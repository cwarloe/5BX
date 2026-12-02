"""YouTube chapters, captions, description and a narration cue sheet for one rendered level.

Pure functions over the renderer's timeline (level_plan.Segment list): no media. render_level.py writes the
outputs next to each MP4:

  <name>.chapters.txt     paste into the YouTube description (first line 0:00, every chapter >= 10 s)
  <name>.srt              captions: what the narrator will say (cards, 3-2-1, scissor warnings), not every count
  <name>.description.md   ready-to-paste description: summary, today's targets, chapters, how to use, credits
  <name>.cues.json        timed narration cue sheet (ids match the voice line list), for the audio step

Numbers come from data/5bx-charts.json through the timeline; wording comes from video/level_cards.json.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

MIN_CHAPTER_S = 10.0  # YouTube's minimum chapter length


@dataclass
class Cue:
    t: float          # seconds from the start of the video
    dur: float        # how long the caption stays up
    id: str           # narration line id (voice line list), or "" for caption-only
    text: str


def fmt_ts(t: float) -> str:
    t = int(math.floor(t + 1e-6))
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def fmt_srt(t: float) -> str:
    ms = int(round(t * 1000))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def starts(segs) -> list[float]:
    out, t = [], 0.0
    for s in segs:
        out.append(t)
        t += s.seconds
    return out


def ex_target(data: dict, chart: int, level: str, ex: int, cards: dict) -> str:
    lv = data["charts"][chart - 1]["levels"][level]
    secs = data["timing"]["secondsPerExercise"][ex - 1]
    if ex < 5:
        return f"{lv['reps'][ex - 1]} {cards['exercises'][str(ex)]['unit']} in {secs // 60}:{secs % 60:02}"
    return f"{lv['steps']} steps in {secs // 60} minutes"


def chapters(segs, data: dict, chart: int, level: str, cards: dict) -> list[tuple[float, str]]:
    """One chapter per exercise (starting at its card) plus the opening and the finish."""
    st = starts(segs)
    lv = data["charts"][chart - 1]["levels"][level]
    out: list[tuple[float, str]] = [(0.0, f"Start: Chart {chart}, Level {level}")]
    for s, t in zip(segs, st):
        if s.kind == "card" and 1 <= (s.exercise or 0) <= 5:
            e = cards["exercises"][str(s.exercise)]
            n = f"{lv['reps'][s.exercise - 1]} reps" if s.exercise < 5 else f"{lv['steps']} steps"
            title = e["title"].capitalize() + (" + scissor jumps" if s.exercise == 5 else "")
            out.append((t, f"{s.exercise}. {title} ({n})"))
        if s.kind == "card" and s.exercise == 6:
            out.append((t, "Mission complete"))
    # YouTube: the first chapter must start at 0:00 and every chapter must last at least 10 s.
    # A short opening card folds into exercise 1's chapter (renamed to start at 0:00); any other
    # short chapter is merged into the one before it.
    if len(out) > 1 and out[1][0] - out[0][0] < MIN_CHAPTER_S:
        out = [(0.0, out[1][1])] + out[2:]
    merged: list[tuple[float, str]] = []
    total = sum(s.seconds for s in segs)
    for i, (t, name) in enumerate(out):
        nxt = out[i + 1][0] if i + 1 < len(out) else total
        if merged and nxt - t < MIN_CHAPTER_S:
            continue
        merged.append((t, name))
    return merged


def cues(segs, data: dict, chart: int, level: str, cards: dict) -> list[Cue]:
    """What the narrator says and when. Line ids follow the voice line list groups (intro, card, cue, steps, outro)."""
    st = starts(segs)
    out: list[Cue] = []
    jump_title = cards["exercises"]["5b"]["title"].capitalize()
    for i, (s, t) in enumerate(zip(segs, st)):
        nxt = segs[i + 1] if i + 1 < len(segs) else None
        if s.kind == "card":
            if s.exercise == 0:
                out.append(Cue(t + 0.5, min(4.0, s.seconds - 0.5), "intro_today",
                               f"Today: Chart {chart}, Level {level}. Eleven minutes. Let's go."))
            elif s.exercise == 6:
                out.append(Cue(t + 0.5, min(4.0, s.seconds - 0.5), "outro_complete", "Mission complete. Same time tomorrow."))
            else:
                e = cards["exercises"][str(s.exercise)]
                out.append(Cue(t + 0.5, min(5.0, s.seconds - 4), f"card_{s.exercise}",
                               f"Exercise {s.exercise}: {e['title'].capitalize()}. {ex_target(data, chart, level, s.exercise, cards)}. {e['tip']}."))
                end = t + s.seconds
                out.append(Cue(end - 3.0, 2.8, "cue_321", "Three, two, one."))
                out.append(Cue(end, 1.2, "cue_go", "Go."))
            continue
        ex = s.exercise
        if s.kind == "run" and nxt is not None and nxt.kind == "jumps":
            end = t + s.seconds
            out.append(Cue(end - 3.0, 2.8, f"steps_{s.count_from + s.reps}",
                           f"{s.count_from + s.reps} steps. {jump_title} in three."))
        if s.kind == "jumps":
            out.append(Cue(t + s.seconds, 1.8, "cue_back_to_running", "And back to running."))
        if s.kind == "done":
            out.append(Cue(t + 0.3, min(2.5, s.seconds), "cue_done" if ex != 5 else "cue_steps_done",
                           "Done. Rest until the timer ends." if ex != 5 else "Steps done. Easy jog to the end."))
    # halfway and ten-seconds-left markers per exercise, from the countdown
    for ex in range(1, 6):
        ex_segs = [(s, t) for s, t in zip(segs, st) if s.exercise == ex and s.kind != "card"]
        if not ex_segs:
            continue
        t0 = ex_segs[0][1]
        allot = ex_segs[0][0].timer_total
        out.append(Cue(t0 + allot / 2, 1.5, "cue_halfway", "Halfway."))
        if allot > 20:
            out.append(Cue(t0 + allot - 10, 1.8, "cue_10s", "Ten seconds."))
    out.sort(key=lambda c: c.t)
    # no overlapping captions: trim each to end before the next starts; if two land within 0.65 s,
    # nudge the later one so both are readable
    for a, b in zip(out, out[1:]):
        if b.t < a.t + 0.65:
            b.t = a.t + 0.65
        a.dur = max(0.6, min(a.dur, b.t - a.t - 0.05))
    return out


def srt(cue_list: list[Cue]) -> str:
    blocks = []
    for n, c in enumerate(cue_list, 1):
        blocks.append(f"{n}\n{fmt_srt(c.t)} --> {fmt_srt(c.t + c.dur)}\n{c.text}\n")
    return "\n".join(blocks)


def chapters_text(ch: list[tuple[float, str]]) -> str:
    return "\n".join(f"{fmt_ts(t)} {name}" for t, name in ch) + "\n"


def description(data: dict, chart: int, level: str, cards: dict, ch: list[tuple[float, str]],
                music_credit: str | None = None) -> str:
    lv = data["charts"][chart - 1]["levels"][level]
    order = data["levelOrder"]
    i = order.index(level)
    nxt = f"Level {order[i + 1]}" if i + 1 < len(order) else f"Chart {chart + 1}, Level {order[0]}"
    ex = cards["exercises"]
    lines = [
        f"5BX Chart {chart}, Level {level}: an {data['meta']['totalSessionMinutes']}-minute follow-along workout.",
        "",
        "Five basic exercises, no equipment. Follow Mark, watch the counter and the timer, and go at your own pace.",
        "",
        "TODAY'S TARGETS",
        f"1. {ex['1']['title'].title()}: {lv['reps'][0]}",
        f"2. {ex['2']['title'].title()}: {lv['reps'][1]}",
        f"3. {ex['3']['title'].title()}: {lv['reps'][2]}",
        f"4. {ex['4']['title'].title()}: {lv['reps'][3]}",
        f"5. {ex['5']['title'].title()}: {lv['steps']} steps, with {ex['5b']['title'].lower()} every 75 steps",
        "",
        "CHAPTERS",
        chapters_text(ch).rstrip(),
        "",
        "HOW TO USE IT",
        f"Start at Chart 1, Level {order[0]}. When you can finish every target at this level inside "
        f"{data['meta']['totalSessionMinutes']} minutes, move up to {nxt}.",
        "It's fine to take longer on some exercises at first. Stop if anything hurts, and check with a doctor "
        "before starting a new exercise program.",
        "",
        f"Based on the {data['meta']['publisher']} 5BX plan by {data['meta']['author']}.",
    ]
    if music_credit:
        lines += ["", f"Music: {music_credit}"]
    return "\n".join(lines) + "\n"


def cue_sheet(cue_list: list[Cue]) -> list[dict]:
    return [dict(t=round(c.t, 2), dur=round(c.dur, 2), id=c.id, text=c.text) for c in cue_list]
