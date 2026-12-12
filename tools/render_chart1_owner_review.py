#!/usr/bin/env python3
"""Render six chronological Chart 1 QA MP4 flipbooks from the selected owner-review manifest.

Inputs: actual individually downloaded native PNGs, never AI cards.
Requires: python3, Pillow, ffmpeg and tools/preview_chart1_flipbook.py.
Does NOT generate new images/video motion or alter Google Drive/GitHub.
Example:
  python tools/render_chart1_owner_review.py \
    --source-dir /path/to/downloaded/Mark1.6/PNGs \
    --output-dir /tmp/chart1-selected-qa
The script locates images by SHA-256, so different filenames are fine.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "photo-traveler" / "chart1_owner_review_selected_TEST.json"
EXERCISE_CODES = ("EX01", "EX02", "EX03", "EX04", "EX05A", "EX05B")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_by_hash(directory: Path, requested: set[str]) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for path in directory.rglob("*.png"):
        digest = sha256(path)
        if digest in requested and digest not in found:
            found[digest] = path
        if len(found) == len(requested):
            break
    return found


def run(args: argparse.Namespace) -> None:
    source = args.source_dir.resolve()
    if not source.is_dir():
        raise ValueError("source directory does not exist: " + str(source))
    record = json.loads(args.manifest.read_text(encoding="utf-8"))
    tracks = record["exercises"]
    codes = [x["code"] for x in tracks]
    if codes != list(EXERCISE_CODES):
        raise ValueError("unexpected track sequence: " + str(codes))
    selected = {f["sha256"] for x in tracks for f in x["slots"]}
    if len(selected) != 18:
        raise ValueError("expected exactly 18 unique selected PNG hashes; got " + str(len(selected)))
    resolved = find_by_hash(source, selected)
    missing = sorted(selected - set(resolved))
    if missing:
        raise ValueError("missing required original PNG files with these SHA-256 values:\n" + "\n".join(missing))
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    renderer = ROOT / "tools" / "preview_chart1_flipbook.py"
    outputs = []
    with tempfile.TemporaryDirectory(prefix="5bx-qa-sequence-") as temp:
        for ex in tracks:
            code = ex["code"]
            sequence = {
                "title": "CHART 1 / " + code + " / MARK v1.6 / QA",
                "hold_seconds": args.hold_seconds,
                "cycles": args.cycles,
                "poses": [
                    {"image": str(resolved[f["sha256"]]), "id": f["phase"], "note": f["label"]}
                    for f in ex["slots"]
                ]
            }
            config = Path(temp) / (code + ".json")
            config.write_text(json.dumps(sequence, indent=2), encoding="utf-8")
            output = out / ("C1_" + code + "_POSES_SELECTED_TEST.mp4")
            subprocess.run([
                sys.executable, str(renderer), "--sequence-file", str(config),
                "--height", "480", "--output", str(output)
            ], check=True)
            outputs.append(output)
    if args.combined:
        playlist = out / "combined-concat.txt"
        playlist.write_text("".join("file '" + str(p) + "'\n" for p in outputs), encoding="utf-8")
        combo = out / "C1_ALL_SIX_POSES_SELECTED_TEST.mp4"
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-safe", "0",
            "-f", "concat", "-i", str(playlist), "-c", "copy", "-movflags", "+faststart", str(combo)
        ], check=True)
        playlist.unlink()
        outputs.append(combo)
    checksums = out / "sha256sum.txt"
    checksums.write_text("".join(sha256(p) + "  " + p.name + "\n" for p in outputs), encoding="utf-8")
    print("PASS: rendered", len(tracks), "individual still flipbooks from", len(selected),
          "verified full-res PNGs; all poses remain TEST, not generated motion")
    print("Output directory:", out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    p.add_argument("--source-dir", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--hold-seconds", type=float, default=0.525)
    p.add_argument("--cycles", type=int, default=2)
    p.add_argument("--combined", action="store_true", help="also concatenate all six review MP4s")
    a = p.parse_args()
    if a.cycles < 1 or a.cycles > 10:
        p.error("cycles must be between 1 and 10")
    if not 0.1 <= a.hold_seconds <= 2:
        p.error("hold-seconds must be 0.1–2")
    try:
        run(a)
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
