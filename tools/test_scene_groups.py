import json
import unittest

import scene_groups as groups


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.items = [{'id': 'house', 'collection': 'Houses'},
                      {'id': 'wind'}, {'id': 'wave'},
                      {'id': 'oulu', 'collection': 'Cities'}]

    def test_new_tab_and_return(self):
        original = groups.generate(self.items)
        code, titles = groups.assign(self.items, ['wave'], 'Tidal Coast')
        self.assertIn('Scene.WAVE -> SceneGroup.TidalCoast', code)
        self.assertIn('name="scenes_tidal_coast">Tidal Coast', titles)
        self.assertEqual(original, groups.assign(self.items, ['wave'], 'Energy'))

    def test_keep_camera_formats_and_existing_tabs(self):
        for subject, name in [('oulu', 'Coast'), ('wave', 'Cities'),
                              ('house', 'Islands'), ('missing', 'Forest'),
                              ('wind', 'bad/name'), ('wind', 'Hou Ses')]:
            with self.subTest(subject=subject, name=name), self.assertRaises(ValueError):
                groups.assign([dict(i) for i in self.items], [subject], name)

    def test_fictional_city_rig_keeps_a_separate_gallery(self):
        self.items.append({'id': 'example', 'collection': 'Cities', 'gallery': 'Gardens',
                           'description': 'Dunes · Track $1'})
        code, titles = groups.generate(self.items)
        self.assertIn('Scene.EXAMPLE -> SceneGroup.Gardens', code)
        self.assertIn(r'Scene.EXAMPLE -> "Dunes · Track \$1"', code)
        self.assertIn('name="scenes_gardens">Gardens', titles)
        with self.assertRaises(ValueError):
            groups.assign(self.items, ['example'], 'Energy')

    def test_catalog_and_android_agree(self):
        items = json.loads(groups.CATALOG.read_text(encoding='utf8'))
        self.assertEqual(groups.generate(items), tuple(
            path.read_text(encoding='utf8') for path in [groups.CODE, groups.TITLES]))
