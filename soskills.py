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
    parser.add_argument('action', choices=['install','update','uninstall','list'])
    parser.add_argument('skills', nargs='*')
    args = parser.parse_args()
    names = args.skills or (available() if args.action == 'list' else [])
    if not names:
        parser.error('Specify a skill ID. Use list for available skills.')
    for name in names:
        print(name, manage(args.action, name, Path.home()/'.agents'/'skills'))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, shutil.Error) as exc:
        sys.exit(str(exc))
