"""The sound mix: narration, coach calls, music, room, projector and footsteps, placed from the section timings."""
import json, subprocess, wave
import numpy as np
from timing import KitError, spans
SR = 48000


def anchors(s, sections):
    """Named moments cues can hang on: ex1.start, card2.end, ex3.middle, round2.jump_start ..."""
    A = {}
    def name(n, a, b): A.update({f'{n}.start': a, f'{n}.end': b, f'{n}.middle': (a + b) / 2})
    for n, (a, b) in spans(sections).items(): name(n, a, b)
    i = len(s['exercises']); e = s['exercises'][-1]
    if e['kind'] == 'run':
        for k, (_, t, d) in enumerate([x for x in sections if x[0] == f'ex{i}'][1:], 1):
            name(f'round{k}', t, t + d); A[f'round{k}.jump_start'] = t + e['jump_start']; A[f'round{k}.jump_end'] = t + e['jump_end']
    return A


def calls(s, sections):
    """[(time, call name)] for every coach call."""
    A = anchors(s, sections); c = s['sound']['calls']; o = []
    plain = [f'ex{i}' for i, e in enumerate(s['exercises'], 1) if e['kind'] != 'run']; rounds = sorted({k.split('.')[0] for k in A if k.startswith('round')}, key=lambda r: int(r[5:]))
    for who, rules in ((plain, c['each_exercise']), (rounds, c['each_round'])):
        for w in who:
            for say, at, plus in rules: o.append((say, f'{w}.{at}', plus))
    o += [tuple(x) for x in c['once']]
    for say, at, _ in o:
        if say not in c['clips']: raise KitError(f'sound.calls: there is no call named "{say}"')
        if at not in A: raise KitError(f'sound.calls: there is no moment named "{at}"')
    return [(A[at] + plus, say) for say, at, plus in o]


def check(s, sections):
    """Everything that can be wrong with the cues, without loading any audio."""
    calls(s, sections); A = anchors(s, sections); names = set()
    for i, m in enumerate(s['sound']['music'], 1):
        if 'ends_at' not in m and not ('from' in m and 'to' in m): raise KitError(f'sound.music[{i}] needs "from" and "to", or "ends_at"')
        for k in ('from', 'to', 'ends_at'):
            if k in m and m[k][0] not in A and m[k][0] not in names: raise KitError(f'sound.music[{i}].{k}: there is no moment named "{m[k][0]}"')
        if 'name' in m: names.add(m['name'] + '.start')


def level(x, db):
    """Bring x to a set loudness: average level of the parts that are not silence."""
    b = x[:len(x) // 4800 * 4800].reshape(-1, 4800); r = np.sqrt((b**2).mean(1)); r = r[r > r.max() * .1]
    return x * 10**(db / 20) / np.sqrt((r**2).mean())


def ramp(x, a=.02, b=.02):
    x = x.copy(); a, b = int(a * SR), int(b * SR); x[:a] *= np.linspace(0, 1, a); x[len(x) - b:] *= np.linspace(1, 0, b); return x


def mix(s, sections, out):
    z = s['sound']; A = anchors(s, sections); N = int((sections[-1][1] + sections[-1][2]) * SR); raw = {}
    def load(f):
        if f not in raw: raw[f] = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', s.path(f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32)
        return raw[f].copy()
    V, M, X = (np.zeros(N, np.float32) for _ in range(3))                       # voice, music, effects
    def put(B, x, t, g=1.):
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        n = min(len(x), N - i); B[i:i + n] += x[:n] * g
    db = lambda v: 10**(v / 20)
    # narration and coach calls
    say = lambda e, t: put(V, ramp(level(load(e['voice']), z['voice_db'])), t)
    say(s['opening'], A['open.start'] + s['opening']['voice_delay'])
    for i, e in enumerate(s['exercises'], 1): say(e, A[f'card{i}.start'] + s['cards']['voice_delay'])
    say(s['ending'], A['end.start'] + s['ending']['voice_delay'])
    c = level(load(z['calls']['file']), z['voice_db']); C = {k: ramp(c[int(a * SR):int(b * SR)], .01, .05) for k, (a, b) in z['calls']['clips'].items()}
    for t, k in calls(s, sections): put(V, C[k], t)
    # music
    for i, m in enumerate(z['music'], 1):
        x = level(load(m['file']), m['db']); at = lambda k: A[m[k][0]] + m[k][1]
        if 'ends_at' in m: a = at('ends_at') - len(x) / SR                      # the whole tune, finishing at this moment
        else:
            a, o = at('from'), m.get('offset', 0); n = at('to') - a
            if o + n > len(x) / SR + .01: raise KitError(f'sound.music[{i}]: {m["file"]} is too short: needs {o + n:.1f} s, has {len(x) / SR:.1f} s')
            x = x[-int(n * SR):] if m.get('last_part') else x[int(o * SR):int((o + n) * SR)]
        put(M, ramp(x, *m['fade']), a)
        if 'name' in m: A[m['name'] + '.start'] = a
    # projector under the old film, quiet gym under the colour
    def bed(x, a, b, v, f=.25):
        n = int((A[b] - A[a]) * SR); put(X, ramp(np.tile(x, n // len(x) + 1)[:n], f, f), A[a], db(v))
    pj, rm = level(load(z['projector']['file']), 0), level(load(z['room']['file']), 0); E = range(1, len(s['exercises']) + 1)
    bed(pj, 'leader.start', 'open.start', z['projector']['leader_db']); bed(pj, 'open.start', 'open.end', z['projector']['film_db'])
    for i in E: bed(pj, f'card{i}.start', f'demo{i}.end', z['projector']['film_db'])
    bed(pj, 'end.start', 'end.end', z['projector']['ending_db'])
    for i in E: bed(rm, f'ex{i}.start', 'fin.end' if s['exercises'][i - 1]['kind'] == 'run' else f'ex{i}.end', z['room']['db'])
    b = z['beep']; t = np.arange(int(b['seconds'] * SR)) / SR; put(X, ramp(np.sin(2 * np.pi * b['hz'] * t).astype(np.float32), .002, .002), b['at'], b['gain'])
    if s['exercises'][-1]['kind'] == 'run': footsteps(s, sections, z['steps'], load, lambda x, t, g: put(X, x, t, g))
    # music dips under the voice
    d = z['ducking']; h = 480; env = np.array([np.abs(V[i:i + h]).max() for i in range(0, N, h)]) > d['threshold']
    want = np.where(np.convolve(env, np.ones(d['hold_blocks']), 'same') > 0, db(d['db']), 1.); g = np.empty_like(want); y = 1.
    for i, x in enumerate(want): y += (x - y) * (d['down'] if x < y else d['up']); g[i] = y
    M *= np.interp(np.arange(N), np.arange(len(g)) * h, g).astype(np.float32)
    O = V + M + X; peak = np.abs(O).max(); print('mix peak %.2f (voice %.2f, music %.2f, effects %.2f)' % (peak, *(np.abs(B).max() for B in (V, M, X))))
    if peak > 1.4: O = np.tanh(O)
    w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(O * z['mix_gain'], -1, 1) * 32767).astype('<i2').tobytes()); w.close()


def footsteps(s, sections, z, load, put):
    """One sneaker sound per real foot landing. times file: {part: [[second, kind]]}; kind 9 = a jump, both feet."""
    x = load(z['file']); H = []; r = np.random.default_rng(z['seed']); T = json.load(open(s.path(z['times']))); k = 0
    for h in z['hits']: q = x[int((h - .02) * SR):int((h + .30) * SR)]; H.append(ramp(q / np.abs(q).max(), .004, .12))
    R = [t for n, t, _ in sections if n == f'ex{len(s["exercises"])}']; fin = next(t for n, t, _ in sections if n == 'fin')
    for part, t in [('intro', R[0])] + [('round', t) for t in R[1:]] + [('finish', fin)]:
        for a, kind in T[z['parts'][part]]:
            hit = H[k % len(H)]; k += 1; g = 10**(r.normal(z['jump_db'] if kind == 9 else z['run_db'], z['spread_db']) / 20); put(hit, t + a - .02, g)
            if kind == 9: put(H[(k + 3) % len(H)], t + a + .012, g * .7)
