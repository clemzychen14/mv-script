"""Exercise the sharing boundaries, live dashboard refresh, and seek requests."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

SCRIPT = Path(__file__).resolve().parents[1] / 'mv-script' / 'scripts' / 'share_dashboard.py'
TOKEN_PATTERN = re.compile(r'<script type="application/json" id="project-data">(.*?)</script>', re.S)


class ShareDashboardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.record = {
            'project': {'title': 'Room preview', 'folder': 'sample'},
            'stages': [{'id': 'styles', 'files': [
                {'path': '分镜 看板.png'},
                {'path': 'sample.mp4'},
                {'path': 'private.md'},
                {'path': 'missing.jpg'},
            ]}],
            'shots': [],
        }
        self.save_project()
        (self.root / '分镜 看板.png').write_bytes(b'board image')
        (self.root / 'sample.mp4').write_bytes(b'0123456789')
        (self.root / 'read.md').write_text('# Shared notes', encoding='utf-8')
        (self.root / 'private.md').write_text('Private notes', encoding='utf-8')
        (self.root / '.private.png').write_bytes(b'hidden')
        (self.root / 'unregistered.png').write_bytes(b'unlisted')

    def save_project(self):
        payload = json.dumps(self.record)
        (self.root / 'project_dashboard.html').write_text(
            '<script type="application/json" id="project-data">' + payload + '</script>', encoding='utf-8',
        )

    def start(self, *flags):
        process = subprocess.Popen(
            [sys.executable, '-B', str(SCRIPT), str(self.root), '--port', '0', *flags],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        )
        self.addCleanup(self.stop, process)
        self.process = process
        header = process.stdout.readline()
        if not header:
            self.fail(process.stderr.read())
        self.url = process.stdout.readline().strip()
        self.assertTrue(self.url.startswith('http://127.0.0.1:'), header)
        return self.url

    @staticmethod
    def stop(process):
        process.terminate()
        process.communicate(timeout=4)

    def request(self, path='', status=200, headers=None, method='GET', base=None):
        request = Request((base or self.url) + path, headers=headers or {}, method=method)
        if status >= 400:
            with self.assertRaises(HTTPError) as error:
                urlopen(request, timeout=4)
            response = error.exception
        else:
            response = urlopen(request, timeout=4)
        with response:
            self.assertEqual(response.code, status)
            return response.headers, response.read()

    def snapshot(self):
        headers, body = self.request()
        self.assertEqual(headers['Referrer-Policy'], 'no-referrer')
        self.assertEqual(headers['Cache-Control'], 'no-store')
        return json.loads(TOKEN_PATTERN.search(body.decode('utf-8'))[1])

    def test_default_starts_with_existing_media_private_and_tracks_saved_status(self):
        self.start()
        self.assertEqual(self.snapshot()['lanFiles'], [])
        self.assertTrue(self.snapshot()['lanPreview'])
        self.request('sample.mp4', status=404)
        self.record['project']['title'] = 'Updated plans'
        self.save_project()
        self.assertEqual(self.snapshot()['project']['title'], 'Updated plans')
        states = {item['path']: item['present'] for item in self.snapshot()['stages'][0]['files']}
        self.assertTrue(states['private.md'])
        self.assertFalse(states['missing.jpg'])

    def test_link_exposes_only_explicit_and_initial_recorded_media(self):
        self.start('--recorded-media', '--include', 'read.md', '--no-follow-new')
        self.assertEqual(self.snapshot()['lanFiles'], ['read.md', 'sample.mp4', '分镜 看板.png'])
        self.assertEqual(self.request(quote('分镜 看板.png'))[1], b'board image')
        self.assertEqual(self.request('read.md')[1], b'# Shared notes')
        self.request('private.md', status=404)
        self.request('unregistered.png', status=404)
        self.request('.private.png', status=404)
        self.request('%2e%2e/unregistered.png', status=404)
        (self.root / 'sample.mp4').unlink()
        try:
            (self.root / 'sample.mp4').symlink_to(self.root / 'private.md')
        except OSError:
            pass
        self.request('sample.mp4', status=404)
        site = urlsplit(self.url)
        self.request(base=f'{site.scheme}://{site.netloc}/wrong/', status=404)
        self.request(base=f'{site.scheme}://{site.netloc}/', status=404)
        self.request('read.md', status=501, method='POST')
        self.assertEqual((self.root / 'read.md').read_bytes(), b'# Shared notes')
        self.record['stages'][0]['files'].append({'path': 'unregistered.png'})
        self.save_project()
        self.request('unregistered.png', status=404)

    def test_range_responses_support_media_preview(self):
        self.start('--recorded-media')
        headers, body = self.request('sample.mp4', status=206, headers={'Range': 'bytes=2-4'})
        self.assertEqual(headers['Content-Range'], 'bytes 2-4/10')
        self.assertEqual(headers['Accept-Ranges'], 'bytes')
        self.assertEqual(body, b'234')
        self.assertEqual(self.request('sample.mp4', status=206, headers={'Range': 'bytes=-3'})[1], b'789')
        headers, body = self.request('sample.mp4', method='HEAD')
        self.assertEqual(headers['Content-Length'], '10')
        self.assertEqual(body, b'')
        headers, _ = self.request('sample.mp4', status=416, headers={'Range': 'bytes=15-'})
        self.assertEqual(headers['Content-Range'], 'bytes */10')

    def test_local_dashboard_link_stays_private(self):
        directory = self.root / '.lan-share'
        directory.mkdir()
        path = '.lan-share/dashboard-link.html'
        local_url = 'http://192.168.1.25:8765/' + 'x' * 32 + '/'
        (self.root / path).write_text(local_url, encoding='utf-8')
        self.start()
        self.assertNotIn(local_url.encode(), self.request()[1])
        self.request(path, status=404)
        self.request('%2elan-share/dashboard-link.html', status=404)

    def test_followed_categories_update_without_changing_the_link(self):
        character = 'assets/characters/lead.png'
        reference = 'assets/uploads/new-reference.webp'
        scene = 'assets/scenes/stage.png'
        voice = 'assets/characters/lead.wav'
        for path in (character, reference, scene, voice):
            file = self.root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(b'test media')
        self.record['assets'] = [{'path': character}, {'path': voice}]
        self.save_project()
        link = self.start('--follow-category', 'characters', '--follow-category', 'references')
        self.assertEqual(self.snapshot()['lanFiles'], [character])
        self.request(reference, status=404)
        self.request(voice, status=404)

        self.record['assets'].extend([{'path': reference, 'category': 'references'}, {'path': scene}])
        self.save_project()
        self.assertEqual(self.request(reference, base=link)[1], b'test media')
        self.assertEqual(self.snapshot()['lanFiles'], sorted([character, reference]))
        self.request(scene, status=404)

        self.record['assets'][0]['category'] = 'other'
        self.save_project()
        self.request(character, status=404)
        self.assertEqual(self.snapshot()['lanFiles'], [reference])

    def test_new_registered_media_is_shared_and_unregistered_files_stay_private(self):
        link = self.start()
        media = 'storyboard_images/new board.png'
        file = self.root / media
        file.parent.mkdir()
        file.write_bytes(b'new board')
        self.request(quote(media), status=404)
        self.record['shots'].append({'id': 'S1', 'thumbnail': media})
        self.record['stages'][0]['files'].append({'path': 'read.md'})
        (self.root / 'missing.jpg').write_bytes(b'now available')
        self.save_project()
        self.assertEqual(self.request(quote(media), base=link)[1], b'new board')
        self.assertEqual(self.request('missing.jpg')[1], b'now available')
        self.assertEqual(self.snapshot()['lanFiles'], ['missing.jpg', media])
        self.request('read.md', status=404)
        self.request('sample.mp4', status=404)
        self.record['shots'].clear()
        self.save_project()
        self.request(quote(media), status=404)
        self.assertEqual(self.snapshot()['lanFiles'], ['missing.jpg'])

    def test_follow_new_can_extend_existing_categories_and_survives_restart(self):
        self.record['assets'] = [{'path': 'unregistered.png', 'category': 'characters'}]
        self.save_project()
        flags = ('--follow-category', 'characters', '--follow-new')
        link = self.start(*flags)
        self.assertEqual(self.snapshot()['lanFiles'], ['unregistered.png'])
        self.record['assets'].append({'path': 'new.mp4', 'category': 'outputs'})
        (self.root / 'new.mp4').write_bytes(b'new animatic')
        self.save_project()
        self.assertEqual(self.snapshot()['lanFiles'], ['new.mp4', 'unregistered.png'])
        self.process.terminate()
        self.process.wait(timeout=4)
        session = self.root / '.session.json'
        session.write_text(json.dumps({'project': str(self.root.resolve()), 'link': link}), encoding='utf-8')
        self.assertEqual(self.start('--resume-session', str(session), *flags), link)
        self.assertEqual(self.request('new.mp4')[1], b'new animatic')
        self.assertEqual(self.snapshot()['lanFiles'], ['new.mp4', 'unregistered.png'])
        self.request('sample.mp4', status=404)
        baseline = next((self.root / '.lan-share').glob('baseline-*.json'))
        self.request('.lan-share/' + baseline.name, status=404)

    def test_existing_session_record_reuses_the_same_link(self):
        link = self.start()
        self.process.terminate()
        self.process.wait(timeout=4)
        session = self.root / '.session.json'
        session.write_text(json.dumps({'project': str(self.root.resolve()), 'link': link}), encoding='utf-8')
        self.assertEqual(self.start('--resume-session', str(session), '--follow-category', 'characters'), link)
        self.assertEqual(self.snapshot()['project']['title'], 'Room preview')


if __name__ == '__main__':
    unittest.main(verbosity=2)
