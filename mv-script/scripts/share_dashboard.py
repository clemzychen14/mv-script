#!/usr/bin/env python3
"""Serve a token-protected, read-only MV dashboard on a trusted local network."""
import argparse
import ipaddress
import json
import mimetypes
import os
import re
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

DASHBOARD = 'project_dashboard.html'
TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'project-dashboard.html'
DATA = re.compile(r'(<script type="application/json" id="project-data">)(.*?)(</script>)', re.S)
PRIVATE_NETWORKS = tuple(ipaddress.IPv4Network(prefix) for prefix in (
    '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16', '169.254.0.0/16',
))
MEDIA = frozenset('avif bmp gif jpeg jpg png svg webp aac aif aiff flac m4a mp3 ogg opus wav m4v mov mp4 ogv webm'.split())
OTHER_FILES = frozenset('csv md markdown pdf srt txt vtt zip'.split())
DASHBOARD_POLICY = (
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data:; media-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'"
)


def valid_path(path):
    return (isinstance(path, str)
            and re.search(r'[\\:\x00-\x1f\x7f]', path) is None
            and all(part and not part.startswith('.') for part in path.split('/')))


def extension(path):
    return Path(path).suffix.lower().lstrip('.')


def project_file(root, path):
    """Resolve visible regular files within the project, leaving symlink targets private."""
    if not valid_path(path):
        return None
    candidate = root.joinpath(*path.split('/'))
    try:
        resolved = candidate.resolve(strict=True)
        if not resolved.is_relative_to(root) or not resolved.is_file():
            return None
        for relative in (candidate, *candidate.parents):
            if relative == root:
                break
            if relative.is_symlink():
                return None
        return resolved
    except (OSError, RuntimeError, ValueError):
        return None


def file_records(value):
    """Visit the dashboard's file entries across stages, versions, and shots."""
    if isinstance(value, dict):
        for key, child in value.items():
            if key in ('files', 'assets') and isinstance(child, list):
                yield from (record for record in child if isinstance(record, dict))
            else:
                yield from file_records(child)
    elif isinstance(value, list):
        for child in value:
            yield from file_records(child)


def read_project(root):
    path = project_file(root, DASHBOARD)
    if path is None:
        raise ValueError('The project root must contain project_dashboard.html.')
    data = DATA.search(path.read_text(encoding='utf-8'))
    if data is None:
        raise ValueError('The dashboard has no project-data block.')
    record = json.loads(data[2])
    if (not isinstance(record, dict) or not isinstance(record.get('project'), dict)
            or not isinstance(record.get('stages'), list) or not isinstance(record.get('shots'), list)):
        raise ValueError('The dashboard does not contain a valid project record.')
    return record


def shared_files(root, initial, include, recorded_media):
    allowed = set()
    if recorded_media:
        candidates = [record.get('path') for record in file_records(initial)]
        for shot in initial.get('shots', []):
            if isinstance(shot, dict):
                candidates.append(shot.get('thumbnail'))
        allowed.update(path for path in candidates if valid_path(path) and extension(path) in MEDIA
                       and project_file(root, path) is not None)
    for path in include:
        if not valid_path(path) or extension(path) not in MEDIA | OTHER_FILES or project_file(root, path) is None:
            raise ValueError('Cannot share this path: ' + path)
        allowed.add(path)
    return frozenset(allowed)


def render_dashboard(root, template, allowed):
    record = read_project(root)
    record['lanPreview'] = True
    record['lanFiles'] = sorted(path for path in allowed if project_file(root, path) is not None)
    for entry in file_records(record):
        entry['present'] = project_file(root, entry.get('path')) is not None
    payload = json.dumps(record, ensure_ascii=False).replace('<', r'\u003c')
    return DATA.sub(lambda match: match[1] + '\n' + payload + '\n' + match[3], template, count=1).encode('utf-8')


def byte_range(header, size):
    if header is None:
        return 0, size
    match = re.fullmatch(r'bytes=(\d{0,20})-(\d{0,20})', header)
    if match is None or not size:
        raise ValueError('Invalid byte range.')
    start, end = match.groups()
    if not start:
        if not end or int(end) == 0:
            raise ValueError('Invalid suffix range.')
        return max(0, size - int(end)), size
    offset = int(start)
    stop = min(size, int(end) + 1) if end else size
    if offset >= stop:
        raise ValueError('Range is outside the file.')
    return offset, stop


class ShareHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        return

    def do_GET(self):
        self.respond(send_body=True)

    def do_HEAD(self):
        self.respond(send_body=False)

    def respond(self, send_body):
        parts = self.path.partition('?')[0].split('/', 2)
        if len(parts) != 3 or parts[0] or not secrets.compare_digest(parts[1].encode(), self.server.token.encode()):
            self.send_error(404)
            return
        try:
            path = unquote(parts[2], errors='strict')
        except UnicodeError:
            self.send_error(404)
            return
        if path in ('', DASHBOARD):
            try:
                body = render_dashboard(self.server.root, self.server.template, self.server.allowed)
            except (OSError, ValueError):
                self.send_error(503, 'The project dashboard is unavailable.')
                return
            self.send_response(200)
            self.headers_for('text/html; charset=utf-8', len(body), DASHBOARD_POLICY)
            if send_body:
                self.write_body(body)
            return

        source = project_file(self.server.root, path) if path in self.server.allowed else None
        if source is None:
            self.send_error(404)
            return
        try:
            stream = source.open('rb')
        except OSError:
            self.send_error(404)
            return
        with stream:
            size = os.fstat(stream.fileno()).st_size
            requested = self.headers.get('Range')
            try:
                start, stop = byte_range(requested, size)
            except ValueError:
                self.send_response(416)
                self.send_header('Content-Range', f'bytes */{size}')
                self.headers_for('text/plain', 0)
                return
            self.send_response(206 if requested is not None else 200)
            self.send_header('Accept-Ranges', 'bytes')
            if requested is not None:
                self.send_header('Content-Range', f'bytes {start}-{stop - 1}/{size}')
            kind = extension(path)
            media_type = 'text/plain; charset=utf-8' if kind in ('csv', 'md', 'markdown', 'srt', 'txt') \
                else mimetypes.guess_type(path)[0] or 'application/octet-stream'
            if kind in ('pdf', 'zip'):
                self.send_header('Content-Disposition', 'attachment')
            self.headers_for(media_type, stop - start)
            if send_body:
                stream.seek(start)
                remaining = stop - start
                while remaining:
                    chunk = stream.read(min(65536, remaining))
                    if not chunk or not self.write_body(chunk):
                        break
                    remaining -= len(chunk)

    def headers_for(self, media_type, length, policy="default-src 'none'; sandbox"):
        self.send_header('Content-Type', media_type)
        self.send_header('Content-Length', str(length))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', policy)
        self.end_headers()

    def write_body(self, chunk):
        try:
            self.wfile.write(chunk)
        except (BrokenPipeError, ConnectionResetError):
            return False
        return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path, help='Project folder containing project_dashboard.html')
    parser.add_argument('--bind', default='127.0.0.1', help='Host IPv4 address (default: this host only)')
    parser.add_argument('--port', type=int, default=8765, help='Listening port (default: 8765)')
    parser.add_argument('--recorded-media', action='store_true', help='Also share image, audio, and video files recorded on launch')
    parser.add_argument('--include', action='append', default=[], metavar='PROJECT_PATH', help='Share one project-relative file; repeat for more')
    args = parser.parse_args()
    try:
        address = ipaddress.IPv4Address(args.bind)
        if not address.is_loopback and not any(address in network for network in PRIVATE_NETWORKS):
            raise ValueError('Choose a specific private LAN or loopback IPv4 address.')
        if not 0 <= args.port <= 65535:
            raise ValueError('Choose a valid port.')
        root = args.project.resolve(strict=True)
        initial = read_project(root)
        template = TEMPLATE.read_text(encoding='utf-8')
        allowed = shared_files(root, initial, args.include, args.recorded_media)
        server = ThreadingHTTPServer((str(address), args.port), ShareHandler)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    with server:
        server.root = root
        server.template = template
        server.allowed = allowed
        server.token = secrets.token_urlsafe(24)
        print(f'Read-only dashboard ({len(allowed)} shared files):', flush=True)
        print(f'http://{address}:{server.server_port}/{server.token}/', flush=True)
        print('Press Ctrl+C to stop sharing.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
