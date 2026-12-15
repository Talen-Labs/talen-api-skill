"""Offline examples. No customer data or network access."""
import json
import subprocess
from pathlib import Path
import tempfile
import unittest


class LookupReports(unittest.TestCase):
    def run_cli(self, kind, inputs, *opts):
        script = 'keywords' if kind == 'xhs-keywords' else 'benchmark'
        path = Path(__file__).parent / 'templates' / ('talen-' + kind) / 'scripts' / (script + '.mjs')
        with tempfile.TemporaryDirectory() as folder:
            files = []
            for n, data in enumerate(inputs):
                f = Path(folder) / f'{n}.json'
                f.write_text(json.dumps(data), encoding='utf8')
                files.append(str(f))
            return json.loads(subprocess.run(
                ['node', str(path), *opts, *files], capture_output=True, check=True).stdout)

    def test_keywords(self):
        data = self.run_cli('xhs-keywords', [
            {'rows': [{'联想词': '咖啡豆怎么选'}, {'联想词': '居家咖啡'}]},
            {'rows': [{'关键词': ' 咖啡豆怎么选 ', '搜索指数': 0, '笔记数': '1,000'}]},
            ['居家咖啡', '咖啡豆价格']])
        self.assertEqual(data['去重后'], 3)
        self.assertEqual(data['待查指数'], ['居家咖啡', '咖啡豆价格'])
        first = data['词表'][0]
        self.assertIn('比较选购', first['意图初判'])
        self.assertEqual(first['测量'][0]['搜索指数'], 0)
        self.assertEqual(first['测量'][0]['笔记数'], 1000)
        self.assertEqual(first['来源'], [[1, 1], [2, 1]])

    def test_channels(self):
        data = self.run_cli('channels-research', [
            {'data': {'items': [
                {'export_id': '101', 'nickname': '店', 'username': 'a', 'like_count': '1,000'},
                {'export_id': '102', 'nickname': '店', 'username': 'b'},
                {'export_id': '103', 'username': 'a', 'like_count': 0}]}},
            [{'作品ID': '101', '点赞数': 2000}, {'作品ID': '104', '点赞数': None}]
        ], '1000')
        self.assertEqual(data['重复'], 1)
        self.assertEqual(data['缺赞数'], 2)
        self.assertEqual(data['筛选后'], 1)
        self.assertEqual(data['全样本作者统计'][0]['点赞中位数'], 500)
        self.assertIsNone(data['全样本作者统计'][1]['点赞中位数'])

    def test_search_then_detail(self):
        row = {"source":{"title":"店名"},"title":'看<em class="highlight">美食</em>',"exportId":"export/x"}
        data = self.run_cli("channels-research",[{"result":{"items":[row,row]}}],"all")
        self.assertEqual(data["重复"],1)
        self.assertEqual(data["作品"][0]["作者"],"店名")
        self.assertEqual(data["作品"][0]["标题"],"看美食")
        self.assertIsNone(data["作品"][0]["点赞数"])
        detail = {"result":{"id":"123","username":"a","nickname":"店名","like_count":19,"media":{"url_token":"hidden"}}}
        result = self.run_cli("channels-research",[detail],"all")
        self.assertEqual(result["全样本作者统计"][0]["点赞中位数"],19)
        self.assertNotIn("hidden",str(result))

    def test_incomplete(self):
        with self.assertRaises(subprocess.CalledProcessError):
            self.run_cli('channels-research', [{'status': 'running'}], 'all')
        with self.assertRaises(subprocess.CalledProcessError):
            self.run_cli('xhs-keywords', [{'status': 'running'}])
