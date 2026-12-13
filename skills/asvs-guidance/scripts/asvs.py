"""Read the local ASVS 5.0.0 catalogue, optionally filtering sections or terms."""
import argparse
import json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name('asvs.json').read_text(encoding='utf8'))

# Ordered suggestions, not normative applicability decisions.
PROFILES = {
    'web': ('Web app', '网站', '2.2 1.2 8.2 14.2 16.5 3.4 15.2'),
    'login': ('Sign-in', '登录', '6.3 7.2 7.4 3.3 16.3 6.2 7.3 6.1'),
    'session': ('Session', '会话', '7.4 7.3 7.2 7.1 3.3 7.5 14.3'),
    'api': ('API', '接口', '4.1 8.2 2.2 15.3 16.5 4.2 12.1'),
    'upload': ('Upload', '上传', '5.2 5.3 5.4 5.1 8.2 2.2'),
    'form': ('Form', '表单', '2.2 1.2 3.5 2.3 2.4 2.1'),
    'privacy': ('Privacy', '隐私', '14.1 14.2 14.3 16.1 16.2 12.1'),
    'oauth': ('OAuth', '联合登录', '10.1 10.2 10.3 10.4 10.5 10.6 10.7 9.1'),
    'admin': ('Admin', '后台', '8.2 8.3 7.5 6.3 16.3 7.4 13.3'),
    'frontend': ('Browser UI', '前端', '3.2 3.4 1.2 3.5 3.3'),
    'logging': ('Logging', '日志', '16.2 16.3 16.4 16.5 14.2'),
    'access': ('Access control', '权限', '8.2 8.3 8.1 16.3'),
}


def recommend(profiles, level=2, limit=5):
    scopes = [PROFILES[key][2].split() for key in profiles]
    ordered = list(dict.fromkeys(parts[n] for n in range(max(map(len,scopes)))
                                 for parts in scopes if n < len(parts)))
    groups = [list(requirements(level,section=s)) for s in ordered]
    return [g[n] for n in range(max(map(len,groups))) for g in groups if n < len(g)][:limit]


def requirements(level=2, chapters=None, section='', term=''):
    for identifier, minimum, text in DATA:
        if minimum > level or (chapters and int(identifier.split('.')[0]) not in chapters):
            continue
        if section and not (identifier + '.').startswith(section.rstrip('.') + '.'):
            continue
        if term.casefold() in text.casefold():
            yield identifier, minimum, text


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', nargs='?', default='recommend', choices=['list','recommend','profiles'])
    parser.add_argument('--profile', action='append', choices=PROFILES)
    parser.add_argument('--limit', type=int)
    parser.add_argument('--json',action='store_true')
    parser.add_argument('--level', type=int, choices=[1, 2, 3], default=2)
    parser.add_argument('--chapters', type=int, choices=range(1,18), nargs='+')
    parser.add_argument('--section', default='')
    parser.add_argument('--term', default='')
    args = parser.parse_args()
    if args.action == 'profiles':
        for key,(en,zh,sections) in PROFILES.items():
            print(f'{key:10} {en} / {zh}   {sections}')
        parser.exit()
    if args.limit is not None and args.limit < 1:
        parser.error('Use a positive limit.')
    if args.action == 'recommend':
        if args.chapters or args.section or args.term:
            parser.error('Use list with --chapters, --section or --term.')
        profiles=args.profile or ['web']
        rows=recommend(profiles,args.level,args.limit or 5)
        if not args.json:
            print(f'Recommended starting points · L{args.level} · {", ".join(profiles)} · not full coverage')
    else:
        if args.profile:
            parser.error('Use recommend with --profile.')
        section=args.section.removeprefix('v5.0.0-').lstrip('Vv')
        rows=list(requirements(args.level,args.chapters,section,args.term))[:args.limit]
    if not rows:
        parser.exit(1, 'No matching requirement within this scope.\n')
    if args.json:
        print(json.dumps([dict(id='v5.0.0-'+i,level=l,requirement=t) for i,l,t in rows],indent=2))
        parser.exit()
    for identifier, level, text in rows:
        print(f'v5.0.0-{identifier} L{level} {text}')
