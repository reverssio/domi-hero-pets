from pathlib import Path
import tempfile
import unittest
import zlib

import filmstrip
import rgba


class StripTests(unittest.TestCase):
    def test_reuse_stays_in_order(self):
        with tempfile.TemporaryDirectory() as folder:
            pet = Path(folder)
            (pet / 'pack').mkdir()
            a, b = bytes.fromhex('ffa500ff'), bytes.fromhex('04becdff')
            (pet / 'pack' / 'idle.png').write_bytes(rgba.sheet(2, 2, [a*4, b*4], 2))
            clip = dict(sheet='idle.png', frameW=2, frameH=2, cols=2,
                        frames=[dict(i=i, ms=100+i*50) for i in [1, 0, 1]])
            file, spec = filmstrip.make(pet, dict(animations=dict(idle=clip)))
            self.assertEqual(spec['frames'], [0, 1, 0])
            self.assertEqual(spec['durations'], [150, 100, 150])
            path = pet / 'motion.png'
            path.write_bytes(file)
            self.assertEqual(rgba.read(path)[1][:4], b)
            clip['frames'][1]['ms'] = 39
            with self.assertRaises(ValueError):
                filmstrip.make(pet, dict(animations=dict(idle=clip)))

    def test_same_art_at_different_compression_levels(self):
        color = bytes.fromhex('ff7012ff')
        high = rgba.sheet(8, 4, [color * 32], 1)
        low = high[:33] + rgba.chunk(b'IDAT', zlib.compress((bytes(1)+color*8)*4, 0)) + rgba.chunk(b'IEND', b'')
        self.assertNotEqual(low, high)
        self.assertEqual(rgba.read_bytes(low, 'strip'), rgba.read_bytes(high, 'strip'))

    def test_transparent_edges_keep_their_color(self):
        cell = bytes.fromhex('7f341aff') + bytes(12)
        self.assertEqual(filmstrip.reduce_cell(cell, 2, 0, 0, 2, 2, 2), bytes.fromhex('7f341a40'))


if __name__ == '__main__':
    unittest.main()
