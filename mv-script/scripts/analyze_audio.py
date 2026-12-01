#!/usr/bin/env python3
"""Measure a local song's energy and map timed lyric cues to the same clock."""

import argparse
from array import array
import csv
from dataclasses import dataclass
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Optional


RATE = 16000
WINDOW = RATE // 10
MAX_SECONDS = 1800
SRT_TIME = r"(\d{2,}:[0-5]\d:[0-5]\d[,.]\d{3})"
SRT_CUE = re.compile(rf"^{SRT_TIME}\s+-->\s+{SRT_TIME}(?:\s|$)")
LRC_TIME = re.compile(r"\[(\d+):([0-5]\d)(?:[.:](\d{1,3}))?\]")


@dataclass
class Cue:
    start_ms: int
    end_ms: Optional[int]
    text: str


def srt_ms(value):
    hours, minutes, seconds, millis = map(int, re.split(r"[:,.]", value))
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + millis


def srt_cues(text):
    cues = []
    for block in re.split(r"\n[ \t]*\n", text.strip()):
        if not block:
            continue
        lines = block.splitlines()
        if lines[0].strip().isdigit():
            lines = lines[1:]
        match = SRT_CUE.match(lines[0].strip()) if lines else None
        if not match:
            raise ValueError("Invalid SRT cue near: " + block.splitlines()[0][:80])
        start, end = map(srt_ms, match.groups())
        if end <= start:
            raise ValueError("SRT cue end must be later than its start")
        cues.append(Cue(start, end, "\n".join(lines[1:])))
    return cues


def lrc_cues(text):
    offsets = re.findall(r"^\s*\[offset:\s*([+-]?\d+)\s*\]\s*$", text,
                         re.MULTILINE | re.IGNORECASE)
    offset_ms = int(offsets[-1]) if offsets else 0
    cues = []
    for line in text.splitlines():
        line = line.lstrip()
        starts = []
        match = LRC_TIME.match(line)
        while match:
            minutes, seconds, fraction = match.groups()
            ms = (int(minutes) * 60 + int(seconds)) * 1000
            starts.append(ms + int((fraction or "").ljust(3, "0")) - offset_ms)
            line = line[match.end():].lstrip()
            match = LRC_TIME.match(line)
        # A timestamp with empty text can be a break and ends the prior window.
        cues.extend(Cue(start, None, line) for start in starts)
    return cues, offset_ms


def decode(audio, ffmpeg, pcm):
    command = [
        ffmpeg, "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file,pipe",
        "-i", str(audio), "-vn", "-sn", "-dn", "-ac", "1", "-ar", str(RATE),
        "-t", str(MAX_SECONDS + 1), "-c:a", "pcm_s16le", "-f", "s16le", "pipe:1",
    ]
    result = subprocess.run(command, stdout=pcm, stderr=subprocess.PIPE, timeout=120)
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError("Audio decoding failed: " + message[-800:])
    size = pcm.tell()
    if size == 0 or size % 2:
        raise RuntimeError("Decoder returned empty or incomplete PCM audio")
    if size > MAX_SECONDS * RATE * 2:
        raise ValueError(f"Audio exceeds {MAX_SECONDS} seconds; analyze a local excerpt")
    return size // 2


def measure(pcm, first, end):
    if end <= first:
        return None, None
    pcm.seek(first * 2)
    count = end - first
    total = peak = 0
    for position in range(first, end, RATE):
        size = min(RATE, end - position)
        samples = array("h", pcm.read(size * 2))
        if sys.byteorder != "little":
            samples.byteswap()
        total += sum(sample * sample for sample in samples)
        peak = max(peak, max(samples), -min(samples))
    fs_squared = 32768 ** 2
    rms_dbfs = round(10 * math.log10(total / count / fs_squared), 2) if total else None
    peak_dbfs = round(20 * math.log10(peak / 32768), 2) if peak else None
    return rms_dbfs, peak_dbfs


def local_transcript(audio, output, config_path):
    if not config_path.is_file():
        return None, "unavailable", "No local lyrics transcriber configured"
    try:
        settings = json.loads(config_path.read_text(encoding="utf-8"))
        executable = Path(settings["executable"]).expanduser().resolve()
        model_dir = Path(settings["sensevoice_model_dir"]).expanduser().resolve()
        if not executable.is_file() or not os.access(executable, os.X_OK):
            raise ValueError("Local Transcriber executable is unavailable")
        if not (model_dir / "model.pt").is_file() or not (model_dir / "config.yaml").is_file():
            raise ValueError("Local SenseVoiceSmall weights are unavailable")
        # An explicit local snapshot avoids invoking the model download path.
        env = dict(os.environ, LYRICSCOG_SENSEVOICE_PATH=str(model_dir),
                   MODELSCOPE_OFFLINE="1", HF_HUB_OFFLINE="1")
        with tempfile.TemporaryDirectory(prefix="mv-lyrics-") as temporary:
            transcript = Path(temporary) / "lyrics.srt"
            result = subprocess.run(
                [str(executable), "--cli", str(audio), "--model", "sensevoice",
                 "-o", str(transcript)],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE, env=env, timeout=600,
            )
            if result.returncode or not transcript.is_file():
                raise RuntimeError("Local transcriber failed: " +
                                   result.stderr.decode("utf-8", errors="replace")[-800:])
            destination = output / transcript.name
            review = transcript.with_suffix(".review.txt")
            for source in (transcript, review):
                if source.is_file():
                    with source.open("rb") as original, (output / source.name).open("xb") as copy:
                        shutil.copyfileobj(original, copy)
        return destination, "transcribed", None
    except (KeyError, OSError, RuntimeError, TypeError, ValueError, subprocess.TimeoutExpired) as exc:
        return None, "unavailable", str(exc)


def read_lyrics(path):
    if path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("Lyric sidecar exceeds 2 MiB")
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".srt":
        return srt_cues(text), 0
    if path.suffix.lower() == ".lrc":
        return lrc_cues(text)
    raise ValueError("Timed lyrics must be a UTF-8 SRT or LRC file")


def lyric_rows(cues, pcm, samples):
    starts = sorted({cue.start_ms for cue in cues})
    next_start = dict(zip(starts, starts[1:]))
    for index, cue in enumerate(sorted(cues, key=lambda c: c.start_ms), 1):
        if not cue.text:
            continue
        stats_end_ms = cue.end_ms if cue.end_ms is not None else next_start.get(cue.start_ms)
        first = max(0, cue.start_ms * RATE // 1000)
        end = samples if stats_end_ms is None else min(samples, stats_end_ms * RATE // 1000)
        overlaps = end > first
        yield (
            f"L{index:03}", cue.start_ms / 1000,
            cue.end_ms / 1000 if cue.end_ms is not None else None,
            "line_range" if cue.end_ms is not None else "display_window",
            first / RATE if overlaps else None, end / RATE if overlaps else None,
            *measure(pcm, first, end),
            "mapped" if overlaps else "outside_audio", cue.text,
        )


def write_csv(path, columns, rows):
    with path.open("x", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--lyrics", type=Path, help="Timed lyrics in SRT or LRC")
    source.add_argument("--instrumental", action="store_true", help="Measure energy only")
    parser.add_argument("--transcriber-config", type=Path,
                        default=Path.home() / ".config/mv-script/lyrics.json")
    args = parser.parse_args(argv)
    audio = args.audio.expanduser().resolve()
    lyrics = args.lyrics.expanduser().resolve() if args.lyrics else None
    output = args.output.expanduser().resolve()
    ffmpeg = shutil.which("ffmpeg")
    if not audio.is_file() or (lyrics is not None and not lyrics.is_file()):
        parser.error("Input audio and lyric sidecars must be accessible local files")
    if args.output.expanduser().is_symlink() or (
            output.exists() and (not output.is_dir() or any(output.iterdir()))):
        parser.error("Output directory must be absent or empty")
    if not ffmpeg:
        parser.error("FFmpeg is required for audio energy analysis")
    try:
        notes = None
        origin = "instrumental" if args.instrumental else "provided"
        cues, lrc_offset_ms = read_lyrics(lyrics) if lyrics else ([], 0)
        with tempfile.TemporaryFile() as pcm:
            samples = decode(audio, ffmpeg, pcm)
            output.mkdir(parents=True, exist_ok=True)
            if not lyrics and not args.instrumental:
                lyrics, origin, notes = local_transcript(
                    audio, output, args.transcriber_config.expanduser())
                if lyrics:
                    try:
                        cues, lrc_offset_ms = read_lyrics(lyrics)
                    except (OSError, ValueError) as exc:
                        notes = "Transcribed cues could not be read: " + str(exc)
            envelope = (
                (first / RATE, min(first + WINDOW, samples) / RATE,
                 *measure(pcm, first, min(first + WINDOW, samples)))
                for first in range(0, samples, WINDOW)
            )
            write_csv(output / "energy_envelope.csv",
                      ("start_s", "end_s", "rms_dbfs", "peak_dbfs"), envelope)
            rows = list(lyric_rows(cues, pcm, samples))
            if rows:
                write_csv(output / "lyrics_energy.csv", (
                    "line_id", "lyric_start_s", "lyric_end_s", "interval_basis",
                    "energy_start_s", "energy_end_s", "rms_dbfs", "peak_dbfs",
                    "status", "text",
                ), rows)
        summary = {
            "audio": audio.name, "decoded_samples": samples, "duration_seconds": samples / RATE,
            "time_origin": "first decoded audio sample", "sample_rate": RATE, "channels": 1,
            "energy_method": "mono PCM RMS and sample peak dBFS; blank at digital silence",
            "envelope_window_seconds": WINDOW / RATE,
            "lyrics": lyrics.name if lyrics else None,
            "lyrics_source": origin, "lyric_lines": len(rows),
            "lyrics_engine": "LYRICSCOG Transcriber / SenseVoiceSmall" if origin == "transcribed" else None,
            "lyric_timing": "needs_review" if rows else "no_cues",
            "lrc_offset_ms_subtracted_from_timestamps": lrc_offset_ms, "notes": notes,
        }
        with (output / "analysis.json").open("x", encoding="utf-8") as file:
            json.dump(summary, file, ensure_ascii=False, indent=2)
            file.write("\n")
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"Audio analysis failed: {exc}\n")
    print(f"Audio energy analyzed; lyric source: {origin}; timed lines: {len(rows)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
