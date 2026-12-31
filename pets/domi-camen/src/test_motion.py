"""Checks authored cues against the published sheet indices and playback durations."""
from pathlib import Path
import json
import unittest

from sequence import clips

class TimingTest(unittest.TestCase):
    def setUp(self):
        self.root=Path(__file__).resolve().parents[1]
        self.pack=json.loads((self.root/'pack/pack.json').read_bytes())
        self.anim=self.pack['animations']

    def test_story_stays_together(self):
        special=self.anim['special']
        self.assertFalse(special['loop'])
        self.assertEqual(55,len(special['frames']))
        self.assertEqual(11510,sum(f['ms'] for f in special['frames']))
        self.assertNotIn('line',self.pack['antigem']['special'])
        self.assertNotIn('special',self.pack['antigem']['lines'])
        end,=self.pack['antigem']['events']['special']
        self.assertEqual('Prrrr…',end['say'])
        self.assertEqual(53,end['frame'])
        self.assertEqual(1110,sum(f['ms'] for f in special['frames'][end['frame']:]))
        pictures=[a for _,a in clips()['special'][1]]
        self.assertTrue(all(a!=b for a,b in zip(pictures, pictures[1:])))
        self.assertEqual([a for _,a in clips()['nip'][1]],pictures[22:29])

    def test_motion_and_palette_budget(self):
        self.assertEqual(set(clips()),set(self.anim))
        budget=0
        for k,(loop,keys) in clips().items():
            a=self.anim[k]
            self.assertEqual([ms for ms,_ in keys],[f['ms'] for f in a['frames']])
            self.assertEqual(loop,a['loop'])
            cells=len({f['i'] for f in a['frames']})
            cost=(a['frameW']+2)*(a['frameH']+2)*4*cells
            self.assertLessEqual(cost,6*1024**2)
            budget+=cost
        self.assertLessEqual(budget,24*1024**2)
        looks=self.pack['antigem']['looks']
        self.assertEqual(3,len(looks))
        for look in looks:
            self.assertTrue(0<len(look['palette'])<=64)
            self.assertFalse(set(look['palette']) & {'#6D9260','#424548','#202122','#FFFCF4'})
        self.assertEqual('CC-BY-NC-4.0',self.pack['license'])
        self.assertEqual('left',self.pack['roam']['faces'])
