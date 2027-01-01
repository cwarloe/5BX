"""Masks of the two clean frames either side of the doubled hand in Chart 1's toe-touch loop: aud/a102.npy, aud/a108.npy, which handfix.py needs.
Run in the working folder with aud/L1.mp4 and the repo's seg.py and film.py beside it."""
import numpy as np
from matte_fn import mt

if __name__ == '__main__':
    from seg import loop
    L = loop(1)
    for k in (102, 108): np.save(f'aud/a{k}.npy', mt(L[k]))
