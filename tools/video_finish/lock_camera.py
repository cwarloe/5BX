"""Undo AI-video camera drift (pan + zoom) by pinning an object that must not move.

For floor exercises the shoes stay planted, so their position and size on screen
should be constant. Grok Imagine often zooms/tilts to follow the body anyway.
This script finds the blue shoes in every frame, measures their bounding box,
and warps each frame (scale + translate) so the shoes match the first frame.
Background is near-white, so revealed edges are filled with the clip's own background colour (median of the corners).

Usage:
  python3 lock_camera.py in.mp4 out.mp4 [--region right|left|all] [--report report.csv]

Detection: pixels that are clearly blue (shoe colour) inside the chosen region
of the frame (default: right 40%, where the feet are in a head-left side view).
The tank top is also blue, so keep the region on the feet side.
"""
import argparse, csv, subprocess
import numpy as np
import cv2


def shoe_box(frame, region, anchor="shoes"):
    h, w = frame.shape[:2]
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    if anchor == "shorts":
        # light grey shorts: low saturation, mid-high value (white background is brighter)
        mask = cv2.inRange(hsv, (0, 0, 120), (180, 40, 222))
    else:
        # Shoe blue: hue ~100-125 (OpenCV 0-180), saturated, mid value
        mask = cv2.inRange(hsv, (95, 90, 40), (130, 255, 230))
    if region == "right":
        mask[:, : int(w * 0.6)] = 0
    elif region == "left":
        mask[:, int(w * 0.4):] = 0
    elif region == "bottom":
        mask[: int(h * 0.7), :] = 0
    elif region == "middle":
        mask[:, : int(w * 0.3)] = 0
        mask[:, int(w * 0.7):] = 0
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
    if n <= 1:
        return None
    # keep components with real area; union of the largest few (two shoes)
    comps = sorted(range(1, n), key=lambda i: -stats[i, cv2.CC_STAT_AREA])[:3]
    comps = [i for i in comps if stats[i, cv2.CC_STAT_AREA] > 0.15 * stats[comps[0], cv2.CC_STAT_AREA]]
    x0 = min(stats[i, 0] for i in comps); y0 = min(stats[i, 1] for i in comps)
    x1 = max(stats[i, 0] + stats[i, 2] for i in comps); y1 = max(stats[i, 1] + stats[i, 3] for i in comps)
    return x0, y0, x1, y1


def smooth(a, k=5):
    a = np.asarray(a, float)
    out = a.copy()
    r = k // 2
    for i in range(len(a)):
        out[i] = np.median(a[max(0, i - r): i + r + 1])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--region", default="right", help="right|left|bottom|all: where to look for the anchor")
    ap.add_argument("--head", default="right", help="side of frame the head is on (shorts anchor only)")
    ap.add_argument("--floor-y", type=float, default=None, help="place the locked floor at this y (standard placement)")
    ap.add_argument("--center-x", type=float, default=None, help="place the anchor x at this x")
    ap.add_argument("--height", type=float, default=None, help="scale so the frame-0 anchor size equals this (body anchor: floor-to-head height)")
    ap.add_argument("--window", type=int, default=12, help="frames per window for --anchor body (about 0.5 s)")
    ap.add_argument("--no-scale", action="store_true", help="translation only")
    ap.add_argument("--anchor", default="shoes", help="shoes (blue), shorts (light grey) or body (floor line + standing height, for running)")
    ap.add_argument("--report", default="")
    ap.add_argument("--margin", type=float, default=0.05, help="fraction of frame kept clear on each side")
    a = ap.parse_args()

    cap = cv2.VideoCapture(a.src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    h, w = frames[0].shape[:2]
    f0 = frames[0]
    bg = tuple(int(v) for v in np.median(np.concatenate([f0[:20, :20].reshape(-1, 3), f0[:20, -20:].reshape(-1, 3), f0[-20:, :20].reshape(-1, 3)]), axis=0))
    if a.anchor == "body":
        # Running/jumping: feet move, so pin the floor line (lowest body point over a
        # short window, when some foot is down) and the standing height (floor to
        # highest head point in the window). Both should be constant with a fixed camera.
        B, T, C = [], [], []
        for f in frames:
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            ys, xs = np.where(g < 200)
            B.append(ys.max()); T.append(ys.min()); C.append(np.median(xs))
        B, T, C = map(np.asarray, (B, T, C))
        k = a.window
        n = len(frames)
        fl = np.array([B[max(0, i - k // 2): i + k // 2 + 1].max() for i in range(n)], float)
        hd = np.array([T[max(0, i - k // 2): i + k // 2 + 1].min() for i in range(n)], float)
        cx = np.array([np.median(C[max(0, i - k // 2): i + k // 2 + 1]) for i in range(n)], float)
        fl, hd, cx = smooth(fl, k), smooth(hd, k), smooth(cx, k)
        boxes = [(int(cx[i]) - 1, int(hd[i]), int(cx[i]) + 1, int(fl[i])) for i in range(n)]
    else:
        boxes = [shoe_box(f, a.region, a.anchor) for f in frames]
    # fill gaps with previous
    last = next(b for b in boxes if b is not None)
    for i, b in enumerate(boxes):
        if b is None:
            boxes[i] = last
        last = boxes[i]
    bx = np.array(boxes, float)
    # anchor point: bottom of the box; x = right edge (toe tip) for side views,
    # centre for front views (region bottom) and for the shorts anchor
    if a.anchor == "body":
        ax = bx[:, 0] + 1
    elif a.anchor == "shorts":
        # waistband edge (x1 when the head is to the right, x0 when it is to the left)
        ax = smooth(bx[:, 2] if a.head == "right" else bx[:, 0])
    elif a.region in ("bottom", "all", "middle"):
        ax = smooth((bx[:, 0] + bx[:, 2]) / 2)
    else:
        ax = smooth(bx[:, 2])
    ay = smooth(bx[:, 3])
    size = smooth((bx[:, 2] - bx[:, 0]) + (bx[:, 3] - bx[:, 1])) if a.anchor != "body" else (bx[:, 3] - bx[:, 1])
    s = size[0] / size  # zoom correction relative to frame 0
    s = smooth(s, 9)
    if a.no_scale or a.anchor == "shorts":
        s = np.ones_like(s)  # shorts box changes shape when legs lift; translation only

    # Locking can push parts of the body off-frame (Grok had been reframing to keep
    # them in). Find the full extent of the locked motion and apply ONE fixed
    # zoom-out/offset for the whole clip so everything fits with a margin.
    gx0, gy0, gx1, gy1 = w, h, 0, 0
    for i, f in enumerate(frames):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        ys, xs = np.where(g < 235)
        if len(xs) == 0:
            continue
        for (px, py) in ((xs.min(), ys.min()), (xs.max(), ys.max()), (xs.min(), ys.max()), (xs.max(), ys.min())):
            qx = s[i] * px + (ax[0] - s[i] * ax[i]); qy = s[i] * py + (ay[0] - s[i] * ay[i])
            gx0, gy0, gx1, gy1 = min(gx0, qx), min(gy0, qy), max(gx1, qx), max(gy1, qy)
    m = a.margin
    if a.floor_y is not None:
        # Place to a fixed standard: locked frame-0 scale kept (or set by --height),
        # floor of frame 0 at floor_y, anchor x of frame 0 at center_x.
        fit = 1.0 if not a.height else a.height / float(size[0])
        ox = (a.center_x if a.center_x is not None else w / 2) - fit * ax[0]
        oy = a.floor_y - fit * ay[0]
    else:
        fit = min(1.0, (w * (1 - 2 * m)) / max(1, gx1 - gx0), (h * (1 - 2 * m)) / max(1, gy1 - gy0))
        # centre horizontally, keep a margin at the bottom (floor)
        ox = (w - fit * (gx1 - gx0)) / 2 - fit * gx0
        oy = h * (1 - m) - fit * gy1
    G = np.array([[fit, 0, ox], [0, fit, oy], [0, 0, 1]], np.float64)

    tmp = a.dst + ".tmp.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{w}x{h}", "-r", f"{fps}", "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", tmp],
                           stdin=subprocess.PIPE)
    rows = []
    for i, f in enumerate(frames):
        # scale about the current anchor, then move anchor to the reference anchor
        L = np.array([[s[i], 0, ax[0] - s[i] * ax[i]],
                      [0, s[i], ay[0] - s[i] * ay[i]], [0, 0, 1]], np.float64)
        M = (G @ L)[:2].astype(np.float32)
        out = cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_LANCZOS4,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=bg)
        enc.stdin.write(out.tobytes())
        rows.append((i, round(i / fps, 3), *boxes[i], round(float(M[0, 0]), 4),
                     round(float(M[0, 2]), 1), round(float(M[1, 2]), 1)))
    enc.stdin.close(); enc.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", a.src, "-map", "0:v", "-map", "1:a?",
                    "-c", "copy", a.dst], check=True)
    import os; os.remove(tmp)
    if a.report:
        with open(a.report, "w", newline="") as fh:
            wr = csv.writer(fh)
            wr.writerow(["frame", "t", "shoe_x0", "shoe_y0", "shoe_x1", "shoe_y1", "scale", "dx", "dy"])
            wr.writerows(rows)
    print(f"{len(frames)} frames; fixed fit {fit:.3f}; per-frame zoom fix {s.min():.3f}-{s.max():.3f}; "
          f"anchor drift x {ax.min():.0f}-{ax.max():.0f}, y {ay.min():.0f}-{ay.max():.0f}")


if __name__ == "__main__":
    main()
