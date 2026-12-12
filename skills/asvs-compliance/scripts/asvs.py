"""Offline OWASP ASVS 5.0.0 catalogue and evidence register. Python 3.9+."""
import argparse, csv, datetime, json, sys
from pathlib import Path
from collections import Counter
from hashlib import sha256
from html import escape

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT/'asvs.json').read_text(encoding='utf8'))
INDEX = {i:(l,t) for i,l,t in DATA}
LABEL = dict(pending='待验收', partial='部分满足', failed='未通过', passed='已通过', na='不适用')
NAMES = '编码与净化 验证与业务逻辑 Web前端 API与Web服务 文件处理 身份认证 会话管理 授权 自包含令牌 OAuth与OIDC 密码学 安全通信 配置 数据保护 安全编码与架构 安全日志与错误处理 WebRTC'.split()
def check(ok, msg):
    if not ok:
        raise ValueError(msg)
check(len(INDEX)==len(DATA)==345 and Counter(l for i,l,t in DATA)=={1:70,2:183,3:92}, '目录不完整')
def select(level, chapters):
    check(type(level) is int and level in (1,2,3),'等级应为 1、2、3')
    check(isinstance(chapters,list) and all(type(x) is int and 1<=x<=17 for x in chapters),'章节应为 1 至 17')
    check(len(chapters)==len(set(chapters)), '重复章节')
    return [i for i,l,t in DATA if l<=level and (not chapters or int(i.split('.')[0]) in chapters)]
def init(project, revision, level=2, chapters=None):
    chapters = chapters or []
    ids = select(level,chapters)
    check(ids,'所选范围没有要求')
    return dict(standard='5.0.0', project=project, revision=revision, level=level, chapters=chapters,
        records=[dict(id=i,status='pending',evidence='',reason='',reviewer='',date='') for i in ids])
def nonempty(s):
    return isinstance(s,str) and bool(s.strip())
def validate(obj):
    check(isinstance(obj,dict) and obj.get('standard')=='5.0.0','标准版本不符')
    check(all(nonempty(obj[k]) for k in ('project','revision')),'项目与版本必填')
    ids = select(obj['level'],obj['chapters'])
    rows = obj['records']
    check(ids and isinstance(rows,list) and all(isinstance(r,dict) for r in rows) and Counter(r['id'] for r in rows)==Counter(ids),'条目缺失、重复或超出范围')
    for r in rows:
        check(isinstance(r,dict),'记录格式错误')
        i,s=r['id'],r['status']
        check(s in LABEL and all(isinstance(r[k],str) for k in ('reason','evidence','reviewer','date')),i+' 字段格式错误')
        if s=='pending':
            continue
        check(nonempty(r['reason']) and nonempty(r['evidence']),i+' 缺少依据或证据定位')
        if s in ('passed','na'):
            check(obj['revision'].strip().casefold() not in ('未指定','unknown','tbd','n/a','-'),i+' 需要明确版本')
            check(nonempty(r['reviewer']) and nonempty(r['date']),i+' 需要人工复核人及日期')
        if r['date']:
            check(datetime.date.fromisoformat(r['date'])<=datetime.date.today(),i+' 日期在未来')
    return rows
def clean(s):
    return escape(' '.join(s.split())).replace('|','&#124;').replace('`','&#96;')
def cell(s):
    return "'"+s if s.lstrip().startswith(('=','+','-','@')) or s.startswith(('\t','\r','\n')) else s
def report(obj,folder):
    rows=validate(obj)
    counts=Counter(r['status'] for r in rows)
    scope='限定章节 '+','.join('V'+str(x) for x in obj['chapters']) if obj['chapters'] else '全部章节'
    state='有未通过项' if counts['failed'] else '验收未完成' if counts['pending']+counts['partial'] else '全部标为不适用' if counts['na']==len(rows) else '范围内记录已通过复核'
    lines=['# '+clean(obj['project'])+' · ASVS 5.0.0 L'+str(obj['level']),'',
           '版本 '+clean(obj['revision'])+' · '+scope+' · '+state,'',
           '仅汇总所提交的证据记录，未独立核验证据真实性，不能作为认证。','',
           '| 章节 | 总数 | '+' | '.join(LABEL.values())+' |','|---|---:|---:|---:|---:|---:|---:|']
    for n,name in enumerate(NAMES,1):
        c=Counter(r['status'] for r in rows if r['id'].startswith(str(n)+'.'))
        if c:
            lines.append('| V%d %s | %s |'%(n,name,' | '.join(map(str,[sum(c.values())]+[c[k] for k in LABEL]))))
    lines+=['| 合计 | '+' | '.join(map(str,[len(rows)]+[counts[k] for k in LABEL]))+' |','','## 逐项记录','',
            '| 编号 | 结果 | 依据 | 证据 | 复核人 | 日期 |','|---|---|---|---|---|---|']
    output=[]
    for r in rows:
        i=r['id']
        a=['v5.0.0-'+i,LABEL[r['status']],r['reason'],r['evidence'],r['reviewer'],r['date']]
        lines.append('| '+' | '.join(map(clean,a))+' |')
        output.append(a+[str(INDEX[i][0]),INDEX[i][1]])
    raw=json.dumps(obj,ensure_ascii=False,indent=2).encode()
    lines+=['','记录快照 SHA-256 '+sha256(raw).hexdigest(),'','[OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)']
    folder.mkdir(parents=True,exist_ok=False)
    gaps = ['# 补证与复验清单', '', clean(obj['project'])+' · '+clean(obj['revision'])+' · '+scope, '']
    for row in rows:
        if row['status'] in ('pending','partial','failed'):
            gaps.append('- [ ] v5.0.0-'+row['id']+' · '+LABEL[row['status']]+' · '+(clean(row['reason']) or '需提供本版本对应的验证记录'))
    if len(gaps)==4:
        gaps.append('没有开放的补证条目。请核实复核范围。')
    (folder/'follow-up.md').write_text(chr(10).join(gaps)+chr(10), encoding='utf8')
    (folder/'snapshot.json').write_bytes(raw)
    (folder/'report.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    with (folder/'matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['编号','结果','依据','证据','复核人','日期','等级','OWASP ASVS 5.0.0 原文 (CC BY-SA 4.0)'])
        w.writerows([cell(x) for x in a] for a in output)
    (folder/'NOTICE.md').write_bytes((ROOT/'NOTICE.md').read_bytes())
    return state
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    for mode in ('list','init'):
        b=sub.add_parser(mode)
        b.add_argument('--level',type=int,default=2)
        b.add_argument('--chapters',type=int,nargs='+',default=[])
        if mode=='init':
            b.add_argument('file',type=Path)
            b.add_argument('--project',required=True)
            b.add_argument('--revision',required=True)
    b=sub.add_parser('report')
    b.add_argument('file',type=Path)
    b.add_argument('folder',type=Path)
    args=p.parse_args()
    if args.cmd=='list':
        for i in select(args.level,args.chapters):
            print('v5.0.0-'+i,'L'+str(INDEX[i][0]),INDEX[i][1])
    elif args.cmd=='init':
        doc=init(args.project,args.revision,args.level,args.chapters)
        validate(doc)
        with args.file.open('x',encoding='utf8') as f:
            json.dump(doc,f,indent=2,ensure_ascii=False)
        print(len(doc['records']),'项')
    else:
        print(report(json.loads(args.file.read_text(encoding='utf-8-sig')),args.folder))
if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,TypeError,KeyError) as exc:
        sys.exit('无法生成结果 '+str(exc))
