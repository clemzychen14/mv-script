# 歌词、时间轴与能量分析

## 确定音频和歌词来源

以本轮采用的歌曲版本为准，记录文件、解码时长和时间轴零点。只分析片段时记下源音频起点，后续在全曲时间轴加回偏移。优先使用与该版音频匹配的 LRC、SRT 或已确认的逐句时间表。核查版本、时长、重复段落、错位和重叠。

只有音频时，用已可用的本地歌声转写工具识别逐句唱词与时间。保留原始转写、识别工具、版本及有疑义的行。用户给了无时间歌词时保留原文，可用已可用的对齐工具，或用逐句转写作候选，逐段核对漏唱、重复和换序。用户原文、识别稿和已确认对齐可分别追溯。听不清、找不到对应时段或只有片段级时间的内容注明待核对。器乐段记录能量与听辨线索。

## 本地工具

`scripts/analyze_audio.py` 使用 FFmpeg 解码本地音频。用 `SKILL_DIR` 代指实际技能目录。

```sh
python3 "SKILL_DIR/scripts/analyze_audio.py" song.mp3 --output audio_analysis
python3 "SKILL_DIR/scripts/analyze_audio.py" song.mp3 --lyrics song.srt --output audio_analysis_v02
```

`--lyrics` 接受 UTF-8 SRT 或普通 LRC。只有音频时，脚本尝试使用本机配置的 LYRICSCOG Transcriber 和 SenseVoiceSmall。用已安装的可执行文件和已缓存的本地模型配置 `~/.config/mv-script/lyrics.json`，也可通过 `--transcriber-config` 指定采用的配置。

```json
{
  "executable": "/path/to/Transcriber.app/Contents/MacOS/Transcriber",
  "sensevoice_model_dir": "/path/to/local/SenseVoiceSmall"
}
```

配置使用已有的 `Transcriber --cli` 接口，模型目录应含 `model.pt` 与 `config.yaml`。也可以用其他已有本地歌声工具导出时间字幕后传给脚本。转写工具或权重不可用时，先保留能量分析，在摘要中写明原因。已确认纯器乐时用 `--instrumental`。单次分析支持最长 30 分钟的本地音频，输出目录须为空或尚不存在。

## 把三种证据放在同一时间轴

| 文件 | 内容 |
| --- | --- |
| `analysis.json` | 解码时长、时间轴零点、音频处理与能量算法、歌词来源及核验状态 |
| `energy_envelope.csv` | 每 0.1 秒的混音 RMS 与样本峰值，以 16 kHz 单声道 PCM 和 dBFS 表示；数字静音留空 |
| `lyrics.srt` 和 `lyrics.review.txt` | 本地工具产生的逐句唱词与校对提示，转写时保存 |
| `lyrics_energy.csv` | 镜头设计可引用的歌词行号、起止、能量统计区间、RMS、峰值和歌词 |

SRT 按每条字幕的起止计算音频区间。LRC 的下一行或音频结尾可用作统计窗结束，歌词结束栏留空。LRC 有全局 `offset` 标签时记录按毫秒提前或延后的调整值。时间戳超出音频范围时，保留原时间并只统计与实际音频重合的部分。字幕时间的精度和歌曲混音的能量是两种证据，统计结果不代表人声响度。

在 `music_narrative_map.md` 中把关键歌词行、时间、前后能量趋势和画面选择并排记录。选对编排有用的句首、句尾、能量上升或回落作为候选切点，标明它来自对齐稿、听辨还是分析曲线，并区分采用的剪辑时间。副歌、重拍、情绪和口型同步须有各自的核验依据。
