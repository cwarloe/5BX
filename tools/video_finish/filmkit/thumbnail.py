#!/usr/bin/env python3
"""YouTube thumbnail (also the film's title card). python3 thumbnail.py chart2.json OUT.png"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'helpers'))
import cv2, numpy as np
from PIL import Image, ImageDraw
import settings
from look import GRAIN, bw, font, xx, yy
from timing import KitError, W, H
SHAPE = dict(main=dict(image=str, shift=int), behind=[dict(image=str, shift=int, strength=float)], headline=str, second_line=str, strip=str)


def biggest(k, grow):            # keep only the largest shape, which is the person
    n, lb, st, _ = cv2.connectedComponentsWithStats(k); return cv2.dilate((lb == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((grow, grow)))


def make(s, out):
    from matte_fn import mt
    if 'thumbnail' not in s: raise KitError('missing setting "thumbnail"')
    t = s['thumbnail']; settings.check(t, SHAPE, 'thumbnail')
    def cut(q):
        x = cv2.imread(s.path(q['image']))
        if x is None: raise KitError(f'missing picture: {s.path(q["image"])}')
        x = cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA); m = cv2.GaussianBlur(mt(x).astype(np.float32) / 255, (0, 0), .8)
        A = np.float32([[1.02, 0, q['shift']], [0, 1.02, -14]]); f = lambda p: cv2.warpAffine(p, A, (W, H), flags=cv2.INTER_CUBIC)
        return f(m).clip(0, 1)[..., None], f(x).astype(np.float32)
    bg = np.zeros((H, W, 3), np.float32); bg[:] = (186, 220, 236)              # warm cream, with a lighter glow
    g = np.exp(-(((xx - 980) / 420)**2 + ((yy - 330) / 380)**2))[..., None]; bg = bg + (255 - bg) * g * .55
    for q in t['behind']:                                                     # faint black-and-white poses
        m, x = cut(q); k = cv2.morphologyEx((m[..., 0] > .4).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(2, (9, 9)))
        m = m * cv2.GaussianBlur(biggest(k, 11).astype(np.float32), (0, 0), 1.5)[..., None]
        b = np.repeat(bw(x.clip(0, 255).astype(np.uint8))[..., None], 3, 2) * np.float32([.86, .96, 1.03]); bg = bg * (1 - m * q['strength']) + b * m * q['strength']
    m, x = cut(t['main']); m = m * biggest((m[..., 0] > .5).astype(np.uint8), 5)[..., None]
    bg = bg * (1 - .22 * cv2.GaussianBlur(np.roll(m[..., 0], (8, 10), (0, 1)), (0, 0), 9)[..., None])      # soft shadow
    bg = bg * (1 - m) + np.clip((x - 128) * 1.08 + 134, 0, 255) * m
    im = Image.fromarray(cv2.cvtColor(bg.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im); navy, red, cream = (24, 34, 66), (196, 40, 32), (250, 240, 214)
    d.text((28, 212), t['headline'], font=font('Bold', 400), fill=red, anchor='lm', stroke_width=8, stroke_fill=red)
    d.text((38, 478), t['second_line'], font=font('BoldCond', 196), fill=navy, anchor='lm', stroke_width=3, stroke_fill=navy)
    d.rectangle((0, 600, W, H), fill=navy); d.text((40, 660), t['strip'], font=font('BoldCond', 68), fill=cream, anchor='lm')
    o = np.asarray(im).astype(np.float32) + GRAIN[0][..., None] * .35; Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(out)


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    try: make(settings.load(sys.argv[1], need_files=False), sys.argv[2])
    except KitError as e: sys.exit(f'STOPPED: {e}')
