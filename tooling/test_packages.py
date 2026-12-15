"""Exercise the actual customer packages. No API, credentials or network required."""
import subprocess
import unittest
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import build_site
import build_skills

ROOT = Path(__file__).resolve().parents[1]

class Packages(unittest.TestCase):
    def test_same_core_and_no_local_settings(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            build_skills.build(out)
            build_site.build_site(ROOT/'tooling/agent', ROOT, out/'site')
            core = (ROOT/'scripts/cli.mjs').read_bytes()
            self.assertEqual((out/'site/cli.mjs').read_bytes(), core)
            self.assertEqual({p.stem for p in out.glob('*.zip')}, set(build_skills.EXTRAS))
            self.assertEqual({p.name for p in build_skills.TEMPLATES.iterdir() if p.is_dir()},set(build_skills.EXTRAS))
            self.assertEqual((ROOT/'references/billing.md').read_bytes(),
                             build_skills.public_file(ROOT/'references/billing.md'))
            for slug in build_skills.EXTRAS:
                with ZipFile(out/(slug+'.zip')) as pkg:
                    self.assertEqual(pkg.read(slug+'/scripts/cli.mjs'), core)
                    self.assertEqual(pkg.read(slug+'/references/billing.md'), (ROOT/'references/billing.md').read_bytes())
                    for entry in pkg.namelist():
                        self.assertTrue(entry.startswith(slug+'/'))
                        self.assertNotIn('..',Path(entry).parts)
                        self.assertTrue(entry.endswith(('.md','.mjs','.py','/LICENSE')))
                    if slug=='talenlabs':
                        self.assertEqual(pkg.read(slug+'/SKILL.md').split(b'\n---\n',1)[1],
                                         (ROOT/'SKILL.md').read_bytes().split(b'\n---\n',1)[1])
                    pkg.extractall(out)
                    for script in (out/slug/'scripts').glob('*.mjs'):
                        subprocess.run(['node','--check',str(script)],check=True)
                    for script in (out/slug/'scripts').glob('*.py'):
                        compile(script.read_bytes(),str(script),'exec')
            with ZipFile(out/'site/talen-agent.zip') as pkg:
                self.assertEqual(pkg.read('talen-social-tools/cli.mjs'), core)
