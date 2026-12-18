"""Package an explicit, user-selected brief for an image agent, Dot or manual operation. No network."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED


MODES = ('agent', 'manual', 'dot')


def clean(text):
    return text.strip().rstrip('。.')


def build(src, mode, out):
    root = src.resolve().parent
    data = json.loads(src.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict):
        raise ValueError('Expected brief JSON object')
    batch, parts, refs, style = data.get('batch'), data.get('parts'), data.get('refs'), data.get('style')
    if (not isinstance(batch, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,60}', batch)
            or not isinstance(parts, list) or not parts
            or not isinstance(refs, list) or not refs
            or not isinstance(style, str) or not style.strip()):
        raise ValueError('Expected a short batch ID, non-empty style, parts and references')
    if out.suffix.lower() != '.zip':
        raise ValueError('Use a fresh .zip file')
    if mode not in MODES:
        raise ValueError("Unknown packet mode")
    machine = mode in ('agent', 'dot')
    files, agent_refs, manual_refs, prompt_refs, ids = {}, [], [], [], set()
    for i, ref in enumerate(refs, 1):
        if not isinstance(ref, dict):
            raise ValueError('Invalid reference entry')
        rel, use = ref.get('file'), ref.get('use')
        if not isinstance(rel, str) or not rel.strip() or not isinstance(use, str) or not use.strip():
            raise ValueError('Each reference requires non-empty file and use')
        path = (root / rel).resolve()
        if not path.is_relative_to(root) or path.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
            raise ValueError('Only listed, local image references are supported')
        if not path.is_file():
            raise ValueError('Missing reference file: ' + rel)
        name = f'refs/ref_{i:02d}' + path.suffix.lower()
        files[name] = path.read_bytes()
        use_clean = clean(use)
        agent_refs.append(f'{name}  {use_clean}')
        manual_refs.append(f'图{i}（{name}）  {use_clean}')
        prompt_refs.append(f'参考图{i}：{use_clean}。')
    guide = '\n'.join(agent_refs if machine else manual_refs)
    prompt_guide = '\n'.join(agent_refs if machine else prompt_refs)
    for part in parts:
        if not isinstance(part, dict):
            raise ValueError('Invalid part entry')
        name = part.get('id')
        if not isinstance(name, str) or not re.fullmatch('[A-Za-z][A-Za-z0-9_]{0,30}', name) or name.lower() in ids:
            raise ValueError('Invalid or duplicate part ID')
        ids.add(name.lower())
        if not all(isinstance(part.get(k), str) and part[k].strip() for k in ('target', 'keep', 'omit', 'extend', 'check')):
            raise ValueError('Missing brief field for ' + name)
    names = [part['id'] + '.png' for part in parts]
    if machine:
        start = (f'本批仅处理 {batch} 的 {len(parts)} 个部件。先打开所有参考图，缺图或不支持带图生成时说明问题并停止。'
                 '依次逐件使用原参考图生成，每项一次，保留原生透明 PNG。失败项单列，不自行追加调用。'
                 f'按下列精确文件名检查方向和透明边缘，仅将成功项放入 {batch}_results.zip。')
    else:
        start = ('请按编号逐项操作。每次按下方图1、图2……顺序附上对应参考图，再粘贴对应 prompts 文本的完整内容到图像工具，'
                 '每次只粘贴一个提示词。若手绘，按目标说明另建透明层。核对深浅底和接缝后导出原尺寸透明 PNG。'
                 '按下面顺序命名，保留原件。可逐张交回，也可以自行压缩。')
    lines = [start, '参考文件', guide, '交付清单']
    style_text = clean(style) + '。'
    for i, part in enumerate(parts, 1):
        name = part['id']
        brief = (style_text + '\n' + prompt_guide
                 + '\n本次仅制作 ' + clean(part['target'])
                 + '。\n保留 ' + clean(part['keep'])
                 + '。\n移除 ' + clean(part['omit'])
                 + '。\n补全 ' + clean(part['extend'])
                 + '。\n单件、原方向、四周透明留边。'
                 '保留抗锯齿，输出真实透明 RGBA PNG，不含拼版、文字、底板或棋盘纹。')
        lines.append(f"{i:02d}  {name}.png   检查 {clean(part['check'])}")
        if machine:
            lines.append(brief + '\n保存为 ' + name + '.png。')
        else:
            files[f'prompts/{i:02d}_{name}.txt'] = brief.encode()
    files['START_HERE.txt'] = '\n\n'.join(lines).encode()
    manifest = {'batch': batch, 'mode': mode, 'expected': names, 'sha256': {
        k: hashlib.sha256(v).hexdigest() for k, v in files.items()}}
    files['manifest.json'] = json.dumps(manifest, ensure_ascii=False, indent=2).encode()
    created = False
    try:
        with ZipFile(out, 'x', ZIP_DEFLATED) as z:
            created = True
            for name, content in files.items():
                z.writestr(name, content)
        with ZipFile(out) as z:
            if z.testzip() or set(z.namelist()) != set(files):
                raise ValueError('Archive verification failed')
    except Exception:
        if created:
            out.unlink(missing_ok=True)
        raise
    print(mode, out, len(parts), 'parts; local archive only')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='backslashreplace')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('brief', type=Path)
    p.add_argument('mode', choices=MODES,
                   help='agent for an image assistant, manual for individual prompts, dot for legacy jobs')
    p.add_argument('output', type=Path)
    args = p.parse_args()
    build(args.brief, args.mode, args.output)
