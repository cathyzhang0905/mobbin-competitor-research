"""在临时目录中验证最小示例、证据校验和原子写入。无需账号或真实截图。"""
from pathlib import Path
from tempfile import TemporaryDirectory
from copy import deepcopy
import json
import sys
import unittest
import subprocess
import shutil

SKILL=Path(__file__).resolve().parents[1]/'mobbin-competitor-research'
sys.path.insert(0,str(SKILL/'scripts'))
from evidence import validate


def sample():
    return json.loads((SKILL/'references/report.md').read_text(encoding='utf-8').split('```json')[1].split('```')[0])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.doc=sample()
        self.doc['version']=3  # 旧版顺序规则，第四版单独测试
        self.f=self.doc['findings'][0]
        self.opt=self.f['options'][0]
        self.shots=self.doc['apps'][0]['shots']
        self.shots.append(dict(self.shots[0],img='own-1-02'))
        self.opt.update(refs=['own-1-01','own-1-02'],relation='sequence')

    def test_sequence(self):
        validate(self.doc)

    def test_reverse(self):
        self.opt['refs'].reverse()
        with self.assertRaisesRegex(SystemExit,'原图顺序'):validate(self.doc)

    def test_other_version(self):
        self.doc['apps'].append(dict(self.doc['apps'][0],app='示例应用（旧版）',shots=[self.shots.pop()]))
        with self.assertRaisesRegex(SystemExit,'不同流程'):validate(self.doc)

    def test_separate_examples(self):
        self.shots[1]['example']='独立演示'
        with self.assertRaisesRegex(SystemExit,'独立示例'):validate(self.doc)

    def test_interrupted_group(self):
        self.shots[0]['example']='演示甲'
        self.shots.append(dict(self.shots[0],img='own-1-03'))
        with self.assertRaisesRegex(SystemExit,'隔开'):validate(self.doc)

    def test_wrong_crop(self):
        self.opt['previews']=[dict(caption='示意',img='own-1-01',box=[10,12,100,22])]
        with self.assertRaisesRegex(SystemExit,'范围超出'):validate(self.doc)

    def test_foreign_preview(self):
        self.opt['previews']=[dict(caption='示意',img='own-2-01')]
        with self.assertRaisesRegex(SystemExit,'没有在本项引用'):validate(self.doc)

    def test_foreign_node(self):
        self.f['node']=dict(title='入口',text='对照',stage=1,refs=['own-1-02'])
        with self.assertRaisesRegex(SystemExit,'不能借用'):validate(self.doc)

    def test_node_count(self):
        self.f['node']=dict(title='入口',text='2 家支持',stage=1,refs=self.f['refs'])
        with self.assertRaisesRegex(SystemExit,'支持产品数'):validate(self.doc)

    def test_denominator(self):
        self.f['node']=dict(title='入口',text='10 家中有 1 家支持',stage=1,refs=self.f['refs'])
        with self.assertRaisesRegex(SystemExit,'比较范围'):validate(self.doc)

    def test_scope(self):
        for value,reason in [('3 款产品','产品数'),('1 款产品 · 3 张图','图片数')]:
            self.doc['scope']=value
            with self.assertRaisesRegex(SystemExit,reason):validate(self.doc)

    def test_duplicate_row(self):
        row=dict(cells=['甲','可见'],sources=[['原图','#own-1-01']])
        self.doc['panels']=[dict(title='比较',rows=[row,deepcopy(row)])]
        with self.assertRaisesRegex(SystemExit,'同名样本'):validate(self.doc)

    def test_single_frame(self):
        self.opt['refs'].pop()
        with self.assertRaisesRegex(SystemExit,'至少需要两张图'):validate(self.doc)

    @unittest.skipUnless(shutil.which('ffmpeg'),'此项需 ffmpeg 生成无内容的测试帧')
    def test_local_import(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            src=root/'素材'/'示例应用'
            src.mkdir(parents=True)
            subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','color=white:size=80x160','-frames:v','1',str(src/'01.png')],check=True)
            out=root/'报告'
            def run(cmd,*args,ok=True):
                result=subprocess.run([sys.executable,str(SKILL/'scripts/report.py'),cmd,str(out),*args],capture_output=True,text=True)
                self.assertEqual(result.returncode==0,ok,result.stderr)
                return result.stderr
            run('add',str(src.parent))
            run('fetch')
            report=sample()
            def write():
                (out/'report.json').write_text(json.dumps(report),encoding='utf-8')
            write()
            run('build','--deep')
            page=out/'index.html'
            saved=page.read_text(encoding='utf-8')
            self.assertEqual(saved.count('<h2 '),4)
            self.assertIn('data:image/jpeg;base64,',saved)
            self.assertNotIn(str(root),saved)
            report['findings'][0]['t']='10 家中有 1 家支持'
            write()
            self.assertIn('分母',run('build','--deep',ok=False))
            self.assertEqual(page.read_text(encoding='utf-8'),saved)


if __name__=='__main__':
    unittest.main()
