import json
from pathlib import Path
import subprocess
import tempfile
import unittest


class LiveScout(unittest.TestCase):
    def run_report(self, filters, rows):
        script = Path(__file__).parent / 'templates/talen-live-scout/scripts/scout.mjs'
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder) / 'sample.json'
            data.write_text(json.dumps({'result': {'data': {
                'distributor_info_list': [{'distributor_data_info': r} for r in rows]}}}))
            return json.loads(subprocess.run(['node', script, json.dumps(filters), data],
                                             capture_output=True, check=True).stdout)

    def test_filters_and_visibility(self):
        a = {'distributor_id': '001', 'distributor_name': '同名', 'fans_num': '10,000',
             'avg_live_viewer_num': 5, 'hidden': 'never_export'}
        report = self.run_report({'minFans': 10000, 'maxFans': 20000}, [
            a, a, dict(a, distributor_id='002', fans_num=20000, avg_live_viewer_num=7),
            dict(a, distributor_id='003', fans_num=None), dict(a, distributor_id='004', fans_num=0),
            dict(a, distributor_id=None)])
        self.assertEqual([r['distributor_id'] for r in report['入选']], ['002', '001'])
        self.assertNotIn('never_export', str(report))
        self.assertEqual(report['重复'], 1)
        self.assertEqual(report['不符合'], 1)
        self.assertEqual(len(report['待核对']), 2)

    def test_bounds(self):
        with self.assertRaises(subprocess.CalledProcessError):
            self.run_report({'minFans': 20, 'maxFans': 19}, [])
        report = self.run_report({'minDays': 0}, [{'red_id': 'b', 'live_day_cnt': 0}])
        self.assertEqual(report['入选'][0]['live_day_cnt'], 0)
