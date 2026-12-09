"""Physics of hop_from_stills.timeline (no images or rembg needed).

Run: python3 -m unittest discover -s tools/hop_from_stills/tests
"""

import importlib.util
import math
import sys
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.modules.setdefault("rembg", types.ModuleType("rembg"))
spec = importlib.util.spec_from_file_location("hop", HERE / "hop_from_stills.py")
hop = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hop)

HOP = 4 * 0.0254


class Timeline(unittest.TestCase):
    def setUp(self):
        self.at, self.total, self.T, self.v0 = hop.timeline(10, 1.2, HOP, lead_in=0.8, lead_out=0.8)

    def test_airtime_matches_formula(self):
        self.assertAlmostEqual(self.T, 2 * math.sqrt(2 * HOP / 9.81), places=6)
        self.assertAlmostEqual(self.T * 24, 6.9, delta=0.1)          # about 7 frames at 24 fps

    def test_peak_height_is_the_hop(self):
        peak = max(self.at(0.8 + 1.2 - self.T + k * self.T / 200)[1] for k in range(201))
        self.assertAlmostEqual(peak, HOP, delta=1e-4)

    def test_ground_frames_have_no_lift_and_no_flight(self):
        for t in (0.1, 0.8 + 0.3, 0.8 + 1.2 + 0.5):
            pose, lift, flight = self.at(t)
            self.assertEqual(lift, 0.0)
            self.assertIsNone(flight)
            self.assertFalse(pose.endswith("_air"))

    def test_legs_switch_at_the_apex(self):
        t0 = 0.8 + 1.2 - self.T
        self.assertEqual(self.at(t0 + 0.25 * self.T)[0], "A_air")
        self.assertEqual(self.at(t0 + 0.75 * self.T)[0], "B_air")
        self.assertEqual(self.at(0.8 + 1.2 + 0.05)[0], "B_land")      # lands in the other stance

    def test_jump_count_and_length(self):
        self.assertAlmostEqual(self.total, 0.8 + 10 * 1.2 + 0.8)
        flights = sum(1 for i in range(int(self.total * 240)) if self.at(i / 240)[2] is not None
                      and self.at((i - 1) / 240)[2] is None)
        self.assertEqual(flights, 10)

    def test_too_short_a_beat_is_refused(self):
        with self.assertRaises(SystemExit):
            hop.timeline(10, 0.4, HOP, lead_in=0, lead_out=0)


if __name__ == "__main__":
    unittest.main()
