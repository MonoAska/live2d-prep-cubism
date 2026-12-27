"""Unit tests for scripts/doctor.py (read-only environment checks)."""
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import doctor  # noqa: E402


class DoctorTests(unittest.TestCase):
    def test_delivery_step_does_not_require_pillow_or_psd2live(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(doctor, 'check_pillow', side_effect=AssertionError('should not check pillow')):
                with mock.patch.object(doctor, 'check_mcp_loopback', side_effect=AssertionError('should not check mcp')):
                    res = doctor.diagnose('delivery', workdir=Path(tmp))
        self.assertTrue(res['ok'])
        self.assertEqual(res['missing'], [])
        self.assertIn('python', res['capabilities'])

    def test_packet_step_only_uses_stdlib(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(doctor, 'check_pillow', side_effect=AssertionError('should not check pillow')):
                res = doctor.diagnose('packet', workdir=Path(tmp))
        self.assertTrue(res['ok'])
        self.assertEqual(res['missing'], [])

    def test_assembly_reports_missing_pillow(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(doctor, 'check_pillow', return_value=(False, 'Pillow >= 10 not installed')):
                res = doctor.diagnose('assembly', workdir=Path(tmp))
        self.assertFalse(res['ok'])
        self.assertTrue(any('Pillow' in m for m in res['missing']))

    def test_rig_rejects_non_loopback_mcp_url(self):
        res = doctor.diagnose('rig', mcp_url='http://example.com:23871/mcp')
        self.assertFalse(res['ok'])
        self.assertTrue(any('loopback' in m.lower() for m in res['missing']))

    def test_rig_detects_listening_and_closed_loopback_port(self):
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.bind(('127.0.0.1', 0))
        srv.listen(1)
        port = srv.getsockname()[1]
        try:
            up = doctor.diagnose('rig', mcp_url=f'http://127.0.0.1:{port}/mcp')
            self.assertTrue(up['ok'])
            self.assertEqual(up['missing'], [])
        finally:
            srv.close()
        down = doctor.diagnose('rig', mcp_url=f'http://127.0.0.1:{port}/mcp')
        self.assertFalse(down['ok'])
        self.assertTrue(any('23871' in m or str(port) in m for m in down['missing']))

    def test_malformed_url_does_not_crash_or_echo_credentials(self):
        urls = ['https://other.invalid/mcp?key=PRIVATE', 'http://127.0.0.1:bad/',
                'http://[::1', 'http://127.0.0.1:0', 'http://user:PRIVATE@localhost:23871/mcp']
        with mock.patch.object(doctor.socket, 'create_connection') as connect:
            for url in urls:
                with self.subTest(url=url):
                    res = doctor.diagnose('rig', mcp_url=url)
                    self.assertFalse(res['ok'])
                    self.assertNotIn('PRIVATE', json.dumps(res))
                    self.assertTrue(res['hint'])
            connect.assert_not_called()

    def test_disk_access_failure_is_a_diagnostic(self):
        with mock.patch.object(doctor.shutil, 'disk_usage', side_effect=PermissionError('unavailable')):
            result = doctor.diagnose('assembly', workdir=Path('.'))
        self.assertFalse(result['ok'])
        self.assertTrue(result['hint'])

    def test_chinese_and_spaced_workdir_readonly(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / '测试 角色 目录'
            target.mkdir()
            before = list(target.iterdir())
            res = doctor.diagnose('packet', workdir=target)
            after = list(target.iterdir())
        self.assertTrue(res['ok'])
        self.assertEqual(before, after)

    def test_cli_json_output(self):
        proc = subprocess.run(
            [sys.executable, '-B', str(SCRIPTS / 'doctor.py'), 'packet', '--json'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload['ok'])
        self.assertEqual(payload['step'], 'packet')


if __name__ == '__main__':
    unittest.main()
