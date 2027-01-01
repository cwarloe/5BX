"""All the arithmetic of a film: how long each part lasts, which frames are used, chapter times. No video or audio needed here."""
import math
W, H, FPS = 1280, 720, 60        # picture size and finished frame rate; the black-and-white film runs at 24


class KitError(Exception):
    """A problem the person running the kit has to fix. The message says what."""


def held(n24):                   # 24 fps frames -> 60 fps frames
    return round(n24 * 2.5)


def frames_from(clip, start, n, wrap=None):
    """Which frames of a clip make n frames of 24 fps film. clip = dict(n, fps).
    24 fps clip: start is a frame number and the clip repeats. 60 fps clip: see below."""
    if clip['fps'] == 24: return [(start + i) % clip['n'] for i in range(n)]
    if wrap == 'loop':           # 60 fps loop: every 2.5th frame, repeating
        m = round(clip['n'] / 2.5); return [min(round((start + i) % m * 2.5), clip['n'] - 1) for i in range(n)]
    m = wrap or 10**9            # 60 fps single take: first `wrap` film frames, repeating; None = never repeat, stop at the end
    o = [math.ceil((start + i) % m * 2.5) for i in range(n)]
    return [k for k in o if k < clip['n']]


def from_second(clip, sec, n):
    """n film frames of a 60 fps clip starting at a time in seconds (fewer if the clip ends first)."""
    b = int(sec * 60); return [b + k for k in (math.ceil(i * 2.5) for i in range(n)) if b + k < clip['n']]


def plan(s, secs, length, clip):
    """Work out the whole film. secs = exercise times from the charts file, length(file) = seconds of audio, clip(file) = dict(n, fps).
    Returns sections [[name, start, seconds]], and the frame and repetition counts the builder needs."""
    P = dict(sections=[], demo={}, reps={}); t = [0.]
    def add(name, frames, start=None, step=True):
        P['sections'].append([name, round(t[0] if start is None else start, 3), round(frames / FPS, 3)])
        if step: t[0] += frames / FPS
    add('leader', clip(s['leader'])['n'])
    P['title'] = round(s['title']['seconds'] * 24); add('title', held(P['title']))
    o = s['opening']; v0 = length(o['voice'])
    P['shot'] = round((o['clips_until'] + o['voice_delay']) / len(o['clips']) * 24)
    P['open'] = round((v0 + o['voice_delay'] + o['after_voice']) * 24); add('open', held(P['open']))
    k = s['cards']; P['card'] = round(k['seconds'] * 24)
    for i, (e, target) in enumerate(zip(s['exercises'], secs), 1):
        add(f'card{i}', held(P['card']))
        D = P['demo'][i] = round((length(e['voice']) + (k['voice_delay'] + k['after_voice']) - k['seconds']) * 24)
        if D < 24: raise KitError(f'exercise {i}: the narration is too short to leave a demonstration')
        add(f'demo{i}', held(D))
        if e['kind'] == 'take':
            n = clip(e['clip'])['n']; add(f'ex{i}', n); got = n / FPS
            if abs(got - target) > 1: raise KitError(f'exercise {i}: the single take is {got:.1f} s but the chart says {target} s')
        elif e['kind'] == 'loop':
            c = clip(e['clip']); one = c['n'] / c['fps']; r = P['reps'][i] = max(1, round(target / one)); t0 = t[0]
            to60 = held if c['fps'] == 24 else int
            for q in range(r): P['sections'].append([f'ex{i}', round(t0 + to60(q * c['n']) / FPS, 3), round(one, 3)])
            t[0] += to60(r * c['n']) / FPS; got = r * one
            if abs(got - target) > one / 2 + .01: raise KitError(f'exercise {i}: one loop is {one:.1f} s, longer than the chart time of {target} s allows')
        else:
            a, b = clip(e['intro'])['n'], clip(e['round'])['n']; q = P['rounds'] = round((target - a / FPS) / (b / FPS))
            if q < 1: raise KitError(f'exercise {i}: one running round does not fit in {target} s')
            for n in [a] + [b] * q: add(f'ex{i}', n)
            add('fin', clip(e['finish'])['n'])
    z = s['ending']; v9 = length(z['voice'])
    P['end'] = round((v9 + z['seconds_after_voice']) * 24); P['end_card'] = round((v9 - z['card_before_voice_ends']) * 24)
    add('end', held(P['end'])); P['seconds'] = t[0]
    return P


def spans(sections):
    """{name: (start, end)}, joining repeats of the same name."""
    o = {}
    for n, t, d in sections: o[n] = (o[n][0] if n in o else t, t + d)
    return o


def clock(t): return '%d:%02d' % divmod(int(t), 60)


def chapters(s, sections, names):
    """YouTube chapter lines. YouTube needs the first at 0:00, at least three, and 10 seconds or more each."""
    S = spans(sections); m = [(0., s['chapters']['start']), (S['open'][0], s['chapters']['open'])]
    m += [(S[f'card{i}'][0], f'Exercise {i}: {n}') for i, n in enumerate(names, 1)]
    m.append((S['end'][0], s['chapters']['end'])); stop = S['end'][1]
    for (a, n), b in zip(m, [x[0] for x in m[1:]] + [stop]):
        if int(b) - int(a) < 10: raise KitError(f'chapter "{n}" is shorter than the 10 seconds YouTube needs')
    return [f'{clock(a)} {n}' for a, n in m]
