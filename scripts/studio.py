"""Build an offline layer review or an RGB8 layered PSD. Python 3.10+, Pillow."""
import argparse
import base64
import hashlib
import io
import importlib.util
import sys
import json
import re
from pathlib import Path
try:
    from PIL import Image, ImageCms
except ImportError:
    if __name__ == '__main__':
        sys.exit('生成预览或 PSD 需要 Pillow 10+ 和 ImageCms。仅试用请直接打开 assets/demo.html。')
    raise


_SRGB_PROFILE = ImageCms.createProfile('sRGB')
_SRGB_SAMPLES = bytes([255, 0, 0, 0, 255, 0, 0, 0, 255, 128, 128, 128, 255, 255, 255, 0, 0, 0, 200, 100, 50])


def check(ok, message):
    if not ok:
        raise ValueError(message)


def check_srgb(icc_bytes, filename):
    try:
        profile = ImageCms.ImageCmsProfile(io.BytesIO(icc_bytes))
    except (ImageCms.PyCMSError, OSError, ValueError) as exc:
        raise ValueError(f"Invalid ICC profile: {filename}") from exc
    if profile.profile.xcolor_space.strip() != 'RGB':
        raise ValueError(f"Convert to sRGB first: {filename}")
    try:
        probe = Image.frombytes('RGB', (7, 1), _SRGB_SAMPLES)
        tf = ImageCms.buildTransformFromOpenProfiles(profile, _SRGB_PROFILE, 'RGB', 'RGB')
        out = ImageCms.applyTransform(probe, tf)
    except (ImageCms.PyCMSError, OSError, ValueError) as exc:
        raise ValueError(f"Convert to sRGB first: {filename}") from exc
    diff = max(abs(a - b) for a, b in zip(_SRGB_SAMPLES, out.tobytes()))
    check(diff <= 3, f"Convert to sRGB first: {filename}")


def png(root, filename, size=None, allow_opaque=False):
    check(isinstance(filename, str) and filename.strip(), f"Invalid asset path: {filename}")
    path = (root / filename).resolve()
    check(path.is_relative_to(root), f"Asset outside scene folder: {filename}")
    check(path.is_file(), f"Missing asset: {filename}")
    with path.open('rb') as fp:
        head = fp.read(25)
    check(len(head) >= 25 and head[:8] == b'\x89PNG\r\n\x1a\n' and head[12:16] == b'IHDR',
          f"Expected PNG: {filename}")
    check(head[24] <= 8, f"Convert to 8-bit PNG first: {filename}")
    with Image.open(path) as im:
        check(im.format == 'PNG', f"Expected PNG: {filename}")
        check(not size or im.size == size, f"Expected {size}: {filename}")
        has_alpha = im.mode in ('RGBA', 'LA') or ('transparency' in im.info and im.mode in ('P', 'RGB', 'L'))
        if allow_opaque:
            check(im.mode in ('RGBA', 'RGB', 'LA', 'L', 'P'), f"Unsupported PNG mode: {filename}")
        else:
            check(has_alpha, f"Expected transparent 8-bit PNG: {filename}")
        if im.info.get('icc_profile'):
            check_srgb(im.info['icc_profile'], filename)
        # Strip unrelated metadata before embedding into review pages.
        rgba = im.convert('RGBA') if im.mode != 'RGBA' else im.copy()
        rgba.load()
        rgba.info.clear()
        check(rgba.getchannel('A').getbbox(), f"Empty layer: {filename}")
        return rgba


def rect_ok(box, w, h):
    if not isinstance(box, list) or len(box) != 4 or any(type(v) != int for v in box):
        return False
    x, y, dx, dy = box
    return 0 <= x < x+dx <= w and 0 <= y < y+dy <= h


def scene(path):
    root = path.resolve().parent
    raw = path.read_bytes()
    data = json.loads(raw.decode('utf-8-sig'))
    check(isinstance(data, dict), 'Expected scene JSON object')
    size = data.get('size')
    check(isinstance(size, list) and len(size) == 2, 'Invalid canvas')
    w, h = size
    check(all(type(v) == int and 0 < v <= 30000 for v in (w, h)), 'Invalid canvas')
    check(w*h <= 80_000_000, 'Canvas exceeds this tool’s memory limit')
    states = data.setdefault('states', ['默认'])
    check(isinstance(states, list) and states and all(isinstance(s,str) and s.strip() for s in states)
          and len(states) == len(set(states)), 'Expected distinct state labels')
    views = data.setdefault('views', {})
    check(isinstance(views, dict)
          and all(isinstance(k, str) and k.strip() and k != '全图' and rect_ok(v, w, h) for k, v in views.items()),
          'Invalid view')
    layers = data.get('layers')
    check(isinstance(layers, list) and 0 < len(layers) < 32768, 'Invalid layer count')
    assets, seen_ids = {}, set()
    # Keep the original byte hash available when reviewing older CRLF exports.
    digest = hashlib.sha256(raw.replace(b'\r\n', b'\n'))
    legacy = hashlib.sha256(raw)
    data.pop('legacyFingerprint', None)
    for layer in layers:
        check(isinstance(layer, dict), 'Invalid layer entry')
        name = layer.get('id')
        check(isinstance(name, str) and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,30}', name)
              and name.lower() not in seen_ids, f'Invalid or duplicate ID: {name}')
        seen_ids.add(name.lower())
        if 'clip' in layer and layer['clip'] is not None:
            clip = layer['clip']
            check(isinstance(clip, str) and clip in assets, f'Missing or misordered clip for {name}')
        allowed = layer.get('states', states)
        check(isinstance(allowed, list) and all(isinstance(s, str) for s in allowed)
              and set(allowed) <= set(states), f'Unknown state for {name}')
        im = png(root, layer.get('file'))
        check(rect_ok([layer.get('x'), layer.get('y'), *im.size], w, h), f'Out of bounds: {name}')
        assets[name] = im
        blob = hashlib.sha256(im.tobytes()).digest() + str(im.size).encode()
        digest.update(blob)
        legacy.update(blob)
    if 'reference' in data and data['reference'] is not None:
        assets['@'] = png(root, data['reference'], (w,h), allow_opaque=True)
        blob = hashlib.sha256(assets['@'].tobytes()).digest()
        digest.update(blob)
        legacy.update(blob)
    if legacy.digest() != digest.digest():
        data['legacyFingerprint'] = legacy.hexdigest()
    data['fingerprint'] = digest.hexdigest()
    return data, assets


def preview(src, out):
    data, images = scene(src)
    payload = {}
    for name, im in images.items():
        buf = io.BytesIO()
        im.save(buf, format='PNG')
        payload[name] = 'data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode()
    tpl = (Path(__file__).resolve().parents[1]/'assets'/'review.html').read_text(encoding='utf-8')
    obj = json.dumps([data, payload], ensure_ascii=True, separators=(',',':')).replace('<',r'\u003c')
    marker = '/*SCENE*/null'
    check(tpl.count(marker) == 1, 'Invalid review template. Check the installed skill files.')
    with out.open('x', encoding='utf-8', newline='\n') as f:
        f.write(tpl.replace(marker, obj))
    print(out, len(data['layers']), 'layers', data['fingerprint'][:12])


def sibling(name):
    # -I and PYTHONSAFEPATH omit the script directory. Load only bundled helpers.
    path = Path(__file__).resolve().with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def demo(folder):
    make = sibling('fixture').make
    folder.mkdir(parents=True, exist_ok=False)
    make(folder)
    preview(folder/'scene.json', folder/'review.html')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('demo').add_argument('folder', type=Path)
    for name in ['preview','psd']:
        cmd = sub.add_parser(name)
        cmd.add_argument('scene', type=Path)
        cmd.add_argument('output', type=Path)
    args = p.parse_args()
    if args.command == 'demo':
        demo(args.folder)
    elif args.command == 'preview':
        preview(args.scene, args.output)
    else:
        export = sibling('psd_writer').export
        export(*scene(args.scene), args.output)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='backslashreplace')
    try:
        main()
    except FileExistsError as exc:
        sys.exit(f'已保留原文件。请换一个新的输出名称再试：{exc.filename}')
    except (ValueError, OSError) as exc:
        sys.exit(f'制作未完成，请检查素材与输出路径。{exc}')
