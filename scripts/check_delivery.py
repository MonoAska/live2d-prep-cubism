"""Read-only validator for exported Live2D Cubism runtime packages (.model3.json). Python 3.10+ stdlib."""
import argparse
import json
import os
import re
import sys
import zlib
from pathlib import Path


PNG_SIG = b'\x89PNG\r\n\x1a\n'
OPTIONAL_JSON_REFS = ('Physics', 'Pose', 'DisplayInfo', 'UserData')
DRIVE_RE = re.compile(r'^[A-Za-z]:')


def resolve_safe_exact(root: Path, rel: object, label: str):
    """Resolve a relative path strictly inside root with exact filename case matching."""
    if not isinstance(rel, str) or not rel.strip():
        return (None, f'{label}: INVALID_PATH (empty or non-string)')
    if '\x00' in rel:
        return (None, f'{label}: PATH_TRAVERSAL ({rel!r})')
    if rel.startswith(('/', '\\')) or DRIVE_RE.match(rel):
        return (None, f'{label}: PATH_TRAVERSAL (absolute path not allowed: {rel})')

    parts = [p for p in rel.replace('\\', '/').split('/') if p not in ('', '.')]
    if not parts or any(p == '..' for p in parts):
        return (None, f'{label}: PATH_TRAVERSAL ({rel})')

    root_resolved = root.resolve()
    curr = root_resolved
    for idx, part in enumerate(parts):
        try:
            entries = os.listdir(curr)
        except OSError:
            return (None, f'{label}: MISSING_FILE ({rel})')
        if part in entries:
            nxt = curr / part
        else:
            matches = [e for e in entries if e.lower() == part.lower()]
            if matches:
                return (None, f'{label}: CASE_MISMATCH (declared {rel!r}, disk has {matches[0]!r})')
            return (None, f'{label}: MISSING_FILE ({rel})')

        resolved_nxt = nxt.resolve()
        if not resolved_nxt.is_relative_to(root_resolved):
            return (None, f'{label}: PATH_TRAVERSAL (symlink escapes model folder: {rel})')
        if idx < len(parts) - 1 and not resolved_nxt.is_dir():
            return (None, f'{label}: MISSING_FILE ({rel})')
        curr = resolved_nxt

    if not curr.is_file():
        return (None, f'{label}: MISSING_FILE ({rel})')
    return (curr, None)


def check_json_file(path: Path, label: str):
    try:
        data = json.loads(path.read_bytes().decode('utf-8-sig'))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return (None, f'{label}: INVALID_JSON ({path.name}: {exc})')
    if not isinstance(data, dict):
        return (None, f'{label}: INVALID_JSON ({path.name}: expected JSON object)')
    return (data, None)


def valid_png(path: Path):
    """Check chunk framing and CRCs without loading decoded textures into memory."""
    with path.open('rb') as f:
        if f.read(8) != PNG_SIG:
            return False
        header = pixels = False
        while True:
            raw = f.read(8)
            if len(raw) != 8:
                return False
            size, kind = int.from_bytes(raw[:4], 'big'), raw[4:]
            if not header:
                if kind != b'IHDR' or size != 13:
                    return False
            elif kind == b'IHDR':
                return False
            crc = zlib.crc32(kind)
            remaining = size
            while remaining:
                buf = f.read(min(remaining, 65536))
                if not buf:
                    return False
                if kind == b'IHDR':
                    if len(buf) != 13 or not int.from_bytes(buf[:4], 'big') or not int.from_bytes(buf[4:8], 'big'):
                        return False
                    header = True
                crc = zlib.crc32(buf, crc)
                remaining -= len(buf)
            if f.read(4) != crc.to_bytes(4, 'big'):
                return False
            if kind == b'IDAT' and size:
                pixels = True
            if kind == b'IEND':
                return size == 0 and pixels


def locate_model_json(target: Path):
    """Resolve the chosen model, including a ZIP's common wrapper folders."""
    if not target.exists():
        return (None, [f'MISSING_TARGET: {target}'])
    moc = target.is_file() and target.suffix.lower() == '.moc3'
    if target.is_file() and not moc:
        if target.name.lower().endswith('.model3.json'):
            return (target.resolve(), [])
        return (None, [f'UNSUPPORTED_TARGET: expected .model3.json, .moc3, or model folder ({target.name})'])

    root = (target.parent if moc else target).resolve()
    folders, candidates, mocs = [(root, 0)], [], []
    for folder, depth in folders:
        for p in folder.iterdir():
            if p.is_symlink() or p.name.startswith('.') or p.name == '__MACOSX':
                continue
            if p.is_dir() and not moc and depth < 2 and p.resolve() == p:
                if len(folders) >= 256:
                    return (None, ['SEARCH_LIMIT: choose a specific model folder'])
                folders.append((p, depth + 1))
            elif p.is_file() and p.name.lower().endswith('.model3.json'):
                if moc:
                    data, err = check_json_file(p, p.name)
                    refs = data.get('FileReferences') if not err else None
                    if not isinstance(refs, dict):
                        continue
                    linked, err = resolve_safe_exact(root, refs.get('Moc'), 'Moc')
                    if err or linked != target.resolve():
                        continue
                candidates.append(p)
            elif p.is_file() and p.suffix.lower() == '.moc3':
                mocs.append(p)
    if len(candidates) == 1:
        return (candidates[0], [])
    if candidates:
        names = ', '.join(str(p.relative_to(root)) for p in sorted(candidates))
        return (None, [f'AMBIGUOUS_MODEL_JSON: multiple matching model entries ({names})'])
    if moc or mocs:
        return (None, ['ORPHAN_MOC3: no matching .model3.json; 请把整个模型文件夹拖进来'])
    return (None, [f'MISSING_MODEL_JSON: no .model3.json found in {target}'])


def next_step(errors):
    if not errors:
        return '模型文件初检通过。请保留整个文件夹，实际显示效果还需在播放器中确认。'
    error = errors[0]
    if 'AMBIGUOUS_MODEL_JSON' in error:
        return '找到多个模型入口。请按角色名或版本选一个，再检查对应的 .model3.json。'
    if 'CASE_MISMATCH' in error:
        return '文件名大小写与清单不一致。请在副本中核对并修正后再检查。'
    if 'PATH_TRAVERSAL' in error:
        return '有引用指向模型目录之外。请换用文件齐全、来源可信的本地模型包。'
    if 'INVALID_PNG' in error or 'INVALID_MOC3_HEADER' in error or 'INVALID_JSON' in error:
        return '文件可能没有下载完整或格式有误。请从原始压缩包重新解压到新目录，或重新导出。'
    if 'READ_ERROR' in error:
        return '无法读取模型文件。请确认文件已下载到本机且有读取权限。'
    if 'MISSING_FILE' in error or 'MISSING_TEXTURES' in error:
        return '模型缺少配套文件。请保留原目录结构，补齐缺失项后再检查。'
    return '请提供完整的模型文件夹或其中的 .model3.json。若是压缩包，请先解压到独立目录。'


def validate_target(target: Path):
    try:
        result = _validate_target(target)
    except (OSError, RuntimeError, ValueError) as exc:
        result = _empty_result(None, [f'READ_ERROR: {exc}'])
    result['hint'] = next_step(result['errors'])
    return result


def _empty_result(model_path, locate_errors):
    return {
        'ok': False,
        'model_json': str(model_path.resolve()) if model_path else None,
        'moc3_version': None,
        'textures_count': 0,
        'expressions_count': 0,
        'motions_count': 0,
        'declared_optional': [],
        'undeclared_optional': [],
        'groups': [],
        'errors': list(locate_errors),
        'warnings': [],
    }


def _validate_target(target):
    model_path, errors = locate_model_json(target)
    result = _empty_result(model_path, errors)
    if not model_path:
        return result

    root = model_path.parent
    data, err = check_json_file(model_path, model_path.name)
    if err:
        result['errors'].append(err)
        return result

    if type(data.get('Version')) is not int:
        result['warnings'].append('Model JSON missing integer Version field')

    refs = data.get('FileReferences')
    if not isinstance(refs, dict):
        result['errors'].append('INVALID_MODEL_JSON: missing FileReferences object')
        return result

    # Required: Moc
    moc_path, moc_err = resolve_safe_exact(root, refs.get('Moc'), 'Moc')
    if moc_err:
        result['errors'].append(moc_err)
    else:
        with moc_path.open('rb') as f:
            head = f.read(8)
        if len(head) < 8 or head[:4] != b'MOC3' or head[4] == 0:
            result['errors'].append(f'Moc: INVALID_MOC3_HEADER ({moc_path.name})')
        else:
            result['moc3_version'] = head[4]

    # Required: Textures
    textures = refs.get('Textures')
    if not isinstance(textures, list) or not textures:
        result['errors'].append('Textures: MISSING_TEXTURES (expected non-empty list)')
    else:
        valid_tex = 0
        for idx, tex in enumerate(textures):
            tpath, terr = resolve_safe_exact(root, tex, f'Textures[{idx}]')
            if terr:
                result['errors'].append(terr)
                continue
            if not valid_png(tpath):
                result['errors'].append(f'Textures[{idx}]: INVALID_PNG ({tex})')
            else:
                valid_tex += 1
        result['textures_count'] = valid_tex

    # Optional single JSON references: missing undeclared does NOT fail validation
    for field in OPTIONAL_JSON_REFS:
        val = refs.get(field)
        if val is None or val == '':
            result['undeclared_optional'].append(field)
            continue
        result['declared_optional'].append(field)
        fpath, ferr = resolve_safe_exact(root, val, field)
        if ferr:
            result['errors'].append(ferr)
        else:
            _, jerr = check_json_file(fpath, field)
            if jerr:
                result['errors'].append(jerr)

    # Optional Expressions
    exps = refs.get('Expressions')
    if exps is None:
        result['undeclared_optional'].append('Expressions')
    elif not isinstance(exps, list):
        result['errors'].append('Expressions: INVALID_TYPE (expected list)')
    else:
        result['declared_optional'].append('Expressions')
        for idx, item in enumerate(exps):
            if not isinstance(item, dict) or not isinstance(item.get('Name'), str) or not item['Name'].strip():
                result['errors'].append(f'Expressions[{idx}]: INVALID_ENTRY (missing Name)')
                continue
            epath, eerr = resolve_safe_exact(root, item.get('File'), f"Expressions[{idx}]({item['Name']})")
            if eerr:
                result['errors'].append(eerr)
            else:
                _, jerr = check_json_file(epath, f"Expressions[{idx}]({item['Name']})")
                if jerr:
                    result['errors'].append(jerr)
                else:
                    result['expressions_count'] += 1

    # Optional Motions
    motions = refs.get('Motions')
    if motions is None:
        result['undeclared_optional'].append('Motions')
    elif not isinstance(motions, dict):
        result['errors'].append('Motions: INVALID_TYPE (expected object)')
    else:
        result['declared_optional'].append('Motions')
        for group, items in motions.items():
            if not isinstance(items, list):
                result['errors'].append(f'Motions[{group}]: INVALID_TYPE (expected list)')
                continue
            for idx, item in enumerate(items):
                if not isinstance(item, dict):
                    result['errors'].append(f'Motions[{group}][{idx}]: INVALID_ENTRY')
                    continue
                mpath, merr = resolve_safe_exact(root, item.get('File'), f'Motions[{group}][{idx}]')
                if merr:
                    result['errors'].append(merr)
                else:
                    _, jerr = check_json_file(mpath, f'Motions[{group}][{idx}]')
                    if jerr:
                        result['errors'].append(jerr)
                    else:
                        result['motions_count'] += 1
                if item.get('Sound'):
                    _, serr = resolve_safe_exact(root, item['Sound'], f'Motions[{group}][{idx}].Sound')
                    if serr:
                        result['errors'].append(serr)

    # Groups (informational)
    groups = data.get('Groups')
    if isinstance(groups, list):
        result['groups'] = [g.get('Name') for g in groups if isinstance(g, dict) and isinstance(g.get('Name'), str)]

    result['ok'] = not result['errors']
    return result


def main():
    ap = argparse.ArgumentParser(description='Read-only Live2D Cubism runtime package (.model3.json) validator.')
    ap.add_argument('target', type=Path, help='Path to .model3.json, .moc3, or runtime model directory')
    ap.add_argument('--json', action='store_true', dest='as_json', help='Emit JSON output')
    args = ap.parse_args()

    res = validate_target(args.target)
    if args.as_json:
        # ASCII escapes keep piped JSON readable across Windows code pages.
        print(json.dumps(res, ensure_ascii=True, indent=2))
    else:
        status = 'PASS' if res['ok'] else 'FAIL'
        print(f'[{status}] {res["model_json"] or args.target}')
        if res['moc3_version'] is not None:
            print(f"  moc3=v{res['moc3_version']}  textures={res['textures_count']}  expressions={res['expressions_count']}  motions={res['motions_count']}")
        if res['declared_optional']:
            print(f"  declared_optional: {', '.join(res['declared_optional'])}")
        if res['undeclared_optional']:
            print(f"  undeclared_optional: {', '.join(res['undeclared_optional'])}")
        for w in res['warnings']:
            print(f'  ! warning: {w}')
        for e in res['errors']:
            print(f'  x error: {e}')
        print('  ' + res['hint'])
    raise SystemExit(0 if res['ok'] else 1)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='backslashreplace')
    main()
