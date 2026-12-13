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
    ('scope',t('Scope','能力范围'),[d['scope'],d['limits']]),
    ('defaults',t('Recommended defaults','默认推荐'),[d.get('defaults',d['summary']),('prompt',f'${key}'),d.get('starter',d['prompt'])]),
    *scenario,
    ('install',t('Install','安装'),[
        t('Use Python 3.9+ and Git in Linux, macOS or WSL. Run as your normal user. Clone once and skip the first command if you have the repository.', '在 Linux、macOS 或 WSL 中用普通用户运行，需 Git 和 Python 3.9+。已克隆项目时跳过第一行。'),
        ('bash',f'git clone {REPO}.git ~/SoSkills\ncd ~/SoSkills\npython3 soskills.py install {key}\npython3 soskills.py list'),
        t('Look for “installed”, then open a session in the same environment. For a manual install, copy this entire folder into the location below. Use doctor before adding another copy.', '确认状态为 installed，在同一环境下新建会话。手动安装时将技能目录完整复制到下方路径。增加第二份副本前先运行 doctor。'),
        ('path',f'~/.agents/skills/{key}/')]),
    ('agents',t('Agent compatibility','Agent 兼容性'),[
        t('Shared is the default for Codex and OpenCode. Add --agent ID to every lifecycle command for a dedicated location. Repeat the flag for distinct locations. Targets with identical paths share one copy. Removing a shared copy affects every client that reads it.', 'Codex 和 OpenCode 推荐共享目录。指定客户端时，安装、更新、卸载均带 --agent ID。可以多次指定。相同路径的 Agent 共用一份，移除共享副本会影响所有读取它的客户端。'),
        ('paths','\n'.join(f'{key:10} {name:16} ~/{path}' for key,(name,path) in AGENTS.items())),
        t('These are local discovery paths. Support depends on client version, trust and script permissions. WSL and Windows have separate homes. A hosted agent may need its own import. If Python cannot run, use the bundled catalog for a text-only answer.', '仅针对本地技能目录。发现和执行取决于客户端版本、工作区信任及脚本权限。WSL 与 Windows 的主目录独立，云端代理可能需另行导入。不能运行 Python 时可读取目录内的标准数据，以文本形式回答。')]),
    ('use',t('Use the skill','使用方式'),[
        t('Use $name in Codex or /name in Claude Code. Elsewhere ask the agent to use the skill by name. Adjust the example to your task.', 'Codex 使用 $名称，Claude Code 使用 /名称。其他客户端可直接要求按名称调用。按实际任务调整示例。'),
        ('prompt',f'${key} '+d['prompt']),d['output'],
        ('bash',f'skill="$HOME/.agents/skills/{key}"\n'+d['example']),d['notes']]),
    ('more',t('More examples','更多用法'),[d.get('extra',d['summary']),('bash',f'skill="$HOME/.agents/skills/{key}"\n'+d.get('commands',d['example']))]),
    ('update',t('Update','更新'),[
        t('From your checkout, pull the latest version and update this skill only. The installer saves the previous copy outside the discovery directory.', '进入源码目录，拉取更新并只升级本技能。旧版本备份保留在技能发现目录之外。'),
        ('bash',f'cd ~/SoSkills\ngit pull --ff-only\npython3 soskills.py update {key}')]),
    ('uninstall',t('Uninstall','卸载'),[
        ('bash',f'cd ~/SoSkills\npython3 soskills.py uninstall {key}\npython3 soskills.py list'),
        t('The status becomes “absent”. Uninstall moves the managed copy to the backup path printed in the terminal. Reports and other skills stay in place. For a manual install, move the folder out of ~/.agents/skills yourself.', '状态变为 absent。卸载会将受管副本移至终端显示的备份路径，保留报告和其他技能。手动安装时请自行将该目录移出 ~/.agents/skills。')]),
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
    intro=t(f'Choose from {len(AGENTS)-1} coding agents for tailored commands. Start with design guidance or organize existing evidence.',f'支持 {len(AGENTS)-1} 款开发助手的安装路径。开发前选设计建议，发布前整理验收证据。')
    setup=t('Pick a skill from the library above. Replace the example ID to install another skill. The installer works offline after cloning.','在上方选择技能。替换示例中的名称即可安装其他技能。克隆后可离线安装。')
    example=block(('bash',f"git clone {REPO}.git ~/SoSkills\ncd ~/SoSkills\npython3 soskills.py install {catalog[0]['id']}"))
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
