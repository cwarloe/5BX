#!/usr/bin/env python3
"""Find where two clips join best, by comparing the person's outline frame against frame.

Use it in the EDIT stage to pick cut points between two clips of the same person on a plain
background, e.g. a run loop and a jump loop, or two single-side leg-raise clips that should meet
at a shared neutral pose. Both clips should already be placed to the same standard
(lock_camera.py with the same --floor-y/--center-x/--height), or the scores mean little.

Score = silhouette IoU (0..1). Rough guide from Chart 1 EX05: >= 0.85 cuts invisibly,
0.75-0.85 reads as a quick pose change (fine mid-hop), < 0.7 shows a jump.
A high score does not guarantee a seamless *moving* join: also check the direction of motion
just before and after the cut (the --motion column) and watch it at normal speed.

Examples
  join_finder.py run.mp4 jump.mp4                       # best A->B cuts anywhere
  join_finder.py run.mp4 jump.mp4 --a-range 60:200 --b-range 0:40
  join_finder.py jump.mp4 run.mp4 --top 5 --sheet joins.png
"""
import argparse
import cv2
import numpy as np


def load(path):
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    if not frames:
        raise SystemExit(f"no frames read from {path}")
    return frames


def silhouette(frame, thresh=30, size=(104, 120)):
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    bg = np.median(np.concatenate([g[:30, :30].ravel(), g[:30, -30:].ravel()]))
    m = (g < bg - thresh).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    ys, xs = np.where(m)
    if len(ys) == 0:
        return np.zeros(size[::-1], np.float32)
    h, w = g.shape
    # fixed crop around the frame centre so position differences count against the score
    y0, y1 = int(h * 0.06), int(h * 0.98)
    x0, x1 = int(w * 0.25), int(w * 0.75)
    return cv2.resize(m[y0:y1, x0:x1].astype(np.float32), size)


def rng(spec, n):
    if not spec:
        return range(n)
    a, b = spec.split(":")
    return range(int(a or 0), min(int(b or n), n))


def motion(masks, i):
    """Vertical centre-of-mass velocity of the outline at frame i (pixels/frame, + = down)."""
    def cy(m):
        ys = np.where(m > 0.5)[0]
        return ys.mean() if len(ys) else 0.0
    j0, j1 = max(i - 1, 0), min(i + 1, len(masks) - 1)
    return (cy(masks[j1]) - cy(masks[j0])) / max(j1 - j0, 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("clip_a", help="outgoing clip (cut OUT of this one)")
    p.add_argument("clip_b", help="incoming clip (cut INTO this one)")
    p.add_argument("--a-range", help="frames of A to consider, start:end")
    p.add_argument("--b-range", help="frames of B to consider, start:end")
    p.add_argument("--top", type=int, default=8)
    p.add_argument("--sheet", help="write a contact sheet of the best join to this PNG")
    a = p.parse_args()

    A, B = load(a.clip_a), load(a.clip_b)
    MA = np.array([silhouette(f) for f in A])
    MB = np.array([silhouette(f) for f in B])
    ar, br = list(rng(a.a_range, len(A))), list(rng(a.b_range, len(B)))
    sub = MB[br]
    results = []
    for i in ar:
        iou = (MA[i] * sub).sum((1, 2)) / np.maximum(np.maximum(MA[i], sub).sum((1, 2)), 1)
        for k in np.argsort(-iou)[:3]:
            results.append((float(iou[k]), i, br[k]))
    results.sort(reverse=True)
    seen, out = set(), []
    for s, i, j in results:
        if (i // 3, j // 3) in seen:
            continue
        seen.add((i // 3, j // 3))
        out.append((s, i, j))
        if len(out) >= a.top:
            break
    print("score  A_frame -> B_frame   motionA  motionB   (+ = moving down, px/frame)")
    for s, i, j in out:
        print(f"{s:.3f}  {i:7d} -> {j:<7d}  {motion(MA, i):7.2f}  {motion(MB, j):7.2f}")

    if a.sheet and out:
        _, i, j = out[0]
        tiles = []
        for f in [A[k] for k in range(max(i - 3, 0), i + 1)] + [B[k] for k in range(j, min(j + 4, len(B)))]:
            tiles.append(cv2.resize(f, (256, 144)))
        cv2.imwrite(a.sheet, np.hstack(tiles))
        print(f"sheet: {a.sheet} (A {max(i-3,0)}..{i} then B {j}..)")


if __name__ == "__main__":
    main()
