import json, subprocess, unittest
from pathlib import Path
from tempfile import TemporaryDirectory
SCRIPT=Path(__file__).parent/'templates/talen-media-report/scripts/delta.mjs'

class Delta(unittest.TestCase):
    def run_tool(self,*files):
        with TemporaryDirectory() as temp:
            inputs=[]
            for i,obj in enumerate(files):
                f=Path(temp)/(str(i)+'.json')
                f.write_text(json.dumps(obj))
                inputs.append(str(f))
            return subprocess.run(['node',str(SCRIPT)]+inputs,capture_output=True,text=True)

    def test_pair_by_id_and_preserve_gaps(self):
        key='7448118827402972455'
        old=[{'id':key,'likes':22,'plays':0},{'id':'12','likes':1}]
        new={'result':{'data':{'statistics_list':[{'aweme_id_str':'13','digg_count':20},
                     {'aweme_id':key,'digg_count':19,'play_count':11,'share_count':6}]}}}
        out=json.loads(self.run_tool(old,new).stdout)
        self.assertEqual(out['指标']['点赞'],{'可比数':1,'净变化':-3,'减少数':1})
        self.assertEqual(out['同批'][0]['变化'],{'播放':11,'分享':None,'点赞':-3})
        self.assertEqual(out['本期未返回'],['12'])
        self.assertEqual(out['首次出现'][0]['编号'],'13')

    def test_reject_bad_or_duplicate_identifiers(self):
        for data in [[{'id':7448118827402972455,'likes':2}],[{'id':'23','likes':0}]*2,
                     {'status':'failed','rows':[{'id':'3','likes':2}]}]:
            self.assertNotEqual(self.run_tool(data).returncode,0)

    def test_snapshot_is_not_a_delta(self):
        out=json.loads(self.run_tool([{'作品编号':'4','点赞数':'0'}]).stdout)
        self.assertEqual(out['作品'][0]['累计']['点赞'],0)
        self.assertNotIn('指标',out)
