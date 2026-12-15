"""Offline checks for account and cross-platform reports."""
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parent / 'templates'


class Reports(unittest.TestCase):
    def report(self, script, *sources, success=True):
        name = 'account-benchmark' if script == 'benchmark' else 'global-video'
        path = ROOT / ('talen-' + name) / 'scripts' / (script + '.mjs')
        with TemporaryDirectory() as folder:
            args = []
            for i, src in enumerate(sources):
                if src is None:
                    args.append('-')
                    continue
                p = Path(folder) / ('input%d.json' % i)
                p.write_text(json.dumps(src), encoding='utf8')
                args.append(str(p))
            r = subprocess.run(['node', str(path)] + args, capture_output=True,
                               encoding='utf8', timeout=10)
        if success:
            self.assertEqual(r.returncode, 0, r.stderr)
            return json.loads(r.stdout)
        self.assertNotEqual(r.returncode, 0)

    def test_douyin_ids_days_and_baseline(self):
        rows = [dict(作品编号=str(i), 作者='A', 点赞数=i, 评论数=1, 分享数=1,
                     发布时间='2026-12-%02d' % i) for i in (5, 1, 3)]
        data = self.report('benchmark', {'rows': rows + rows[1:2], 'platform': '抖音'},
                           [{'点赞数': 0}, {'点赞数': 3}, {'点赞数': 0}])
        self.assertEqual(data[0]['发布日间隔中位天数'], 2)
        self.assertEqual(data[0]['中位数'], 5)
        self.assertEqual(data[0]['去重数'], 1)
        self.assertEqual(data[0]['作品'][0]['相对倍数'], 1.4)
        self.assertEqual(data[1]['中位数'], 0)
        self.assertIsNone(data[1]['作品'][0]['相对倍数'])

    def test_partial_and_invalid_dates(self):
        data = self.report('benchmark', [{'发布时间': '2026-12-01T22:00:00Z', '点赞数': '1,234'},
                                         {'发布时间': '2026-02-30', '点赞数': ''}])[0]
        self.assertEqual(data['首日'], '2026-12-02')
        self.assertEqual(data['有效样本数'], 1)
        self.assertIsNone(data['作品'][0]['相对倍数'])
        self.report('benchmark', [{'作者': 'A'}, {'作者': 'B'}], success=False)

    def test_platform_isolation(self):
        post = {'标题': 'Budget review', '播放量': '1,000', '视频编号': '001'}
        data = self.report('topics', {'platform':'TikTok', 'rows':[post, post]},
                           [{'标题':'实测', '播放数':0}, {'标题':'开箱', '播放量':None}])
        self.assertEqual(data['TikTok']['重复'], 1)
        self.assertEqual(data['YouTube']['有播放数据'], 1)
        self.assertEqual(data['YouTube']['作品'][0]['播放'], 0)
        self.assertEqual(data['标题角度'][0]['TikTok']['命中数'], 1)
        self.assertEqual(data['标题角度'][0]['YouTube']['命中数'], 1)
        self.assertIsNone(self.report('topics', None, [post])['TikTok'])
        self.report('topics', {'platform':'YouTube', 'rows': [post]}, None, success=False)
        self.report('topics', [{'无标题': 4}], None, success=False)
