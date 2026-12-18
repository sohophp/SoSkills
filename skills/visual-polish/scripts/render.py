"""Self-contained audit view. Only numeric geometry enters CSS."""
from html import escape
import json

LABEL = dict(fail='不通过', conditional='有条件通过', insufficient='证据不足',
             remaining='遗留', fixed='已修', new='新增', unchanged='持续通过',
             current='本版', unknown='未知')
LABEL['pass'] = '通过'
STYLE = """
*{box-sizing:border-box}body{margin:auto;max-width:1260px;padding:2em;background:#f4f6fa;color:#17233a;
font:16px/1.55 system-ui,sans-serif;overflow-wrap:anywhere}
article,header{background:white;border:1px solid #cdd5e2;padding:1.2em;margin-bottom:1em}
h1,h2,h3,p{margin:.5em 0}small,summary{color:#425574}summary,label{cursor:pointer}
a{color:#15499c}.pass{color:#056447}.fail{color:#a12017}.unknown,.insufficient,.conditional{color:#874500}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,390px),1fr));gap:1em}
figure{margin:0;min-width:0}.frame{position:relative}img{width:100%;display:block}
.mark{position:absolute;box-shadow:inset 0 0 0 2px #c11640,inset 0 0 0 4px white;background:#fa26521a}
.mark b{background:#a41332;color:white;padding:0 3px;position:absolute;top:0;left:0;font: bold 13px/18px system-ui}
input:not(:checked)~.pair .mark{display:none}code{white-space:pre-wrap}section{border-top:1px solid #d5deeb;padding:.6em 0}
:target,:focus-visible{outline:3px solid #2853a0;outline-offset:3px}
.version{color:#334f70}.counts{list-style:none;padding:0;display:grid;gap:.65em;
grid-template-columns:repeat(auto-fit,minmax(min(100%,155px),1fr))}
.counts li{border-top:3px solid #8295ae;background:#f0f4fa;padding:.65em}
.counts b{display:block;color:#17233a;font-size:1.75em;font-variant-numeric:tabular-nums}
.counts a{display:block;text-underline-offset:3px}
.fixed,.unchanged{color:#056447}.new,.remaining{color:#922517}
details{border-top:1px solid #d5deeb}summary{padding:.55em 0}li{margin-bottom:.3em}
@media(max-width:600px){body{padding:.5em}header,article{padding:.7em}
h1{font-size:1.45em}h2{font-size:1.15em}.counts{grid-template-columns:1fr 1fr;gap:.35em}
.counts li{padding:.4em}.counts strong{font-size:.875em}.counts b{font-size:1.3em}}
"""


def text(value):
    return escape(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False))


def badge(code):
    name = {'unchanged': 'Still passing', 'insufficient': 'Insufficient evidence',
            'conditional': 'Conditional pass'}.get(code, code.capitalize())
    return f'<strong class="{code}">{LABEL[code]} <span lang="en">{name}</span></strong>'


def marks(regions, pic, index):
    w, h = pic['width'], pic['height']
    for x, y, width, height in regions:
        left, top = max(x, 0), max(y, 0)
        right, bottom = min(w, x+width), min(h, y+height)
        if right <= left or bottom <= top:
            continue
        style = (f'left:{left/w:.5%};top:{top/h:.5%};'
                 f'width:{(right-left)/w:.5%};height:{(bottom-top)/h:.5%}')
        yield f'<span class="mark" style="{style}"><b>{index}</b></span>'


def figure(side, version, snap, images, rows):
    pic = snap['image']
    label = ('前 Before' if side == 'before' else '后 After') + ' · ' + text(version)
    out = f'<figure><figcaption><b>{label}</b><br>{text(snap["conditions"])}</figcaption>'
    if not pic:
        return out + '<p>无可用截图 · Image unavailable</p></figure>'
    src = images[pic['sha256']]
    out += f'<div class="frame"><img alt="{label}" src="data:image/png;base64,{src}">'
    missing = []
    for i, row in rows:
        result = row[side]
        if result['status'] != 'fail':
            continue
        boxes = ''.join(marks(result['regions'], pic, i))
        if not boxes:
            missing.append(str(i))
        out += boxes
    out += f'</div><small>{pic["width"]} × {pic["height"]} px</small>'
    if missing:
        out += '<p>无图内定位 · Unlocated #' + ', #'.join(missing) + '</p>'
    return out + '</figure>'


def finding(i, row, versions):
    check = row['check']
    out = (f'<section id="r{i}"><h3>#{i} {text(row["id"])} · {row["severity"]} · '
           f'{badge(row["change"])}</h3>')
    rule = {k: v for k, v in check.items()
            if k in ('kind', 'expected', 'target', 'other', 'tolerance')}
    out += '<code>' + text(rule) + '</code><div class="pair">'
    for side in versions:
        result = row[side]
        out += (f'<p>{side} · {badge(result["status"])} · {result["source"]}<br>'
                f'<code>{text(result["actual"])}</code> {text(result.get("reason", ""))}</p>')
    out += '</div>'
    for field, label in [('impact', '影响 Impact'), ('advice', '建议 Advice'), ('retest', '复验 Retest')]:
        default = '按相同条件重放步骤并核对规则 · Replay with the same conditions' if field == 'retest' else '未提供 · Not supplied'
        out += f'<p><b>{label}</b> {text(check.get(field) or default)}</p>'
    return out + '</section>'


def overview(report):
    versions = ' → '.join(text(v) for v in report['versions'].values())
    regression = report['mode'] == 'regression'
    categories = (('new', 'remaining', 'insufficient', 'fixed', 'unchanged')
                  if regression else ('fail', 'unknown', 'pass'))
    groups = {code: [] for code in categories}
    for i, row in enumerate(report['results'], 1):
        category = row['change'] if regression else row['after']['status']
        groups[category].append((i, row))

    heading = '版本回归 <span lang="en">Regression</span>' if regression else '单版验收 <span lang="en">Acceptance</span>'
    out = [f'<p class="version">{heading} · <b>{versions}</b></p>',
           f'<h2>整体验收 <span lang="en">Overall</span>　{badge(report["verdict"])}</h2>',
           f'<h3>单项检查 <span lang="en">Checks</span> · {len(report["results"])}</h3>',
           '<ul class="counts">']
    for code, rows in groups.items():
        content = f'{badge(code)}<b>{len(rows)}</b>'
        if rows:
            content = f'<a href="#group-{code}">{content}</a>'
        out.append(f'<li data-result="{code}">{content}</li>')
    out.append('</ul><p><small>仅限所列检查 · Declared checks only. '
               '矩形交叠不能证明遮挡顺序 · Intersection does not establish stacking order.</small></p>')
    for code, rows in groups.items():
        if not rows:
            continue
        out.append(f'<details id="group-{code}"><summary>{badge(code)} ({len(rows)})</summary><ol>')
        for i, row in rows:
            impact = row['check'].get('impact') or row['id']
            out.append(f'<li><a href="#r{i}">{text(impact)}</a> '
                       f'<small>#{i} · {text(row["case"])} · {row["severity"]}</small></li>')
        out.append('</ol></details>')
    return ''.join(out)


def render(report, images):
    title = text(report['title'])
    parts = ['''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width,initial-scale=1">''',
             f'<title>{title}</title><style>{STYLE}</style><body><header>',
             f'<h1>{title}</h1>', overview(report)]
    grouped = {}
    for i, row in enumerate(report['results'], 1):
        grouped.setdefault(row['case'], []).append((i, row))
    parts.append('<h3>未测与限制 · Evidence gaps</h3>')
    parts.extend('<p>' + text(gap) + '</p>' for gap in report['untested'] or ['未声明 · None declared'])
    parts.append('</header><main>')
    versions = report['versions']
    for n, (key, rows) in enumerate(grouped.items()):
        case = report['cases'][key]
        parts.append(f'<article><h2>{text(key)} · {case["platform"]}</h2>'
                     f'<p><b>复现 Steps</b> {text(case["steps"])}</p>'
                     f'<p><b>整改 Fix</b> {text(case["fix"] or "未记录 · Not recorded")}</p>'
                     f'<input id="m{n}" type="checkbox" checked> '
                     f'<label for="m{n}">显示问题区域 · Show failure regions</label><div class="pair">')
        for side, version in versions.items():
            parts.append(figure(side, version, case[side], images, rows))
        parts.append('</div>')
        parts.extend(finding(i, row, versions) for i, row in rows)
        parts.append('</article>')
    return ''.join(parts) + '</main></body></html>'
