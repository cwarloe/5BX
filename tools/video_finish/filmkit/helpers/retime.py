"""Change the speed of part of a 24 fps clip by holding or skipping real frames on a 60 fps timeline (never by blending).
python3 retime.py in.mp4 out.mp4 "0:1 1934:1 1943:1.24 1966:1.55 2166:1.55 2177:1"     frame:speed pairs, 1 = true speed
Used to make jumps fall at real gravity. Do not use it to slow exercise down: it looks like slowed video."""
import subprocess, sys
import cv2, numpy as np


def repeats(n, keys):
    """How many 60 fps frames each of n source frames is shown for."""
    sp = np.interp(np.arange(n), *zip(*keys)); t = np.concatenate([[0], np.cumsum(1 / sp)]) / 24; N = int(round(t[-1] * 60))
    return np.bincount(np.clip(np.searchsorted(t, (np.arange(N) + .5) / 60, side='right') - 1, 0, n - 1), minlength=n)


if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    c = cv2.VideoCapture(sys.argv[1]); n = int(c.get(7)); keys = [tuple(float(v) for v in k.split(':')) for k in sys.argv[3].split()]
    r = repeats(n, keys); print('%.2f s, was %.2f s; %d source frames skipped' % (r.sum() / 60, n / 24, (r == 0).sum()))
    p = subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -threads 3 -preset veryfast -crf 20 -pix_fmt yuv420p'.split() + [sys.argv[2]], stdin=subprocess.PIPE)
    for k in r:
        b = c.read()[1].tobytes()
        for _ in range(k): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
