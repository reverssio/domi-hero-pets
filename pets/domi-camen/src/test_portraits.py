"""Run here with python -m unittest. Locked SVG portraits remain reproducible."""
import unittest
from hashlib import sha256
from portrait import front, g, head, svg, profile

class PortraitTest(unittest.TestCase):
    def test_key_poses(self):
        for art,expected in [
            (front(),'d49baa4f21454c7971ce6aaf496d3f364b4569fcd12afb13157bab44abd6dd07'),
            (front(True,True),'ca8c66f63fd308837b37b540c362a13475a1bca86f8b0788d6c2d3f73c6c2ea5'),
            (g(head(True),'translate(-27 27) scale(1.27)'),'cecf8c832e016207c64c6bee197f156d2e62780d72d22baf56076c10051765da'),
            (profile(),'dd4aeef5b292735bdbadd3425119bff5ac2374ad46e51a7a2e6a4e5046f4929d')]:
            self.assertEqual(sha256(svg(art).encode()).hexdigest(),expected)
