"""Checks for tools/clip_qa on synthetic clips (a drawn figure on white; no real footage, no downloads).

  python3 -m unittest discover -s tools/clip_qa/tests
"""
import os, sys, tempfile, unittest
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import clip_qa as cq  # noqa: E402

CFG = cq.load_config()
W, H, FPS = 320, 560, 24
TANK, SHORTS, SKIN, HAIR, SHOE = (57, 151, 225), (81, 79, 78), (213, 156, 126), (60, 40, 30), (150, 150, 150)


def figure(heads=7.1, belly=0, bg=(253, 253, 253), y_off=0, x_off=0, height=480, top=40):
    """One side-view frame of a simple standing figure facing right. `belly` pushes the lower tank forward (px)."""
    f = np.zeros((H, W, 3), np.uint8); f[:] = bg
    head = height / heads
    cx = W // 2 + x_off
    t = top + y_off
    yy, xx = np.mgrid[0:H, 0:W]
    # head: hair cap then face, an ellipse of head length
    hy = t + head / 2
    ell = ((xx - cx) / (head * 0.42)) ** 2 + ((yy - hy) / (head / 2)) ** 2 <= 1
    f[ell] = SKIN
    f[ell & (yy < t + head * 0.35)] = HAIR
    chin = t + head
    # neck
    f[(yy >= chin) & (yy < chin + head * 0.25) & (abs(xx - cx) < head * 0.18)] = SKIN
    sh = chin + head * 0.25
    torso_end = t + height * 0.48
    half = head * 0.55
    body = (yy >= sh) & (yy < torso_end) & (xx > cx - half) & (xx < cx + half)
    f[body] = TANK
    if belly:
        lower = (yy >= sh + (torso_end - sh) * 0.6) & (yy < torso_end) & (xx >= cx + half) & (xx < cx + half + belly)
        f[lower] = TANK
    shorts_end = t + height * 0.62
    f[(yy >= torso_end) & (yy < shorts_end) & (abs(xx - cx) < half)] = SHORTS
    feet = t + height
    f[(yy >= shorts_end) & (yy < feet - 14) & (abs(xx - cx) < half * 0.6)] = SKIN
    f[(yy >= feet - 14) & (yy < feet) & (xx > cx - half * 0.6) & (xx < cx + half * 1.1)] = SHOE
    return f


def write_clip(frames, path):
    cq.vf.write_video(frames, path, W, H, FPS)


def bouncing(n=96, period=24, amp=6, **kw):
    return [figure(y_off=int(round(amp * (1 - np.cos(2 * np.pi * i / period)))), **kw) for i in range(n)]


class ClipQA(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def run_clip(self, frames, **kw):
        p = os.path.join(self.tmp, "c.mp4")
        write_clip(frames, p)
        rep = cq.check_clip(p, CFG, kw.get("pose"), kw.get("view"), None)
        return {r["check"]: r for r in rep["results"]}, rep

    def test_good_clip_passes_and_writes_reports(self):
        res, rep = self.run_clip(bouncing(), pose="standing", view="side")
        self.assertEqual(res["background"]["status"], "PASS")
        self.assertEqual(res["framing"]["status"], "PASS")
        self.assertEqual(res["frame jumps"]["status"], "PASS")
        self.assertEqual(res["outfit colours"]["status"], "PASS")
        self.assertEqual(res["belly line (side)"]["status"], "PASS")
        for ext in (".qa.md", ".qa.json", ".qa.png"):
            self.assertTrue(os.path.exists(os.path.join(self.tmp, "c" + ext)))

    def test_tinted_background_fails(self):
        res, _ = self.run_clip(bouncing(bg=(245, 243, 252)))
        self.assertEqual(res["background"]["status"], "FAIL")
        self.assertIn("tinted", res["background"]["detail"])

    def test_gray_background_fails(self):
        res, _ = self.run_clip(bouncing(bg=(225, 225, 225)))
        self.assertEqual(res["background"]["status"], "FAIL")

    def test_head_cut_off_fails_framing(self):
        res, _ = self.run_clip(bouncing(n=48, top=-20))
        self.assertEqual(res["framing"]["status"], "FAIL")

    def test_feet_cut_off_fails_framing(self):
        res, _ = self.run_clip(bouncing(n=48, top=100))
        self.assertEqual(res["framing"]["status"], "FAIL")

    def test_teleport_is_a_frame_jump(self):
        fr = bouncing(n=72)
        fr[40:] = [figure(x_off=60) for _ in fr[40:]]
        res, _ = self.run_clip(fr)
        self.assertEqual(res["frame jumps"]["status"], "FAIL")

    def test_loop_finds_the_bounce_period(self):
        res, _ = self.run_clip(bouncing(n=96, period=24))
        lp = res["loop point"]
        self.assertIn(lp["status"], ("PASS", "WARN"))
        self.assertAlmostEqual((lp["end"] - lp["start"]) % 24, 0, delta=2)

    def test_paunch_is_flagged(self):
        res, _ = self.run_clip(bouncing(belly=12), view="side")
        self.assertEqual(res["belly line (side)"]["status"], "WARN")

    def test_heads_tall_measures_the_figure(self):
        res, _ = self.run_clip(bouncing(heads=7.0), pose="standing")
        self.assertAlmostEqual(res["heads tall"]["median"], 7.0, delta=0.35)
        res, _ = self.run_clip(bouncing(heads=8.2), pose="standing")
        self.assertEqual(res["heads tall"]["status"], "WARN")

    def test_shirt_colour_drift_warns(self):
        global TANK
        old = TANK
        try:
            TANK = (150, 190, 230)   # the "paler shirt" drift
            res, _ = self.run_clip(bouncing())
        finally:
            TANK = old
        self.assertEqual(res["outfit colours"]["status"], "WARN")


if __name__ == "__main__":
    unittest.main()
