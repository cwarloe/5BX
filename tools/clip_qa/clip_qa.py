#!/usr/bin/env python3
"""Check a raw white-background Mark clip (from Grok or Flow) before anyone edits it.

    python3 tools/clip_qa/clip_qa.py clip.mp4                       # all general checks
    python3 tools/clip_qa/clip_qa.py clip.mp4 --pose standing --view side   # + proportions and belly line
    python3 tools/clip_qa/clip_qa.py incoming/*.mp4 --out qa_reports/

Writes <name>.qa.md (one page, pass/warn/fail), <name>.qa.json and <name>.qa.png (contact sheet with flagged
frames) next to the clip or in --out. Exit code 1 if any check FAILS.

Checks: white background, head and feet inside the frame, frame jumps, best loop point, outfit colours against
the approved v1.5G master, and (only when asked, because they need an upright pose) heads tall and the side-view
belly line. Thresholds live in config.json, each with its source.

A passing report is not approval. It only means the clip is worth a person's time; Charles accepts final videos.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "tools" / "video_finish"))
import video_finish as vf  # noqa: E402  (probe, read_frames, find_loop, joint_verdict)

PASS, WARN, FAIL, SKIP = "PASS", "WARN", "FAIL", "SKIP"


def load_config(path: Path | None = None) -> dict:
    return json.loads((path or HERE / "config.json").read_text())


# ---------------------------------------------------------------- frames

def sample_frames(src: str, cfg: dict) -> tuple[np.ndarray, list[int], float, tuple[int, int]]:
    """Frames resized to analysis_width, sampled at sample_fps. Returns (frames, source indices, fps, (W, H))."""
    W, H, fps = vf.probe(src)
    w = cfg["analysis_width"]
    h = int(round(H * w / W / 2)) * 2
    allf = vf.read_frames(src, size=(w, h))
    step = max(1, int(round(fps / cfg["sample_fps"])))
    idx = list(range(0, len(allf), step))
    return allf[idx], idx, fps, (W, H)


# ---------------------------------------------------------------- individual checks

def background_colour(frames: np.ndarray, frac: float) -> np.ndarray:
    """Median colour of the left, right and top border bands (the floor band can hold a shadow)."""
    n, h, w, _ = frames.shape
    b = max(2, int(round(min(h, w) * frac)))
    bands = [frames[:, :, :b], frames[:, :, -b:], frames[:, :b, :]]
    return np.median(np.concatenate([x.reshape(-1, 3) for x in bands]), axis=0)


def check_background(frames, cfg) -> dict:
    c = cfg["background"]
    bg = background_colour(frames, c["border_fraction"])
    spread = float(bg.max() - bg.min())
    ok_white = bg.min() >= c["min_channel"]
    ok_neutral = spread <= c["max_spread"]
    status = PASS if (ok_white and ok_neutral) else FAIL
    why = [] if status == PASS else (
        (["not white enough"] if not ok_white else []) + (["tinted, not neutral"] if not ok_neutral else []))
    return dict(check="background", status=status, rgb=[int(v) for v in bg], spread=spread,
                detail="white and neutral" if status == PASS else ", ".join(why))


def subject_masks(frames, bg, cfg) -> np.ndarray:
    d = np.abs(frames.astype(np.int16) - bg.astype(np.int16)).max(axis=3)
    return d > cfg["subject"]["diff_from_background"]


def hair_mask(frame, mask):
    f = frame.astype(int)
    return (f.max(2) < 90) & (f[..., 0] > f[..., 2] + 6) & mask


def check_framing(frames, masks, cfg) -> tuple[dict, list[int]]:
    c = cfg["framing"]
    n, h, w = masks.shape
    bad = []
    worst = dict(top=1.0, bottom=1.0, left=1.0, right=1.0)
    for i in range(n):
        m = masks[i]
        if not m.any():
            bad.append(i); continue
        ys, xs = np.nonzero(m)
        hair = hair_mask(frames[i], m)
        head_top = (np.nonzero(hair.any(1))[0].min() if hair.any() else ys.min()) / h
        feet = 1 - (ys.max() + 1) / h
        left, right = xs.min() / w, 1 - (xs.max() + 1) / w
        worst = dict(top=min(worst["top"], head_top), bottom=min(worst["bottom"], feet),
                     left=min(worst["left"], left), right=min(worst["right"], right))
        if head_top < c["head_top_margin"] or feet < c["feet_bottom_margin"]:
            bad.append(i)
    frac = len(bad) / max(1, n)
    status = PASS if frac <= c["max_bad_frame_fraction"] else FAIL
    if status == PASS and min(worst["left"], worst["right"]) < c["side_margin"]:
        status = WARN
    detail = ("head and feet inside the frame in every sampled frame" if not bad else
              f"head or feet touch the edge in {len(bad)} of {n} sampled frames")
    if status == WARN:
        detail += "; body touches a side edge (hands may, check it is only a hand)"
    return dict(check="framing", status=status, bad_frames=len(bad), sampled=n,
                tightest_margins={k: round(v, 3) for k, v in worst.items()}, detail=detail), bad


def check_jumps(gray: np.ndarray, idx: list[int], cfg) -> tuple[dict, list[int]]:
    steps = np.array([np.abs(gray[i].astype(np.float32) - gray[i - 1]).mean() for i in range(1, len(gray))])
    if len(steps) == 0:
        return dict(check="frame jumps", status=SKIP, detail="clip too short"), []
    med = float(np.median(steps)) or 1e-6
    spikes = [i + 1 for i, s in enumerate(steps) if s > cfg["jumps"]["spike_over_median"] * med]
    status = PASS if not spikes else FAIL
    return dict(check="frame jumps", status=status, spikes_at_source_frames=[idx[i] for i in spikes],
                detail="no sudden jumps" if not spikes else f"{len(spikes)} sudden jump(s) (cut, glitch or teleport)"), spikes


def check_loop(src: str, fps: float, cfg) -> dict:
    vf_cfg = vf.load_config()
    W, H, _ = vf.probe(src)
    w = 96; h = int(round(H * w / W))
    G = vf.read_frames(src, size=(w, h), gray=True)
    try:
        a, b, joint = vf.find_loop(G, fps, min_cycle_s=cfg["loop"]["min_cycle_seconds"])
    except ValueError as e:
        return dict(check="loop point", status=WARN, detail=str(e))
    verdict = vf.joint_verdict(joint, vf_cfg)
    status = PASS if verdict == "smooth" else (WARN if verdict == "slight hitch" else FAIL)
    return dict(check="loop point", status=status, start=int(a), end=int(b), joint=round(joint, 2),
                seconds=round((b - a) / fps, 2), verdict=verdict,
                config_entry={"start": int(a), "end": int(b), "mode": "cut", "joint": round(joint, 2)},
                detail=f"best loop frames {a}-{b} ({(b - a) / fps:.1f} s), joint {joint:.2f} = {verdict}")


def check_outfit(frames, masks, cfg) -> dict:
    c = cfg["outfit"]
    f = frames.reshape(-1, 3).astype(int); m = masks.reshape(-1)
    r, g, b = f[:, 0], f[:, 1], f[:, 2]
    tank = m & (b > 140) & (b - r > 60)
    mx, mn = f.max(1), f.min(1)
    shorts = m & (mx < 130) & (mx > 40) & (mx - mn < 22)
    out = dict(check="outfit colours")
    issues = []
    for name, sel, ref in (("tank", tank, c["tank_rgb"]), ("shorts", shorts, c["shorts_rgb"])):
        if sel.sum() < 200:
            issues.append(f"{name} not found"); out[name] = None; continue
        med = np.median(f[sel], axis=0)
        dist = float(np.linalg.norm(med - np.array(ref)))
        out[name] = dict(rgb=[int(v) for v in med], distance=round(dist, 1))
        if dist > c["max_rgb_distance"]:
            issues.append(f"{name} colour drifted ({dist:.0f} from master)")
    out["status"] = PASS if not issues else WARN
    out["detail"] = "tank and shorts match the v1.5G master colours" if not issues else "; ".join(issues)
    return out


def heads_tall(frame, mask) -> float | None:
    """Silhouette height / (hair top to chin). The chin is the top of the narrowest rows under the head (the neck)."""
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        return None
    top, bot = ys.min(), ys.max()
    height = bot - top + 1
    widths = mask[top:bot + 1].sum(1).astype(float)
    head_zone = widths[: max(4, int(height * 0.12))]
    head_w = head_zone.max()
    search = widths[int(height * 0.06): int(height * 0.22)]
    if len(search) == 0 or head_w == 0:
        return None
    neck_rel = int(np.argmin(search)) + int(height * 0.06)
    neck_w = widths[neck_rel]
    # chin = first row (coming down) where the width falls within 15% of the neck width
    chin = neck_rel
    for y in range(int(height * 0.06), neck_rel + 1):
        if widths[y] <= neck_w * 1.15:
            chin = y; break
    head_len = chin + 1
    return height / head_len if head_len > 0 else None


def check_proportions(frames, masks, cfg) -> dict:
    c = cfg["proportion"]
    vals = []
    for f, m in zip(frames, masks):
        ys, xs = np.nonzero(m)
        if len(ys) == 0:
            continue
        aspect = (ys.max() - ys.min() + 1) / (xs.max() - xs.min() + 1)
        if aspect < c["standing_min_aspect"]:
            continue
        v = heads_tall(f, m)
        if v:
            vals.append(v)
    if len(vals) < 3:
        return dict(check="heads tall", status=SKIP, detail="fewer than 3 upright standing frames")
    med = float(np.median(vals))
    status = PASS if c["heads_tall_min"] <= med <= c["heads_tall_max"] else WARN
    side = "older/taller than spec" if med > c["heads_tall_max"] else "younger/smaller than spec"
    return dict(check="heads tall", status=status, median=round(med, 2), frames=len(vals),
                detail=f"about {med:.1f} heads tall" + ("" if status == PASS else f" ({side}; target {c['heads_tall_min']}-{c['heads_tall_max']})"))


def check_belly(frames, masks, cfg) -> dict:
    """Side view facing right: front edge of the blue tank at the belly vs at the chest."""
    c = cfg["belly"]
    vals = []
    for f, m in zip(frames, masks):
        fi = f.astype(int)
        tank = m & (fi[..., 2] > 140) & (fi[..., 2] - fi[..., 0] > 60)
        rows = np.nonzero(tank.sum(1) > 3)[0]
        ys = np.nonzero(m.any(1))[0]
        if len(rows) < 20 or len(ys) == 0:
            continue
        body_h = ys.max() - ys.min() + 1
        top, bot = rows.min(), rows.max()
        span = bot - top
        front = np.array([np.nonzero(tank[y])[0].max() if tank[y].any() else -1 for y in range(top, bot + 1)])
        chest = front[int(span * 0.25): int(span * 0.40) + 1]
        belly = front[int(span * 0.55): int(span * 0.95) + 1]
        chest, belly = chest[chest >= 0], belly[belly >= 0]
        if len(chest) == 0 or len(belly) == 0:
            continue
        vals.append((belly.max() - np.median(chest)) / body_h)
    if len(vals) < 3:
        return dict(check="belly line (side)", status=SKIP, detail="no side-view frames with the tank visible")
    med = float(np.median(vals))
    status = PASS if med <= c["max_protrusion_frac"] else WARN
    return dict(check="belly line (side)", status=status, protrusion_frac=round(med, 4),
                detail=f"belly sits {med * 100:.1f}% of body height past the chest line"
                       + ("" if status == PASS else " (reads as a paunch)"))


# ---------------------------------------------------------------- report

def contact_sheet(frames, flagged: set[int], out: Path, title: str):
    n = len(frames)
    picks = sorted(set(np.linspace(0, n - 1, min(6, n)).astype(int).tolist()) | set(list(flagged)[:6]))
    th = 220
    tiles = []
    for i in picks:
        im = Image.fromarray(frames[i]); im = im.resize((int(im.width * th / im.height), th))
        if i in flagged:
            ImageDraw.Draw(im).rectangle((0, 0, im.width - 1, im.height - 1), outline=(220, 40, 40), width=5)
        tiles.append(im)
    W = sum(t.width for t in tiles) + 8 * (len(tiles) + 1)
    sheet = Image.new("RGB", (W, th + 44), "white")
    d = ImageDraw.Draw(sheet)
    try:
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
    except OSError:
        fnt = ImageFont.load_default()
    d.text((8, 6), title + "   (red border = flagged)", fill=(30, 30, 30), font=fnt)
    x = 8
    for t in tiles:
        sheet.paste(t, (x, 36)); x += t.width + 8
    sheet.save(out)


def overall(results: list[dict]) -> str:
    st = [r["status"] for r in results]
    return FAIL if FAIL in st else (WARN if WARN in st else PASS)


def write_markdown(rep: dict, out: Path):
    icon = {PASS: "✅", WARN: "⚠️", FAIL: "❌", SKIP: "–"}
    lines = [f"# Clip check: {rep['clip']}", "",
             f"**Overall: {icon[rep['overall']]} {rep['overall']}**  ·  {rep['seconds']} s, {rep['size'][0]}x{rep['size'][1]}, {rep['fps']:.0f} fps",
             "", "| Check | Result | Detail |", "|---|---|---|"]
    for r in rep["results"]:
        lines.append(f"| {r['check']} | {icon[r['status']]} {r['status']} | {r['detail']} |")
    loop = next((r for r in rep["results"] if r["check"] == "loop point" and "config_entry" in r), None)
    if loop:
        lines += ["", "Loop entry for `tools/video_finish/config.json`:", "",
                  "```json", json.dumps({"loop": loop["config_entry"]}), "```"]
    lines += ["", "A passing report is not approval. It means the clip is worth watching; Charles accepts final videos."]
    out.write_text("\n".join(lines) + "\n")


def check_clip(src: str, cfg: dict, pose: str | None, view: str | None, out_dir: Path | None) -> dict:
    frames, idx, fps, (W, H) = sample_frames(src, cfg)
    bg_res = check_background(frames, cfg)
    bg = np.array(bg_res["rgb"], float)
    masks = subject_masks(frames, bg, cfg)
    gray = frames.mean(axis=3).astype(np.uint8)
    framing, bad = check_framing(frames, masks, cfg)
    jumps, spikes = check_jumps(gray, idx, cfg)
    results = [bg_res, framing, jumps, check_loop(src, fps, cfg), check_outfit(frames, masks, cfg)]
    if pose == "standing":
        results.append(check_proportions(frames, masks, cfg))
    if view == "side":
        results.append(check_belly(frames, masks, cfg))
    n_src = int(round(len(vf.read_frames(src, size=(16, 16), gray=True))))
    rep = dict(clip=os.path.basename(src), size=[W, H], fps=fps, seconds=round(n_src / fps, 2),
               pose=pose, view=view, results=results, overall=overall(results),
               status_note="REVIEW aid only, not approval")
    base = (out_dir or Path(src).parent) / Path(src).stem
    base.parent.mkdir(parents=True, exist_ok=True)
    Path(f"{base}.qa.json").write_text(json.dumps(rep, indent=1))
    write_markdown(rep, Path(f"{base}.qa.md"))
    contact_sheet(frames, set(bad) | set(spikes), Path(f"{base}.qa.png"), f"{rep['clip']}: {rep['overall']}")
    return rep


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--pose", choices=["standing", "floor"], help="standing enables the heads-tall check")
    ap.add_argument("--view", choices=["front", "side"], help="side (facing right) enables the belly-line check")
    ap.add_argument("--out", help="folder for reports (default: next to each clip)")
    ap.add_argument("--config")
    a = ap.parse_args(argv)
    cfg = load_config(Path(a.config) if a.config else None)
    worst = PASS
    for c in a.clips:
        rep = check_clip(c, cfg, a.pose, a.view, Path(a.out) if a.out else None)
        print(f"{rep['overall']:4}  {rep['clip']}")
        for r in rep["results"]:
            print(f"   {r['status']:4}  {r['check']}: {r['detail']}")
        if rep["overall"] == FAIL:
            worst = FAIL
    return 1 if worst == FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
