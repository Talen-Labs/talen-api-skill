"""Offline checks for the public Agent bundle. No paid calls or outbound requests."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

from build_site import build_site

HERE = Path(__file__).resolve().parent
BASELINE = HERE / 'agent'
REPO = HERE.parent


class SiteTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def test_legacy_layout_and_no_extra_files(self):
        target = self.tmp / 'output'
        build_site(BASELINE, REPO, target)
        with ZipFile(target / 'talen-agent.zip') as new:
            self.assertSetEqual(set(new.namelist()), {'接入说明.md', 'codex.toml', 'workbuddy.json',
                                    'talen-social-tools/cli.mjs', 'talen-social-tools/SKILL.md'})
            self.assertIsNone(new.testzip())
            for config in ('codex.toml', 'workbuddy.json'):
                self.assertEqual((BASELINE/'connect'/config).read_bytes(), new.read(config))
            for name in ('SKILL.md', 'cli.mjs'):
                self.assertEqual(new.read('talen-social-tools/' + name), (target / name).read_bytes())
            self.assertEqual(new.read('接入说明.md'), (target / 'connect/接入说明.md').read_bytes())
        self.assertEqual((REPO / 'scripts/cli.mjs').read_bytes(), (target / 'cli.mjs').read_bytes())
        subprocess.run(['node', '--check', str(target/'cli.mjs')], check=True)
        docs = (target / 'SKILL.md').read_text()
        self.assertIn('name: talen-social-tools\n', docs)
        self.assertNotIn('](references/', docs)
        self.assertNotIn('scripts/cli.mjs', docs)
        self.assertNotIn('小红书、微博和 YouTube 的作品评论支持', docs)
        for phrase in ('site-preview', 'site-run', 'site-status', 'langnaqi', '1000', '/plans', '/mcp', 'TALEN_API_KEY'):
            self.assertIn(phrase, docs)
        self.assertFalse((target / 'index.html').exists())

    def test_follows_core_and_shared_docs(self):
        fixture = self.tmp / 'fixture'
        for name in ('scripts/cli.mjs', 'SKILL.md', 'references/billing.md', 'references/website.md'):
            (fixture / name).parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(REPO / name, fixture / name)
        previous = None
        for i in range(2):
            for rel in ('scripts/cli.mjs', 'SKILL.md', 'references/billing.md', 'references/website.md'):
                with (fixture / rel).open('a') as f:
                    f.write(f'\n// probe {rel} {i}\n')
            for name in ('first', 'second'):
                out = self.tmp / (name + str(i))
                build_site(BASELINE, fixture, out)
                bundle = (out / 'talen-agent.zip').read_bytes()
                signature = hashlib.sha256(bundle).hexdigest()
                if name == 'first':
                    self.assertNotEqual(signature, previous)
                    previous = signature
                else:
                    self.assertEqual(signature, previous)
                with ZipFile(out / 'talen-agent.zip') as z:
                    self.assertIn(f'probe scripts/cli.mjs {i}', z.read('talen-social-tools/cli.mjs').decode())
                    docs = z.read('talen-social-tools/SKILL.md').decode()
                    self.assertIn(f'probe references/billing.md {i}', z.read('接入说明.md').decode())
                    for rel in ('SKILL.md', 'references/website.md', 'references/billing.md'):
                        self.assertIn(f'probe {rel} {i}', docs)

    def test_refuses_changed_public_template_or_overwrite(self):
        public = self.tmp / 'agent'
        shutil.copytree(BASELINE, public)
        with (public / 'connect/codex.toml').open('a') as f:
            f.write('# unexpected personal change\n')
        with self.assertRaises(ValueError):
            build_site(public, REPO, self.tmp / 'out')
        with self.assertRaises(ValueError):
            build_site(public, REPO, public)
        self.assertFalse((self.tmp / 'out').exists())


if __name__ == '__main__':
    unittest.main()
