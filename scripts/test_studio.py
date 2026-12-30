import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree
import build
import workbench


class StudioTests(TestCase):
    def test_single_artwork(self):
        readme=(build.ROOT/'README.md').read_text()
        self.assertEqual(readme.count('<img '),1)
        self.assertEqual(readme.count('<source '),3)
        for file in build.OUT.glob('*.svg'):
            self.assertIn(file.name,readme)
            raw=file.read_text()
            self.assertNotIn('<script',raw)
            self.assertNotIn('data-act=',raw)
            self.assertIn('prefers-reduced-motion:no-preference',raw)
            self.assertLess(len(raw.encode()),55000)
            for _,name,*_ in build.PATCHES:
                self.assertIn(name,raw)
            parsed=ElementTree.fromstring(raw)
            self.assertIn(parsed.get('width'),['720','1100'])

    def test_workbench(self):
        for blocked in ['private','fork']:
            meta={'private':False,'fork':False,blocked:True}
            with patch.object(workbench,'get',return_value=meta), self.assertRaises(ValueError):
                workbench.collect()
        with self.assertRaises(ValueError):
            workbench.select([])

    def test_generated_views(self):
        rows=json.loads((build.ROOT/'activity.json').read_text())
        output=(build.ROOT/'docs/index.html').read_text()
        self.assertNotIn('<!-- ART -->',output)
        self.assertEqual(output.count('<template id='),4)
        for mobile in [True,False]:
            for dark in [True,False]:
                self.assertIn(build.Story(mobile,dark,True,rows).build(),output)
        for row in rows:
            self.assertIn(build.GITHUB+row['path'],output)
        for title,body,slug in build.PROJECTS:
            self.assertIn(build.ME+slug,output)
            self.assertIn(title,output)
