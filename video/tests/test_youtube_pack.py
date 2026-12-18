"""Chapters, captions, description and cue sheet for every Chart 1-3 level (timeline only, no media).

  python3 -m unittest discover -s video/tests
"""
import json, os, re, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import level_plan as lp  # noqa: E402
import youtube_pack as yt  # noqa: E402

DATA = lp.load_data()
CARDS = json.load(open(os.path.join(os.path.dirname(HERE), "level_cards.json")))
ORDER = ["toe", "situp_headonly", "legraise", "kneepushup", "run", "scissor"]
CLIPS = {"toe": lp.ClipInfo("toe", 111, 1), "situp_headonly": lp.ClipInfo("situp_headonly", 68, 1),
         "legraise": lp.ClipInfo("legraise", 180, 1), "kneepushup": lp.ClipInfo("kneepushup", 137, 1),
         "run": lp.ClipInfo("run", 91, 3.5), "scissor": lp.ClipInfo("scissor", 28, 2)}


def every_level():
    for chart in (1, 2, 3):
        for level in DATA["levelOrder"]:
            yield chart, level, lp.plan_level(DATA, chart, level, CLIPS, ORDER)


def secs(ts):
    parts = [int(x) for x in ts.split(":")]
    return sum(v * 60 ** i for i, v in enumerate(reversed(parts)))


class YouTubePack(unittest.TestCase):
    def test_chapters_follow_youtube_rules(self):
        for chart, level, segs in every_level():
            ch = yt.chapters(segs, DATA, chart, level, CARDS)
            total = lp.total_seconds(segs)
            self.assertEqual(ch[0][0], 0.0)
            self.assertGreaterEqual(len(ch), 3)
            ends = [t for t, _ in ch[1:]] + [total]
            for (t, _), e in zip(ch, ends):
                self.assertGreaterEqual(e - t, yt.MIN_CHAPTER_S, (chart, level))
            # text form parses back and starts at 0:00
            lines = yt.chapters_text(ch).strip().splitlines()
            self.assertTrue(lines[0].startswith("0:00 "))
            self.assertEqual([secs(l.split()[0]) for l in lines], sorted(secs(l.split()[0]) for l in lines))

    def test_chapter_counts_come_from_data(self):
        segs = lp.plan_level(DATA, 1, "A+", CLIPS, ORDER)
        lv = DATA["charts"][0]["levels"]["A+"]
        text = yt.chapters_text(yt.chapters(segs, DATA, 1, "A+", CARDS))
        self.assertIn(f"({lv['reps'][0]} reps)", text)
        self.assertIn(f"({lv['steps']} steps)", text)

    def test_captions_are_ordered_and_do_not_overlap(self):
        for chart, level, segs in every_level():
            cl = yt.cues(segs, DATA, chart, level, CARDS)
            for a, b in zip(cl, cl[1:]):
                self.assertLessEqual(a.t + a.dur, b.t + 1e-6)
            srt = yt.srt(cl)
            self.assertEqual(len(re.findall(r"-->", srt)), len(cl))

    def test_one_scissor_warning_per_jump_set(self):
        for chart, level, segs in every_level():
            sets = lp.ex5_plan(DATA, chart, level)["sets"]
            cl = yt.cues(segs, DATA, chart, level, CARDS)
            self.assertEqual(sum(1 for c in cl if c.id.startswith("steps_")), sets)
            self.assertEqual(sum(1 for c in cl if c.id == "cue_back_to_running"), sets)

    def test_description_has_targets_and_next_level(self):
        segs = lp.plan_level(DATA, 1, "D-", CLIPS, ORDER)
        d = yt.description(DATA, 1, "D-", CARDS, yt.chapters(segs, DATA, 1, "D-", CARDS), "Song by Someone (CC BY 4.0)")
        lv = DATA["charts"][0]["levels"]["D-"]
        self.assertIn(f"{lv['steps']} steps", d)
        self.assertIn("move up to Level D.", d)
        self.assertIn("Music: Song by Someone", d)
        last = yt.description(DATA, 1, "A+", CARDS, [(0.0, "x")])
        self.assertIn("Chart 2, Level D-", last)
        self.assertNotRegex(d, r"[Vv]ersion 2|\bv2\b")


if __name__ == "__main__":
    unittest.main()
