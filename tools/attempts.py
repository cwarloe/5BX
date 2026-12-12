#!/usr/bin/env python3
"""Generation attempt catalog: record every try (worked or not) and read past tries before the next one.

Catalog: photo-traveler/registry/attempts.jsonl (one JSON object per line, append-only).
Media stays in Drive; records point to Drive file IDs. Never put image bytes here.

Before a new generation (Production Workflow, GENERATE MOTION):
  python3 tools/attempts.py lookup --unit C1_EX05 [--provider flow] [--tag build_thin]
After it:
  python3 tools/attempts.py add --id A0042 --date 2026-12-11 --unit C1_EX03_RIGHT_LEG \
      --kind side_clip --provider flow --model "Omni 1.2 Flash" --settings "Frames 720p 8s x1" \
      --inputs "start=<driveId>@f52" "end=<driveId>@f52" --prompt "..." \
      --output <driveId> --verdict partial --tags facing_turn --harvest "frames 0-40" \
      --lesson "..."
  python3 tools/attempts.py tags      # list the defect vocabulary
"""
import argparse, json, sys, pathlib
from collections import Counter

LOG = pathlib.Path(__file__).resolve().parent.parent / "photo-traveler/registry/attempts.jsonl"
TAGS = {
    "camera_drift": "camera pans/zooms with the body (fix: lock_camera.py)",
    "build_thin": "Mark thinner than the master",
    "build_heavy": "Mark heavier/more muscular than the master",
    "facing_turn": "body turns away from the planned angle mid-clip",
    "wrong_limb": "wrong leg/arm moves, or limbs swap ownership",
    "same_side": "same-side arm and leg forward where opposite is needed",
    "overshoot": "range too big (jump too high, split too wide)",
    "undershoot": "movement too small to read",
    "travel": "moves forward/sideways when it should stay in place",
    "identity": "face/hair/clothes drift from Mark v1.6",
    "logo_wrist": "CFC or wristband on the wrong side or missing",
    "body_hair": "armpit/body hair visible (reject, regenerate)",
    "tint": "background colour cast",
    "framing": "head or feet cut off, or too small in frame",
    "morph": "limbs melt, extra/missing limbs, shoe deformation",
    "pace": "too slow/fast or uneven rhythm",
    "endpoint_miss": "did not land on the pinned start/end frame",
    "join_visible": "visible jump at a join after editing",
}
VERDICTS = ("keep", "partial", "reject")

def load():
    if not LOG.exists():
        return []
    return [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()]

def add(a):
    bad = [t for t in a.tags if t not in TAGS]
    if bad:
        sys.exit(f"unknown tag(s) {bad}; see `attempts.py tags` (add new ones to TAGS deliberately)")
    recs = load()
    if any(r["id"] == a.id for r in recs):
        sys.exit(f"id {a.id} already exists")
    rec = {k: v for k, v in vars(a).items() if k not in ("cmd", "func") and v not in (None, [], "")}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("added", a.id)

def lookup(a):
    recs = load()
    sel = [r for r in recs
           if (not a.unit or r.get("unit", "").startswith(a.unit))
           and (not a.provider or a.provider.lower() in r.get("provider", "").lower())
           and (not a.tag or a.tag in r.get("tags", []))
           and (not a.verdict or r.get("verdict") == a.verdict)]
    if not sel:
        print("no attempts match"); return
    for r in sel:
        print(f"{r['id']}  {r.get('date','')}  {r.get('unit','')}  [{r.get('kind','')}]  {r.get('provider','')} {r.get('model','')}  -> {r.get('verdict','').upper()}")
        if r.get("tags"): print("    defects:", ", ".join(r["tags"]))
        if r.get("harvest"): print("    harvested:", r["harvest"])
        if r.get("lesson"): print("    lesson:", r["lesson"])
    c = Counter(t for r in sel for t in r.get("tags", []))
    v = Counter(r.get("verdict") for r in sel)
    print(f"\n{len(sel)} attempts: " + ", ".join(f"{k} {n}" for k, n in v.items()))
    if c: print("most common defects: " + ", ".join(f"{t} ({n})" for t, n in c.most_common(5)))

def worked(a):
    """Human view: only what worked (keep/partial with a prompt or output), grouped by unit."""
    recs = [r for r in load() if r.get("verdict") in ("keep", "partial")
            and (not a.unit or r.get("unit", "").startswith(a.unit))]
    by = {}
    for r in recs:
        by.setdefault(r.get("unit", "?"), []).append(r)
    lines = ["# What worked", ""]
    for unit in sorted(by):
        lines.append(f"## {unit}")
        for r in by[unit]:
            out = f"https://drive.google.com/file/d/{r['output']}/view" if r.get("output") else ""
            lines.append(f"- **{r.get('verdict')}** · {r.get('provider','')} {r.get('model','')} · {r.get('kind','')} · {out}")
            if r.get("prompt"):
                lines.append(f"  - prompt: {r['prompt']}")
        lines.append("")
    text = "\n".join(lines)
    if a.out:
        pathlib.Path(a.out).write_text(text); print("wrote", a.out)
    else:
        print(text)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    ad = s.add_parser("add")
    ad.add_argument("--id", required=True); ad.add_argument("--date", required=True)
    ad.add_argument("--unit", required=True, help="e.g. C1_EX05, C1_EX05A-05B, C1_EX03_RIGHT_LEG")
    ad.add_argument("--kind", required=True, help="long_take | loop | side_clip | bridge | still | edit")
    ad.add_argument("--provider", required=True); ad.add_argument("--model"); ad.add_argument("--settings")
    ad.add_argument("--inputs", nargs="*", default=[], help="role=<driveId>[@frame] ...")
    ad.add_argument("--prompt"); ad.add_argument("--output", help="Drive ID of the result")
    ad.add_argument("--verdict", required=True, choices=VERDICTS)
    ad.add_argument("--tags", nargs="*", default=[]); ad.add_argument("--harvest"); ad.add_argument("--lesson")
    ad.add_argument("--credits", type=int)
    ad.set_defaults(func=add)
    lk = s.add_parser("lookup")
    lk.add_argument("--unit"); lk.add_argument("--provider"); lk.add_argument("--tag"); lk.add_argument("--verdict", choices=VERDICTS)
    lk.set_defaults(func=lookup)
    wk = s.add_parser("worked", help="human view: prompts and clips that worked, by unit")
    wk.add_argument("--unit"); wk.add_argument("--out")
    wk.set_defaults(func=worked)
    tg = s.add_parser("tags"); tg.set_defaults(func=lambda a: [print(f"{k:14s} {v}") for k, v in TAGS.items()])
    a = p.parse_args(); a.func(a)

if __name__ == "__main__":
    main()
