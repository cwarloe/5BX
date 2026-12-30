# Robbie Chart 1 EX05: the scripts that built the 6-minute video

Working copies from December 30, 2026, kept as a worked example. They are **not a polished tool**: file names,
frame numbers and coordinates belong to these exact clips (1280x720, 24 fps, locked camera). Copy one, then change
the numbers. The method and prompts are in
[ROBBIE_FLOW_PLAYBOOK.md](../../../photo-traveler/ROBBIE_FLOW_PLAYBOOK.md).

| Script | What it does |
| --- | --- |
| `ex03_alternating.py` | Leg lift: one near-leg rep and one far-leg rep joined into one loop |
| `plate.py` | Builds an empty-gym background from frames where he stands in different spots |
| `assemble_round.py` | Joins run, transitions and jumps; counts footfalls; rescales him in one clip to match the others |
| `intro.py`, `intro2.py`, `intro_edit.py` | Standing intro: color match, cut out a wrong glance, join to the run-in |
| `finish_clip.py` | Color-matches the tired finish and takes clean floor from it |
| `measure_gravity.py` | Fits a parabola to each jump and compares it with real gravity |
| **`plain.py`** | **Use this one.** Renders intro, round and finish from the original pixels: joins, jump timing and the watermark spot only |
| `dump.py`, `srnet.py`, `runsr.py` | *Rejected look, kept for the record.* Upscale each distinct frame once (Real-ESRGAN `realesr-general-x4v3`, CPU) |
| `sweat.py` | *Rejected look.* Tracks face and collar; adds flush, sheen and damp hair at a chosen strength |
| `final.py` | *Rejected look.* Puts him on the upscaled background, retimes the jumps, ramps the sweat, writes 1080p60 |

Needs `opencv-python-headless`, `numpy`, `scipy`, `torch`, `rembg` and `../gemini_loop.py` in the same folder.
Model weights (not committed): the `realesr-general-x4v3.pth` and `realesr-general-wdn-x4v3.pth` files from the
Real-ESRGAN v0.2.5.0 release, in a folder named `sr/`.
