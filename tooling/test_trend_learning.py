"""No network or customer data required."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent / 'templates'
DIGEST = TEMPLATES / 'talen-hot-digest/scripts/digest.mjs'
TIMELINE = TEMPLATES / 'talen-bili-learning/scripts/timeline.mjs'


class StudyAndTrendTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = Path(directory.name)

    def save(self, name, content):
        if not isinstance(content, str):
            content = json.dumps(content, ensure_ascii=False)
        (self.cwd / name).write_text(content, encoding='utf8')

    def invoke(self, script, *args, ok=True):
        run = subprocess.run(['node', script, *args], cwd=self.cwd, capture_output=True, text=True)
        self.assertEqual(run.returncode == 0, ok, run.stderr)
        return run.stdout

    def test_overlap_preserves_rank_and_missing_values(self):
        self.save('one.json', {'result': {'data': {'word_list': [
            {'word': '#咖啡#', 'hot_value': 0, 'rank': 4},
            {'word': '茶|饮', 'hot_value': 8}]}}})
        self.save('two.json', {'result': {'data': {'trending': {'list': [
            {'keyword': '咖啡', 'heat_score': 30}]}}}})
        self.save('three.json', {'rows': [{'话题': '咖啡', '排名': '8'}]})
        md = self.invoke(DIGEST, 'douyin=one.json', 'bili=two.json', 'weibo=three.json')
        self.assertIn('咖啡（抖音 名次 4、B站 第1条、微博 名次 8）', md)
        self.assertIn('| #咖啡# | 0 |', md)
        self.assertIn('| 咖啡 | 未提供 |', md)
        self.assertIn(r'茶\|饮', md)

    def test_failed_and_empty_sources(self):
        self.save('empty.json', {'rows': []})
        self.save('failed.json', {'success': False, 'rows': ['不应出现']})
        for name in ['empty.json','failed.json']:
            self.assertEqual(self.invoke(DIGEST, 'weibo='+name, ok=False), '')

    def test_part_links_and_srt(self):
        sample='1\r\n00:00:04,100 --> 00:00:05,500\r\n开场\r\n\r\n2\r\n00:03:42,000 --> 00:03:44,000\r\n训练'
        self.save('receipt.json', {'result': {'srt': sample, 'text': '全文'}})
        url='https://www.bilibili.com/video/BV1Bz1Yz9EgC/?p=2'
        md=self.invoke(TIMELINE, 'receipt.json',url+'&tracking=private')
        self.assertIn(url+'&t=4)',md)
        self.assertIn(url+'&t=222)',md)
        self.assertNotIn('tracking',md)
        self.assertEqual(md.count('## '),2)
        self.assertEqual(self.invoke(TIMELINE, 'receipt.json','https://invalid.example/video/BV1Bz1Yz9EgC/',ok=False),'')

    def test_vtt_and_plain_text(self):
        self.save('lecture.vtt','WEBVTT\n\n03:02.200 --> 04:05.700\n课程')
        self.assertIn('00:03:02',self.invoke(TIMELINE, 'lecture.vtt'))
        self.save('lesson.txt','标题\n内容')
        md=self.invoke(TIMELINE, 'lesson.txt')
        self.assertIn('第 2 段',md)
        self.assertNotIn('&t=',md)
        self.save('invalid.srt','00:00:03,000 --> 00:00:02,000\n倒序')
        self.assertEqual(self.invoke(TIMELINE,'invalid.srt',ok=False),'')


if __name__ == '__main__':
    unittest.main()
