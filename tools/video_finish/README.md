# Video finishing: white-background clip → looping gym video

For current white-studio exercise edits, start with [Edit exercise videos for natural motion](NATURAL_MOTION.md). It includes the reproducible Chart 2 astride-jump example and the checks to use on other exercises.

Turns a white-background exercise clip of Mark (from Flow or Grok) into a looping review MP4 on the Charles Fit Club
studio plate, sized by depth so every exercise is in proportion. Built and tested on the six Chart 1 white clips, 2026-11-27.

- **Settings and per-clip data:** [`config.json`](config.json). Every number in it was measured, and each says how.
  Change a value there, never in the code.
- **Tool:** [`video_finish.py`](video_finish.py). Tests: `python3 -m unittest discover -s tools/video_finish/tests`.
- **Needs:** `pip install -r tools/video_finish/requirements.txt` and ffmpeg. The first cut-out downloads the
  `u2net_human_seg` model (~176 MB).

## The sequence

1. **Get the source.** Download the clip by its `drive_id` (in `config.json`) to `work/<clip>/src.mp4`.
   Use the original white Flow clip, not a review edit (edits are re-encoded and may already be trimmed).
2. **Measure Mark** (new clips only): `python3 video_finish.py measure --clip <clip> --src work/<clip>/src.mp4`.
   Record `body_length_px` and `body_kind` (`standing` = head-to-feet height with arms not raised;
   `lying` = head-to-feet length lying straight). If he is never straight, estimate from the shin:
   shin length / 0.194, then check it against the matching figure in the proportion reference (the knee push-up
   needed that correction). Write how you measured it in `measured`.
3. **Find the loop:** `python3 video_finish.py loops --clip <clip> --src work/<clip>/src.mp4 --out work/<clip>`.
   It prints the best cut and a ready `"loop"` entry for `config.json`, and writes white test loops
   (`white_loop_cut.mp4`, `white_loop_pingpong.mp4`). Watch both and pick `cut` or `pingpong`.
4. **Composite on the gym:** `python3 video_finish.py composite --clip <clip> --src work/<clip>/src.mp4 --out out/<clip>.mp4`,
   or every clip at once with `python3 video_finish.py all --work work --out out` (two at a time).
   Each MP4 gets a `.json` report next to it.
5. **Check the report before anyone watches:** `head_visible` must be true and `visible_cut_lines` empty.
   Then a person watches the loop joint and the form. A passing report is not approval; Charles accepts each final video.

## Rules (with the reason for each)

| Rule | Value | Why |
|---|---|---|
| Size depends on depth | on-screen length = `size_per_depth[kind]` × (contact line − horizon) | Flat floor in perspective: nearer is bigger. Measured from Charles's white proportion check (`Five-position_exercise_scale_comparison.png`): horizon 0.444; standing 1.634, lying 1.667, kneeling 1.248 (feet-to-head width). Standing, lying and the runner agree within 5% |
| Standing moves | feet at 95% down the frame → about 83% of frame height tall | Charles: standing moves at the very front of the frame |
| Floor moves | body at 90% down → lying about 76% long, knee push-up about 57% wide | Charles: floor moves a small bit back from the standing spot |
| Position | centred | Front and centre |
| Measure on white | use the white-background version of a proportion check | Dumbbell racks and furniture break the cut-out and shrink the measurements (the rack clipped the kneeling boy's feet: 0.384 instead of 0.448) |
| One transform per clip | fixed scale and offset | Tracking per frame makes Mark slide around the mat |
| Head and hair | always inside the frame | Hands may leave the top of the screen; the head may not. The report checks every frame |
| No mid-air cut lines | source edges stay off-canvas | If Mark touches an edge of the source frame and that edge lands inside the canvas, the body ends at a straight line in mid-air |
| Cut-out | person-segmentation model (`u2net_human_seg`) | Brightness keying fails: grey shoes (~220) match the studio white (216-230), so it keeps the floor shadow and loses the shoes |
| Edge colour | remove the studio white from part-transparent edge pixels | Otherwise Mark has a white halo on the dark gym |
| Loop joint | under 1.5x a normal frame step = smooth; 1.5-3 slight hitch; over 3 visible | Measured; matches what you see |
| Loop score | compares 5 frames each side of the joint | Matching one frame lets a loop join poses that are moving in opposite directions |
| Whole movement in the loop | cycle must reach half the clip's largest pose change | Otherwise the finder picks a short still stretch |
| Parallel jobs | 2 | Six at once ran out of memory (7 GB) |

## Mistakes already made (do not repeat)

- **Cross-fading unaligned poses.** A slight head turn created a double head in the blend. Check a clean cut at
  the best-matching frame first. For close, quiet poses, see the [motion-matched overlap](NATURAL_MOTION.md#how-to-choose-and-edit-a-take).
- **One repetition is not enough** for a clean loop (toe touch, sit-up). Ask for more in the render (below).
- **Alternating exercises** (leg raise): the shortest good loop held one leg only. Set `min_cycle_seconds` long
  enough for both sides.
- **Frames after a scene change** (the sit-up source flips him round at ~frame 104): set `usable_until_frame`.
- **Hair detection fooled by the wristband** (both dark): the check uses the largest dark-brown area.
- **One size for every depth.** The first rule (standing = 50% of frame height everywhere) ignored perspective; when the room was zoomed in and floor moves moved behind standing moves, sizes had to come from depth. Re-measure from a new proportion check whenever the room or camera changes.
- **Measuring on a busy background.** The in-room proportion check under-measured two figures where they overlapped a dumbbell rack; the white version fixed it.

## What to ask for in a render (so finishing just works)

- **2-3 full repetitions**, and **start and end in the same resting pose, held still for half a second**:
  that hold is where the loop joins.
- **Full body with empty space on every side, including above raised hands** (toe touch arms-up, scissor hops).
  Anything cropped by the frame shows as a straight cut once Mark is placed in the gym.
- **Camera far enough back that a floor move fits with room to spare.** Floor moves came back 1.35-3x too
  large (knee push-up worst); shrinking works but loses sharpness.
- **Plain white background, one person, fixed camera**, no zoom or pan.

## Chart 1 status (2026-11-27)

See each clip's `notes` in `config.json`. In short: run loops smoothly; toe touch, knee push-up and scissor have a
slight hitch; leg raise has a slight hitch with both legs in each loop; sit-up uses ping-pong. The toe touch needs a
re-render with room above the hands; the scissor clip is a bounce, not the split-leg exchange.

## lock_camera.py — undo AI camera drift (Dec 9)

Grok Imagine zooms and tilts to follow the body even when told the camera is locked. For floor exercises the planted shoes must not move, so `lock_camera.py in.mp4 out.mp4 --report r.csv` pins them: per-frame scale and translation from the blue-shoe bounding box, then one fixed fit so the whole motion stays in frame, edges filled with the clip's background colour. Verify afterwards: sole and toe should stay within a few pixels for every frame. Use `--region left` when the feet are on the left of the frame.


## join_finder.py and still_check.py

`join_finder.py A.mp4 B.mp4 [--a-range s:e --b-range s:e --top N --sheet x.png]` scores every A→B frame pair by silhouette overlap and prints the best cuts with the vertical motion on each side. Place both clips to the same standard with `lock_camera.py` first. Rough guide: ≥0.85 invisible, 0.75–0.85 reads as a quick pose change.

`still_check.py original.png derived.png [--sheet x.png]` verifies that an upscaled or cleaned-up frame kept the outline, height, floor, position, shoe and tank positions and limb widths. Exit 0 = PASS. Wristband side, CFC side and body hair still need a 100 % look.
