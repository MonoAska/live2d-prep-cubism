"""Unit tests for scripts/check_delivery.py (read-only runtime package validator)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import check_delivery  # noqa: E402

PNG_STUB = b'\x89PNG\r\n\x1a\n' + b'\x00\x00\x00\rIHDR' + b'\x00' * 17
MOC3_STUB = b'MOC3\x04' + b'\x00' * 32


def build_sample_bundle(root: Path, *, with_physics=True, declare_physics=True,
                        texture_disk_name='texture_00.png',
                        texture_ref='Avatar.4096/texture_00.png',
                        create_texture=True):
    tex_dir = root / 'Avatar.4096'
    tex_dir.mkdir(parents=True, exist_ok=True)
    (root / 'Avatar.moc3').write_bytes(MOC3_STUB)
    if create_texture:
        (tex_dir / texture_disk_name).write_bytes(PNG_STUB)
    refs = {
        'Moc': 'Avatar.moc3',
        'Textures': [texture_ref],
    }
    if declare_physics:
        refs['Physics'] = 'Avatar.physics3.json'
    if with_physics:
        (root / 'Avatar.physics3.json').write_text(json.dumps({'Version': 3}), encoding='utf-8')
    model = {
        'Version': 3,
        'FileReferences': refs,
        'Groups': [
            {'Target': 'Parameter', 'Name': 'EyeBlink', 'Ids': ['ParamEyeLOpen', 'ParamEyeROpen']},
            {'Target': 'Parameter', 'Name': 'LipSync', 'Ids': ['ParamMouthOpenY']},
        ],
    }
    model_path = root / 'Avatar.model3.json'
    model_path.write_text(json.dumps(model, ensure_ascii=False, indent=2), encoding='utf-8')
    return model_path


class DeliveryTests(unittest.TestCase):
    def test_1_valid_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / '测试 角色'
            model_path = build_sample_bundle(root)
            res = check_delivery.validate_target(model_path)
        self.assertTrue(res['ok'], res)
        self.assertEqual(res['errors'], [])
        self.assertEqual(res['moc3_version'], 4)
        self.assertEqual(res['textures_count'], 1)
        self.assertIn('Physics', res['declared_optional'])

    def test_2_missing_texture_blocks_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_path = build_sample_bundle(Path(tmp), create_texture=False)
            res = check_delivery.validate_target(model_path)
        self.assertFalse(res['ok'])
        self.assertTrue(any('texture_00.png' in e and 'MISSING_FILE' in e for e in res['errors']), res)

    def test_3_case_mismatch_detected_even_on_windows(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_path = build_sample_bundle(
                Path(tmp),
                texture_disk_name='Texture_00.png',
                texture_ref='Avatar.4096/texture_00.png',
            )
            res = check_delivery.validate_target(model_path)
        self.assertFalse(res['ok'])
        self.assertTrue(any('CASE_MISMATCH' in e for e in res['errors']), res)

    def test_4_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / 'escape.png').write_bytes(PNG_STUB)
            root = base / 'model'
            model_path = build_sample_bundle(root, texture_ref='../escape.png', create_texture=False)
            res = check_delivery.validate_target(model_path)
        self.assertFalse(res['ok'])
        self.assertTrue(any('PATH_TRAVERSAL' in e for e in res['errors']), res)

    def test_5_undeclared_optional_physics_does_not_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_path = build_sample_bundle(Path(tmp), with_physics=False, declare_physics=False)
            res = check_delivery.validate_target(model_path)
        self.assertTrue(res['ok'], res)
        self.assertIn('Physics', res['undeclared_optional'])

    def test_declared_missing_physics_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_path = build_sample_bundle(Path(tmp), with_physics=False, declare_physics=True)
            res = check_delivery.validate_target(model_path)
        self.assertFalse(res['ok'])
        self.assertTrue(any('Avatar.physics3.json' in e for e in res['errors']), res)

    def test_orphan_moc3_gives_actionable_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            moc = Path(tmp) / 'Solo.moc3'
            moc.write_bytes(MOC3_STUB)
            res = check_delivery.validate_target(moc)
        self.assertFalse(res['ok'])
        self.assertTrue(any('ORPHAN_MOC3' in e for e in res['errors']), res)

    def test_cli_valid_directory_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_sample_bundle(root)
            proc = subprocess.run(
                [sys.executable, '-B', str(SCRIPTS / 'check_delivery.py'), str(root), '--json'],
                capture_output=True, text=True, check=False,
            )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload['ok'])


if __name__ == '__main__':
    unittest.main()
