#!/usr/bin/env python3
"""Serve a token-protected, read-only MV dashboard on a trusted local network."""
import argparse
import ipaddress
import json
import mimetypes
import os
import re
import secrets
import signal
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

DASHBOARD = 'project_dashboard.html'
TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'project-dashboard.html'
DATA = re.compile(r'(<script type="application/json" id="project-data">)(.*?)(</script>)', re.S)
PRIVATE_NETWORKS = tuple(ipaddress.IPv4Network(prefix) for prefix in (
    '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16', '169.254.0.0/16',
))
IMAGES = frozenset('avif bmp gif jpeg jpg png svg webp'.split())
AUDIO = frozenset('aac aif aiff flac m4a mp3 ogg opus wav'.split())
VIDEO = frozenset('m4v mov mp4 ogv webm'.split())
MEDIA = IMAGES | AUDIO | VIDEO
OTHER_FILES = frozenset('csv md markdown pdf srt txt vtt zip'.split())
FOLLOW_CATEGORIES = ('characters', 'references')
ASSET_CATEGORIES = frozenset((
    'characters', 'scenes', 'props', 'storyboards', 'references', 'audio', 'outputs', 'other',
))
ASSET_FOLDERS = {
    'characters': 'characters', 'cast': 'characters',
    'scenes': 'scenes', 'backgrounds': 'scenes', 'environments': 'scenes',
    'props': 'props', 'storyboard': 'storyboards', 'storyboards': 'storyboards',
    'storyboard_images': 'storyboards', 'references': 'references',
    'audio': 'audio', 'music': 'audio', 'animatic': 'outputs', 'still_edit': 'outputs',
    'outputs': 'outputs', 'renders': 'outputs',
}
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


def followed_media(record, categories):
    """Share only currently registered media in the opted-in categories."""
    if not categories:
        return set()
    assets = record.get('assets')
    explicit = {}
    for entry in assets if isinstance(assets, list) else ():
        if not isinstance(entry, dict) or not valid_path(entry.get('path')):
            continue
        category = entry.get('category')
        if isinstance(category, str) and category in ASSET_CATEGORIES:
            explicit[entry['path']] = category

    allowed = set()
    for entry in file_records(record):
        path = entry.get('path')
        if not valid_path(path):
            continue
        suffix = extension(path)
        if suffix not in MEDIA:
            continue
        category = explicit.get(path, entry.get('category'))
        if not isinstance(category, str) or category not in ASSET_CATEGORIES:
            folders = path.lower().split('/')[:-1]
            category = next((ASSET_FOLDERS[part] for part in folders if part in ASSET_FOLDERS), None)
            if category is None and suffix not in AUDIO:
                if 'source_media' in folders or entry.get('role') == 'reference':
                    category = 'references'
        if category in categories and (category != 'characters' or suffix in IMAGES):
            allowed.add(path)
    return allowed


def render_dashboard(root, template, allowed, categories):
    record = read_project(root)
    allowed = allowed | followed_media(record, categories)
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
                body = render_dashboard(self.server.root, self.server.template, self.server.allowed, self.server.categories)
            except (OSError, ValueError):
                self.send_error(503, 'The project dashboard is unavailable.')
                return
            self.send_response(200)
            self.headers_for('text/html; charset=utf-8', len(body), DASHBOARD_POLICY)
            if send_body:
                self.write_body(body)
            return

        source = self.shared_path(path)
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

    def shared_path(self, path):
        if path in self.server.allowed:
            return project_file(self.server.root, path)
        categories = self.server.categories
        if not categories or not valid_path(path) or extension(path) not in MEDIA:
            return None
        try:
            if path not in followed_media(read_project(self.server.root), categories):
                return None
        except (OSError, ValueError):
            return None
        return project_file(self.server.root, path)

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


def resumed_link(path, root, address):
    record = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(record, dict) or record.get('project') != str(root):
        raise ValueError('The session record belongs to a different project.')
    raw_link = record.get('link')
    if not isinstance(raw_link, str):
        raise ValueError('The session record does not contain a valid link.')
    link = urlsplit(raw_link)
    match = re.fullmatch(r'/([A-Za-z0-9_-]{32})/', link.path)
    if (link.scheme != 'http' or link.netloc != f'{address}:{link.port}' or not link.port
            or link.query or link.fragment or not match):
        raise ValueError('The session record does not match the selected host address.')
    return link.port, match[1]


def publish_local_link(root, url):
    directory = root / '.lan-share'
    directory.mkdir(mode=0o700, exist_ok=True)
    if directory.is_symlink():
        raise OSError('The local share folder must be inside the project.')
    path = directory / 'dashboard-link.html'
    payload = json.dumps({'type': 'mv-local-share', 'url': url, 'pid': os.getpid()}).replace('<', r'\u003c')
    markup = f'<!doctype html><meta charset="utf-8"><script>parent.postMessage({payload}, "*")</script>\n'
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=directory, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(markup)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return path, markup


def stop_on_signal(signum, frame):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path, help='Project folder containing project_dashboard.html')
    parser.add_argument('--bind', default='127.0.0.1', help='Host IPv4 address (default: this host only)')
    parser.add_argument('--port', type=int, default=8765, help='Listening port (default: 8765)')
    parser.add_argument('--recorded-media', action='store_true', help='Also share image, audio, and video files recorded on launch')
    parser.add_argument('--include', action='append', default=[], metavar='PROJECT_PATH', help='Share one project-relative file; repeat for more')
    parser.add_argument('--follow-category', action='append', choices=FOLLOW_CATEGORIES, default=[],
                        help='Share currently registered media in this category; repeat for more')
    parser.add_argument('--resume-session', type=Path, metavar='SESSION_JSON',
                        help='Reuse the link in a local session record after stopping its previous server')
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
        categories = frozenset(args.follow_category)
        port, token = resumed_link(args.resume_session, root, address) if args.resume_session \
            else (args.port, secrets.token_urlsafe(24))
        server = ThreadingHTTPServer((str(address), port), ShareHandler)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    with server:
        server.root = root
        server.template = template
        server.allowed = allowed
        server.categories = categories
        server.token = token
        current = allowed | followed_media(initial, categories)
        count = sum(project_file(root, path) is not None for path in current)
        url = f'http://{address}:{server.server_port}/{server.token}/'
        local_link = None
        signal.signal(signal.SIGTERM, stop_on_signal)
        try:
            if not address.is_loopback:
                try:
                    local_link = publish_local_link(root, url)
                except OSError as error:
                    print(f'Could not update the local dashboard link: {error}', file=sys.stderr)
            print(f'Read-only dashboard ({count} shared files):', flush=True)
            print(url, flush=True)
            print('Press Ctrl+C to stop sharing.', flush=True)
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            if local_link:
                path, markup = local_link
                try:
                    if path.read_text(encoding='utf-8') == markup:
                        path.unlink(missing_ok=True)
                except FileNotFoundError:
                    pass


if __name__ == '__main__':
    main()
