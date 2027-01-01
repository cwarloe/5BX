#!/usr/bin/env python3
"""Build a whole follow-along film from one settings file.
  python3 build_film.py chart2.json              picture, sound, finished film, chapters
  python3 build_film.py chart2.json --check      only check the settings and print the timings
  --out FOLDER  --media FOLDER  --only picture|sound|join"""
import argparse, json, os, pickle, shutil, subprocess, sys
import cv2, numpy as np
import settings, sound
from timing import KitError, FPS, W, H, plan, spans, clock, chapters, frames_from, from_second
from look import film, bw, fade, text, check_width, flush, read, Writer

SOFT = .75        # old-film strength on moving pictures; cards and titles use 1


def seconds(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True)
    try: return float(r.stdout)
    except ValueError: raise KitError(f'cannot read {path}: {r.stderr.strip()}')


def probe(path):
    c = cv2.VideoCapture(path); d = dict(n=int(c.get(7)), fps=round(c.get(5)))
    if not d['n']: raise KitError(f'cannot read the video {path}')
    if (int(c.get(3)), int(c.get(4))) != (W, H): raise KitError(f'{path} must be {W}x{H}')
    if d['fps'] not in (24, 60): raise KitError(f'{path} is {d["fps"]} frames a second; the kit takes 24 or 60')
    return d


class Picture:
    def __init__(s, cfg, P, out):
        s.c, s.P, s.out, s.parts = cfg, P, out, []
        s.clip = lambda f: probe(cfg.path(f))
        t = cv2.imread(cfg.path(cfg['title']['image']))
        if t is None or t.shape[:2] != (H, W): raise KitError(f'the title image must be a {W}x{H} picture')
        s.title = cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32) - cfg['title']['darken']

    def part(s, name, fn, crf=20):
        o = Writer(f'{s.out}/{name}.mp4', crf); fn(o); o.close(); s.parts.append(f'{name}.mp4'); print('  ', name, clock(o.n / FPS), flush=True)
    def copy(s, name, f): shutil.copy(s.c.path(f), f'{s.out}/{name}.mp4'); s.parts.append(f'{name}.mp4')

    def moving(s, e, start, n):
        """(file, frame numbers) for n film frames of an exercise. start = film frame, or a second for the run."""
        if e['kind'] == 'run': return e['round'], from_second(s.clip(e['round']), start, n)
        return e['clip'], frames_from(s.clip(e['clip']), start, n, 'loop' if e['kind'] == 'loop' else e['demo_repeat_frames'])
    def old(s, o, shots, seed, n):
        """Write shots as black-and-white film, holding the last picture if they run out. n = frames wanted."""
        k = 0; x = None
        for f, idx in shots:
            for x in read(s.c.path(f), idx[:n - k]): o.put(film(bw(x), seed + k, SOFT)); k += 1
        while k < n: o.put(film(bw(x), seed + k, SOFT)); k += 1

    def build(s):
        c, P = s.c, s.P
        s.copy('leader', c['leader']); n = P['title']
        s.part('title', lambda o: [o.put(film(fade(s.title, i, n, 8, 8), 400 + i)) for i in range(n)])
        o = c['opening']; shots = [s.moving(c['exercises'][q['exercise'] - 1], q['start'], P['shot']) for q in o['clips']]
        shots += [(q['clip'], from_second(s.clip(q['clip']), q['start_second'], q['frames'])) for q in o['then']]
        s.part('open', lambda o: s.old(o, shots, 5000, P['open']))
        f, idx = shots[-1]; s.last = next(read(c.path(f), idx[-1:]))           # the picture the ending holds on
        for i, e in enumerate(c['exercises'], 1):
            s.part(f'card{i}', lambda o: s.card(o, i, e)); n = P['demo'][i]
            if e['kind'] == 'run': s.run(i, e, n)
            else:
                s.part(f'demo{i}', lambda o: s.old(o, [s.moving(e, e['demo_start_frame'], n)], 1000 * i, n))
                if e['kind'] == 'take': s.copy(f'loop{i}', e['clip'])
                else: s.part(f'loop{i}', lambda o: s.loop(o, i, e), 15)
        s.part('end', s.end)
        open(f'{s.out}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in s.parts))
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{s.out}/list.txt', '-c', 'copy', f'{s.out}/pic.mp4'])
        got = probe(f'{s.out}/pic.mp4')['n']; want = round(P['seconds'] * FPS)
        if got != want: raise KitError(f'the picture has {got} frames but the plan says {want}')

    def card(s, o, i, e):
        f, idx = s.moving(e, e['card_second'] if e['kind'] == 'run' else e['card_frame'], 1); n = s.P['card']
        g = cv2.GaussianBlur(bw(next(read(s.c.path(f), idx))), (0, 0), 7) * .36
        g = text([(s.c['cards']['top_line'], 'BoldCond', 96, 196, 215), (s.c.names[i - 1].upper(), 'BoldCond', 150, 318, 238)], g)
        for k in range(n): o.put(film(fade(g, k, n, 6, 6), 600 + i * 100 + k))

    def track(s, e, f):
        """Cheek positions for one clip, from the tracking file."""
        t = pickle.load(open(s.c.path(e['flush']['track']), 'rb')); k = os.path.splitext(os.path.basename(f))[0]
        if k not in t: raise KitError(f'{e["flush"]["track"]} has no tracking for {k}')
        return t[k]
    def loop(s, o, i, e):
        """All repetitions as one continuous take, so there is no step at each restart."""
        r = s.P['reps'][i]; c = s.clip(e['clip']); w = o.put if c['fps'] == 24 else o.raw; u = e.get('flush')
        if u:
            T = s.track(e, e['clip'])
            if len(T) != c['n']: raise KitError(f'exercise {i}: flush tracking has {len(T)} frames, the clip has {c["n"]}')
        for q in range(r):
            for k, x in enumerate(read(s.c.path(e['clip']))):
                w(flush(x, T[k], u['start'] + (u['end'] - u['start']) * (q + k / c['n']) / r, u['patch']) if u else x)

    def run(s, i, e, n):
        d = e['demo']; a = int(n * d['run_share']); sec = lambda t, m: s.moving(e, t, m)
        shots = [sec(d['run_second'], a), sec(e['jump_start'] - d['seconds_before_jumps'], n - a)]
        left = n - sum(len(x[1]) for x in shots)
        if left: shots.append(sec(d['run_second'], left))
        s.part(f'demo{i}', lambda o: s.old(o, shots, 7000, n))
        u = e.get('flush'); q = s.P['rounds']; z = u and u['end'] - u['start']
        def piece(name, f, s0, s1):
            if not u: return s.copy(name, f)
            N, R = s.track(e, f); at = {j: p for j, p, _ in R}             # tracked only where the picture changes
            if N != s.clip(f)['n']: raise KitError(f'{f}: flush tracking is for a clip of {N} frames')
            def fn(o):
                for j, x in enumerate(read(s.c.path(f))):
                    if j in at: b = flush(x, at[j] + u['shift'], s0 + (s1 - s0) * j / N, u['patch'])
                    o.raw(b)
            s.part(name, fn, 14)
        l = u or dict(start=0, end=0, finish_end=0); z = z or 0
        piece(f'intro{i}', e['intro'], l['start'], l['start'])
        for k in range(q): piece(f'round{i}_{k}', e['round'], l['start'] + z * k / q, l['start'] + z * (k + 1) / q)
        piece(f'fin{i}', e['finish'], l['end'], l['finish_end'])

    def end(s, o):
        """Hold on his last picture, dissolve to the title card, then THE END over it, then black."""
        c = s.last.astype(np.float32); g0 = bw(s.last); tc = s.title; te = text([('THE END', 'BoldCond', 230, 214, 245)], tc * .38)
        n, a0 = s.P['end'], s.P['end_card']; a1 = a0 + 72
        for i in range(n):
            if i < a0: g = g0
            elif i < a1: q = min(1, (i - a0) / 20); g = g0 * (1 - q) + tc * q
            else: q = min(1, (i - a1) / 14); g = tc * (1 - q) + te * q
            if i > n - 34: g = g * max(0, (n - 6 - i) / 28)
            x = film(g.astype(np.float32), 20000 + i, SOFT if i < a0 else 1.)
            if i < 14: q = (i + 1) / 15; x = (c * (1 - q) + x * q).astype(np.uint8)
            o.put(x)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('settings'); a.add_argument('--media'); a.add_argument('--out', default='out'); a.add_argument('--check', action='store_true')
    a.add_argument('--only', choices=('picture', 'sound', 'join')); a = a.parse_args()
    s = settings.load(a.settings, a.media); P = plan(s, s.secs, lambda f: seconds(s.path(f)), lambda f: probe(s.path(f)))
    for n in s.names: check_width(n.upper(), 'BoldCond', 150)
    ch = chapters(s, P['sections'], s.names); sound.check(s, P['sections'])
    for n, (b, e) in spans(P['sections']).items(): print(f'{n:8}{clock(b):>6}  {e - b:7.2f} s')
    print('film length', clock(P['seconds']), '| repetitions', P['reps'], '| running rounds', P.get('rounds', 0)); print('\n'.join(ch))
    if a.check: return
    os.makedirs(a.out, exist_ok=True); json.dump(P['sections'], open(f'{a.out}/pic.json', 'w')); open(f'{a.out}/chapters.txt', 'w').write('\n'.join(ch) + '\n')
    if a.only in (None, 'picture'): Picture(s, P, a.out).build()
    if a.only in (None, 'sound'): sound.mix(s, P['sections'], f'{a.out}/mix.wav')
    if a.only in (None, 'join'):
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', f'{a.out}/pic.mp4', '-i', f'{a.out}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                               '-af', s['sound']['join_filter'], '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-movflags', '+faststart', f'{a.out}/{s["output"]}'])
        print('finished:', f'{a.out}/{s["output"]}')


if __name__ == '__main__':
    try: main()
    except KitError as e: sys.exit(f'STOPPED: {e}')
