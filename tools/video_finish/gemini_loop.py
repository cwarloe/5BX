"""Turn one 10-second Gemini exercise clip into a seamless loop and a fixed-length file.

Built for the Robbie 1961 Chart 1 Gemini clips (December 23, 2026). Gemini clips
are 1280x720, 24 fps, 240 frames, with a locked camera. The script:

1. checks camera drift with phase correlation (expect under 1 px);
2. finds the start/end pair of frames that match best (the loop seam);
3. joins end back to start with a short optical-flow morph (not a crossfade,
   which shows as a ghosted double image when the poses differ);
4. writes the single loop and a copy repeated out to --seconds.

Usage:
  python gemini_loop.py clip.mp4 OUT_PREFIX [--start A B] [--end A B]
                        [--morph 10] [--seconds 60]

--start / --end give frame ranges to search for the seam. Defaults search the
first 1.5 s and the last 3 s. Always look at the contact sheet afterwards
(OUT_PREFIX_seam.jpg): a low score is not proof the join looks right.
"""

import argparse
import subprocess

import cv2
import numpy as np


def load(path):
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frames.append(frame)
    return frames


def drift(frames):
    g = lambda f: np.float32(cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY))
    first = g(frames[0])
    return [tuple(round(v, 1) for v in cv2.phaseCorrelate(first, g(frames[i]))[0])
            for i in range(0, len(frames), len(frames) // 4)]


def best_seam(frames, start, end):
    small = [cv2.resize(f, (160, 90)).astype(np.int16) for f in frames]
    return min((float(np.abs(small[a] - small[b]).mean()), a, b)
               for a in range(*start) for b in range(*end))


def morph(a, b, n):
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    h, w = a.shape[:2]
    gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    fab, fba = dis.calc(ga, gb, None), dis.calc(gb, ga, None)
    out = []
    for k in range(1, n + 1):
        t = k / (n + 1)
        t = t * t * (3 - 2 * t)  # ease in and out
        ma = cv2.remap(a, gx + t * fba[..., 0], gy + t * fba[..., 1], cv2.INTER_LINEAR,
                       borderMode=cv2.BORDER_REPLICATE)
        mb = cv2.remap(b, gx + (1 - t) * fab[..., 0], gy + (1 - t) * fab[..., 1],
                       cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        out.append(cv2.addWeighted(ma, 1 - t, mb, t, 0))
    return out


def encode(frames, path, fps=24):
    h, w = frames[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                          '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p',
                          '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('clip')
    ap.add_argument('prefix')
    ap.add_argument('--start', nargs=2, type=int)
    ap.add_argument('--end', nargs=2, type=int)
    ap.add_argument('--morph', type=int, default=10)
    ap.add_argument('--seconds', type=float, default=60)
    args = ap.parse_args()

    frames = load(args.clip)
    n = len(frames)
    print('frames', n, 'camera drift (px)', drift(frames))
    start = args.start or [0, 36]
    end = args.end or [n - 72, n]
    score, a, b = best_seam(frames, start, end)
    print(f'seam: frame {b} -> frame {a}, difference {score:.2f} '
          '(under ~3 is near-invisible; 5-7 needs a longer morph and a visual check)')

    loop = frames[a:b + 1] + morph(frames[b], frames[a], args.morph)
    encode(loop, f'{args.prefix}_LOOP.mp4')
    total = int(round(args.seconds * 24))
    encode((loop * (total // len(loop) + 1))[:total], f'{args.prefix}_{int(args.seconds)}s.mp4')
    L = len(loop)
    sheet = [cv2.resize((loop + loop)[i], (240, 135)) for i in range(L - 12, L + 9, 3)]
    cv2.imwrite(f'{args.prefix}_seam.jpg', np.hstack(sheet))
    print(f'loop {L / 24:.2f} s; wrote {args.prefix}_LOOP.mp4, _{int(args.seconds)}s.mp4, _seam.jpg')


if __name__ == '__main__':
    main()
