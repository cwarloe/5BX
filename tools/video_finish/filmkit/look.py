"""The picture style every film shares: old-film look, title lettering, facial flush, clip reading and the 60 fps writer."""
import subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from timing import FPS, W, H, KitError

FONT = '/usr/share/fonts/truetype/adf/GilliusADF-%s.otf'      # Linux package: fonts-adf-gillius
_r = np.random.default_rng(7)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGNETTE = 1 - .42 * (((xx - W/2) / (W/2))**2 + ((yy - H/2) / (H/2))**2)**1.3 / 2
GRAIN = [cv2.GaussianBlur(_r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8) * 13 for _ in range(12)]


def film(g, seed, k=1.):
    """Grey picture -> scratched, flickering, weaving 16 mm look. Same seed = same scratches. k = strength."""
    r = np.random.default_rng(1000 + seed)
    M = np.float32([[1, 0, r.normal(0, .5) * k], [0, 1, r.normal(0, .8) * k]])
    g = cv2.warpAffine(g.astype(np.float32), M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    g = g * VIGNETTE * (1 + r.normal(0, .018) * k) + GRAIN[r.integers(12)] * k
    for _ in range(r.poisson(1.1 * k)):                         # dust
        c = (int(r.integers(W)), int(r.integers(H)))
        cv2.ellipse(g, c, (int(r.integers(1, 4)), int(r.integers(1, 3))), float(r.integers(180)), 0, 360, float(r.choice([25, 225])), -1)
    if r.random() < .10 * k:                                    # scratch
        x = int(r.integers(W)); cv2.line(g, (x, 0), (x + int(r.integers(-3, 4)), H), 215., 1)
    if r.random() < .03 * k:                                    # hair
        p = np.cumsum(r.normal(0, 5, (14, 2)), 0) + [r.integers(W), r.integers(H)]
        cv2.polylines(g, [p.astype(np.int32)], False, 30., 1, cv2.LINE_AA)
    g = np.clip(g, 0, 255)
    return np.clip(np.stack([g * .90, g * .97, g * 1.02], -1), 0, 255).astype(np.uint8)


def bw(x):
    g = cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    return np.clip((g - .5) * 1.12 + .5, 0, 1) * 235 + 8


def fade(g, i, n, a, b):
    return g * min(1, (i + 1) / a if a else 1, (n - i) / b if b else 1)


def font(name, size):
    try:
        return ImageFont.truetype(FONT % name, size, layout_engine=ImageFont.Layout.BASIC)
    except OSError:
        raise KitError(f'font not found: {FONT % name} (install the Gillius ADF fonts)')


def check_width(s, f, size):
    if font(f, size).getlength(s) > W - 40: raise KitError(f'card text is too wide for the screen: "{s}". Give the exercise a shorter "card_name"')


def text(lines, base):
    """lines: (words, font, size, y, brightness). Centred, with a soft shadow."""
    im = Image.new('L', (W, H), 0); o = base.copy(); d = ImageDraw.Draw(im)
    for s, f, size, y, v in lines:
        d.rectangle((0, 0, W, H), fill=0); fo = font(f, size); w = d.textlength(s, font=fo)
        d.text(((W - w) / 2, y), s, font=fo, fill=255)
        a = cv2.GaussianBlur(np.asarray(im).astype(np.float32) / 255, (0, 0), .9)
        b = np.roll(cv2.GaussianBlur(a, (0, 0), 2.5), (4, 4), (0, 1)); o = o * (1 - .65 * b)
        o = o * (1 - a) + v * a
    return o


def flush(x, c, s, r):
    """Facial flush: colour only, on skin only, around a tracked cheek c. s: 0 = as filmed, 1 = strong. r = patch size."""
    if abs(s) < .02: return x
    cx, cy = c; hx, hy = int(r[0] * 2.1), int(r[1] * 2.5); x0, y0 = max(0, int(cx) - hx), max(0, int(cy) - hy)
    q = x[y0:y0 + 2*hy, x0:x0 + 2*hx]; h, w = q.shape[:2]
    lab = cv2.cvtColor(q.astype(np.float32) / 255, cv2.COLOR_BGR2LAB); Y, X = np.mgrid[y0:y0 + h, x0:x0 + w]
    m = np.exp(-(((X - cx) / r[0])**2 + ((Y - cy) / r[1])**2)**1.5)
    L, a, b = cv2.split(lab); skin = ((L > 34) & (a > 5) & (a < 34) & (b > 4) & (b < 36)).astype(np.float32)
    m = (m * cv2.GaussianBlur(skin, (0, 0), 1.1 if r[0] < 24 else 2.2)).astype(np.float32) * s
    lab[..., 1] += 8 * m; lab[..., 0] -= 2.2 * m; lab[..., 2] += 1.2 * m
    o = x.copy(); o[y0:y0 + h, x0:x0 + w] = (cv2.cvtColor(lab, cv2.COLOR_LAB2BGR) * 255 + .5).clip(0, 255).astype(np.uint8)
    return o


def read(path, idx=None):
    """Yield the frames numbered idx (all frames if None), one at a time, so a long clip never sits in memory."""
    c = None; at = -1; x = None
    for i in (idx if idx is not None else iter(int, 1)):        # iter(int, 1) = forever
        if idx is None: i = at + 1
        if c is None or i < at: c = cv2.VideoCapture(path); at = -1
        while at < i:
            if not c.grab():
                if idx is None and at >= 0: return
                raise KitError(f'{path}: frame {i} does not exist (the clip ends at frame {at})')
            at += 1; x = None
        if x is None: x = c.retrieve()[1]
        yield x


class Writer:
    """Writes one 60 fps piece of the film. All pieces share these encoder settings, so they join without re-encoding."""
    def __init__(s, path, crf=20):
        # -threads is fixed so the file does not depend on how many processors the computer has;
        # -g 9000 -sc_threshold 0 stops the faint pulse every few seconds
        s.p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 3 -preset veryfast '
                               f'-crf {crf} -g 9000 -sc_threshold 0 -pix_fmt yuv420p -video_track_timescale 15360'.split() + [path], stdin=subprocess.PIPE)
        s.t = s.n = 0
    def raw(s, x): s.p.stdin.write(x.tobytes()); s.n += 1       # one 60 fps frame
    def put(s, x):                                              # one 24 fps frame, held for 2 or 3 frames
        s.t += 1
        for _ in range(round(s.t * 2.5) - s.n): s.raw(x)
    def close(s):
        s.p.stdin.close()
        if s.p.wait(): raise KitError('ffmpeg failed while writing the picture')
