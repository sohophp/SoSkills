"""Build the bilingual documentation and per-skill README files without dependencies."""
from pathlib import Path
import json, re, sys, shutil
from html import escape as h

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0,str(ROOT))
from soskills import AGENTS
OUT = ROOT / 'dist'
REPO = 'https://github.com/sohophp/SoSkills'
URL = 'https://soskills.sohophp.app'
catalog = []
for p in (ROOT/'skills').glob('*/skill.json'):
    meta = json.loads(p.read_text(encoding='utf8'))
    key = meta['id']
    if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',key) or p.parent.name != key:
        raise ValueError(p)
    if f'name: {key}\n' not in (p.parent/'SKILL.md').read_text(encoding='utf8'):
        raise ValueError('Skill ID mismatch '+key)
    for lang in ('en','zh'):
        meta[lang]=json.loads((p.parent/'docs'/f'{lang}.json').read_text(encoding='utf8'))
    catalog.append(meta)
catalog.sort(key=lambda m:(m['order'],m['id']))
if not catalog:
    raise ValueError('No skills')
if OUT.is_symlink():
    raise ValueError('Invalid output')
OUT.mkdir(exist_ok=True)
if any(OUT.iterdir()):
    if not (OUT/'_headers').exists():
        raise ValueError('Unexpected dist contents')
    shutil.rmtree(OUT)
    OUT.mkdir()

def picker():
    options=''.join(f'<option value="{key}" data-folder="{path}">{h(name if key!="shared" else t("Shared · recommended","共享目录 · 推荐"))}</option>' for key,(name,path) in AGENTS.items())
    return f'<label class="picker">{t("Your agent","选择 Agent")}<select id="agent">{options}</select><small id="where">~/.agents/skills</small></label>'


def sections(m):
    key=m['id']
    d=m[lang]
    scenario=[]
    if d.get('profiles'):
        command='recommend' if key=='asvs-guidance' else 'preview'
        scenario=[('scenario',t('Try a scenario','按场景试用'),[
            t('From the installed folder, preview a profile without writing files.','选好 Agent 和场景后，复制命令即可预览，不写文件。'),
            ('bash',f'skill="$HOME/.agents/skills/{key}"\npython3 "$skill/scripts/asvs.py" {command} --profile web --level 2')])]
    return [
    ('install',t('Install once','首次安装'),[
        t('Use Git and Python 3.9+ in Linux, macOS or WSL. Already cloned? Run only the part after &&.','在 Linux、macOS 或 WSL 终端运行，需要 Git 和 Python 3.9+。已克隆时只执行 && 后半段。'),
        ('bash',f'git clone {REPO}.git ~/SoSkills && python3 ~/SoSkills/soskills.py install {key}'),
        t('Open a new agent session in the same environment.','安装后在同一环境打开新的 Agent 会话。')]),
    ('defaults',t('Just the name','只输入技能名'),[d['defaults'],('prompt','$'+key),d['starter']]),
    ('use',t('Add a request','加一句需求'),[
        t('Pick an example and attach the target.','任选一条并提供要审查的界面。') if not d.get('profiles') else t('Pick one example. No level or chapter required.','任选一条发送，不用指定等级或章节。'),
        ('prompt','$'+key+' '+d['simple']),('prompt','$'+key+' '+d['detail'])]),
    ('advanced',t('Specify scope or output','指定范围与输出'),[('prompt','$'+key+' '+d['prompt']),d['output']]),
    ('update',t('Update','更新'),[
        ('bash',f'git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update {key}'),
        t('A backup is kept outside the skill directory.','旧版会备份到技能目录之外。')]),
    ('uninstall',t('Uninstall','卸载'),[
        ('bash',f'python3 ~/SoSkills/soskills.py uninstall {key}'),
        t('Keeps reports and prints the backup path. Removing a shared copy affects every client that uses it.','保留报告并显示备份路径。移除共享副本会影响所有使用它的客户端。')]),
    ('scope',t('Scope','能力范围'),[d['scope'],d['limits']]),
    *scenario,
    ('more',t('Optional CLI examples','进阶命令行示例'),[d['extra'],('bash',f'skill="$HOME/.agents/skills/{key}"\n'+d['commands']),t('Detailed example','详细示例'),('bash',f'skill="$HOME/.agents/skills/{key}"\n'+d['example']),d['notes']]),
    ('agents',t('Agent compatibility','Agent 兼容性'),[
        t('Shared is the default for Codex and OpenCode. Add --agent ID to every lifecycle command for a dedicated location. Repeat the flag for distinct locations. Targets with identical paths share one copy. Removing a shared copy affects every client that reads it.', 'Codex 和 OpenCode 推荐共享目录。指定客户端时，安装、更新、卸载均带 --agent ID。可以多次指定。相同路径的 Agent 共用一份，移除共享副本会影响所有读取它的客户端。'),
        ('paths','\n'.join(f'{key:10} {name:16} ~/{path}' for key,(name,path) in AGENTS.items())),
        t('Discovery depends on client version, trust and script permissions. WSL and Windows have separate homes. Without Python, review the interface using the included references.', '技能发现取决于客户端版本、工作区信任及脚本权限。WSL 与 Windows 的主目录独立。无法运行 Python 时仍可按内置参考审查界面。') if key=='visual-polish' else t('These are local discovery paths. Support depends on client version, trust and script permissions. WSL and Windows have separate homes. A hosted agent may need its own import. If Python cannot run, use the bundled catalog for a text-only answer.', '仅针对本地技能目录。发现和执行取决于客户端版本、工作区信任及脚本权限。WSL 与 Windows 的主目录独立，云端代理可能需另行导入。不能运行 Python 时可读取目录内的标准数据，以文本形式回答。')]),
    ('help',t('Troubleshooting','常见问题'),[
        ('bash','cd ~/SoSkills\npython3 soskills.py agents\npython3 soskills.py doctor '+key+'\npython3 soskills.py install '+key+' --dry-run'),
        t('“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.', 'external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。'),
        ('path',f'skills/{key}/references/profile.md')])]

def block(item):
    if isinstance(item,str):
        return '<p>'+h(item)+'</p>'
    kind,code=item
    return f'<div class="snippet"><small>{kind}</small><button>{copy}</button><pre><code>{h(code)}</code></pre></div>'

def page(slug,title,summary,body):
    link=prefix+slug
    opposite=('/' if zh else '/zh/')+slug
    target=OUT/link.lstrip('/')
    target.mkdir(parents=True,exist_ok=True)
    data={'lang': 'zh-CN' if zh else 'en','title':h(title),'desc':h(summary),'body':body,
          'prefix':prefix,'switch':opposite,'link':link,'other':t('中文','English'),'repo':REPO,
          'home':t('Skills','技能库'),'quick':t('Quick start','快速开始'),'url':URL,
          'en':'/'+slug,'zh':'/zh/'+slug,'made':t('Independent skills for coding agents','为编程助手设计的独立技能'),
          'maintain':t('Maintainer guide','维护指南')}
    (target/'index.html').write_text(template.format(**data),encoding='utf8')
    pages.append(URL+link)

pages=[]
template=(HERE/'base.html').read_text(encoding='utf8')
for file in ('style.css','client.js','layers.svg','mark.svg','_headers'):
    shutil.copyfile(HERE/file,OUT/file)
for lang in ('en','zh'):
    zh=lang=='zh'
    prefix='/zh/' if zh else '/'
    def t(en,cn):
        return cn if zh else en
    copy=t('Copy','复制')
    cards=nav=''
    for i,m in enumerate(catalog,1):
        key=m['id']
        d=m[lang]
        dest=prefix+'skills/'+key+'/'
        nav+=f'<a href="{dest}">{h(d["name"])}</a>'
        cards+=f"""<a class="card" href="{dest}"><div class="meta"><span>/{i:02d}</span> {h(m['category'])} <em>v{h(m['version'])}</em></div>
        <h3>{h(d['name'])}</h3><p>{h(d['summary'])}</p><b>{t('Read guide','查看文档')} <span>→</span></b></a>"""
    title=t('Skills for coding agents','编程助手技能库')
    intro=t(f'Choose from {len(AGENTS)-1} coding agents for tailored commands. Review interface visuals, plan security controls or organize evidence.',f'支持 {len(AGENTS)-1} 款开发助手的安装路径。优化界面视觉、选择安全要求或整理验收证据。')
    setup=t('Install all skills. For just one, open its guide above. Already cloned? Run only the part after &&.','一条命令安装全部技能。只安装一项可打开上方指南。已克隆时只执行 && 后半段。')
    example=block(('bash',f'git clone {REPO}.git ~/SoSkills && python3 ~/SoSkills/soskills.py install --all'))
    for label,kind,cmd in [(t('Implement a feature','开发功能'),'prompt',t('$asvs-guidance Implement admin sign-in.','$asvs-guidance 实现后台管理员登录功能。')),(t('Generate report.md','生成 report.md'),'prompt','$asvs-compliance'),(t('Review a screen','审查界面'),'prompt',t('$visual-polish Review the attached screen.','$visual-polish 审查所附界面。')),(t('Update installed skills','更新已安装的技能'),'bash','git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update --all'),(t('Uninstall all skills and keep reports','卸载全部技能，保留报告'),'bash','python3 ~/SoSkills/soskills.py uninstall --all')]:
        example+='<p>'+label+'</p>'+block((kind,cmd))
    page('',title,intro,f"""<main><div class="hero"><div><div class="tag">SOHOPHP / {t('DEVELOPER TOOLS','开发工具')}</div>
    <h1>{t('Skills for<br>coding agents','为编程助手<br>打造的技能库')}<span>.</span></h1><p>{intro}</p>
    <a class="primary" href="#library">{t('Browse skills','浏览技能')}　↓</a></div>
    <img class="art" src="/layers.svg" alt=""></div>
    <section id="library"><h2>{t('Skill library','技能库')} <sup>{len(catalog):02d}</sup></h2>
    <div class="grid">{cards}</div></section><section id="start"><div><h2>{t('Quick start','快速开始')}</h2><p>{setup}</p><small>Git · Python 3.9+ · Linux / macOS / WSL</small></div><div class="setup">{picker()}{example}</div></section></main>""")
    for m in catalog:
        d=m[lang]
        key=m['id']
        title=d['name']
        links=html=''
        md=['# '+title,'',d['summary'],'',f'[SoSkills]({URL}{prefix}skills/{key}/) · v'+m['version'],'']
        for anchor,label,items in sections(m):
            links+=f'<a href="#{anchor}">{label}</a>'
            controls=''
            if anchor=='scenario':
                options=''.join(f'<option value="{h(k)}">{h(v)} · {h(k)}</option>' for k,v in d['profiles'].items())
                controls=f'<label class="picker">{t("Scenario","场景")}<select id="profile">{options}</select></label><label class="picker">{t("Level","等级")}<select id="level"><option>1</option><option selected>2</option><option>3</option></select></label>'
            html+=f'<section id="{anchor}"><h2>{label}</h2>{controls}'+''.join(map(block,items))+'</section>'
            md+=['## '+label,'']
            for item in items:
                md+=[item if isinstance(item,str) else '```'+('bash' if item[0]=='bash' else 'text')+'\n'+item[1]+'\n```','']
        path=ROOT/'skills'/key/('README.zh-CN.md' if zh else 'README.md')
        path.write_bytes('\n'.join(md).encode('utf8'))
        curr=nav.replace(f'href="{prefix}skills/{key}/"',f'aria-current="page" href="{prefix}skills/{key}/"')
        page('skills/'+key+'/',title,d['summary'],f"""<main class="doc"><aside><small>{t('SKILLS','技能库')}</small>{curr}
        <small>{t('ON THIS PAGE','本页内容')}</small>{links}</aside><article><a href="{prefix}#library">← {t('All skills','全部技能')}</a>
        <h1>{h(title)}</h1><div class="tag">{h(key)} · v{h(m['version'])}</div><p>{h(d['summary'])}</p>{picker()}{html}
        <a href="{REPO}/tree/master/skills/{key}">{t('View source','查看源码')} ↗</a></article></main>""")
(OUT/'404.html').write_text('<!doctype html><meta charset="utf-8"><title>404 · SoSkills</title><h1>404</h1><a href="/">SoSkills</a> · <a href="/zh/">中文首页</a>',encoding='utf8')
(OUT/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+p+'</loc></url>' for p in pages)+'</urlset>',encoding='utf8')
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+URL+'/sitemap.xml\n',encoding='utf8')
print(len(pages),'pages generated')
