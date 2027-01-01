"""Quick tests; no video or audio needed. python3 -m pytest tests   or   python3 tests/test_kit.py"""
import copy, json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [ROOT, os.path.join(ROOT, 'helpers')]
import settings, sound, timing
from timing import KitError

FILM = os.path.join(ROOT, 'chart2.json')
RAW = json.load(open(FILM))
# lengths of the real Chart 2 files, so the arithmetic can be checked without them
CLIPS = {'aud/h_leader.mp4': (300, 60), 'c2/L1_v5.mp4': (476, 60), 'c2/L2_s.mp4': (147, 24), 'c2/L3_s.mp4': (191, 24), 'c2/L4_v6.mp4': (3600, 60),
         'c2/intro5_s.mp4': (557, 60), 'c2/round5_s.mp4': (5571, 60), 'c2/fin5_s.mp4': (386, 60)}
VOICE = {'aud2/v0.mp3': 25.547755, 'aud2/v1.mp3': 17.946122, 'aud2/v2.mp3': 17.789388, 'aud2/v3.mp3': 18.755918, 'aud2/v4.mp3': 15.490612, 'aud2/v5.mp3': 23.170612, 'aud2/v9.mp3': 9.247347}
clip = lambda f: dict(zip(('n', 'fps'), CLIPS[f]))


def load(change=None, **k):
    d = copy.deepcopy(RAW)
    if change: change(d)
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(d, f)
    try: return settings.load(f.name, **{'need_files': False, **k})
    finally: os.unlink(f.name)


def film(s, clip=clip): return timing.plan(s, s.secs, VOICE.__getitem__, clip)


def stops(words, fn):
    try: fn()
    except KitError as e: assert words in str(e), f'wrong message: {e}'; return
    raise AssertionError(f'should have stopped with: {words}')


def test_settings_are_checked():
    load()
    stops('missing setting "opening.voice"', lambda: load(lambda d: d['opening'].pop('voice')))
    stops('unknown setting "cards.secnds"', lambda: load(lambda d: d['cards'].update(secnds=3)))
    stops('unknown setting "exercises[1].seconds"', lambda: load(lambda d: d['exercises'][0].update(seconds=120)))    # chart times may not be retyped
    stops('wrong kind of value', lambda: load(lambda d: d['title'].update(seconds='8')))
    stops('exercises, the settings file has 4', lambda: load(lambda d: d['exercises'].pop(0)))
    stops('not in the charts file', lambda: load(lambda d: d.update(chart=9)))
    stops('missing from', lambda: load(need_files=True, media='/nowhere'))
    stops('settings file not found', lambda: settings.load('/nowhere.json'))


def test_chart_numbers_come_from_the_charts_file():
    s = load(); assert s.secs == json.load(open(settings.charts_path()))['timing']['secondsPerExercise']
    assert s.names == ['Toe touching', 'Sit-up', 'Back extension', 'Push-up', 'Running in place']


def test_chart2_timings():
    P = film(load()); S = timing.spans(P['sections'])
    assert P['reps'] == {1: 15, 2: 10, 3: 8} and P['rounds'] == 4 and len(P['sections']) == 54
    assert P['sections'][5] == ['ex1', 58.617, 7.933] and P['sections'][-1] == ['end', 827.467, 17.25]
    assert abs(P['seconds'] - 50683 / 60) < 1e-6
    b = 0
    for n, (a, e) in S.items(): assert abs(a - b) < .02, n; b = e                                                   # no gaps or overlaps


def test_wrong_length_clips_stop_the_build():
    s = load(); bad = lambda f, n: lambda g: dict(n=n, fps=clip(g)['fps']) if g == f else clip(g)
    stops('the chart says 60 s', lambda: film(s, bad('c2/L4_v6.mp4', 3000)))
    stops('longer than the chart time', lambda: film(s, bad('c2/L2_s.mp4', 24 * 150)))
    stops('does not fit', lambda: film(s, bad('c2/round5_s.mp4', 60 * 800)))


def test_frame_choice():
    f = timing.frames_from; c24, c60 = dict(n=10, fps=24), dict(n=25, fps=60)
    assert f(c24, 8, 4) == [8, 9, 0, 1]
    assert f(c60, 0, 11, 'loop') == [0, 2, 5, 8, 10, 12, 15, 18, 20, 22, 0]
    assert f(c60, 0, 4, 3) == [0, 3, 5, 0]
    assert timing.from_second(c60, .2, 9) == [12, 15, 17, 20, 22]                                                     # stops at the end of the clip


def test_chapters():
    s = load(); P = film(s); c = timing.chapters(s, P['sections'], s.names)
    assert c[0] == '0:00 Titles' and c[2] == '0:40 Exercise 1: Toe touching' and c[-1] == '13:47 Well done' and len(c) == 8
    assert timing.clock(3599.9) == '59:59'
    short = [[n, t, d] for n, t, d in P['sections'][:-1]] + [['end', P['sections'][-1][1], 5]]
    stops('10 seconds', lambda: timing.chapters(s, short, s.names))


def test_cues():
    s = load(); P = film(s); sound.check(s, P['sections']); c = sound.calls(s, P['sections']); S = timing.spans(P['sections'])
    assert len(c) == 4 * 3 + 4 * 2 + 3
    assert any(k == 'ten' and abs(t - (S['ex1'][1] - 10)) < 1e-9 for t, k in c)
    def bad(f): q = load(f); return lambda: sound.check(q, P['sections'])
    stops('no moment named "round9.start"', bad(lambda d: d['sound']['calls']['once'].append(['half', 'round9.start', 0])))
    stops('no call named "stop"', bad(lambda d: d['sound']['calls']['once'].append(['stop', 'ex1.start', 0])))
    stops('sound.music[1].from', bad(lambda d: d['sound']['music'][0].update({'from': ['intro.start', 0]})))


def test_retime_holds_real_frames():
    try: from retime import repeats
    except ImportError: return                                                                                       # OpenCV not installed
    r = repeats(24, [(0, 1), (24, 1)]); assert r.sum() == 60 and set(r) == {2, 3}
    assert abs(repeats(240, [(0, 2), (240, 2)]).sum() - 300) <= 1


if __name__ == '__main__':
    for n, f in list(globals().items()):
        if n.startswith('test_'): f(); print('ok  ', n)
