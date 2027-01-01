"""Cut the person out of a picture. mt(frame) -> mask, 0 to 255. Used by thumbnail.py and by the repo's thumb.py, thumb2.py, look2.py.
Needs the rembg package; it fetches its isnet-general-use model the first time."""
import cv2
from rembg import remove, new_session
_session = new_session('isnet-general-use')


def mt(x):
    return remove(cv2.cvtColor(x, cv2.COLOR_BGR2RGB), session=_session, only_mask=True)
