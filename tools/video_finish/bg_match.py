#!/usr/bin/env python3
"""Match one clip's studio background, region by region, to another clip's.

A single colour gain (grade_match.py) can only fix the overall grey. Clips from
different providers are also lit differently across the frame (one darker and warmer
on the left, another brighter at the top), so a cut between them still shows a
colour shift. This measures a low-resolution background map of each frame from the
strips left and right of the person (filling the person's columns by interpolation), and
multiplies the frame by target_surface / frame_surface. Gains are smoothed over time
so bridges that change light during the clip do not flicker. The person gets the
same correction as the background around them, so skin and clothes stay consistent.

Used by chart_film.py for the run's jump block (owner, 2026-12-12: "it goes from a
blue to a pinkish color back to a yellow"). Not a background replacement: nothing is
cut out or composited.

  python3 bg_match.py TARGET.mp4 SOURCE.mp4 OUT.mp4 [--keep-x 380:900]
"""
import argparse, subprocess
import cv2, numpy as np

GW, GH = 64, 36                     # analysis grid


def _cells(frame, keep):
    small = cv2.resize(frame, (GW, GH), interpolation=cv2.INTER_AREA).astype(np.float32)
    xs = np.arange(GW) * frame.shape[1] / GW
    use = (xs < keep[0]) | (xs > keep[1])
    yy, xx = np.mgrid[0:GH, 0:GW]
    m = np.broadcast_to(use, (GH, GW))
    return small[m], xx[m] / GW, yy[m] / GH


def _design(x, y):
    return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], 1)


def fit(frame, keep):
    """Low-res background map (GH x GW x 3): the strips beside the person as measured,
    the person's columns filled by straight-line interpolation along each row, then blurred."""
    small = cv2.resize(frame, (GW, GH), interpolation=cv2.INTER_AREA).astype(np.float32)
    xs = (np.arange(GW) + .5) * frame.shape[1] / GW
    use = (xs < keep[0]) | (xs > keep[1])
    xi = np.arange(GW)
    out = small.copy()
    for r in range(GH):
        for c in range(3):
            out[r, ~use, c] = np.interp(xi[~use], xi[use], small[r, use, c])
    return cv2.GaussianBlur(out, (0, 0), 2.0)


def surface(m, w, h):
    return cv2.resize(m.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)


def target_coef(frames, keep):
    return np.median(np.stack([fit(f, keep) for f in frames[::max(1, len(frames) // 24)]]), 0)


def match(frames, tcoef, keep, smooth=9):
    """Return frames corrected so their background surface equals tcoef's."""
    coefs = np.stack([fit(f, keep) for f in frames])
    k = np.ones(smooth) / smooth
    pad = smooth // 2
    padded = np.pad(coefs, ((pad, pad), (0, 0), (0, 0), (0, 0)), mode='edge')
    sm = np.stack([padded[i:i + smooth].mean(0) for i in range(len(frames))])
    h, w = frames[0].shape[:2]
    tgt = surface(tcoef, w, h)
    out = []
    for f, c in zip(frames, sm):
        g = tgt / np.maximum(surface(c, w, h), 1.0)
        out.append(np.clip(f.astype(np.float32) * g, 0, 255).astype(np.uint8))
    return out


def read(path):
    cap = cv2.VideoCapture(path); fr = []
    while True:
        ok, f = cap.read()
        if not ok: return fr
        fr.append(f)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('target'); ap.add_argument('source'); ap.add_argument('out')
    ap.add_argument('--keep-x', default='380:900', help='x range (px) holding the person; excluded from the fit')
    a = ap.parse_args()
    keep = tuple(int(v) for v in a.keep_x.split(':'))
    t = read(a.target); s = read(a.source)
    o = match(s, target_coef(t, keep), keep)
    h, w = o[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}',
                          '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                          '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
    for f in o: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
