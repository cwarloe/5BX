#!/usr/bin/env python3
# TEST ONLY (v1.x): experimental. Not part of the production pipeline. See README.md in this folder.
"""hop_from_stills.py: animate scissor jumps from a handful of stills, with real gravity.

    python3 tools/hop_from_stills/hop_from_stills.py --stills-dir DIR --out hops.mp4
    python3 tools/hop_from_stills/hop_from_stills.py --stills-dir DIR --out cmp.mp4 --compare

Why: AI image-to-video tools choose their own timing, and every jump we measured floats
(0.94 m/s² on the legacy track clip, 5.1 m/s² on the ten-hop workprint). When code animates
the stills, we own every frame, so the flight can follow real physics exactly.

Physics (the same rule a game engine integrates every tick):
    take-off speed     v0 = sqrt(2 g h)            h = centre-of-mass rise (default 4 in)
    time in the air    T  = 2 v0 / g = 2 sqrt(2h/g)    (4 in -> 0.288 s -> about 7 frames at 24 fps)
    height at time t   y(t) = v0 t - g t^2 / 2
So the body leaves the floor fast, slows to a brief hang at the top and lands as fast as it left.

Stills used (six, from the Chart 1 05 folder, matched by file-name pattern):
    A ground, A airborne, A landing      (one lead)
    B ground, B airborne, B landing      (the other lead)
One jump A -> B: A stance -> A landing still (knees bent, counter-movement) -> flight [A airborne pose until
the apex, B airborne pose after it] -> B landing still (knee absorb) -> B stance. Then B -> A.
On the ground the shoes are pinned to the floor; in the air the pelvis follows the arc.

Each still is cut out (rembg u2net) and scaled so the head-to-pelvis length matches A ground (that
length doesn't change with the leg pose). Ground stills are placed with the shoes on the floor;
airborne stills are placed by the pelvis (centroid of the charcoal shorts), so code alone sets the
height and any lift the generator baked into an airborne still is removed. The contact shadow is drawn on the floor in code: it stays on the floor and fades and
narrows while he is in the air.

Each output frame averages 4 sub-frames (a 360° shutter), so the fast take-off and landing get
natural motion blur. The pose switch at the apex is a hard cut. With only two airborne stills
there is no in-between "legs passing" pose, which is the main visual limit of this method.
"""

from __future__ import annotations

import argparse
import glob
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

G = 9.81
W, H, FPS = 1280, 720, 24
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PATTERNS = {
    "A_ground": "02_POSE_SCISSOR_A_*_WHITE.png", "A_air": "03_POSE_SCISSOR_A_*AIRBORNE*.png",
    "A_land": "04_POSE_SCISSOR_A_*LANDING*.png", "B_ground": "02_POSE_SCISSOR_B_*_WHITE.png",
    "B_air": "03_POSE_SCISSOR_B_*AIRBORNE*.png", "B_land": "04_POSE_SCISSOR_B_*LANDING*.png",
}


# ---------- stills ----------

def find_stills(d: Path) -> dict[str, Path]:
    out = {}
    for k, pat in PATTERNS.items():
        hits = sorted(p for p in glob.glob(str(d / pat)) if "BEFORE" not in p)
        if not hits:
            raise SystemExit(f"missing still for {k}: {pat}")
        out[k] = Path(hits[0])
    return out


def cut_out(path: Path, session) -> dict:
    from rembg import remove
    im = Image.open(path).convert("RGB")
    a = np.asarray(remove(im, session=session, only_mask=True)).astype(np.float32) / 255.0
    rgb = np.asarray(im).astype(np.float32)
    ys, xs = np.nonzero(a > 0.5)
    top, bottom, left, right = ys.min(), ys.max(), xs.min(), xs.max()
    mx, mn = rgb.max(2), rgb.min(2)
    dark = (a > 0.5) & (mx < 120) & (mx > 35) & ((mx - mn) < 28)        # charcoal shorts
    dy, dx = np.nonzero(dark)
    sel = (dy > top + 0.3 * (bottom - top)) & (dy < top + 0.75 * (bottom - top))
    return dict(rgb=rgb, alpha=a, top=int(top), bottom=int(bottom), left=int(left), right=int(right),
                pelvis=(float(dx[sel].mean()), float(dy[sel].mean())))


def prepare(stills: dict[str, Path], stand_px: float, cache: Path | None):
    """Scale every cut-out to A ground's head-to-pelvis length; return RGBA layers + anchors."""
    from rembg import new_session
    s = new_session("u2net")
    raw = {k: cut_out(p, s) for k, p in stills.items()}
    ref = raw["A_ground"]
    ref_torso = ref["pelvis"][1] - ref["top"]
    k0 = stand_px / (ref["bottom"] - ref["top"])            # A ground standing height -> stand_px
    layers = {}
    for k, c in raw.items():
        scale = k0 * ref_torso / (c["pelvis"][1] - c["top"])
        rgba = np.dstack([c["rgb"], c["alpha"] * 255]).astype(np.uint8)
        x0, x1 = max(0, c["left"] - 6), c["right"] + 7
        y0, y1 = max(0, c["top"] - 6), c["bottom"] + 7
        crop = Image.fromarray(rgba[y0:y1, x0:x1], "RGBA")
        crop = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
        layers[k] = dict(img=crop, pelvis=((c["pelvis"][0] - x0) * scale, (c["pelvis"][1] - y0) * scale),
                         feet=(c["bottom"] - y0) * scale, span=(c["right"] - c["left"]) * scale, scale=scale)
    return layers


# ---------- motion ----------

def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def timeline(n_jumps: int, period: float, hop_m: float, lead_in: float, lead_out: float):
    """Return at(t) -> (pose, lift_m, flight) and the total seconds.

    flight is None on the ground, else (take_off_pose, landing_pose, fraction_of_flight).
    On the ground the feet are pinned to the floor; the landing still (knees bent) is held
    just after landing and just before take-off, so the knee bend comes from the pose, not
    from sliding the whole picture down (which would push the shoes through the floor).
    """
    v0 = math.sqrt(2 * G * hop_m)
    T = 2 * v0 / G
    land_hold, pre_hold = 0.16, 0.14
    if period < T + land_hold + pre_hold + 0.05:
        raise SystemExit(f"period {period:.2f}s too short for a {T:.3f}s flight plus landing and take-off")
    total = lead_in + n_jumps * period + lead_out

    def at(t: float):
        if t < lead_in:
            return "A_ground", 0.0, None
        u = t - lead_in
        j = int(u // period)
        if j >= n_jumps:
            return ("B" if n_jumps % 2 else "A") + "_ground", 0.0, None
        side = "A" if j % 2 == 0 else "B"
        other = "B" if side == "A" else "A"
        p = u - j * period
        take_off = period - T
        if p < take_off:
            bent = (j > 0 and p < land_hold) or p > take_off - pre_hold
            return side + ("_land" if bent else "_ground"), 0.0, None
        f = p - take_off
        lift = v0 * f - 0.5 * G * f * f
        return (side if f < T / 2 else other) + "_air", max(0.0, lift), (side + "_land", other + "_land", f / T)

    return at, total, T, v0


def equal_hold_timeline(n_jumps: int, period: float, lead_in: float, lead_out: float):
    """The current video/chart.py style: each pose held for an equal share of the beat, no arc."""
    seq = ["ground", "air", "land"]
    total = lead_in + n_jumps * period + lead_out

    def at(t):
        if t < lead_in:
            return "A_ground", 0.0, None
        u = t - lead_in
        j = int(u // period)
        if j >= n_jumps:
            return ("B" if n_jumps % 2 else "A") + "_ground", 0.0, None
        side = "A" if j % 2 == 0 else "B"
        other = "B" if side == "A" else "A"
        k = int((u - j * period) / period * 3)
        name = seq[min(k, 2)]
        return (other if name == "land" else side) + "_" + name, 0.0, None

    return at, total


# ---------- render ----------

def place(layers, pose, lift_m, flight, px_per_m, floor_y):
    """Top-left of the still. Ground poses: shoes on the floor. Air poses: pelvis on the arc,
    starting from the take-off pose's standing pelvis height and ending at the landing pose's."""
    L = layers[pose]
    if flight is None:
        return L["img"], (W * 0.5 - L["pelvis"][0], floor_y - L["feet"])
    start, end, frac = flight
    base = lambda k: floor_y - (layers[k]["feet"] - layers[k]["pelvis"][1])   # pelvis y when that pose stands
    py = (1 - frac) * base(start) + frac * base(end) - lift_m * px_per_m
    return L["img"], (W * 0.5 - L["pelvis"][0], py - L["pelvis"][1])


def frame_image(layers, pose, lift_m, flight, px_per_m, floor_y, ground_span, label):
    canvas = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    img, (x, y) = place(layers, pose, lift_m, flight, px_per_m, floor_y)
    cx = W * 0.5
    # contact shadow on the floor: narrows and fades as he rises
    fade = 1.0 / (1.0 + max(0.0, lift_m) / 0.06)
    sw = ground_span * (0.55 + 0.45 * fade)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse((cx - sw / 2, floor_y - 9, cx + sw / 2, floor_y + 9), fill=int(70 * fade))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    canvas.paste((150, 150, 150, 255), (0, 0), sh)
    canvas.alpha_composite(img, (round(x), round(y)))
    if label:
        d = ImageDraw.Draw(canvas)
        d.text((24, 20), label[0], font=ImageFont.truetype(FONT, 24), fill=(52, 69, 44, 255))
        d.text((24, 52), label[1], font=ImageFont.truetype(FONT, 17), fill=(200, 97, 42, 255))
    return np.asarray(canvas.convert("RGB")).astype(np.float32)


def render(at, total, layers, px_per_m, out: Path, label, subframes=4):
    floor_y = int(H * 0.93)
    span = layers["A_ground"]["span"] * 0.9
    n = int(round(total * FPS))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    cache = {}
    for i in range(n):
        acc = np.zeros((H, W, 3), np.float32)
        pose, _, _ = at((i + 0.5) / FPS)            # one pose per frame: blending two poses makes a double exposure
        for s in range(subframes):
            t = (i + (s + 0.5) / subframes) / FPS
            _, lift, flight = at(t)                 # only the position is blurred across sub-frames
            if flight is not None and not pose.endswith("_air"):
                flight = None                       # sub-frame peeks past take-off/landing: keep the frame's pose grounded
            key = (pose, round(lift * px_per_m), None if flight is None else (flight[0], flight[1], round(flight[2], 2)))
            if key not in cache:
                if len(cache) > 64:
                    cache.clear()
                cache[key] = frame_image(layers, pose, lift, flight, px_per_m, floor_y, span, label)
            acc += cache[key]
        ff.stdin.write((acc / subframes).astype(np.uint8).tobytes())
    ff.stdin.close()
    ff.wait()
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stills-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--jumps", type=int, default=None, help="default: jumpCount from data/5bx-charts.json (10)")
    ap.add_argument("--period", type=float, default=None,
                    help="seconds per jump; default jumpWindowSeconds / jumpCount from the data file (1.2 s)")
    ap.add_argument("--hop-in", type=float, default=4.0, help="centre-of-mass rise in inches (3-4 for Mark)")
    ap.add_argument("--height-m", type=float, default=1.55, help="Mark's standing height, for the pixel scale")
    ap.add_argument("--stand-frac", type=float, default=0.80, help="A-ground standing height as a fraction of frame height")
    ap.add_argument("--compare", action="store_true", help="also render the equal-hold (chart.py-style) version above it")
    a = ap.parse_args()

    data = json.loads((Path(__file__).resolve().parents[2] / "data" / "5bx-charts.json").read_text())
    ex5 = data["charts"][0]["exercises"][4]
    jumps = a.jumps or ex5["jumpCount"]
    period = a.period or ex5["jumpWindowSeconds"] / ex5["jumpCount"]

    stills = find_stills(a.stills_dir)
    stand_px = H * a.stand_frac
    layers = prepare(stills, stand_px, None)
    px_per_m = stand_px / a.height_m
    hop_m = a.hop_in * 0.0254
    at, total, T, v0 = timeline(jumps, period, hop_m, lead_in=0.8, lead_out=0.8)
    label = ("v1.6 TEST · scissor hops from stills, real gravity",
             f"{a.hop_in:g}-in hop · {T:.2f}s in the air ({T * FPS:.1f} frames) · 9.81 m/s² · {period:g}s per jump")
    out = a.out if not a.compare else a.out.with_name(a.out.stem + "_physics.mp4")
    n = render(at, total, layers, px_per_m, out, label)
    report = dict(stills={k: str(v) for k, v in stills.items()}, jumps=jumps, period_s=period, hop_m=round(hop_m, 4),
                  airtime_s=round(T, 4), airtime_frames=round(T * FPS, 2), takeoff_speed_mps=round(v0, 3),
                  px_per_m=round(px_per_m, 1), frames=n, fps=FPS,
                  scales={k: round(v["scale"], 4) for k, v in layers.items()})
    if a.compare:
        at2, total2 = equal_hold_timeline(jumps, period, 0.8, 0.8)
        old = a.out.with_name(a.out.stem + "_equal_hold.mp4")
        render(at2, total2, layers, px_per_m, old,
               ("v1.6 TEST · same stills, equal hold per pose (chart.py style)",
                f"each pose held {period / 3:.2f}s · no arc · 'air' pose sits on the floor"))
        F = FONT
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(old), "-i", str(out), "-filter_complex",
                        "[0:v]scale=960:540[a];[1:v]scale=960:540[b];[a][b]vstack",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", str(a.out)], check=True)
        report["compare"] = dict(top=str(old), bottom=str(out))
    a.out.with_suffix(".hop.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
