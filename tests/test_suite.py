import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import soskills


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Toolkit(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)/'skills'
        self.g = 'asvs-guidance'
        self.c = 'asvs-compliance'
        self.a = load('register', soskills.SOURCE/self.c/'scripts/asvs.py')
        self.obj = self.a.init('Demo','1.2',2,[7])

    def test_isolation(self):
        for key in [self.g,self.c]:
            self.assertEqual(soskills.manage('install',key,self.root),'installed')
            self.assertEqual(soskills.manage('install',key,self.root),'up to date')
        soskills.manage('uninstall',self.g,self.root)
        self.assertEqual(soskills.state(self.root/self.g),'absent')
        self.assertEqual(soskills.state(self.root/self.c),'installed')
        self.assertEqual(len(load('single', self.root/self.c/'scripts/asvs.py').DATA),345)

    def test_update(self):
        import shutil
        source=self.root.parent/'source'
        shutil.copytree(soskills.SOURCE/self.g,source/self.g)
        with patch.object(soskills,'SOURCE',source):
            soskills.manage('install',self.g,self.root)
            (source/self.g/'references/profile.md').write_text('v2')
            self.assertIn('backup',soskills.manage('update',self.g,self.root))
            self.assertEqual((self.root/self.g/'references/profile.md').read_text(),'v2')

    def test_local_changes(self):
        soskills.manage('install',self.c,self.root)
        (self.root/self.c/'SKILL.md').write_text('custom')
        for action in ['uninstall','install','update']:
            self.assertRaises(ValueError,soskills.manage,action,self.c,self.root)

    def test_external(self):
        (self.root/self.g).mkdir(parents=True)
        for key in [self.g,'../notes']:
            self.assertRaises(ValueError,soskills.manage,'install',key,self.root)

    def test_catalogue(self):
        g=load('guide',soskills.SOURCE/self.g/'scripts/asvs.py')
        self.assertEqual(self.a.DATA,g.DATA)
        for n,count in enumerate([70,253,345],1):
            self.assertEqual(len(self.a.select(n,[])),count)
            self.assertEqual(len(list(g.requirements(n))),count)
        self.assertEqual(next(g.requirements(section='7.4.1'))[0],'7.4.1')
        self.assertFalse(list(g.requirements(1,section='77')))

    def test_reject_incomplete(self):
        r=self.obj['records'][0]
        for s in ['passed','na','partial','failed','invalid']:
            r['status']=s
            self.assertRaises(ValueError,self.a.validate,self.obj)
        r.update(status='passed',reason='ok',evidence='report 1')
        self.assertRaises(ValueError,self.a.validate,self.obj)
        r.update(reviewer='Demo',date='2025-01-03')
        self.a.validate(self.obj)
        self.obj['revision']='未指定'
        self.assertRaises(ValueError,self.a.validate,self.obj)

    def test_duplicate(self):
        self.obj['records'][0]=self.obj['records'][1]
        self.assertRaises(ValueError,self.a.validate,self.obj)

    def test_export(self):
        out=self.root/'report'
        self.obj['records'][0].update(status='failed',reason='=test',evidence='report 5')
        self.assertEqual(self.a.report(self.obj,out),'有未通过项')
        self.assertEqual(json.loads((out/'snapshot.json').read_bytes()),self.obj)
        self.assertIn("'=test",(out/'matrix.csv').read_text(encoding='utf-8-sig'))
        self.assertIn('限定章节 V7',(out/'report.md').read_text(encoding='utf8'))
        self.assertEqual((out/'follow-up.md').read_text(encoding='utf8').count('- [ ]'),18)
        self.assertRaises(FileExistsError,self.a.report,self.obj,out)

    def test_site(self):
        for prefix in ('','zh/'):
            for slug in ['']+['skills/'+i+'/' for i in soskills.available()]:
                src=(Path('dist')/prefix/slug/'index.html').read_text(encoding='utf8')
                self.assertIn('lang="zh-CN"' if prefix else 'lang="en"',src)
                self.assertIn('href="/'+('' if prefix else 'zh/')+slug+'"',src)
                if slug:
                    for part in ('install','use','uninstall','scope','update'):
                        self.assertIn('id="'+part+'"',src)

    def test_agent_lifecycle(self):
        with patch.object(Path,'home',return_value=self.root):
            self.assertEqual(len(soskills.roots(['shared','codex'])),1)
            for key,(_,folder) in soskills.AGENTS.items():
                root=soskills.roots([key])[0]
                self.assertEqual(root,self.root/folder)
                for skill in [self.g,self.c]:
                    soskills.manage('install',skill,root)
                    self.assertTrue((root/skill/'SKILL.md').is_file())
                    self.assertEqual(soskills.manage('update',skill,root),'up to date')
                    soskills.manage('uninstall',skill,root)
                    self.assertFalse((root/skill).exists())

    def test_recommendations(self):
        g=load('guide',soskills.SOURCE/self.g/'scripts/asvs.py')
        self.assertEqual(len(g.recommend(['web'])),5)
        for name in g.PROFILES:
            for level in (1,2,3):
                rows=g.recommend([name],level)
                self.assertTrue(rows)
                self.assertTrue(all(l<=level for _,l,_ in rows))
        combined=g.recommend(['login','admin','login'],2,8)
        self.assertEqual(len(set(i for i,_,_ in combined)),8)

    def test_diff_evidence_only(self):
        new=self.a.init('Demo','1.3',2,[7])
        new['records'][0]['evidence']='QA-2'
        changes=self.a.compare(self.obj,new)['changes']
        self.assertEqual(changes[0]['fields'],['evidence'])
        self.assertNotIn('QA-2',str(changes))
        for other in [self.a.init('Other','1.2',2,[7]),self.a.init('Demo','1.2',1,[7]),self.a.init('Demo','1.2',2,[8])]:
            self.assertRaises(ValueError,self.a.compare,self.obj,other)

    def test_no_implicit_approval(self):
        doc=self.a.init('Example','unspecified')
        self.assertEqual(self.a.summary(doc)['open'],253)
        doc['records'][0].update(status='passed',reason='ok',evidence='test',reviewer='A',date='2025-01-01')
        self.assertRaises(ValueError,self.a.validate,doc)
        doc['records'][0].update(status='pending',date='20250101')
        self.assertRaises(ValueError,self.a.validate,doc)

    def test_en_report(self):
        self.obj['records'][-1].update(status='failed',reason='QA failure',evidence='case A')
        result=self.root/'en'
        self.a.report(self.obj,result,'en')
        self.assertIn('Selected chapters V7',(result/'report.md').read_text(encoding='utf8'))
        self.assertIn('Failed',(result/'follow-up.md').read_text(encoding='utf8').splitlines()[4])
        self.assertEqual(json.loads((result/'summary.json').read_bytes())['counts']['failed'],1)

    def test_scopes_and_queue(self):
        guide=load('guide',soskills.SOURCE/self.g/'scripts/asvs.py')
        self.assertEqual(set(guide.PROFILES),set(self.a.SCOPES))
        for key in (self.g,self.c):
            for lang in ('zh','en'):
                doc=json.loads((soskills.SOURCE/key/'docs'/(lang+'.json')).read_bytes())
                self.assertEqual(set(doc['profiles']),set(guide.PROFILES))
        for chapters in self.a.SCOPES.values():
            for level in (1,2,3):
                preview=self.a.preview(level,chapters)
                self.assertEqual(sum(preview['by_chapter'].values()),len(self.a.init('Demo','1',level,chapters)['records']))
        self.obj['records'][-2].update(status='partial',reason='limited',evidence='private')
        self.obj['records'][-1].update(status='failed',reason='missing',evidence='private')
        items=self.a.follow_up(self.obj,3)
        self.assertEqual([x['status'] for x in items],['failed','partial','pending'])
        self.assertNotIn('private',str(items))
        self.assertRaises(ValueError,self.a.follow_up,self.obj,0)

    def test_default_markdown(self):
        import subprocess, sys, os
        home=self.root.parent.resolve()
        script=soskills.SOURCE/self.c/'scripts/asvs.py'
        def run(*args,ok=True):
            result=subprocess.run([sys.executable,'-B',str(script),*args],cwd=home,
                env=dict(os.environ,HOME=str(home),USERPROFILE=str(home),PYTHONUTF8='1'),
                capture_output=True,encoding='utf8')
            self.assertEqual(result.returncode==0,ok,result.stderr)
            if ok:
                return Path(result.stdout.strip().splitlines()[-1])
        first=run()
        self.assertEqual(first.parent.parent,home/'asvs-reports')
        self.assertEqual([x.name for x in first.parent.iterdir()],['report.md'])
        self.assertNotEqual(first,run())
        body=first.read_text(encoding='utf8')
        self.assertIn('| 合计 | 253 | 253 |',body)
        self.assertIn('## 下一步',body)
        self.assertEqual(body.count('| v5.0.0-'),253)
        (home/'ledger.json').write_text(json.dumps(self.obj),encoding='utf8')
        doc=run('md','ledger.json','--lang','en','--out','review')
        self.assertIn('Selected chapters V7',doc.read_text(encoding='utf8'))
        run('md','--out','review',ok=False)
        run('md','ledger.json','--level','1',ok=False)
        self.assertIn('Selected chapters V7',doc.read_text(encoding='utf8'))

    def test_bulk_commands(self):
        import sys
        def run(*args):
            with patch.object(Path,'home',return_value=self.root), patch.object(sys,'argv',['soskills.py',*args]), patch('builtins.print'):
                soskills.main()
        folder=self.root/'.agents/skills'
        run('install','--all')
        for name in (self.g,self.c):
            self.assertEqual(soskills.state(folder/name),'installed')
        run('uninstall',self.g)
        run('update','--all')
        self.assertFalse((folder/self.g).exists())
        run('uninstall','--all')
        self.assertFalse((folder/self.c).exists())
