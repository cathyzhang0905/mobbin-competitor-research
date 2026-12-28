"""检查各项目的安装位置、上传包和没有 ffmpeg 时的报告生成。"""
from base64 import b64decode
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import importlib.util
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from install import NAME, SOURCE, FILES, PATHS, install

PACKAGE = ROOT / 'downloads' / (NAME + '.zip')


class PortabilityTests(unittest.TestCase):
    def test_project_install(self):
        for tool, path in PATHS.items():
            with self.subTest(tool=tool), TemporaryDirectory() as tmp:
                project = Path(tmp).resolve()
                dest = install(tool, project)
                self.assertEqual(dest, project / path / NAME)
                self.assertEqual(install(tool, project), dest)
                actual = {f.relative_to(dest).as_posix() for f in dest.rglob('*') if f.is_file()}
                self.assertEqual(actual, set(FILES))
                for f in FILES:
                    self.assertEqual((dest / f).read_bytes(), (SOURCE / f).read_bytes())

    def test_keep_existing_edits(self):
        with TemporaryDirectory() as tmp:
            page = install('cursor', tmp) / 'SKILL.md'
            page.write_bytes(b'local')
            with self.assertRaises(FileExistsError):
                install('cursor', tmp)
            self.assertEqual(page.read_bytes(), b'local')

    def test_no_symlink(self):
        with TemporaryDirectory() as tmp, TemporaryDirectory() as other:
            try:
                (Path(tmp) / '.cursor').symlink_to(other, target_is_directory=True)
            except OSError:
                self.skipTest('没有创建符号链接的权限')
            with self.assertRaises(ValueError):
                install('cursor', tmp)
            self.assertFalse(list(Path(other).iterdir()))

    def test_upload_matches_source(self):
        with ZipFile(PACKAGE) as archive:
            self.assertCountEqual(archive.namelist(), [NAME + '/' + f for f in FILES])
            for f in FILES:
                self.assertEqual(archive.read(NAME + '/' + f), (SOURCE / f).read_bytes())

    @unittest.skipUnless(importlib.util.find_spec('PIL'), '需要 Pillow')
    def test_pillow_without_ffmpeg(self):
        from PIL import Image
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with ZipFile(PACKAGE) as archive:
                archive.extractall(root)
            skill = root / NAME
            src = root / '素材' / '示例应用'
            src.mkdir(parents=True)
            Image.new('RGB', (96, 160), 'red').save(src / '01.png')
            dest = root / '报告'

            def run(command, *args):
                subprocess.run([sys.executable, str(skill / 'scripts/report.py'), command,
                                str(dest), *args], env={**os.environ, 'PATH': ''},
                               check=True, stdout=subprocess.PIPE)

            run('add', str(src.parent))
            run('fetch')
            schema = (skill / 'references/report.md').read_text(encoding='utf-8')
            report = json.loads(schema.split('```json')[1].split('```')[0])
            report['apps'][0]['shots'][0]['mask'] = [[0, 0, 50, 100]]
            (dest / 'report.json').write_text(json.dumps(report), encoding='utf-8')
            run('build', '--deep')
            html = (dest / 'index.html').read_text(encoding='utf-8')
            self.assertEqual(html.count('<h2 '), 4)
            self.assertNotIn(str(root), html)
            images = re.findall(r'data:image/jpeg;base64,([a-zA-Z0-9+/=]+)', html)
            self.assertTrue(images)
            for data in images:
                with Image.open(BytesIO(b64decode(data))) as image:
                    self.assertTrue(all(abs(v - 128) < 4 for v in image.getpixel((16, 80))))
                    self.assertGreater(image.getpixel((80, 80))[0], 245)
                    self.assertLess(image.getpixel((80, 80))[1], 10)
