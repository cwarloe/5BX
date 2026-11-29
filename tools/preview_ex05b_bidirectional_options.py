#!/usr/bin/env python3
"""Render four EX05B three-still hop comparisons from the numbered Drive sheet.

No video model is involved. The original source IDs and the three-frame order
remain visible in the output. The sheet contains the selected still pixels.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "ex05_all_review_sheet.png"
OUT = ROOT / "EX05B_BIDIRECTIONAL_4_OPTIONS_480P"
W, H, FPS = 854, 480, 24
BG = "#FFFFFF"
OLIVE = "#293F29"
ORANGE = "#BD5B17"
CREAM = "#F8EDD6"
OPTIONS = [
    ("A", "ROUND TRIP 12+11", (12, 11, 24, 11, 12)),
    ("B", "ROUND TRIP 28+11", (28, 11, 24, 11, 28)),
    ("C", "ROUND TRIP 12+05", (12, 5, 24, 5, 12)),
    ("D", "ROUND TRIP 28+05", (28, 5, 24, 5, 28)),
]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)


def extract_pose(sheet, n):
    col, row = (n - 1) % 6, (n - 1) // 6
    x = 54 + col * 888
    y = 54 + 420 + row * 1058
    # The original scene in each numbered tile, with label and border excluded.
    return sheet.crop((x + 19, y + 126, x + 851, y + 906))


def pose_frame(pose, code, kind, seq, frame_number):
    frame = Image.new("RGBA", (W, H), BG)
    arr = np.asarray(pose.convert("RGB"), dtype=np.uint8)
    dark = np.min(arr, axis=2) < 175
    yy, xx = np.where(dark)
    x0, x1 = max(0, int(xx.min()) - 12), min(pose.width, int(xx.max()) + 13)
    y0, y1 = max(0, int(yy.min()) - 8), min(pose.height, int(yy.max()) + 14)
    actor = pose.crop((x0, y0, x1, y1)).convert("RGB")
    actor_arr = np.asarray(actor, dtype=np.int16)
    # Smoothly remove the slight rectangular studio gradient in the review tiles.
    alpha = np.clip((255 - np.min(actor_arr, axis=2)) * 5, 0, 255).astype('uint8')
    actor = actor.convert('RGBA')
    actor.putalpha(Image.fromarray(alpha, 'L'))
    scale = 365 / (y1 - y0)
    actor = actor.resize((int(actor.width * scale), int(actor.height * scale)), Image.Resampling.LANCZOS)
    # Keep the same apparent actor size. Airborne frames lift about 3-4 inches.
    shoe_line = 419 - (27 if frame_number in (5, 11) else 0)
    frame.alpha_composite(actor, ((W - actor.width)//2, shoe_line - actor.height))
    frame = frame.convert("RGB")
    draw = ImageDraw.Draw(frame)
    draw.rounded_rectangle((12, 10, 355, 48), radius=8, fill=OLIVE)
    draw.text((23, 19), f"OPTION {code}  |  {kind}", font=font(16, True), fill=CREAM)
    draw.text((624, 18), f"FRAME #{frame_number:02}", font=font(19, True), fill=OLIVE)
    draw.rounded_rectangle((240, 450, 616, 476), radius=6, fill=CREAM)
    draw.text((257, 453), "  →  ".join(f"{v:02}" for v in seq), font=font(16, True), fill=ORANGE)
    return frame


def break_card(next_code, next_kind, next_seq):
    frame = Image.new("RGB", (W,H), CREAM)
    d = ImageDraw.Draw(frame)
    d.rectangle((0, 0, W, 12), fill=OLIVE)
    d.rectangle((0, H-18, W, H), fill=OLIVE)
    d.text((40, 90), "NEXT COMPARISON", font=font(32, True), fill=ORANGE)
    d.text((40, 155), f"OPTION {next_code}", font=font(71, True), fill=OLIVE)
    d.text((40, 255), next_kind, font=font(33, True), fill=OLIVE)
    d.text((40, 334), " → ".join(f"{x:02}" for x in next_seq), font=font(34, True), fill=ORANGE)
    return frame


def encode_frames(frames, target):
    with tempfile.TemporaryDirectory(prefix="ex05_poses_") as temp:
        td = Path(temp)
        for i, frame in enumerate(frames):
            frame.save(td/f"{i:05d}.jpg", quality=88)
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", str(td/"%05d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-movflags", "+faststart", str(target),
        ], check=True)


def main():
    OUT.mkdir(exist_ok=True)
    sheet = Image.open(SOURCE).convert("RGB")
    assert sheet.size == (5418, 6858), f"Unexpected input geometry: {sheet.size}"
    singles = {}
    combined = []
    # Each selected 5-key round-trip sequence is looped four times, exactly in user order.
    # Pose hold = 8 frames / 24 fps = one third of a second.
    for index, (code, kind, seq) in enumerate(OPTIONS):
        poses = {n: extract_pose(sheet, n) for n in seq}
        frames = []
        for _ in range(4):
            for n in seq:
                still = pose_frame(poses[n], code, kind, seq, n)
                frames.extend([still] * 8)
        path = OUT / f"EX05B_OPTION_{code}_{'-'.join(f'{n:02}' for n in seq)}_480p.mp4"
        encode_frames(frames, path)
        singles[code] = path
        combined += frames
        if index < len(OPTIONS) - 1:
            code2, kind2, seq2 = OPTIONS[index + 1]
            combined += [break_card(code2, kind2, seq2)] * (FPS * 2)
    comparison = OUT / "EX05B_ALL_FOUR_BIDIRECTIONAL_OPTIONS_480p.mp4"
    encode_frames(combined, comparison)
    # A static check for pose order and source image acquisition.
    proof = Image.new("RGB", (W*5, H*4), "white")
    for row, (code, kind, seq) in enumerate(OPTIONS):
        for col, n in enumerate(seq):
            proof.paste(pose_frame(extract_pose(sheet,n),code,kind,seq,n), (col*W,row*H))
    proof.save(OUT/"EX05B_BIDIRECTIONAL_CONTACT.png", compress_level=1)
    print(f"combined: {comparison}")
    for code, path in singles.items():
        print(f"option {code}: {path}")


if __name__ == "__main__":
    main()
