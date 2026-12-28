"""Fourth-edition interaction and reasoning rules, using fictional fixtures only."""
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
            self.assertEqual(r['version'], 4)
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
