# hop_from_stills: v1.6 TEST

> **Experimental, v1.x testing only. Not part of the production pipeline.** Nothing in `video/`,
> `tools/video_finish` or the app calls this. It tests one method: animating the Chart 1 scissor
> jump in code from six stills, with flight timed by real gravity, instead of letting an AI video
> tool pick the timing. Charles decides whether it becomes a pipeline step. No paid generation is
> used.

## Run it

```bash
pip install rembg numpy pillow          # plus ffmpeg on PATH
python3 tools/hop_from_stills/hop_from_stills.py --stills-dir DIR --out hops.mp4
python3 tools/hop_from_stills/hop_from_stills.py --stills-dir DIR --out cmp.mp4 --compare   # adds the equal-hold version on top
python3 -m unittest discover -s tools/hop_from_stills/tests
```

`DIR` holds the six scissor stills from the Chart 1 Drive folder `05_Run_and_Scissor_Jump`,
matched by name: `02_POSE_SCISSOR_{A,B}_*_WHITE.png` (stance), `03_*AIRBORNE*` and `04_*LANDING*`.
Jump count and seconds per jump default to `jumpCount` and `jumpWindowSeconds / jumpCount` from
`data/5bx-charts.json` (10 jumps, 1.2 s each). `--hop-in` sets the hop (default 4 in).

## How it moves

| Phase | Pose shown | Placement |
|---|---|---|
| Stance | ground still | shoes pinned to the floor |
| Just before take-off (0.14 s) and just after landing (0.16 s) | landing still (knees bent) | shoes pinned to the floor |
| Flight, first half | airborne still of the current lead | pelvis on the arc `y = v0·t − ½·g·t²` |
| Flight, second half (after the apex) | airborne still of the other lead | pelvis on the arc |

- `v0 = √(2gh)` and `T = 2v0/g`. A 4 in hop is 0.288 s in the air, 6.9 frames at 24 fps, with a take-off speed of 1.41 m/s.
- The flight sits at the end of each 1.2 s beat; the rest of the beat is on the ground.
- Each frame averages 4 sub-frames, so the fast take-off and landing blur naturally. The **pose** is chosen once per frame, at its centre; only the **position** is blurred.
- The contact shadow is drawn on the floor in code. It narrows and fades while he's up.

## First test (2026-11-28)

**Inputs:** the six hand-corrected scissor stills that the traveler marks current, all on a white
background. SHA-256 prefixes: A stance `129849fe…`, A air `4ecb01da…`, A landing `491c40b7…`, B stance
`782b944a…`, B air `d8a94666…`, B landing `e8cb807b…`.

**Outputs** (review only, in Drive under `Claude outputs/`): the physics version and a side-by-side
with the equal-hold version (the `video/chart.py` style: each pose held one third of the beat, no arc).

Measured with `tools/gravity_check` (pelvis arc fit over each detected flight):

| | Equal hold (chart.py style) | Physics (this tool) |
|---|---|---|
| Time in the air | about 1.2 s, flat; the "air" pose just sits on the floor | **0.29 s per hop** (7 frames) |
| Apparent gravity | about 0 (no arc at all) | **9.3 m/s² median** (9.06–9.51, r² ≥ 0.99 on all 10 hops) |

The tool counts only frames where both feet are 8 px clear of the floor, so it sees about 5 of the 7 airborne frames. The parabola fit is the real check. Full numbers: `sample_result_v1_6_test.json`.

## What it taught us (also in `sprites/docs/JUMP_PHYSICS_LESSONS.md`)

1. **Pin the feet on the ground; put the pelvis on the arc in the air.** The first try anchored
   every still by the pelvis. The landing and stance stills then floated or sank by a few pixels,
   and a "knee dip" made by sliding the whole picture pushed the shoes through the floor. Knee bend
   has to come from a still, not from moving the image.
2. **Never blend two poses into one frame.** Averaging sub-frames across the A-to-B switch at the
   apex made a double exposure. Choose one pose per frame and blur only the movement.
3. **The side view hides the switch.** A and B stills look almost the same from the side: the
   forward arm and forward leg are on screen-right both times. In the render, the hop reads clearly,
   but the leg exchange barely does. This is the camera problem written up in the scissor reference
   (front three-quarter camera, red band on the near ankle for review).
4. **Generated airborne stills come with baked lift and their own scale.** Here they were drawn
   about 0.3 in up, with a shadow, and their head-to-pelvis length differed by up to 8% from the
   stance stills. Cut out, rescale by head-to-pelvis length and let code set the height.
5. **Two airborne stills aren't enough for a smooth switch.** The legs jump from one split to the
   other at the apex. A third airborne still with the **legs passing** (feet together under the
   hips) would fill the gap, and a **toe push-off** still would stop the feet "popping" up at
   take-off.

## Still set this method needs (for the next generation round)

All from the same camera, same distance, white background, **no shadow baked into airborne stills**:

1. Stance A and stance B (front three-quarter camera so the swap is visible).
2. Push-off: both feet down, heels up, knees just straightening.
3. Airborne, legs passing: feet together under the hips, arms crossing the middle.
4. Airborne A-split and B-split (optional; they make the switch read).
5. Landing A and landing B: knees softly bent, both feet down.
