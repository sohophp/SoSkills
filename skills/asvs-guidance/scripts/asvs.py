"""Read the local ASVS 5.0.0 catalogue, optionally filtering sections or terms."""
import argparse
import json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name('asvs.json').read_text(encoding='utf8'))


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
    parser.add_argument('action', choices=['list'])
    parser.add_argument('--level', type=int, choices=[1, 2, 3], default=2)
    parser.add_argument('--chapters', type=int, choices=range(1,18), nargs='+')
    parser.add_argument('--section', default='')
    parser.add_argument('--term', default='')
    args = vars(parser.parse_args())
    args.pop('action')
    rows = list(requirements(**args))
    if not rows:
        parser.exit(1, 'No matching requirement within this scope.\n')
    for identifier, level, text in rows:
        print(f'v5.0.0-{identifier} L{level} {text}')
