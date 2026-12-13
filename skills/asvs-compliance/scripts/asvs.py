"""Offline OWASP ASVS 5.0.0 catalogue and evidence register. Python 3.9+."""
import argparse, csv, datetime, json, sys, re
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
        if r['date']:
            check(re.fullmatch(r'\d{4}-\d{2}-\d{2}',r['date']) and
                  datetime.date.fromisoformat(r['date'])<=datetime.date.today(),i+' 日期格式错误或在未来')
        if s=='pending':
            continue
        check(nonempty(r['reason']) and nonempty(r['evidence']),i+' 缺少依据或证据定位')
        if s in ('passed','na'):
            check(obj['revision'].strip().casefold() not in ('未指定','unknown','unspecified','tbd','n/a','-'),i+' 需要明确版本')
            check(nonempty(r['reviewer']) and nonempty(r['date']),i+' 需要人工复核人及日期')
    return rows
def clean(s):
    return escape(' '.join(s.split())).replace('|','&#124;').replace('`','&#96;')
def cell(s):
    return "'"+s if s.lstrip().startswith(('=','+','-','@')) or s.startswith(('\t','\r','\n')) else s
def summary(obj):
    rows=validate(obj)
    counts=Counter(r['status'] for r in rows)
    return dict(project=obj['project'],revision=obj['revision'],standard=obj['standard'],
                level=obj['level'],chapters=obj['chapters'],total=len(rows),
                counts={s:counts[s] for s in LABEL},
                open=counts['failed']+counts['partial']+counts['pending'])


def compare(old,new):
    previous={r['id']:r for r in validate(old)}
    current=validate(new)
    check(old['project']==new['project'] and old['level']==new['level'] and
          sorted(old['chapters'])==sorted(new['chapters']), 'Project or scope mismatch / 项目或范围不同')
    return dict(before=summary(old), after=summary(new),
                changes=[dict(id=r['id'],before=previous[r['id']]['status'],after=r['status'],
                              fields=[k for k in ('status','evidence','reason','reviewer','date')
                                      if previous[r['id']][k]!=r[k]])
                         for r in current if r!=previous[r['id']]])


def load_ledger(path):
    doc=json.loads(path.read_text(encoding='utf-8-sig'))
    validate(doc)
    return doc


def report(obj,folder,lang='zh',*,markdown_only=False):
    rows=validate(obj)
    en=lang=='en'
    labels=dict(pending='Pending',partial='Partial',failed='Failed',passed='Passed',na='Not applicable') if en else LABEL
    names=['Encoding','Validation','Frontend','API','Files','Authentication','Sessions','Authorization',
           'Tokens','OAuth and OIDC','Cryptography','Communication','Configuration','Data protection',
           'Architecture','Logging and errors','WebRTC'] if en else NAMES
    counts=Counter(r['status'] for r in rows)
    scope='限定章节 '+','.join('V'+str(x) for x in obj['chapters']) if obj['chapters'] else '全部章节'
    state='有未通过项' if counts['failed'] else '验收未完成' if counts['pending']+counts['partial'] else '全部标为不适用' if counts['na']==len(rows) else '范围内记录已通过复核'
    if en:
        scope='Selected chapters '+','.join('V'+str(x) for x in obj['chapters']) if obj['chapters'] else 'All chapters'
        state={'有未通过项':'Failed items','验收未完成':'Review incomplete','全部标为不适用':'All marked N/A',
               '范围内记录已通过复核':'Reviewed records in scope'}[state]
    headers=['ID','Status','Reason','Evidence','Reviewer','Date','Level'] if en else ['编号','结果','依据','证据','复核人','日期','等级']
    lines=['# '+clean(obj['project'])+' · ASVS 5.0.0 L'+str(obj['level']),'',
           ('Release ' if en else '版本 ')+clean(obj['revision'])+' · '+scope+' · '+state,'',
           'Evidence supplied by reviewers. No independent certification.' if en else '仅汇总所提交的证据记录，未独立核验证据真实性，不能作为认证。','',
           ('| Chapter | Total | ' if en else '| 章节 | 总数 | ')+' | '.join(labels.values())+' |','|---|---:|---:|---:|---:|---:|---:|']
    for n,name in enumerate(names,1):
        c=Counter(r['status'] for r in rows if r['id'].startswith(str(n)+'.'))
        if c:
            lines.append('| V%d %s | %s |'%(n,name,' | '.join(map(str,[sum(c.values())]+[c[k] for k in LABEL]))))
    lines+=[('| Total | ' if en else '| 合计 | ')+' | '.join(map(str,[len(rows)]+[counts[k] for k in LABEL]))+' |','']
    columns=headers[:6]
    if markdown_only:
        open_rows=follow_up(obj,3)
        tips=['## Next steps' if en else '## 下一步','']
        if open_rows:
            tips.append('Provide the release, environment and dated review results for these items.' if en else '请补充对应版本、站点环境及带日期的复核记录。优先处理以下条目。')
            tips.extend(['']+['- '+r['id']+' · '+labels[r['status']]+' · '+clean(r['requirement']) for r in open_rows])
        else:
            tips.append('Confirm scope and approvals.' if en else '请核对范围和审批记录。')
        lines+=tips+['']
        columns.append('Requirement' if en else '条文原文')
    lines+=['## Records' if en else '## 逐项记录','','| '+' | '.join(columns)+' |','|'+'---|'*len(columns)]
    output=[]
    for r in rows:
        i=r['id']
        a=['v5.0.0-'+i,labels[r['status']],r['reason'],r['evidence'],r['reviewer'],r['date']]
        lines.append('| '+' | '.join(map(clean,a+([INDEX[i][1]] if markdown_only else [])))+' |')
        output.append(a+[str(INDEX[i][0]),INDEX[i][1]])
    raw=json.dumps(obj,ensure_ascii=False,indent=2).encode()
    lines+=['',('Snapshot SHA-256 ' if en else '记录快照 SHA-256 ')+sha256(raw).hexdigest(),'','[OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)']
    if markdown_only:
        folder.mkdir(parents=True,exist_ok=True,mode=0o700)
        with (folder/'report.md').open('x',encoding='utf8') as f:
            f.write(chr(10).join(lines)+chr(10))
        return state
    folder.mkdir(parents=True,exist_ok=False)
    gaps = ['# Follow-up' if en else '# 补证与复验清单', '', clean(obj['project'])+' · '+clean(obj['revision'])+' · '+scope, '']
    for row in sorted(rows,key=lambda r:('failed','partial','pending','passed','na').index(r['status'])):
        if row['status'] in ('pending','partial','failed'):
            gaps.append('- [ ] v5.0.0-'+row['id']+' · '+labels[row['status']]+' · '+(clean(row['reason']) or ('Supply release-specific evidence' if en else '需提供本版本对应的验证记录')))
    if len(gaps)==4:
        gaps.append('No open items. Confirm scope.' if en else '没有开放的补证条目。请核实复核范围。')
    (folder/'summary.json').write_text(json.dumps(summary(obj),ensure_ascii=False,indent=2),encoding='utf8')
    (folder/'follow-up.md').write_text(chr(10).join(gaps)+chr(10), encoding='utf8')
    (folder/'snapshot.json').write_bytes(raw)
    (folder/'report.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    with (folder/'matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(headers+['OWASP ASVS 5.0.0 (CC BY-SA 4.0)'])
        w.writerows([cell(x) for x in a] for a in output)
    (folder/'NOTICE.md').write_bytes((ROOT/'NOTICE.md').read_bytes())
    return state
# Editorial chapter scopes. Empty chapters mean the entire selected level.
SCOPES = {
    'web': [],
    'login': [6, 7, 8],
    'session': [7],
    'api': [4, 8],
    'upload': [5],
    'form': [1, 2, 3],
    'privacy': [14],
    'oauth': [9, 10],
    'admin': [6, 7, 8, 16],
    'frontend': [1, 3],
    'logging': [14, 16],
    'access': [8],
}


def preview(level=2, chapters=None):
    ids = select(level, chapters or [])
    check(ids, 'No requirements in this scope')
    counts = Counter(i.split('.')[0] for i in ids)
    return dict(level=level, chapters=chapters or [], total=len(ids),
                pending=len(ids), by_chapter={'V'+k:v for k,v in counts.items()})


def follow_up(doc, limit):
    rows = validate(doc)
    check(limit > 0, 'Use a positive limit')
    # Only public catalogue text and status. Exclude private evidence and notes.
    return [dict(id='v5.0.0-'+r['id'], status=status, requirement=INDEX[r['id']][1])
            for status in ('failed','partial','pending')
            for r in rows if r['status']==status][:limit]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd')
    for mode in ('list','init','start','preview','md'):
        b=sub.add_parser(mode)
        b.add_argument('--level',type=int,default=2)
        scope=b.add_mutually_exclusive_group()
        scope.add_argument('--profile',action='append',choices=SCOPES)
        scope.add_argument('--chapters',type=int,nargs='+',default=[])
        if mode=='md':
            b.add_argument('ledger',nargs='?',type=Path)
            b.add_argument('--lang',choices=['zh','en'],default='zh')
            b.set_defaults(level=None)
        if mode in ('init','start','md'):
            if mode=='init':
                b.add_argument('file',type=Path)
            else:
                b.add_argument('--out',type=Path)
            b.add_argument('--project',required=mode=='init',default=Path.cwd().name or 'Project')
            b.add_argument('--revision',required=mode=='init',default='unspecified')
        if mode=='md':
            b.set_defaults(project=None,revision=None)
    sub.add_parser('summary').add_argument('file',type=Path)
    diff=sub.add_parser('compare')
    diff.add_argument('before',type=Path)
    diff.add_argument('after',type=Path)
    b=sub.add_parser('report')
    b.add_argument('file',type=Path)
    b.add_argument('folder',type=Path)
    b.add_argument('--lang',choices=['zh','en'],default='zh')
    queue=sub.add_parser('next')
    queue.add_argument('file',type=Path)
    queue.add_argument('--limit',type=int,default=5)
    args=p.parse_args(sys.argv[1:] or ['md'])
    if getattr(args,'profile',None):
        if 'web' in args.profile and len(set(args.profile))>1:
            p.error('web covers all chapters. Choose web alone or combine narrower profiles.')
        args.chapters=sorted({n for key in args.profile for n in SCOPES[key]})
    if args.cmd=='md':
        if args.ledger:
            if args.level is not None or args.chapters or args.profile or args.project is not None or args.revision is not None:
                p.error('Use the scope and release recorded in the ledger.')
            doc=load_ledger(args.ledger)
        else:
            doc=init(args.project or Path.cwd().name or 'Project',args.revision or 'unspecified',2 if args.level is None else args.level,args.chapters)
        folder=args.out or Path.home()/'asvs-reports'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        state=report(doc,folder,args.lang,markdown_only=True)
        print(state)
        print((folder/'report.md').resolve())
    elif args.cmd=='preview':
        print(json.dumps(preview(args.level,args.chapters),indent=2))
    elif args.cmd=='next':
        print(json.dumps(follow_up(load_ledger(args.file),args.limit),indent=2))
    elif args.cmd=='list':
        for i in select(args.level,args.chapters):
            print('v5.0.0-'+i,'L'+str(INDEX[i][0]),INDEX[i][1])
    elif args.cmd in ('init','start'):
        doc=init(args.project,args.revision,args.level,args.chapters)
        validate(doc)
        if args.cmd=='start':
            folder=args.out or Path.home()/'asvs-reports'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
            folder.mkdir(mode=0o700,parents=True,exist_ok=False)
            args.file=folder/'ledger.json'
            print(args.file.resolve())
        with args.file.open('x',encoding='utf8') as f:
            json.dump(doc,f,indent=2,ensure_ascii=False)
        print(len(doc['records']),'项')
    elif args.cmd=='summary':
        print(json.dumps(summary(load_ledger(args.file)),ensure_ascii=False,indent=2))
    elif args.cmd=='compare':
        print(json.dumps(compare(load_ledger(args.before),load_ledger(args.after)),ensure_ascii=False,indent=2))
    else:
        print(report(load_ledger(args.file),args.folder,args.lang))
if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,TypeError,KeyError) as exc:
        sys.exit('无法生成结果 '+str(exc))
