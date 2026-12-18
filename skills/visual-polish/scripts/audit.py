"""Evaluate a declared journey against local evidence. See references/evidence.md."""
import argparse
import base64
import hashlib
import json
import math
from pathlib import Path, PureWindowsPath
import struct
import zlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import render

ORDER = ('critical', 'major', 'minor')
GEOMETRY = ('bounds', 'overlap')
CHANGES = {('pass', 'fail'): 'new', ('fail', 'pass'): 'fixed',
           ('fail', 'fail'): 'remaining', ('pass', 'pass'): 'unchanged'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def string(value):
    return isinstance(value, str) and value.strip()


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def objects(items):
    result = dict(items)
    require(len(items) == len(result), 'duplicate JSON key')
    return result


def entries(items, name):
    require(isinstance(items, list) and items, 'expected nonempty ' + name)
    seen = set()
    for item in items:
        require(isinstance(item, dict) and string(item.get('id')), 'missing id in ' + name)
        require(item['id'] not in seen, 'duplicate id in ' + name)
        seen.add(item['id'])
        yield item


def known(value):
    if isinstance(value, list):
        return all(map(known, value))
    if isinstance(value, dict):
        return all(map(known, value.values()))
    return bool(string(value) or number(value) or isinstance(value, bool))


def complete(value):
    if isinstance(value, dict):
        return bool(value) and all(string(k) and complete(v) for k, v in value.items())
    if isinstance(value, list):
        return bool(value) and all(map(complete, value))
    return known(value)


def same(a, b):
    # JSON booleans must never match 0 or 1.
    if number(a) and number(b):
        return a == b
    if type(a) != type(b):
        return False
    if isinstance(a, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def rectangle(r):
    return (isinstance(r, list) and len(r) == 4 and all(map(number, r))
            and min(r[2:]) > 0 and all(abs(v) <= 10**8 for v in r))


def validate(check):
    kind = check.get('kind')
    require(isinstance(check.get('require_image', False), bool), 'invalid require_image')
    require(check.get('severity') in ORDER, 'invalid severity')
    require(kind in GEOMETRY + ('state', 'focus', 'action', 'transition'), 'invalid kind')
    if kind in GEOMETRY:
        require(string(check.get('target')), 'missing target')
        if kind == 'overlap' or 'other' in check:
            require(string(check.get('other')) and check['other'] != check['target'], 'invalid other')
        t = check.get('tolerance', 0)
        require(number(t) and t >= 0, 'invalid tolerance')
    else:
        expected = check.get('expected')
        require(known(expected) and not isinstance(expected, dict), 'missing expected value')
        if kind == 'transition':
            require(isinstance(expected, list) and len(expected) >= 2, 'expected transition trace')


def measure(check, snap):
    key, kind = check['id'], check['kind']
    rects = snap.get('rects') or {}
    target = rects.get(check.get('target'))
    regions = [target] if rectangle(target) else []
    actual = (snap.get('observed') or {}).get(key)
    inferred = key in snap.get('inferred', [])
    result = dict(status='unknown', actual=None, regions=regions, source='missing')
    if kind in GEOMETRY:
        other = rects.get(check['other']) if 'other' in check else snap.get('viewport')
        if not rectangle(target) or not rectangle(other):
            return dict(result, reason='Missing or invalid rectangle')
        x, y, w, h = target
        a, b, u, v = other
        if kind == 'bounds':
            delta = [max(0, d) for d in (a-x, b-y, x+w-a-u, y+h-b-v)]
            error = max(delta)
            actual = dict(target=target, container=other, overflow_ltrb=delta)
        else:
            regions.append(other)
            intersection = [max(0, min(x+w, a+u)-max(x, a)),
                            max(0, min(y+h, b+v)-max(y, b))]
            error = min(intersection)
            actual = dict(target=target, other=other, intersection_wh=intersection)
        passed = error <= check.get('tolerance', 0)
    else:
        if not known(actual) or isinstance(actual, dict):
            return dict(result, reason='Observation absent or incomplete')
        if kind == 'transition' and (not isinstance(actual, list) or len(actual) < 2):
            return dict(result, reason='Incomplete trace')
        passed = same(actual, check['expected'])
    result.update(actual=actual, source='inferred' if inferred else 'observed')
    if inferred:
        return dict(result, reason='Indirect evidence only')
    if 'viewport' in snap and not rectangle(snap['viewport']):
        return dict(result, reason='Invalid viewport')
    if not snap.get('conditions') or not complete(snap['conditions']):
        return dict(result, reason='Missing conditions')
    return dict(result, status='pass' if passed else 'fail')


def png_size(data):
    require(data.startswith(b'\x89PNG\r\n\x1a\n'), 'invalid PNG')
    pos, size, pixels = 8, None, False
    while pos + 12 <= len(data):
        length, kind = struct.unpack_from('>I4s', data, pos)
        end = pos + 8 + length
        require(end + 4 <= len(data) and zlib.crc32(data[pos+4:end]) ==
                struct.unpack_from('>I', data, end)[0], 'bad PNG chunk')
        if pos == 8:
            require(kind == b'IHDR' and length == 13, 'invalid header')
            size = struct.unpack_from('>II', data, pos+8)
            require(min(size) and size[0]*size[1] <= 40000000, 'bad image size')
        pixels |= kind == b'IDAT' and length > 0
        pos = end + 4
        if kind == b'IEND' and not length and pixels and pos == len(data):
            return size
    raise ValueError('incomplete PNG')


def picture(root, name, images):
    if not name:
        return None
    try:
        require(string(name) and not PureWindowsPath(name).anchor and ':' not in name
                and '..' not in PureWindowsPath(name).parts and name.lower().endswith('.png'),
                'unsafe path')
        path = (root / name).resolve(strict=True)
        require(root in path.parents and path.is_file() and path.stat().st_size <= 16000000,
                'not a local screenshot')
        data = path.read_bytes()
        width, height = png_size(data)
        digest = hashlib.sha256(data).hexdigest()
        if digest not in images:
            images[digest] = base64.b64encode(data).decode('ascii')
        return dict(sha256=digest, width=width, height=height)
    except (OSError, ValueError, RuntimeError):
        return None


def verdict(rows):
    failures = [r for r in rows if r['after']['status'] == 'fail']
    if any(r['severity'] != 'minor' for r in failures):
        return 'fail'
    if any(r['change'] == 'insufficient' or r['after']['status'] == 'unknown' for r in rows):
        return 'insufficient'
    return 'conditional' if failures else 'pass'


def audit(doc, root):
    require(isinstance(doc, dict) and type(doc.get('schema')) is int and doc['schema'] == 1,
            'expected schema 1')
    mode = doc.get('mode')
    require(mode in ('acceptance', 'regression'), 'invalid mode')
    regression = mode == 'regression'
    sides = ('before', 'after') if regression else ('after',)
    versions = {s: doc.get(s + '_version') for s in sides}
    require(all(map(string, versions.values())), 'missing version')
    gaps = doc.get('untested', [])
    require(isinstance(gaps, list) and all(map(string, gaps)), 'invalid untested')
    gaps = gaps.copy()
    rows, cases, images = [], {}, {}
    for case in entries(doc.get('cases'), 'cases'):
        key = case['id']
        require(case.get('platform') in ('desktop', 'web', 'mobile', 'email'), 'invalid platform')
        require(string(case.get('steps')), 'missing steps')
        info = cases[key] = dict(platform=case['platform'], steps=case['steps'], fix=case.get('fix'))
        info['require_image'] = case.get('require_image', False)
        require(isinstance(info['require_image'], bool), 'invalid require_image')
        checks = list(entries(case.get('checks'), 'checks'))
        check_ids = {c['id'] for c in checks}
        snaps = {}
        for side in sides:
            snap = case.get(side)
            snap = {} if snap is None else snap
            require(isinstance(snap, dict), 'invalid snapshot')
            for field in ('conditions', 'rects', 'observed'):
                require(isinstance(snap.get(field, {}), dict), 'invalid ' + field)
            ids = snap.get('inferred', [])
            require(isinstance(ids, list) and all(map(string, ids)), 'invalid inferred')
            require(set(ids) <= check_ids, 'unknown inferred check id')
            require(set(snap) <= {'conditions', 'viewport', 'rects', 'image', 'observed', 'inferred'},
                    'unknown snapshot field')
            snaps[side] = snap
            pic = picture(root, snap.get('image'), images)
            info[side] = dict(conditions=snap.get('conditions'), viewport=snap.get('viewport'), image=pic)
            if not pic:
                gaps.append(f'{key} {side}: screenshot unavailable')
        aligned = True
        if regression:
            aligned = all(same(info['before'][k], info['after'][k]) for k in ('conditions', 'viewport'))
            if not aligned:
                gaps.append(key + ': different conditions or viewport')
        for check in checks:
            validate(check)
            check = {k: v for k, v in check.items() if k in (
                'id', 'kind', 'severity', 'target', 'other', 'expected', 'tolerance',
                'impact', 'advice', 'retest', 'require_image')}
            row = dict(case=key, id=check['id'], severity=check['severity'], check=check,
                       before=None, change='current')
            for side in sides:
                row[side] = measure(check, snaps[side])
                needs_image = info['require_image'] or check.get('require_image')
                if needs_image and not info[side]['image'] and row[side]['status'] == 'pass':
                    row[side].update(status='unknown', reason='Required screenshot unavailable')
                if row[side]['status'] == 'unknown':
                    gaps.append(f"{key} / {check['id']} / {side}: {row[side]['reason']}")
            if regression:
                pair = row['before']['status'], row['after']['status']
                row['change'] = CHANGES.get(pair, 'insufficient') if aligned else 'insufficient'
            rows.append(row)
    rows.sort(key=lambda r: (('fail', 'unknown', 'pass').index(r['after']['status']),
                             ORDER.index(r['severity']), r['change'] != 'new'))
    return dict(schema=1, title=doc.get('title', 'Visual Polish'), mode=mode, versions=versions,
                verdict=verdict(rows), cases=cases, results=rows, untested=gaps), images


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=objects,
                          parse_constant=lambda _: require(False, 'invalid number'))
        report, images = audit(data, args.input.resolve().parent)
        payload = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False).encode()
        html = render(report, images).encode()
        args.output.mkdir(parents=True, exist_ok=False)
        (args.output / 'report.json').write_bytes(payload + b'\n')
        (args.output / 'report.html').write_bytes(html)
        print(report['verdict'])
    except (ValueError, TypeError, OSError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
