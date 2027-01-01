"""Verify the built Pages artifact, including every route the client can request."""
import json
from pathlib import Path
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT/'build/pages/Diorama'


class GalleryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenes = json.loads((PUBLIC/'scenes.json').read_text(encoding='utf8'))

    def test_catalog(self):
        source = json.loads((ROOT/'viewer/catalog.json').read_text(encoding='utf8'))
        self.assertCountEqual([s['id'] for s in source], [s['id'] for s in self.scenes])
        self.assertTrue(all(s['name'] and s['group'] for s in self.scenes))

    def test_public_files(self):
        # Reject missing camera variants, orphaned art, and any studio or build files.
        expected = {'index.html', 'style.css', 'gallery.js', 'painting.js', 'mark.svg', 'scenes.json'}
        for scene in self.scenes:
            site = scene['id']
            expected.add(f'thumbs/{site}.webp')
            for camera in ('', 'wide/'):
                base = f'art/{site}/{camera}'
                expected.add(base+'depth.bin')
                if scene['city'] and camera:
                    continue
                for light in ('dawn', 'day', 'evening', 'dusk', 'night'):
                    expected.add(base+light+'.avif')
                    if scene.get('canopy'):
                        expected.add(base+light+'.webp')
        self.assertSetEqual(expected, {p.relative_to(PUBLIC).as_posix()
                                       for p in PUBLIC.rglob('*') if p.is_file()})

    def test_image_headers(self):
        for path in PUBLIC.rglob('*'):
            if path.suffix not in ('.webp', '.avif'):
                continue
            with path.open('rb') as file:
                head = file.read(12)
            if path.suffix == '.webp':
                self.assertEqual(head[:4]+head[8:], b'RIFFWEBP', path)
                self.assertEqual(struct.unpack_from('<I', head, 4)[0]+8, path.stat().st_size, path)
            else:
                self.assertEqual(head[4:], b'ftypavif', path)
