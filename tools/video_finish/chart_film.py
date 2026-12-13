#!/usr/bin/env python3
"""Build one full chart film from accepted, graded loops.

Order: opening card (level table) -> for each exercise: a "next up" card that already
plays the exercise dimmed, then the exercise with title/tip block, countdown ring and
pencil head -> end card. Exercise times, names, counts, the level table and the
run's jump rule are read from data/5bx-charts.json. Clip paths and the run plan come
from a config in configs/ (see chart1_film_2026-12-12.json).

Layout follows the owner's layout decisions of 2026-11-28 (style B1): fixed-width
title block top left with one continuous slanted right edge, tip in italics on the
orange bar, countdown ring top right (r 77, centre y 97, 24 px from the edge),
pencil head bottom left (84 px), bottom-right corner left empty for the YouTube
watermark, no rep counter. Mark keeps each clip's native framing (no re-placement).

  python3 chart_film.py configs/chart1_film_2026-12-12.json OUT.mp4
  python3 chart_film.py CONFIG OUT.png --still SECONDS [SECONDS ...]   # check frames
"""
import argparse, json, os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA = json.load(open(os.path.join(ROOT, 'data', '5bx-charts.json')))
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
FONTS = os.path.join(ROOT, 'sprites', 'assets', 'fonts')
BAR_B, BAR_BI, BAR_M = (os.path.join(FONTS, f) for f in
                        ('BarlowCondensed-Bold.ttf', 'BarlowCondensed-BoldItalic.ttf', 'BarlowCondensed-Medium.ttf'))
GREEN, ORANGE, CREAM = (41, 55, 14), (180, 71, 1), (247, 243, 230)
CARD_BG = (224, 223, 221)          # the graded studio grey (RGB)
BRAND = os.environ.get('CFC_LOCKUP', '/home/claude/film/assets/lockup_white.png')  # Drive 1gwZbv8qFI-uemcHvFkBzhadz54NRp-fP

W, H = 1280, 720
F = lambda path, size: ImageFont.truetype(path, size)


# ---------- overlay plumbing ----------
class Patch:
    """An RGBA overlay cropped to its visible box, ready to composite onto BGR frames."""
    def __init__(self, rgba):
        a = np.array(rgba)
        ys, xs = np.nonzero(a[..., 3])
        if len(ys) == 0:
            self.empty = True; return
        self.empty = False
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        self.x, self.y = x0, y0
        crop = a[y0:y1, x0:x1].astype(np.uint16)
        self.al = crop[..., 3:4]
        self.bgr = crop[..., 2::-1] * self.al           # premultiplied BGR
        self.inv = 255 - self.al

    def on(self, frame):
        if self.empty: return frame
        h, w = self.al.shape[:2]
        roi = frame[self.y:self.y + h, self.x:self.x + w]
        roi[:] = ((roi.astype(np.uint16) * self.inv + self.bgr + 127) // 255).astype(np.uint8)
        return frame


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]


def wrap_two(d, s, f, width):
    """One line if it fits; else break at the natural pause nearest the middle."""
    if text_w(d, s, f) <= width: return [s]
    words = s.split(); best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        pause = words[i - 1][-1] in ',:;.'
        score = abs(text_w(d, a, f) - text_w(d, b, f)) - (400 if pause else 0)
        if max(text_w(d, a, f), text_w(d, b, f)) <= width and (best is None or score < best[0]):
            best = (score, [a, b])
    return best[1] if best else [s]


# ---------- exercise screen pieces ----------
def title_block(num, name, tip, width):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    ft, fi = F(ANTON, 38), F(BAR_BI, 27)
    lines = wrap_two(d, tip, fi, width - 60)
    y0, th = 22, 60
    tip_h = 12 + 30 * len(lines)
    total = th + tip_h
    slant = 0.24
    def right(y): return width - slant * (y - y0)
    d.polygon([(0, y0), (right(y0), y0), (right(y0 + th), y0 + th), (0, y0 + th)], fill=GREEN + (240,))
    d.polygon([(0, y0 + th), (right(y0 + th), y0 + th), (right(y0 + total), y0 + total), (0, y0 + total)],
              fill=ORANGE + (240,))
    d.text((22, y0 + 6), f'{num}  {name.upper()}', font=ft, fill=CREAM)
    for k, ln in enumerate(lines):
        d.text((24, y0 + th + 5 + 30 * k), ln, font=fi, fill=CREAM)
    return Patch(im)


def needed_title_width(chart):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    return max(460, max(text_w(d, f"{e['n']}  {e['name'].upper()}", F(ANTON, 38)) + 22 + 40 + 30
                        for e in chart['exercises']))


def ring(remaining, total):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    r, cx, cy = 77, W - 24 - 77, 97
    d.ellipse((cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7), fill=CREAM + (232,))
    d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=(205, 205, 198, 235), width=11)
    p = max(0.0, min(1.0, remaining / total))
    if p > 0:
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=ORANGE + (255,), width=11)
    s = f'{remaining // 60}:{remaining % 60:02d}'
    f = F(ANTON, 44); b = d.textbbox((0, 0), s, font=f)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), s, font=f, fill=GREEN)
    return Patch(im)


def pencil_head():
    lk = Image.open(BRAND).convert('RGBA')
    head = lk.crop((1680, 130, 2120, 560))
    head = head.resize((round(head.width * 84 / head.height), 84), Image.LANCZOS)
    im = Image.new('RGBA', (W, H)); im.alpha_composite(head, (18, H - 18 - 84))
    return Patch(im)


# ---------- cards ----------
def opening_card(chart):
    im = Image.new('RGB', (W, H), CARD_BG); d = ImageDraw.Draw(im)
    d.text((64, 34), f"5BX  CHART {chart['id']}", font=F(ANTON, 72), fill=GREEN)
    d.text((66, 128), 'Find your level. Start at D–.', font=F(BAR_BI, 34), fill=ORANGE)
    ex = chart['exercises']; levels = chart['levels']
    order = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-']
    order = [k for k in order if k in levels]
    ages = {}
    for g in chart.get('ageGroups', []): ages.setdefault(g['level'], []).append(g['label'])
    cols = [('Level', 110)] + [(str(e['n']), 118) for e in ex] + [('Age', 120)]
    x0, y0, rh = 64, 176, 25
    fh, fb, fm = F(BAR_B, 25), F(BAR_B, 24), F(BAR_M, 22)
    # header: numbers plus short names
    x = x0
    for k, (c, w) in enumerate(cols):
        d.text((x, y0), c, font=fh, fill=GREEN)
        if 1 <= k <= len(ex):
            for j, part in enumerate(wrap_two(d, ex[k - 1]['name'], F(BAR_M, 16), w - 10)):
                d.text((x, y0 + 28 + 16 * j), part, font=F(BAR_M, 16), fill=(90, 96, 80))
        x += w
    tw = sum(w for _, w in cols)
    y = y0 + rh + 40
    d.line([(x0, y - 3), (x0 + tw, y - 3)], fill=GREEN, width=2)
    prev = None
    for lv in order:
        if prev and prev[0] != lv[0]:
            d.line([(x0, y + 1), (x0 + tw, y + 1)], fill=(150, 152, 140), width=1); y += 4
        v = levels[lv]; vals = [lv] + [str(n) for n in v['reps']] + [str(v['steps'])] + [', '.join(ages.get(lv, []))]
        x = x0
        for k, (c, w) in enumerate(cols):
            d.text((x, y), vals[k], font=fb if k == 0 else fm, fill=GREEN if k == 0 else (40, 40, 36))
            x += w
        y += rh; prev = lv
    d.line([(x0, y + 2), (x0 + tw, y + 2)], fill=GREEN, width=2)
    mins = [s // 60 for s in DATA['timing']['secondsPerExercise']]
    x = x0
    for k, (c, w) in enumerate(cols):
        t = 'Minutes' if k == 0 else (str(mins[k - 1]) if k <= len(mins) else f"{DATA['timing']['totalSeconds'] // 60} total")
        d.text((x, y + 8), t, font=fb, fill=ORANGE); x += w
    lk = Image.open(BRAND).convert('RGBA')
    lk = lk.resize((round(lk.width * 150 / lk.height), 150), Image.LANCZOS)
    im.paste(lk, (W - lk.width - 10, H - 150 - 4), lk)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def end_card(chart):
    im = Image.new('RGB', (W, H), CARD_BG); d = ImageDraw.Draw(im)
    lk = Image.open(BRAND).convert('RGBA')
    lk = lk.resize((1100, round(lk.height * 1100 / lk.width)), Image.LANCZOS)
    im.paste(lk, ((W - lk.width) // 2, 150), lk)
    s = f"Chart {chart['id']} complete."
    f = F(BAR_BI, 40); d.text(((W - text_w(d, s, f)) / 2, 540), s, font=f, fill=ORANGE)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def next_panel(num, name, tip, seconds):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 560, H), fill=(18, 24, 8, 200))
    d.text((60, 170), 'NEXT', font=F(BAR_B, 34), fill=ORANGE + (255,))
    d.text((60, 210), str(num), font=F(ANTON, 120), fill=CREAM + (255,))
    nf = F(ANTON, 54)
    for k, ln in enumerate(wrap_two(d, name.upper(), nf, 440)):
        d.text((150, 236 + 62 * k), ln, font=nf, fill=CREAM + (255,))
    mins = f'{seconds // 60} minute' + ('s' if seconds // 60 != 1 else '')
    d.text((62, 380), mins, font=F(BAR_B, 34), fill=ORANGE + (255,))
    tf = F(BAR_BI, 30)
    for k, ln in enumerate(wrap_two(d, tip, tf, 460)):
        d.text((62, 430 + 36 * k), ln, font=tf, fill=CREAM + (255,))
    return Patch(im)


def countdown(n):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    f = F(ANTON, 150); s = str(n); b = d.textbbox((0, 0), s, font=f)
    d.text((280 - (b[2] - b[0]) / 2 - b[0], 520 - b[1]), s, font=f, fill=ORANGE + (255,))
    return Patch(im)


# ---------- sources ----------
def read_range(path, a, b):
    cap = cv2.VideoCapture(path); cap.set(cv2.CAP_PROP_POS_FRAMES, a)
    for _ in range(b - a):
        ok, f = cap.read()
        if not ok: raise RuntimeError(f'{path}: ran out at frame')
        yield f


def loop_from(path, start):
    n = int(cv2.VideoCapture(path).get(cv2.CAP_PROP_FRAME_COUNT))
    i = start % n
    while True:
        yield from read_range(path, i, n); i = 0


def run_stream(spec, chart):
    """Run section: jog strides with a jump block after every `jumpEvery` counts."""
    ex5 = chart['exercises'][4]; jog = spec['jog']; blk = spec['block']
    cap = cv2.VideoCapture(jog['src']); cyc = []
    for _ in range(jog['cycle_frames']):
        cyc.append(cap.read()[1])
    phases = [p for p in range(jog['cycle_frames']) if p != jog['drop_phase']]
    sp = jog['start_phase']
    stride = [cyc[(sp + k) % jog['cycle_frames']] for k in range(jog['cycle_frames'])
              if (sp + k) % jog['cycle_frames'] in phases]
    srcs = {'clip02': blk['clip02'], 'scissor': blk['scissor']}
    block = [f for name, a, b in blk['parts'] for f in read_range(srcs[name], a, b)]
    if blk.get('bg_match'):
        # match the block's studio light, region by region, to the jog's (bg_match.py)
        import bg_match
        keep = tuple(blk.get('bg_keep_x', (380, 900)))
        block = bg_match.match(block, bg_match.target_coef(stride, keep), keep, smooth=1)
    return stride, block, ex5['jumpEvery']


def run_frames(stride, block, every, total):
    n = 0; steps = 0
    while n < total:
        for f in stride:
            if n >= total: return
            yield f; n += 1
        steps += 1
        if steps % every == 0:
            if n + len(block) > total: continue        # never start a jump set the clock would cut
            for f in block:
                yield f; n += 1


def grok_pair(spec):
    """Run section from the approved Grok run + scissor pair (same angle, build, background).
    Returns (run_loop_frames, jump_block_frames, insert_index_in_loop, frames_per_count)."""
    def rd(path):
        cap = cv2.VideoCapture(path); fr = []
        while True:
            ok, f = cap.read()
            if not ok: return fr
            fr.append(f)
    run, sc = rd(spec['run']), rd(spec['scissor'])
    a, b = spec['run_loop']
    loop_idx = list(range(a, b + 1))
    blk_idx = [i for x, y in spec['block'] for i in range(x, y)]
    def head(f):
        m = (765 - f.astype(np.int16).sum(2)) > 60; m[:20] = False
        return -float(np.nonzero(m)[0].min())
    def trim(frames, idx, offset, guard):
        # gravity check (owner 2026-12-12: "he looks like he is hovering"): Grok holds each bounce's
        # top ~1 frame longer than a body falling at 9.8 m/s^2 would. Drop one frame per bounce
        # beside the apex (offset +1 = on the way down, -1 = on the way up).
        h = [head(frames[i]) for i in idx]
        drop = set()
        for k in range(1, len(h) - 1):
            if h[k] >= h[k - 1] and h[k] > h[k + 1] and guard <= k + offset < len(h) - guard:
                drop.add(k + offset)
        return [i for k, i in enumerate(idx) if k not in drop]
    n0 = len(loop_idx)
    loop = [run[i] for i in loop_idx]
    block = [sc[i] for i in blk_idx]
    ins_pos = next(k for k, i in enumerate(loop_idx) if i >= spec['insert_at'])
    sp = spec.get('speed')             # gravity check (owner 2026-12-12, "he looks like he is hovering"):
    if sp:                             # measured head arcs vs 9.8 m/s^2; speed up with flow in-betweens
        import morph
        n1 = round(len(loop) / sp['run']); ins_pos = round(ins_pos * n1 / len(loop))
        loop = morph.retime(loop, n1, cyclic=True)
        block = morph.retime(block, round(len(block) / sp['switch']))
    spec = dict(spec, frames_per_count=spec['frames_per_count'] * len(loop) / n0)
    # one grade for both clips: white studio -> the chart's grey (same target as grade_match.py)
    tgt = np.array(spec.get('grade_to', [221, 223, 224]), np.float32)
    def lut_for(frames):    # each clip graded from its own background (r07: Flow and Grok whites differ)
        bg = np.median(np.concatenate([f[:120].reshape(-1, 3) for f in frames[::12]]), 0).astype(np.float32)
        return [np.clip(np.arange(256) * g, 0, 255).astype(np.uint8) for g in tgt / bg]
    def stats(frames):
        xs, hs, fl = [], [], []
        for f in frames:
            m = (765 - f.astype(np.int16).sum(2)) > 60; m[:20] = False
            ys, x = np.nonzero(m)
            xs.append(np.median(x)); hs.append(ys.max() - ys.min()); fl.append(np.percentile(ys, 99.5))
        return np.array(xs), np.median(hs), np.median(fl)
    _, run_h, run_floor = stats(loop)
    def fix(frames):
        luts = lut_for(frames)
        # hold the body on one spot (Grok's run sways ~50 px) and give both clips the run's
        # size and floor line (the switch clip is 3.6 % smaller and 15 px higher)
        out = []
        xs, h, floor = stats(frames)
        z = run_h / h
        xs = np.convolve(np.pad(xs, 6, mode='edge'), np.ones(13) / 13, 'valid')
        for f, x in zip(frames, xs):
            M = np.float32([[z, 0, spec['center_x'] - x * z], [0, z, run_floor - floor * z]])
            g = cv2.warpAffine(f, M, (f.shape[1], f.shape[0]), borderMode=cv2.BORDER_REPLICATE)
            out.append(cv2.merge([cv2.LUT(c, l) for c, l in zip(cv2.split(g), luts)]))
        return out
    return fix(loop), fix(block), ins_pos, spec['frames_per_count']


def pair_frames(loop, block, ins, fpc, every, total, start=0):
    n = 0; i = start; since = 0
    while n < total:
        yield loop[i]; n += 1; since += 1
        i = (i + 1) % len(loop)
        if i == ins and since >= every * fpc and n + len(block) <= total:
            for f in block:
                yield f; n += 1
            since = 0


def zoomed(frames, z, anchor_y, keep=(300, 980)):
    """Back the camera off: shrink the frame by z around (W/2, anchor_y) and fill the new
    border with the frame's own studio-light map (bg_match.fit), feathered so no edge shows."""
    import bg_match
    w, h = int(W * z), int(H * z)
    x0, y0 = int(W / 2 - W / 2 * z), int(anchor_y - anchor_y * z)
    ramp = np.zeros((H, W), np.float32)
    ramp[y0:y0 + h, x0:x0 + w] = 1
    ramp = cv2.GaussianBlur(ramp, (0, 0), 6)
    ramp[y0 + 12:y0 + h - 12, x0 + 12:x0 + w - 12] = 1
    a = ramp[..., None]
    rows = np.arange(36)
    use = (rows < 3) | (rows > 32)          # floor moves: wall above him, floor below him
    for f in frames:
        sm = cv2.resize(f, (64, 36), interpolation=cv2.INTER_AREA).astype(np.float32)
        m = sm.copy()
        for c in range(64):
            for k in range(3):
                m[~use, c, k] = np.interp(rows[~use], rows[use], sm[use, c, k])
        m = cv2.GaussianBlur(m, (0, 0), 1.5)
        bg = bg_match.surface(m, W, H)
        canvas = bg.copy()
        canvas[y0:y0 + h, x0:x0 + w] = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
        yield (canvas * a + bg * (1 - a)).astype(np.uint8)


# ---------- assembly ----------
def build(cfg, out, stills=None):
    chart = DATA['charts'][cfg['chart'] - 1]
    fps = cfg['fps']; secs = DATA['timing']['secondsPerExercise']
    card_n = DATA['appDefaults']['transitionSeconds'] * fps
    tw = needed_title_width(chart); head = pencil_head()
    tips = []
    for e, c in zip(chart['exercises'], cfg['exercises']):
        tips.append(c['tip'].format(every=e.get('jumpEvery', ''), count=e.get('jumpCount', '')))
    rings = {}
    def ring_at(rem, tot):
        if (rem, tot) not in rings: rings[(rem, tot)] = ring(rem, tot)
        return rings[(rem, tot)]

    def sections():
        op = opening_card(chart)
        for _ in range(cfg['opening_seconds'] * fps): yield op, 'open'
        run = None
        for i, (e, c) in enumerate(zip(chart['exercises'], cfg['exercises'])):
            total = secs[i] * fps
            if 'grok_pair' in c:
                loop, block, ins, fpc = grok_pair(c['grok_pair'])
                card_src = iter([loop[(ins - card_n + k) % len(loop)] for k in range(card_n)])
                body = pair_frames(loop, block, ins, fpc, e['jumpEvery'], total, start=ins)
            elif 'jog' in c:
                stride, block, every = run_stream(c, chart)
                lead = stride * (card_n // len(stride) + 1)
                card_src = iter(lead[-card_n:])
                body = run_frames(stride, block, every, total)
            else:
                src = loop_from(c['src'], 0)
                if c.get('zoom'):
                    src = zoomed(src, c['zoom'], c.get('zoom_anchor_y', 620))
                card_src = src; body = src
            panel = next_panel(e['n'], e['name'], tips[i], secs[i])
            for k in range(card_n):
                f = (next(card_src).astype(np.uint16) * 105 // 255).astype(np.uint8)
                panel.on(f)
                left = (card_n - k + fps - 1) // fps
                if left <= 3: countdown(left).on(f)
                yield f, 'card'
            tb = title_block(e['n'], e['name'], tips[i], tw)
            for k in range(total):
                f = next(body).copy()
                if k < 8:
                    g = 105 + (255 - 105) * (k + 1) // 8
                    f = (f.astype(np.uint16) * g // 255).astype(np.uint8)
                rem = secs[i] - k // fps
                tb.on(f); ring_at(rem, secs[i]).on(f); head.on(f)
                yield f, f'ex{e["n"]}'
        en = end_card(chart)
        for _ in range(cfg['end_seconds'] * fps): yield en, 'end'

    if stills:
        want = {round(s * fps): s for s in stills}; last = max(want)
        for n, (f, tag) in enumerate(sections()):
            if n in want:
                cv2.imwrite(out.replace('.png', f'_{want[n]:07.1f}s_{tag}.png'), f)
            if n >= last: break
        return
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                          '-r', str(fps), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                          '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    prev = None; n = 0; tags = {}
    for f, tag in sections():
        if prev is not None and tag != prev[1] and tag in ('card', 'end'):
            pass
        tags.setdefault(tag, [n, n]); tags[tag][1] = n
        p.stdin.write(f.tobytes()); n += 1; prev = (f, tag)
        if n % 1200 == 0: print(f'{n} frames ({n / fps / 60:.1f} min)', flush=True)
    p.stdin.close(); p.wait()
    print('frames', n, 'seconds', n / fps)
    for t, (a, b) in tags.items(): print(f'  {t}: {a / fps:.1f}s - {b / fps:.1f}s')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('config'); ap.add_argument('out')
    ap.add_argument('--still', nargs='+', type=float, help='write PNGs at these seconds instead of a video')
    a = ap.parse_args()
    build(json.load(open(a.config)), a.out, a.still)
