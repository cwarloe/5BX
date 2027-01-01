"""Turn head23.py's tracking into the cheek tracking the film uses. This step was done by hand for Chart 2 and never saved as a script.
python3 cheek23.py head23.pkl cheek23.pkl L2_s=-18
clip=pixels: how far to lift the point when he is at his highest in the clip, easing to nothing at his lowest (sit-up: his head tips as he rises)."""
import pickle, sys
import numpy as np


def lift(P, px):
    y = P[:, 1]; o = P.copy(); o[:, 1] += px * (y.max() - y) / (y.max() - y.min()); return o


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    T = pickle.load(open(sys.argv[1], 'rb'))
    for a in sys.argv[3:]: k, v = a.split('='); T[k] = lift(T[k], float(v))
    pickle.dump(T, open(sys.argv[2], 'wb'))
