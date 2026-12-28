"""Fourth and fifth edition interaction and reasoning rules, using fictional fixtures only."""
from pathlib import Path
import json
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / 'mobbin-competitor-research'
sys.path.insert(0, str(SKILL / 'scripts'))
from evidence import validate
from layout import render


def sample(language=''):
    doc = SKILL / 'references' / ('report' + language + '.md')
    return json.loads(doc.read_text(encoding='utf-8').split('```json')[1].split('```')[0])


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.doc = sample()
        self.doc["version"] = 4  # Keep coverage of the legacy checks.
        self.f = self.doc['findings'][0]
        self.opt = self.f['options'][0]
        self.shots = self.doc['apps'][0]['shots']
        self.state = self.opt['interaction']

    def pair(self):
        self.doc['scope'] = '1 款产品 · 2 张图'
        self.shots.append(dict(self.shots[0], img='own-1-02'))
        self.f['refs'].append('own-1-02')
        self.opt.update(refs=self.f['refs'], relation='sequence')
        self.state.update(action='点击输入框', basis='示例录屏 00:05', feedback='出现光标')

    def test_examples(self):
        for language in ('', '.en'):
            r = sample(language)
            validate(r)
            self.assertEqual(r['version'], 5)
            app = r['apps'][0]['app']
            page = render(r, {'own-1-01': app+' 1'}, {'own-1-01': app}, lambda *_: '')
            self.assertEqual(page.count('<h2 '), 4)
            self.assertIn('How to tell' if language else '如何区分', page)
            self.assertIn(r['advice'][0]['stop'], page)
            self.assertNotIn('{tr(', page)

    def test_no_gesture_from_still(self):
        for key in ('action', 'basis', 'feedback'):
            self.state[key] = '未知'
            with self.assertRaisesRegex(SystemExit, '单图'):
                validate(self.doc)
            del self.state[key]

    def test_sequence(self):
        self.pair()
        validate(self.doc)
        for key in ('action', 'basis', 'feedback', 'available', 'recovery'):
            value = self.state.pop(key)
            with self.assertRaisesRegex(SystemExit, key):
                validate(self.doc)
            self.state[key] = value

    def test_placeholder_is_not_evidence(self):
        self.pair()
        for value in ('未核实', 'unknown', 'N/A'):
            self.state['basis'] = value
            with self.assertRaisesRegex(SystemExit, '操作依据'):
                validate(self.doc)

    def test_parallel(self):
        self.pair()
        del self.opt['relation']
        with self.assertRaisesRegex(SystemExit, '多图'):
            validate(self.doc)
        self.opt['relation'] = 'parallel'
        with self.assertRaisesRegex(SystemExit, '并列图'):
            validate(self.doc)
        for key in ('action', 'feedback', 'basis'):
            del self.state[key]
        validate(self.doc)

    def test_conflicting_versions(self):
        self.pair()
        self.doc['apps'].append(dict(self.doc['apps'][0], app='示例应用（旧版）', shots=[self.shots.pop()]))
        with self.assertRaisesRegex(SystemExit, '不同流程'):
            validate(self.doc)

    def test_separate_recordings(self):
        self.pair()
        self.shots[-1]['example'] = '另一条录屏'
        with self.assertRaisesRegex(SystemExit, '独立示例'):
            validate(self.doc)

    def test_skipped_frame(self):
        self.pair()
        self.doc['scope'] = '1 款产品 · 3 张图'
        self.shots.insert(1, dict(self.shots[0], img='extra'))
        with self.assertRaisesRegex(SystemExit, '相邻'):
            validate(self.doc)

    def test_rationale(self):
        for field in ('alternative', 'check'):
            old = self.opt.pop(field)
            with self.assertRaisesRegex(SystemExit, field):
                validate(self.doc)
            self.opt[field] = old
        self.opt['alternative'] = self.opt['why'] + '！'
        with self.assertRaisesRegex(SystemExit, '重复'):
            validate(self.doc)

    def test_untested_advice(self):
        a = self.doc['advice'][0]
        a['refs'] = ['other']
        with self.assertRaisesRegex(SystemExit, '分析'):
            validate(self.doc)
        del a['stop']
        with self.assertRaisesRegex(SystemExit, 'stop'):
            validate(self.doc)

    def test_scope_en(self):
        doc = sample('.en')
        doc['scope'] = '2 products, 1 screen'
        with self.assertRaisesRegex(SystemExit, 'Scope'):
            validate(doc)


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.r = sample()
        self.f = self.r['findings'][0]
        self.o = self.f['options'][0]
        self.a = self.r['advice'][0]

    def pair(self):
        self.r['scope'] = '1 款产品 · 2 张图'
        app = self.r['apps'][0]
        app['shots'].append(dict(app['shots'][0],img='own-1-02'))
        self.f['refs'].append('own-1-02')
        self.o.update(refs=self.f['refs'], relation='sequence')
        self.o['interaction'].update(action='点原词',basis='录屏 A 00:04',feedback='光标可见')
        p = dict(id='own-1',platform='iOS',session='录屏 A',build='未核实',account='free')
        event = dict(kind='recording',locator='录屏 A 00:04',action='点原词')
        event['from'] = 'own-1-01'
        return {'own-1-01':(p,1,{}),'own-1-02':(p,2,{'event':event})}

    def test_bilingual_detail(self):
        for lang in ('', '.en'):
            r = sample(lang)
            o = r['findings'][0]['options'][0]
            html = render(r, {'own-1-01':'App 1'}, {'own-1-01':'App'}, lambda *_: '')
            self.assertIn('href="#q0-o1"',html)
            for k in ('expected','counter','cost'):
                self.assertIn(o[k],html)
            self.assertIn('Supports alternative' if lang else '支持另一解释',html)

    def test_verified_pair(self):
        manifest = self.pair()
        validate(self.r,manifest)
        for k in ('platform','build','account','session'):
            with self.subTest(k=k),self.assertRaisesRegex(SystemExit,k):
                manifest['own-1-02'][2][k]='other'
                validate(self.r,manifest)
            del manifest['own-1-02'][2][k]

    def test_caption_platform_mismatch(self):
        manifest = self.pair()
        shots = self.r['apps'][0]['shots']
        shots[0]['step'] = 'iOS 旧版，游客'
        shots[1]['step'] = 'Android 新版，登录后'
        with self.assertRaisesRegex(SystemExit, '平台'):
            validate(self.r, manifest)
        shots[1]['step'] = '查看 Android 下载说明'
        validate(self.r, manifest)

    def test_action_log(self):
        manifest = self.pair()
        ev = manifest['own-1-02'][2]['event']
        for k in ('kind','action','from','locator'):
            value = ev.pop(k)
            with self.assertRaises(SystemExit):
                validate(self.r,manifest)
            ev[k] = value
        ev['locator'] = self.o['interaction']['basis'] = '根据文件名猜测 00:04'
        with self.assertRaisesRegex(SystemExit,'推测'):
            validate(self.r,manifest)

    def test_multi_action(self):
        manifest = self.pair()
        self.o['interaction']['action'] = manifest['own-1-02'][2]['event']['action'] = '点击搜索再点返回'
        with self.assertRaisesRegex(SystemExit,'一次操作'):
            validate(self.r,manifest)

    def test_bad_still(self):
        for phrase in ('点击原词后自动弹出键盘','Tapping the field opens a keyboard.'):
            self.o['detail']=phrase
            with self.assertRaisesRegex(SystemExit,'静态'):
                validate(self.r)

    def test_unsupported_lift(self):
        for phrase in ('付费率提高 30%', 'Conversion increased by 40%'):
            self.o['why']=phrase
            with self.assertRaisesRegex(SystemExit,'效果数字'):
                validate(self.r)

    def test_two_predictions(self):
        self.o['counter']=self.o['expected']+'!'
        with self.assertRaisesRegex(SystemExit,'预期'):
            validate(self.r)

    def test_generic_reason(self):
        self.o['why']='提升用户体验'
        with self.assertRaisesRegex(SystemExit,'具体分析'):
            validate(self.r)

    def test_wrong_option(self):
        self.a['supports']=['missing']
        with self.assertRaisesRegex(SystemExit,'supports'):
            validate(self.r)
        self.pair()
        self.o.pop('relation')
        self.o['refs']=['own-1-01']
        self.o['interaction']={k:v for k,v in self.o['interaction'].items() if k in ('context','recovery','available')}
        self.f['options'].append(dict(self.o,id='other',refs=['own-1-02']))
        self.a['supports']=['other']
        with self.assertRaisesRegex(SystemExit,'不匹配'):
            validate(self.r)
