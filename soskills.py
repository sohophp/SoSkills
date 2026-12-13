"""Install self-contained skills for the current user. No network or third-party packages."""
import argparse
import hashlib
import json
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / 'skills'
MARK = '.soskills.json'
AGENTS = {
    'shared': ('Shared', '.agents/skills'),
    'codex': ('Codex', '.agents/skills'),
    'opencode': ('OpenCode', '.config/opencode/skills'),
    'claude': ('Claude Code', '.claude/skills'),
    'copilot': ('GitHub Copilot', '.copilot/skills'),
    'gemini': ('Gemini CLI', '.gemini/skills'),
    'cursor': ('Cursor', '.cursor/skills'),
    'kiro': ('Kiro', '.kiro/skills'),
    'amp': ('Amp', '.config/agents/skills'),
    'cline': ('Cline', '.agents/skills'),
    'kimi-code-cli': ('Kimi Code CLI', '.agents/skills'),
    'warp': ('Warp', '.agents/skills'),
    'zed': ('Zed', '.agents/skills'),
    'qwen-code': ('Qwen Code', '.qwen/skills'),
    'trae': ('Trae', '.trae/skills'),
    'trae-cn': ('Trae CN', '.trae-cn/skills'),
    'windsurf': ('Windsurf', '.codeium/windsurf/skills'),
    'goose': ('Goose', '.config/goose/skills'),
    'kilo': ('Kilo Code', '.kilo/skills'),
}


def roots(agents):
    return list(dict.fromkeys(Path.home()/AGENTS[a][1] for a in agents or ['shared']))


def available():
    return sorted(p.name for p in SOURCE.iterdir() if (p / 'SKILL.md').is_file())


def fingerprint(folder):
    result = {}
    for item in sorted(folder.rglob('*')):
        if item.is_symlink() or item.stat().st_mode & 0o170000 not in (stat.S_IFDIR, stat.S_IFREG):
            raise ValueError(f'Unsupported entry: {item}')
        if item.is_file() and item != folder / MARK:
            result[item.relative_to(folder).as_posix()] = hashlib.sha256(item.read_bytes()).hexdigest()
    return result


def state(target):
    if target.is_symlink():
        return 'external'
    if not target.exists():
        return 'absent'
    marker = target / MARK
    if not marker.is_file() or marker.is_symlink():
        return 'external'
    version = json.loads(marker.read_text(encoding='utf8'))
    if version.get('id') != target.name:
        return 'external'
    return 'installed' if version.get('files') == fingerprint(target) else 'modified'


def manage(action, name, root):
    if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Invalid skill ID')
    destination = root / name
    current = state(destination)
    if action == 'list':
        return current
    if current in ('external', 'modified'):
        raise ValueError(f'{destination} is {current}. Back up and move that directory first.')
    if action == 'uninstall' and current == 'absent':
        return 'absent'
    if action == 'update' and current == 'absent':
        raise ValueError('Install the skill first')
    if action != 'uninstall':
        if name not in available():
            raise ValueError(f'Unknown skill: {name}')
        src = SOURCE / name
        if src.is_symlink() or (src / MARK).exists():
            raise ValueError('Unexpected source directory')
        files = fingerprint(src)
        if current == 'installed':
            if files == fingerprint(destination):
                return 'up to date'
            if action == 'install':
                raise ValueError('Use update to replace the installed version')
    root.mkdir(exist_ok=True, parents=True)
    stage = Path(tempfile.mkdtemp(prefix='soskills-', dir=root.parent))
    old = stage / name
    new = stage / 'new'
    try:
        if action != 'uninstall':
            shutil.copytree(src, new)
            if fingerprint(new) != files:
                raise ValueError('Source changed during installation')
            (new / MARK).write_text(json.dumps(dict(id=name, files=files)), encoding='utf8')
        if current == 'installed':
            destination.rename(old)
        if action != 'uninstall':
            try:
                new.rename(destination)
            except OSError:
                if old.exists():
                    old.rename(destination)
                raise
    finally:
        if not old.exists():
            shutil.rmtree(stage)
    suffix = f' · backup {old}' if old.exists() else ''
    return ('uninstalled' if action == 'uninstall' else 'installed') + suffix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', nargs='?', default='list',
                        choices=['install','update','uninstall','list','agents','doctor'])
    parser.add_argument('--agent', action='append', choices=AGENTS,
                        help='Repeat to manage several locations. Default: shared')
    parser.add_argument('--dry-run', action='store_true', help='Show existing state without writing')
    parser.add_argument('--all',action='store_true',help='Manage all bundled skills. Update skips absent skills.')
    parser.add_argument('skills', nargs='*')
    args = parser.parse_intermixed_args()
    if args.all and (args.skills or args.action not in ('install','update','uninstall')):
        parser.error('Use --all instead of skill IDs with install, update or uninstall.')
    if args.all:
        args.skills=available()
    if args.action == 'agents':
        for key,(title,path) in AGENTS.items():
            print(f'{key:10} {title:18} ~/{path}')
        return
    names = list(dict.fromkeys(args.skills or (available() if args.action in ('list','doctor') else [])))
    if not names:
        parser.error('Specify a skill ID. Use list for available skills.')
    locations = roots(args.agent or (list(AGENTS) if args.action == 'doctor' else None))
    flags = ''.join(' --agent '+key for key in args.agent or [])
    for name in names:
        found = []
        for root in locations:
            if args.all and args.action=='update' and state(root/name)=='absent':
                print(f'{root/name}  skipped (absent)')
                continue
            action = 'list' if args.dry_run or args.action == 'doctor' else args.action
            result = manage(action, name, root)
            if result != 'absent':
                found.append(root)
            if args.action == 'doctor' and result == 'absent':
                continue
            if result == 'installed' and action == 'list' and name in available():
                if fingerprint(root/name) != fingerprint(SOURCE/name):
                    result += ' (update available)'
            print(f'{root/name}  {result}')
        if args.action == 'doctor':
            if not found:
                print(f'{name}: absent. Recommended: python3 soskills.py install {name}{flags}')
            elif len(found)>1:
                print(f'{name}: multiple copies. Check agent discovery order.')
    if args.dry_run:
        print('Preview only. No changes written.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, shutil.Error) as exc:
        sys.exit(str(exc))
