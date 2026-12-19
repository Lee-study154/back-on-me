import unittest
from fractions import Fraction
from cue import cues, nearest, STUDIES


class CutSheetTests(unittest.TestCase):
    def test_all_styles(self):
        for style in STUDIES:
            result = list(cues(style))
            self.assertEqual(result[0][1:3], (0, 0))
            self.assertEqual(result[-1][1:3], (113, 180000))
            self.assertTrue(all(a[1] < b[1] for a, b in zip(result, result[1:])))

    def test_ties_and_drift(self):
        self.assertEqual(nearest(Fraction(1, 2)), 1)
        self.assertEqual(list(cues("grid", beats=32))[-1][1:3], (450, 720000))
        self.assertEqual(list(cues("ink", beats=32, fps=60))[-1][1:3], (900, 720000))

    def test_fractional_fps_and_pickup(self):
        rows = list(cues("cutout", bpm=120, fps=Fraction(30000, 1001),
                         start=Fraction(1, 4), rate=44100))
        self.assertEqual(rows[0][1:3], (7, 11025))
        self.assertEqual(rows[-1][1:3], (127, 187425))


if __name__ == "__main__":
    unittest.main()
