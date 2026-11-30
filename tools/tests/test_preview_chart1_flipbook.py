"""Exercise the generic ordered-PNG still-flipbook path with local test fixtures."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw


SCRIPT = Path(__file__).resolve().parents[1] / "preview_chart1_flipbook.py"


def make_png(path: Path, color: str) -> None:
    image = Image.new("RGB", (240, 360), "white")
    pen = ImageDraw.Draw(image)
    pen.rectangle((70, 35, 180, 340), fill=color)
    image.save(path)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg and ffprobe required")
class GenericFlipbookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="chart1-preview-test-")
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.first = self.folder / "far_lead.png"
        self.center = self.folder / "center_hop.png"
        self.opposite = self.folder / "near_lead.png"
        make_png(self.first, "#2b90d0")
        make_png(self.center, "#f2b737")
        make_png(self.opposite, "#6c90c0")

    def execute(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(SCRIPT), *args], text=True, capture_output=True)

    def verify_movie(self, movie: Path, expected_seconds: float) -> None:
        info = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "stream=width,height",
             "-show_entries", "format=duration", "-of", "json", str(movie)], text=True
        )
        probe = json.loads(info)
        self.assertEqual((probe["streams"][0]["width"], probe["streams"][0]["height"]), (854, 480))
        self.assertAlmostEqual(float(probe["format"]["duration"]), expected_seconds, delta=0.12)

    def test_json_sequence_preserves_exact_repeated_sources(self) -> None:
        plan = self.folder / "selection.json"
        plan.write_text(json.dumps({
            "title": "EX05B / SCISSOR HOPS / TEST",
            "cycles": 2,
            "hold_seconds": 0.25,
            "poses": [
                {"id": "C01", "image": "far_lead.png", "note": "far lead", "hold_seconds": 0.4},
                {"id": "C02", "image": "center_hop.png"},
                {"id": "C03", "image": "near_lead.png", "note": "opposite lead", "hold_seconds": 0.4},
                {"id": "C04", "image": "center_hop.png"},
                {"id": "C05", "image": "far_lead.png", "note": "same start", "hold_seconds": 0.4},
            ],
        }), encoding="utf-8")
        movie = self.folder / "scissor-480p.mp4"
        result = self.execute("--sequence-file", str(plan), "--output", str(movie))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.verify_movie(movie, 2 * (0.4 + 0.25 + 0.4 + 0.25 + 0.4))
        with movie.with_suffix(".csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual([r["pose_id"] for r in rows], ["C01", "C02", "C03", "C04", "C05"] * 2)
        self.assertEqual(rows[1]["source_file"], rows[3]["source_file"])
        self.assertEqual(rows[0]["source_file"], rows[4]["source_file"])
        self.assertEqual(rows[1]["source_sha256"], rows[3]["source_sha256"])
        self.assertEqual(rows[0]["source_sha256"], hashlib.sha256(self.first.read_bytes()).hexdigest())
        self.assertEqual(rows[0]["start_s"], "0.000")
        self.assertEqual(rows[-1]["end_s"], "3.400")

    def test_repeatable_frame_flag(self) -> None:
        movie = self.folder / "direct.mp4"
        result = self.execute("--frame", str(self.first), "--frame", str(self.center),
                              "--frame", str(self.first), "--cycles", "2",
                              "--hold-seconds", "0.2", "--label", "SCISSOR TEST",
                              "--output", str(movie))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.verify_movie(movie, 1.2)
        with movie.with_suffix(".csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[0]["source_file"], rows[2]["source_file"])

    def test_existing_four_panel_mode_still_works(self) -> None:
        card = self.folder / "old-layout.png"
        Image.new("RGB", (600, 600), "white").save(card)
        movie = self.folder / "legacy.mp4"
        result = self.execute("--exercise", "EX02", "--card", str(card), "--output", str(movie))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.verify_movie(movie, 3.6)
        with movie.with_suffix(".csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 12)
        self.assertEqual([r["source_panel"] for r in rows[:4]], ["card:1", "card:2", "card:3", "card:4"])

    def test_missing_pose_fails_before_video(self) -> None:
        plan = self.folder / "invalid.json"
        plan.write_text(json.dumps({"poses": [{"image": "missing.png"}]}), encoding="utf-8")
        movie = self.folder / "must-not-exist.mp4"
        result = self.execute("--sequence-file", str(plan), "--output", str(movie))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not found", result.stderr)
        self.assertFalse(movie.exists())

    def test_rejects_nonsensical_holds(self) -> None:
        plan = self.folder / "bad-hold.json"
        plan.write_text(json.dumps({"poses": [{"image": "far_lead.png", "hold_seconds": -1}]}), encoding="utf-8")
        result = self.execute("--sequence-file", str(plan), "--output", str(self.folder / "invalid.mp4"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("between 0.05 and 5 seconds", result.stderr)


if __name__ == "__main__":
    unittest.main()
