"""Read-only validator for exported Live2D Cubism runtime packages (.model3.json). Python 3.10+ stdlib."""
import argparse
import json
import os
import re
import sys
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


def locate_model_json(target: Path):
    if not target.exists():
        return (None, [f'MISSING_TARGET: {target}'])
    if target.is_file():
        if target.name.lower().endswith('.model3.json'):
            return (target, [])
        if target.suffix.lower() == '.moc3':
            candidates = sorted(p for p in target.parent.iterdir()
                                if p.is_file() and p.name.lower().endswith('.model3.json'))
            if len(candidates) == 1:
                return (candidates[0], [])
            if len(candidates) > 1:
                for c in candidates:
                    data, err = check_json_file(c, c.name)
                    if not err and isinstance(data.get('FileReferences'), dict):
                        if Path(str(data['FileReferences'].get('Moc', ''))).name == target.name:
                            return (c, [])
                return (None, [f'AMBIGUOUS_MODEL_JSON: multiple .model3.json files next to {target.name}'])
            return (None, ['ORPHAN_MOC3: found standalone .moc3 without matching .model3.json; 请把整个模型文件夹拖进来'])
        return (None, [f'UNSUPPORTED_TARGET: expected .model3.json, .moc3, or model folder ({target.name})'])

    candidates = sorted(p for p in target.iterdir()
                        if p.is_file() and p.name.lower().endswith('.model3.json'))
    if len(candidates) == 1:
        return (candidates[0], [])
    if len(candidates) > 1:
        names = ', '.join(p.name for p in candidates)
        return (None, [f'AMBIGUOUS_MODEL_JSON: found multiple model entries ({names})'])
    mocs = sorted(p.name for p in target.iterdir() if p.is_file() and p.suffix.lower() == '.moc3')
    if mocs:
        return (None, [f'ORPHAN_MOC3: found {", ".join(mocs)} without .model3.json; 请把整个模型文件夹拖进来'])
    return (None, [f'MISSING_MODEL_JSON: no .model3.json found in {target}'])


def validate_target(target: Path):
    model_path, locate_errors = locate_model_json(target)
    result = {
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
        head = moc_path.read_bytes()[:8]
        if len(head) < 5 or head[:4] != b'MOC3':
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
            head = tpath.read_bytes()[:8]
            if head != PNG_SIG:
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
        print(json.dumps(res, ensure_ascii=False, indent=2))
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
    raise SystemExit(0 if res['ok'] else 1)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='backslashreplace')
    main()
