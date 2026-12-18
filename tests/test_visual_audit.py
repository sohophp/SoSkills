import base64
import copy
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import soskills


class Evidence(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.skill = self.root / 'skills' / 'visual-polish'
        soskills.manage('install', self.skill.name, self.skill.parent)
        guide = (self.skill / 'references/evidence.md').read_text(encoding='utf8')
        self.doc = json.loads(guide.split('```json')[1].split('```')[0])
        self.case = self.doc['cases'][0]
        self.after = self.case['after']
        self.count = 0

    def audit(self, invalid=False):
        self.count += 1
        src, dest = self.root / 'data.json', self.root / str(self.count)
        src.write_text(json.dumps(self.doc), encoding='utf8')
        result = subprocess.run(
            [sys.executable, '-IB', self.skill / 'scripts/audit.py', src, dest],
            cwd=self.root, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 2 if invalid else 0, result.stderr)
        self.assertEqual(json.loads(src.read_bytes()), self.doc)
        if invalid:
            self.assertFalse(dest.exists())
            return
        self.html = (dest / 'report.html').read_text(encoding='utf8')
        report = json.loads((dest / 'report.json').read_bytes())
        counts = dict(re.findall(r'<li data-result="(\w+)">.*?<b>(\d+)</b>', self.html))
        expected = ('fixed', 'remaining', 'new', 'insufficient', 'unchanged') if self.doc['mode'] == 'regression' else ('pass', 'fail', 'unknown')
        self.assertEqual(set(counts), set(expected))
        for code in expected:
            total = sum((r['change'] if self.doc['mode'] == 'regression' else r['after']['status']) == code
                        for r in report['results'])
            self.assertEqual(int(counts[code]), total)
        self.rows = {r['id']: r for r in report['results']}
        self.assertEqual(soskills.state(self.skill), 'installed')
        return report['verdict']

    def test_documented_example_reverse_and_replay(self):
        self.assertEqual(self.audit(), 'pass')
        self.assertEqual(self.rows['edge']['before']['actual']['overflow_ltrb'], [0, 0, 30, 0])
        self.assertEqual(self.rows['cover']['before']['actual']['intersection_wh'], [20, 20])
        self.assertEqual({r['change'] for r in self.rows.values()}, {'fixed'})
        before = self.case['before']
        self.case.update(before=self.after, after=before)
        self.assertEqual(self.audit(), 'fail')
        self.assertEqual({r['change'] for r in self.rows.values()}, {'new'})
        self.case['before'] = before
        self.assertEqual(self.audit(), 'fail')
        self.assertEqual({r['change'] for r in self.rows.values()}, {'remaining'})
        self.case.update(before=self.after, after=self.after)
        self.assertEqual(self.audit(), 'pass')
        self.assertEqual({r['change'] for r in self.rows.values()}, {'unchanged'})

    def test_single_build_severity_and_types(self):
        self.doc['mode'] = 'acceptance'
        del self.case['before'], self.doc['before_version']
        self.after['rects']['hint'] = [300, 190, 80, 20]
        self.assertEqual(self.audit(), 'pass')  # touching edges
        self.after['rects']['hint'][1] += 1
        self.assertEqual(self.audit(), 'conditional')
        self.after['observed']['enabled'] = 0
        self.assertEqual(self.audit(), 'fail')
        self.assertEqual(self.rows['enabled']['change'], 'current')

    def test_partial_or_mismatched(self):
        self.after['conditions']['dpi'] = 96
        self.assertEqual(self.audit(), 'insufficient')
        self.assertEqual(self.rows['edge']['change'], 'insufficient')
        self.after['conditions']['dpi'] = 144
        self.after['inferred'] = ['enter']
        del self.after['observed']['focus'], self.after['rects']['hint']
        self.after['observed']['changed'] = [0]
        self.assertEqual(self.audit(), 'insufficient')
        for key in ('enter', 'focus', 'cover', 'changed'):
            self.assertEqual(self.rows[key]['after']['status'], 'unknown')
        self.assertEqual(self.rows['enter']['after']['source'], 'inferred')
        self.assertEqual(self.rows['edge']['change'], 'fixed')
        self.after['observed']['enabled'] = True
        self.assertEqual(self.audit(), 'fail')

    def test_conditions_and_missing_build(self):
        for bad in [{}, {'window': []}, {'device': {'scale': None}}, {'size': [{}]}]:
            for side in ('before', 'after'):
                self.case[side]['conditions'] = bad
            self.assertEqual(self.audit(), 'insufficient')
        del self.case['after']
        self.assertEqual(self.audit(), 'insufficient')

    def test_required_visual_evidence(self):
        self.case['checks'][0]['require_image'] = True
        self.assertEqual(self.audit(), 'insufficient')
        self.assertEqual(self.rows['edge']['after']['status'], 'unknown')
        self.assertEqual(self.rows['edge']['before']['status'], 'fail')
        self.assertEqual(self.rows['enter']['change'], 'fixed')
        self.case['require_image'] = True
        self.assertEqual(self.audit(), 'insufficient')
        self.assertEqual(self.rows['enter']['change'], 'insufficient')

    def test_bad_inventory(self):
        self.after['inferred'] = ['focuss']
        self.audit(invalid=True)
        del self.after['inferred']
        checks = self.case['checks']
        checks.append(copy.deepcopy(checks[0]))
        self.audit(invalid=True)
        self.case['checks'] = []
        self.audit(invalid=True)

    def test_escaped_offline_png(self):
        png = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='
        (self.root / 'a.png').write_bytes(base64.b64decode(png))
        self.case['before']['rects']['cancel'] = [0, 0, 410, 10]
        self.after['image'] = '../a.png'
        dirty = '"><script>alert(1)</script>'
        self.doc.update(title=dirty, before_version=dirty)
        self.case.update(steps=dirty, fix=dirty)
        self.case['checks'][0]['impact'] = dirty
        self.assertEqual(self.audit(), 'pass')
        self.assertEqual(self.html.count('data:image/png;base64,' + png), 1)
        self.assertIn('class="mark"', self.html)
        self.assertNotIn('<script', self.html)
        self.assertIn('&lt;script&gt;', self.html)
        self.assertNotIn('src="http', self.html)
        self.assertIn("default-src 'none'", self.html)
