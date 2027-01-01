"""Cut him out of every frame of the foot-switch jump clip: hop.mp4 -> hopA.npy, which assemble_round.py needs. Run in the clip folder."""
import cv2, numpy as np
from matte_fn import mt

if __name__ == '__main__':
    c = cv2.VideoCapture('hop.mp4'); A = []
    while True:
        ok, x = c.read()
        if not ok: break
        A.append(mt(x))
    if not A: raise SystemExit('STOPPED: hop.mp4 not found or unreadable')
    np.save('hopA.npy', np.stack(A)); print('hopA.npy', len(A), 'frames')
