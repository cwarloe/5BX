#!/usr/bin/env python3
"""Make low-resolution Chart 1 QA flipbooks from four/six-panel still cards.

This is a still-image animatic. It does not synthesize motion or call video AI.
"""

from __future__ import annotations

import argparse
import csv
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


def make_movie(args: argparse.Namespace) -> None:
    global W, H
    H = args.height
    W = round(H * 16 / 9 / 2) * 2
    if args.exercise in {"EX01", "EX02", "EX03", "EX04"}:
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
            rows.append((index, f"{elapsed:.3f}", f"{elapsed + seconds:.3f}", stage, note, source))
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
                "-crf", "19", "-preset", "medium", "-movflags", "+faststart",
                str(args.output),
            ],
            check=True,
        )

    with manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("frame", "start_s", "end_s", "stage", "pose_note", "source_panel"))
        writer.writerows(rows)
    print(f"MP4: {args.output}")
    print(f"Manifest: {manifest}")
    print(f"Duration: {elapsed:.2f}s; {len(frames)} still-frame instances; no interpolation")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exercise", choices=("EX01", "EX02", "EX03", "EX04", "EX05A", "EX05B", "EX05_ALL"), default="EX05_ALL")
    parser.add_argument("--height", type=int, choices=(480, 720), default=480)
    parser.add_argument("--card", type=Path)
    for key in ("run", "enter", "scissor", "intermediate", "leave"):
        parser.add_argument(f"--{key}", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    make_movie(parser.parse_args())


if __name__ == "__main__":
    main()
