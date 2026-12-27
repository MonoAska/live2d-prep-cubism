"""Exercise the offline entry point and the sample without external artwork."""
import base64
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from PIL import Image, ImageChops, ImageCms
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[1]
STUDIO = ROOT / 'scripts' / 'studio.py'


class ReviewTests(unittest.TestCase):
    def test_bundled_demo_is_standalone_and_uses_current_template(self):
        template = (ROOT / 'assets/review.html').read_text(encoding='utf-8')
        demo = (ROOT / 'assets/demo.html').read_text(encoding='utf-8')
        before, after = template.split('/*SCENE*/null')
        self.assertTrue(demo.startswith(before) and demo.endswith(after))
        scene, payload = json.loads(demo[len(before):-len(after)])
        self.assertEqual(len(scene['layers']), 16)
        self.assertEqual(set(payload), {layer['id'] for layer in scene['layers']})
        for value in payload.values():
            scheme, encoded = value.split(',', 1)
            self.assertEqual(scheme, 'data:image/png;base64')
            self.assertTrue(base64.b64decode(encoded, validate=True).startswith(b'\x89PNG\r\n\x1a\n'))

    def test_missing_pillow_points_to_offline_demo_without_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / '试装'
            result = subprocess.run([sys.executable, '-I', '-S', '-B', '-X', 'utf8', str(STUDIO),
                                     'demo', str(output)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b'assets/demo.html', result.stderr)
            self.assertNotIn(b'Traceback', result.stderr)
            self.assertFalse(output.exists())

    @unittest.skipIf(Image is None, 'Pillow and ImageCms are optional')
    def test_demo_and_psd_match_without_baking_masks(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / '离线 试用'
            cmd = [sys.executable, '-B', '-X', 'utf8', str(STUDIO)]
            subprocess.run(cmd + ['demo', str(folder)], capture_output=True, check=True)
            source, psd = folder / 'scene.json', folder / 'demo.psd'
            subprocess.run(cmd + ['psd', str(source), str(psd)], capture_output=True, check=True)
            manifest = json.loads(psd.with_suffix('.layers.json').read_text(encoding='utf-8'))
            self.assertIn(manifest['fingerprint'], (folder / 'review.html').read_text(encoding='utf-8'))
            original = psd.read_bytes()
            retry = subprocess.run(cmd + ['psd', str(source), str(psd)], capture_output=True)
            self.assertNotEqual(retry.returncode, 0)
            self.assertEqual(original, psd.read_bytes())
            layers = {layer['id']: layer for layer in manifest['layers']}
            self.assertEqual(len(layers), 16)
            for side in ('L', 'R'):
                iris = layers['Iris_' + side]
                mask = layers[iris['clip']]
                x, y = iris['x'] - mask['x'], iris['y'] - mask['y']
                with Image.open(folder / iris['file']) as im, Image.open(folder / mask['file']) as source_mask:
                    alpha = im.getchannel('A')
                    area = source_mask.getchannel('A').crop((x, y, x + im.width, y + im.height))
                    diff = ImageChops.difference(alpha, ImageChops.multiply(alpha, area))
                    self.assertLessEqual(diff.getextrema()[1], 1)
