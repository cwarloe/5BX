"""Reads one film's settings file and checks it before anything is built."""
import json, os
from timing import KitError
HERE = os.path.dirname(os.path.abspath(__file__))
num = (int, float)
# What a settings file must contain. A type, a dict (nested) or a list with one example item. "?" at the end of a name = may be left out.
LOOP = dict(kind=str, clip=str, voice=str, card_frame=int, demo_start_frame=int, **{'card_name?': str, 'demo_repeat_frames?': int, 'flush?': dict(track=str, start=num, end=num, patch=[num])})
RUN = dict(kind=str, intro=str, round=str, finish=str, voice=str, card_second=num, jump_start=num, jump_end=num, landings_per_jump=int,
           demo=dict(run_second=num, run_share=num, seconds_before_jumps=num),
           **{'card_name?': str, 'flush?': dict(track=str, start=num, end=num, finish_end=num, patch=[num], shift=[num])})
SHOT = dict(frames=int, clip=str, start_second=num)
SHAPE = dict(
    chart=int, output=str, leader=str, title=dict(image=str, seconds=num, darken=num),
    opening=dict(voice=str, voice_delay=num, after_voice=num, clips_until=num, clips=[dict(exercise=int, start=num)], then=[SHOT]),
    cards=dict(top_line=str, seconds=num, voice_delay=num, after_voice=num), exercises=list,
    ending=dict(voice=str, voice_delay=num, seconds_after_voice=num, card_before_voice_ends=num),
    chapters=dict(start=str, open=str, end=str),
    sound=dict(voice_db=num, music=list, ducking=dict(db=num, threshold=num, hold_blocks=int, down=num, up=num), mix_gain=num, join_filter=str,
               calls=dict(file=str, clips=dict, each_exercise=list, each_round=list, once=list),
               projector=dict(file=str, leader_db=num, film_db=num, ending_db=num), room=dict(file=str, db=num),
               beep=dict(at=num, hz=num, seconds=num, gain=num),
               **{'steps?': dict(file=str, hits=[num], times=str, parts=dict(intro=str, round=str, finish=str), run_db=num, jump_db=num, spread_db=num, seed=int)}),
    **{'thumbnail?': dict})
MUSIC = {'file': str, 'db': num, 'fade': [num], 'from?': list, 'to?': list, 'offset?': num, 'ends_at?': list, 'last_part?': bool, 'name?': str}


def check(v, shape, where):
    """Fail with the exact name of a missing, misspelt or wrongly typed setting."""
    if isinstance(shape, dict):
        if not isinstance(v, dict): raise KitError(f'setting "{where}" must be a group {{...}}')
        known = {k.rstrip('?'): k for k in shape}
        for k in v:
            if k not in known and not k.startswith('_'): raise KitError(f'unknown setting "{where}.{k}" (misspelt?)'.replace('".', '"'))
        for k, full in known.items():
            if k in v: check(v[k], shape[full], f'{where}.{k}'.lstrip('.'))
            elif full == k: raise KitError(f'missing setting "{where}.{k}"'.replace('".', '"'))
    elif isinstance(shape, list):
        if not isinstance(v, list) or not v: raise KitError(f'setting "{where}" must be a list [...] with something in it')
        for i, x in enumerate(v): check(x, shape[0], f'{where}[{i + 1}]')
    elif not isinstance(v, shape) or (isinstance(v, bool) and shape is not bool):
        raise KitError(f'setting "{where}" has the wrong kind of value: {v!r}')


def charts_path():
    """data/5bx-charts.json, looked for in this folder and every folder above it."""
    d = HERE
    while True:
        p = os.path.join(d, 'data', '5bx-charts.json')
        if os.path.exists(p): return p
        if d == os.path.dirname(d): raise KitError('data/5bx-charts.json not found in this folder or any folder above it')
        d = os.path.dirname(d)


class Settings(dict):
    """The settings plus what the charts file says: self.secs (exercise times), self.names (card names), self.path(file)."""
    def path(self, f): return os.path.join(self.media, f)


def load(path, media=None, charts=None, need_files=True):
    if not os.path.exists(path): raise KitError(f'settings file not found: {path}')
    try: s = Settings(json.load(open(path)))
    except ValueError as e: raise KitError(f'{path} is not valid JSON: {e}')
    check(s, SHAPE, '')
    for i, e in enumerate(s['exercises'], 1):
        if not isinstance(e, dict) or e.get('kind') not in ('loop', 'take', 'run'): raise KitError(f'exercises[{i}].kind must be "loop", "take" or "run"')
        check(e, RUN if e['kind'] == 'run' else LOOP, f'exercises[{i}]')
        if e['kind'] == 'take' and ('flush' in e or 'demo_repeat_frames' not in e): raise KitError(f'exercises[{i}]: a "take" needs demo_repeat_frames, and its flush must already be in the clip')
    for i, m in enumerate(s['sound']['music'], 1): check(m, MUSIC, f'sound.music[{i}]')
    runs = [i for i, e in enumerate(s['exercises'], 1) if e['kind'] == 'run']
    if runs and (runs != [len(s['exercises'])]): raise KitError('only the last exercise can be a "run"')
    if runs and 'steps' not in s['sound']: raise KitError('missing setting "sound.steps" (needed for a run)')
    # chart numbers come from the charts file, never from the settings file
    d = json.load(open(charts or charts_path())); s.secs = d['timing']['secondsPerExercise']
    c = next((c for c in d['charts'] if c['id'] == s['chart']), None)
    if c is None: raise KitError(f'chart {s["chart"]} is not in the charts file')
    if len(c['exercises']) != len(s['exercises']): raise KitError(f'chart {s["chart"]} has {len(c["exercises"])} exercises, the settings file has {len(s["exercises"])}')
    for q in s['opening']['clips']:
        if not 1 <= q['exercise'] <= len(s['exercises']): raise KitError(f'opening.clips: there is no exercise {q["exercise"]}')
    s.names = [e.get('card_name', x['name']) for e, x in zip(s['exercises'], c['exercises'])]; s.chart_run = c['exercises'][-1]
    s.media = media or os.path.join(os.path.dirname(os.path.abspath(path)), 'media')
    if need_files:
        gone = [f for f in files(s) if not os.path.exists(s.path(f))]
        if gone: raise KitError(f'missing from {s.media}: ' + ', '.join(gone))
        if runs:                                                # jumps heard must match the chart
            n = sum(k == 9 for _, k in json.load(open(s.path(s['sound']['steps']['times'])))[s['sound']['steps']['parts']['round']])
            j, k = s.chart_run['jumpCount'], s['exercises'][-1]['landings_per_jump']
            if n != j * k: raise KitError(f'{n} jump landings in the steps file; the chart needs {j} {s.chart_run["jumpName"]} with {k} landings each')
    return s


def files(s):
    """Every media file the settings file names (thumbnail stills are checked by thumbnail.py)."""
    o = set()
    def walk(v):
        for x in (v.values() if isinstance(v, dict) else v if isinstance(v, list) else ()):
            if isinstance(x, str) and os.path.splitext(x)[1] in ('.mp4', '.mp3', '.png', '.pkl', '.json'): o.add(x)
            else: walk(x)
    walk({k: v for k, v in s.items() if k not in ('output', 'thumbnail')})
    return sorted(o)
