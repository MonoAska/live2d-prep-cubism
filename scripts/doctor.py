"""Read-only step-scoped environment check for live2d-prep-cubism. Python 3.10+ stdlib."""
import argparse
import importlib.util
import json
import os
import shutil
import socket
import sys
from pathlib import Path
from urllib.parse import urlparse


STEP_ALIASES = {
    'packet': 'packet',
    'assembly': 'assembly',
    'review': 'assembly',
    'psd': 'assembly',
    'rig': 'rig',
    'psd2live': 'rig',
    'delivery': 'delivery',
    'play': 'delivery',
    'all': 'all',
}

DEFAULT_MCP_URL = 'http://127.0.0.1:23871/mcp'
LOOPBACK_HOSTS = {'127.0.0.1', 'localhost', '::1'}


def check_python():
    ver = sys.version_info
    text = f'{ver.major}.{ver.minor}.{ver.micro}'
    return (ver >= (3, 10), text)


def check_pillow():
    if importlib.util.find_spec('PIL') is None:
        return (False, 'Pillow >= 10 not installed (required only for preview/PSD assembly)')
    try:
        import PIL
        from PIL import ImageCms
    except Exception as exc:
        return (False, f'Pillow / ImageCms import failed: {exc}')
    ver = getattr(PIL, '__version__', '0')
    try:
        major = int(ver.split('.')[0])
    except ValueError:
        major = 0
    if major < 10:
        return (False, f'Pillow {ver} is below required 10.0')
    try:
        ImageCms.createProfile('sRGB')
    except Exception as exc:
        return (False, f'ImageCms sRGB profile unavailable: {exc}')
    return (True, f'Pillow {ver} (with ImageCms)')


def check_workdir(workdir: Path, min_mb: int):
    resolved = workdir.resolve()
    probe = resolved
    while not probe.exists() and probe.parent != probe:
        probe = probe.parent
    if not probe.exists() or not probe.is_dir():
        return (False, None, f'Output directory is not accessible: {resolved}')
    writable = os.access(probe, os.W_OK)
    usage = shutil.disk_usage(probe)
    free_mb = usage.free // (1024 * 1024)
    if not writable:
        return (False, free_mb, f'Output directory is not writable: {probe}')
    if free_mb < min_mb:
        return (False, free_mb, f'Low disk space ({free_mb} MB free, need >= {min_mb} MB) at {probe}')
    return (True, free_mb, f'writable ({free_mb} MB free)')


def check_mcp_loopback(mcp_url: str, timeout: float = 1.0):
    # Invalid addresses can contain secrets. Never echo the supplied URL.
    try:
        parsed = urlparse(mcp_url)
        host = (parsed.hostname or '').lower()
        port = parsed.port
    except ValueError:
        return (False, 'Invalid local MCP address or port')
    if parsed.scheme not in ('http', 'https') or host not in LOOPBACK_HOSTS:
        return (False, 'Refused non-loopback MCP URL (loopback only)')
    if port == 0 or parsed.username is not None:
        return (False, 'Invalid local MCP port or embedded credentials')
    port = port or (443 if parsed.scheme == 'https' else 80)
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return (True, f'Local port reachable at {host}:{port}; MCP handshake not tested')
    except OSError:
        return (False, f'Local PSD2Live MCP not listening at {host}:{port}')


def diagnose(step: str, *, workdir: Path | None = None, mcp_url: str = DEFAULT_MCP_URL, min_mb: int = 200):
    norm = STEP_ALIASES.get(step.lower())
    if not norm:
        raise ValueError(f'Unknown step: {step}. Expected one of: {", ".join(sorted(STEP_ALIASES))}')

    capabilities = {}
    missing = []

    py_ok, py_ver = check_python()
    capabilities['python'] = py_ver
    if not py_ok:
        missing.append(f'Python 3.10+ required (found {py_ver})')

    if workdir is not None:
        try:
            wd_ok, free_mb, wd_msg = check_workdir(workdir, min_mb)
        except (OSError, RuntimeError, ValueError):
            wd_ok, free_mb, wd_msg = False, None, 'Unable to check the output directory'
        capabilities['workdir'] = {'path': str(workdir.absolute()), 'free_mb': free_mb, 'status': wd_msg}
        if not wd_ok:
            missing.append(wd_msg)

    if norm in ('assembly', 'all'):
        pil_ok, pil_msg = check_pillow()
        capabilities['pillow'] = pil_msg
        if not pil_ok:
            missing.append(pil_msg)

    if norm in ('rig', 'all'):
        mcp_ok, mcp_msg = check_mcp_loopback(mcp_url)
        capabilities['psd2live_mcp'] = mcp_msg
        if not mcp_ok:
            missing.append(mcp_msg)

    hint = '当前步骤所需的基础检查通过。'
    if not py_ok:
        hint = '请先查找已有的 Python 3.10 或更新版本。'
    elif workdir is not None and not wd_ok:
        hint = '请选一个可保存作品且空间足够的文件夹，原文件不用移动。'
    elif norm in ('assembly', 'all') and not pil_ok:
        hint = '生成自己的分层预览需要 Pillow 和 ImageCms。可以先打开随附示例，无需安装。'
    elif norm in ('rig', 'all'):
        hint = ('本机端口可达，还需确认 PSD2Live 的身份和工具列表。' if mcp_ok else
                '请先检查 PSD2Live 是否已启动并开启本机连接。无需在聊天里发送密钥。')
    return {
        'ok': not missing,
        'step': norm,
        'capabilities': capabilities,
        'missing': missing,
        'hint': hint,
    }


def main():
    ap = argparse.ArgumentParser(description='Read-only environment check for a specific workflow step.')
    ap.add_argument('step', choices=sorted(STEP_ALIASES.keys()), help='Workflow step to check')
    ap.add_argument('--workdir', type=Path, default=None, help='Optional output directory to verify writability and space')
    ap.add_argument('--mcp-url', default=DEFAULT_MCP_URL, help=f'Loopback PSD2Live MCP URL (default: {DEFAULT_MCP_URL})')
    ap.add_argument('--min-mb', type=int, default=200, help='Minimum free MB required in workdir (default: 200)')
    ap.add_argument('--json', action='store_true', dest='as_json', help='Emit JSON output')
    args = ap.parse_args()

    res = diagnose(args.step, workdir=args.workdir, mcp_url=args.mcp_url, min_mb=args.min_mb)
    if args.as_json:
        # ASCII escapes keep piped JSON readable across Windows code pages.
        print(json.dumps(res, ensure_ascii=True, indent=2))
    else:
        status = 'READY' if res['ok'] else 'MISSING'
        print(f"[{status}] step={res['step']}")
        for key, val in res['capabilities'].items():
            print(f'  + {key}: {val}')
        for item in res['missing']:
            print(f'  - missing: {item}')
        print('  ' + res['hint'])
    raise SystemExit(0 if res['ok'] else 1)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='backslashreplace')
    main()
