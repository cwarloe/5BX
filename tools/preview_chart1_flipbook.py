#!/usr/bin/env python3
"""Make low-resolution Chart 1 QA flipbooks from ordered stills or legacy cards.

This is a still-image animatic. It does not synthesize motion or call video AI.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1280, 720
FPS = 30
OLIVE = (43, 63, 43)
RUST = (186, 77, 14)
WHITE = (255, 255, 255)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(name, size)


def split_grid(path: Path, columns: int, rows: int) -> list[Image.Image]:
    image = Image.open(path).convert("RGB")
    result = []
    for row in range(rows):
        for col in range(columns):
            left = round(col * image.width / columns)
            top = round(row * image.height / rows)
            right = round((col + 1) * image.width / columns)
            bottom = round((row + 1) * image.height / rows)
            # Avoid faint gutters; don't crop into hair, hands, or shoes.
            result.append(image.crop((left + 3, top + 3, right - 3, bottom - 3)))
    return result


def render(panel: Image.Image, stage: str, note: str, ordinal: int) -> Image.Image:
    scale = H / 720
    p = lambda n: round(n * scale)
    canvas = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, W, p(71)), fill=OLIVE)
    draw.rectangle((0, p(71), W, p(78)), fill=RUST)
    draw.text((p(30), p(17)), stage, font=font(p(32), True), fill=WHITE)
    label = f"POSE {ordinal:02d} / QA"
    width = draw.textbbox((0, 0), label, font=font(p(19)))[2]
    draw.text((W - width - p(27), p(27)), label, font=font(p(19)), fill=(237, 227, 200))

    fitted = ImageOps.contain(panel, (p(1080), p(620)), Image.Resampling.LANCZOS)
    x = (W - fitted.width) // 2
    y = p(700) - fitted.height
    canvas.paste(fitted, (x, y))
    draw = ImageDraw.Draw(canvas)
    draw.text((p(27), p(672)), note, font=font(p(20)), fill=OLIVE)
    draw.text((p(27), p(696)), "TEST ONLY  |  NO AI-GENERATED MOTION", font=font(p(14), True), fill=RUST)
    return canvas


def scissor_hop(scissor, intermediate):
    return [
        (scissor[0], "start stance", "scissor:1"),
        (intermediate[0], "compress feet", "intermediate:1"),
        (intermediate[1], "small airborne hop", "intermediate:2"),
        (intermediate[2], "recover split", "intermediate:3"),
        (scissor[3], "opposite stance candidate", "scissor:4"),
        (scissor[4], "small airborne hop candidate", "scissor:5"),
        (scissor[5], "land stance candidate", "scissor:6"),
    ]


def sequence(run, enter, scissor, intermediate, leave):
    # No mathematical timing claim: this is a short cycle-quality test.
    result = []
    for _ in range(2):
        result.extend((run[i], "RUN IN PLACE", "Easy two-count step", 0.20, f"run:{i+1}") for i in range(4))
    result.extend((enter[i], "RUN  →  SCISSORS", "Feet gather as arms open", 0.27, f"enter:{i+1}") for i in range(4))
    hop = scissor_hop(scissor, intermediate)
    for _ in range(3):
        result.extend((frame, "SCISSOR HOP POSES", note, 0.19, origin) for frame, note, origin in hop)
    result.extend((leave[i], "SCISSORS  →  RUN", "Arms fold as feet gather", 0.27, f"exit:{i+1}") for i in range(4))
    for _ in range(2):
        result.extend((run[i], "RUN IN PLACE", "Easy two-count step", 0.20, f"run:{i+1}") for i in range(4))
    return result


def sequence_card(card, label, seconds: float = 0.30):
    return [
        (card[i], label, "Four-pose loop test", seconds, f"card:{i+1}")
        for _ in range(3) for i in range(4)
    ]


def positive_hold(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number of seconds")
    seconds = float(value)
    if not math.isfinite(seconds) or not 0.05 <= seconds <= 5.0:
        raise ValueError(f"{name} must be between 0.05 and 5 seconds")
    return seconds


def positive_cycles(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 30:
        raise ValueError("cycles must be an integer from 1 through 30")
    return value


def custom_sequence(args: argparse.Namespace):
    """Return image tuples and a matching list of immutable source evidence.

    The JSON path is relative to the sequence file. A repeated image path is
    deliberately reopened without creating or inventing another keyframe.
    """
    if args.sequence_file:
        config_path = args.sequence_file.resolve()
        config = json.loads(config_path.read_text(encoding="utf-8"))
        if not isinstance(config, dict):
            raise ValueError("sequence file must contain a JSON object")
        raw_poses = config.get("poses")
        base = config_path.parent
        title = config.get("title", args.label or "CHART 1 / POSE SELECTION")
        cycles = positive_cycles(args.cycles if args.cycles is not None else config.get("cycles", 1))
        default_hold = positive_hold(
            args.hold_seconds if args.hold_seconds is not None else config.get("hold_seconds", 0.3),
            "hold_seconds",
        )
    else:
        raw_poses = [{"image": str(path), "id": f"P{i:02d}"} for i, path in enumerate(args.frame, 1)]
        base = Path.cwd()
        title = args.label or "CHART 1 / POSE SELECTION"
        cycles = positive_cycles(args.cycles if args.cycles is not None else 1)
        default_hold = positive_hold(args.hold_seconds if args.hold_seconds is not None else 0.3, "hold_seconds")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("title must be nonempty text")
    if not isinstance(raw_poses, list) or not 1 <= len(raw_poses) <= 100:
        raise ValueError("poses must be a list of 1 through 100 entries")
    if len(raw_poses) * cycles > 1000:
        raise ValueError("sequence exceeds 1000 pose instances; shorten it for QA")

    stills = []
    source_evidence = []
    for ordinal, pose in enumerate(raw_poses, 1):
        if not isinstance(pose, dict) or not isinstance(pose.get("image"), str):
            raise ValueError(f"pose {ordinal}: expected an image filename")
        path = (base / pose["image"]).resolve()
        if path.suffix.lower() != ".png":
            raise ValueError(f"pose {ordinal}: source must be an individual PNG: {path}")
        if not path.is_file():
            raise ValueError(f"pose {ordinal}: source PNG not found: {path}")
        pose_id = pose.get("id", f"P{ordinal:02d}")
        note = pose.get("note", pose_id)
        if not isinstance(pose_id, str) or not pose_id.strip() or not isinstance(note, str):
            raise ValueError(f"pose {ordinal}: id and note must be text")
        seconds = positive_hold(pose.get("hold_seconds", default_hold), f"pose {ordinal} hold_seconds")
        with Image.open(path) as source:
            still = source.convert("RGB")
        evidence = {"pose_id": pose_id, "source_file": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
        stills.append((still, title, note, seconds, f"{pose_id}:{path.name}"))
        source_evidence.append(evidence)

    frames = stills * cycles
    rows = source_evidence * cycles
    return frames, rows


def make_movie(args: argparse.Namespace) -> None:
    global W, H
    H = args.height
    W = round(H * 16 / 9 / 2) * 2
    source_evidence = None
    if args.sequence_file or args.frame:
        frames, source_evidence = custom_sequence(args)
    elif args.exercise in {"EX01", "EX02", "EX03", "EX04"}:
        if not args.card:
            raise ValueError("--card is required for EX01 through EX04")
        frames = sequence_card(split_grid(args.card, 2, 2), args.exercise)
    elif args.exercise == "EX05A":
        if not args.run:
            raise ValueError("--run is required for EX05A")
        frames = sequence_card(split_grid(args.run, 2, 2), "EX05A  /  RUN IN PLACE", 0.20)
    elif args.exercise == "EX05B":
        if not args.scissor or not args.intermediate:
            raise ValueError("--scissor and --intermediate are required for EX05B")
        hop = scissor_hop(split_grid(args.scissor, 3, 2), split_grid(args.intermediate, 3, 1))
        frames = [
            (image, "EX05B  /  SCISSOR HOPS", note, 0.19, origin)
            for _ in range(3) for image, note, origin in hop
        ]
    else:
        names = ("run", "enter", "scissor", "intermediate", "leave")
        if any(getattr(args, name) is None for name in names):
            raise ValueError(f"--exercise EX05_ALL requires {names}")
        frames = sequence(
            split_grid(args.run, 2, 2),
            split_grid(args.enter, 2, 2),
            split_grid(args.scissor, 3, 2),
            split_grid(args.intermediate, 3, 1),
            split_grid(args.leave, 2, 2),
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    manifest = args.output.with_suffix(".csv")
    elapsed = 0.0
    with tempfile.TemporaryDirectory(prefix="ex05-flipbook-") as temp:
        temp_path = Path(temp)
        concat = temp_path / "concat.txt"
        lines = []
        rows = []
        last_file = None
        for index, (frame, stage, note, seconds, source) in enumerate(frames, 1):
            image_path = temp_path / f"frame_{index:03d}.png"
            render(frame, stage, note, index).save(image_path, optimize=True)
            lines.append(f"file '{image_path.as_posix()}'\n")
            lines.append(f"duration {seconds:.4f}\n")
            evidence = source_evidence[index - 1] if source_evidence else {}
            rows.append((index, f"{elapsed:.3f}", f"{elapsed + seconds:.3f}", stage, note, source,
                         evidence.get("pose_id", ""), evidence.get("source_file", ""), evidence.get("sha256", "")))
            elapsed += seconds
            last_file = image_path
        # ffmpeg concat format holds the last frame only if it appears again.
        lines.append(f"file '{last_file.as_posix()}'\n")
        concat.write_text("".join(lines), encoding="utf-8")
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-safe", "0", "-f", "concat", "-i", str(concat),
                "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264",
                "-crf", "19", "-preset", "medium", "-movflags", "+faststart", "-t", f"{elapsed:.4f}",
                str(args.output),
            ],
            check=True,
        )

    with manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("frame", "start_s", "end_s", "stage", "pose_note", "source_panel", "pose_id", "source_file", "source_sha256"))
        writer.writerows(rows)
    print(f"MP4: {args.output}")
    print(f"Manifest: {manifest}")
    print(f"Duration: {elapsed:.2f}s; {len(frames)} still-frame instances; no interpolation")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exercise", choices=("EX01", "EX02", "EX03", "EX04", "EX05A", "EX05B", "EX05_ALL"), default="EX05_ALL")
    parser.add_argument("--height", type=int, choices=(480, 720), default=480)
    sources = parser.add_mutually_exclusive_group()
    sources.add_argument("--sequence-file", type=Path, help="JSON with ordered individual PNG poses; paths relative to JSON")
    sources.add_argument("--frame", type=Path, action="append", help="individual PNG in sequence order; repeat option to reuse a pose")
    parser.add_argument("--cycles", type=int, help="repeat complete source sequence (default: JSON value or 1)")
    parser.add_argument("--hold-seconds", type=float, help="default time to hold each PNG (default: JSON value or 0.3s)")
    parser.add_argument("--label", help="title for command-line --frame sequences")
    parser.add_argument("--card", type=Path)
    for key in ("run", "enter", "scissor", "intermediate", "leave"):
        parser.add_argument(f"--{key}", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if (args.sequence_file or args.frame) and (args.card or any(getattr(args, key) for key in ("run", "enter", "scissor", "intermediate", "leave"))):
        parser.error("--sequence-file and --frame cannot be mixed with legacy card options")
    try:
        make_movie(args)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
