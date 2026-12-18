import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

import soskills


class VisualPolish(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.skill = root / 'visual-polish'
        soskills.manage('install', self.skill.name, root)

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, '-IB', self.skill / 'scripts/contrast.py', *args],
            cwd=self.skill.parent, capture_output=True, text=True, timeout=10,
        )

    def test_examples_from_installed_guides(self):
        for lang in ('en', 'zh'):
            doc = json.loads((self.skill / 'docs' / (lang + '.json')).read_bytes())
            for key in ('example', 'commands'):
                args = shlex.split(doc[key])
                self.assertEqual(args[:2], ['python3', '$skill/scripts/contrast.py'])
                result = self.cli(*args[2:])
                self.assertEqual(result.returncode, 0, result.stderr)
                if key == 'example':
                    self.assertIn('4.47809:1 (< 4.5:1)', result.stdout)
                    self.assertIn('5.74184:1 (>= 4.5:1)', result.stdout)
                else:
                    self.assertIn('21.00000:1 (>= 7:1)', result.stdout)
        self.assertEqual(soskills.state(self.skill), 'installed')

    def test_no_rounding_and_symmetry(self):
        result = self.cli('#785afc', '#ffffff', '--after', '#FFFFFF', '#785AFC')
        self.assertEqual(result.stdout.count('4.49993:1 (< 4.5:1)'), 2)
        self.assertIn('1.00000:1 (< 3:1)', self.cli('#aaaaaa', '#AAAAAA', '--minimum', '3').stdout)

    def test_invalid_arguments(self):
        for args in [('#fff',), ('#112233FF',), ('#zzzzzz',), ('#ffffff', '--minimum', 'nan'),
                     ('#ffffff', '--after', '#111111')]:
            result = self.cli('#000000', *args)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
