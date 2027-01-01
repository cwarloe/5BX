"""Count left-foot lifts in a run clip by watching the dark shoe against the empty room. python3 count.py plate.png run.mp4 [t1.mp4 ...]
The shoe area below fits Robbie's Chart 1 run (1280x720); change it for another person or camera."""
import sys
import cv2, numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
Y0, Y1, X0, X1 = 560, 690, 650, 720          # right of screen = his left shoe


def lifts(clip, plate):
    P = plate.astype(int)[Y0:Y1, X0:X1]; c = cv2.VideoCapture(clip); y = []
    while True:
        ok, x = c.read()
        if not ok: break
        x = x[Y0:Y1, X0:X1]; dark = (x.max(2) < 95) & (np.abs(x.astype(int) - P).sum(2) > 90); r = np.where(dark.sum(1) > 4)[0]
        y.append(Y0 + r.max() if len(r) else Y0)
    y = gaussian_filter1d(np.array(y, float), 2); return find_peaks(-y, prominence=3)[0], y


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    P = cv2.imread(sys.argv[1])
    for f in sys.argv[2:]: up, y = lifts(f, P); np.save(f.rsplit('.', 1)[0] + '_y.npy', y); print(f, 'left-foot lifts', len(up), up.tolist())
