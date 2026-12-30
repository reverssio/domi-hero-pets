import unittest

from paints import PaintTable


class PaintTests(unittest.TestCase):
    def test_mix_gets_a_matching_recipe_but_not_a_new_alpha(self):
        colors = {'#FF0000': '#0000FF'}
        sample = bytes.fromhex('ff0000ff 990000ff 000000ff 00000034')
        table = PaintTable(['#000000'], [{'palette': colors}], sample)
        self.assertEqual(colors, {'#FF0000': '#0000FF', '#990000': '#000099'})
        self.assertEqual(table.apply(sample), sample)
        self.assertEqual(table.apply(bytes.fromhex('99000032')), bytes.fromhex('99000032'))

    def test_fixed_ink_cannot_be_recolored(self):
        with self.assertRaises(ValueError):
            PaintTable(['#000000'], [{'palette': {'#000000': '#FFFFFF'}}], bytes(4))


if __name__ == '__main__':
    unittest.main()
