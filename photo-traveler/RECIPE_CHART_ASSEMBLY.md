# Recipe: assemble a chart from accepted loops (proven on Chart 1, 2026-12-11)

**One proven recipe, not the only allowed process.** Other approaches can be tried; log them in the attempt catalog and compare against this baseline. Owner verdict on the result: "Outstanding. This is a great workflow." This is the order of work that produced the Chart 1 set in Drive **Chart 1 Graded Loops (native studio, matched grey) 2026-12-11** (`1BPcLHdltZjYSa_JFBfDPJfB6iPntE8_v`). It sits inside the [Production Workflow](PRODUCTION_WORKFLOW.md). Prompts and provider behaviour are in [PROMPT_LIBRARY.md](PROMPT_LIBRARY.md), and every attempt is logged with `tools/attempts.py`.

## Principles (owner decisions)

1. **Reuse before generating.** Start from accepted loops (for Chart 1, the Drive folder *Chart 1 Edited Loops*). A slightly thinner Mark is acceptable when the motion is right.
2. **Never put Mark on a new background.** Studio plates and white both read as a green screen. Keep each clip's own generated studio and only **colour-match** the clips.
3. **Keep the native framing.** Each clip keeps its own framing. That already makes floor moves large, and hands may leave the frame.
4. **Movements that join must come from the same session or share the same angle.** Find a partner clip by outline matching before generating anything.
5. **Generate only short pinned bridges.** A 3-second Flow clip whose Start and End are the exact join frames.

## Steps

1. **Inventory and check each loop.** Look at a contact sheet and the end-to-start wrap of each loop. Measure the camera (floor line and planted parts). Check the form against the booklet: one rep per side, and no double lifts or extra movements.
2. **Fix form by re-cutting, not regenerating.** If a rep repeats (for example a leg lifted twice before switching), splice at the matching apex frames with `tools/video_finish/join_finder.py CLIP.mp4 CLIP.mp4 --a-range … --b-range …`. A score of at least 0.98 at the apex is invisible. Chart 1 EX03: frames 0–61 + 130–251 + 324–383.
3. **Fix loop hitches by moving the loop point** (`video_finish.py loops --src CLIP.mp4`). Chart 1 EX04: frames 170–356.
4. **Pair the joined movements.** For each run ↔ jump pair, compare the outline of every candidate run against the chosen jump, size-normalised. Pick the candidate from the **same generation session**: same studio grey, same facing, same build. Chart 1: jump `EX05B` paired with the Flow jog `fb0f42aa`. Scale the partner as a whole frame (edges replicated) so its height and floor line match.
5. **Find the join frames** with `join_finder.py` (A = the run's loop cycle, B = the jump clip), in both directions.
6. **Make the bridges, only where a change still shows.** In Flow: Video, Frames, Omni 1.2 Flash, 720p, **3 s, x1 (9 credits)**. Start = the exact outgoing frame, End = the exact incoming frame. Use the plain-movement prompt (no exercise names), saying "stays turned the same way", "no travel, no sideways steps, no wide split" and "same boy, same build". The prompts used are in attempts A0022 and A0023. Upload: the frames live in the session folder, and Flow's *Upload media* file input is captured with a click hook and filled with the browser `file_upload` tool. Don't put media in GitHub.
7. **Check each bridge lands on its pins** (outline IoU ≥ 0.93 to both pinned frames) and holds angle and build. Then assemble: loop cycles → bridge → jump → bridge → loop cycles, with 2-frame blends at the joins.
8. **Grade everything to one grey** with `tools/video_finish/grade_match.py` (target BGR 221,223,224). Each segment gets its own gain, bridges included (Flow adds a faint green cast).
9. **Deliver and log.** Upload to the chart's graded folder with convention names (`C1_EX05_CLIP02_Mark1.6_TEST.mp4`; LOOP02 for re-cut loops). Re-encode at CRF 21 if a file is over 7.5 MB, because the Drive connector refuses larger files. Add an attempt record for every edit and generation.

## Chart 1 result (TEST, awaiting owner acceptance)

| Exercise | File | Source and edit |
|---|---|---|
| EX01 toe touch | C1_EX01_LOOP02 | Edited Loops, graded |
| EX02 partial sit-up | C1_EX02_LOOP02 | Edited Loops, graded |
| EX03 leg raise | C1_EX03_LOOP02 | re-cut to one lift per side, graded |
| EX04 knee push-up | C1_EX04_LOOP02 | loop point moved (frames 170–356), graded |
| EX05A run | C1_EX05A_LOOP02 | Flow jog fb0f42aa, scaled ×0.955, graded |
| EX05 run ↔ jump | C1_EX05_CLIP02 | jog → 3 s bridge → EX05B → 3 s bridge → jog, graded |

Cost: 18 Flow credits (two bridges, first take each). Everything else came from existing footage.

## Step 10: the full chart film (added 2026-12-12)

`python3 tools/video_finish/chart_film.py tools/video_finish/configs/chart1_film_2026-12-12.json OUT.mp4` builds the whole timed video from the graded loops: level-table opening card, a 10-second "next" card that already plays the exercise dimmed (with 3-2-1), each exercise for its booklet time with the B1 title/tip block, countdown ring and pencil head, then an end card. Times, names, the table and the jump rule come from `data/5bx-charts.json`. The run uses the jog stride retimed to the app's level C pace (one stillest frame dropped per stride) and inserts the bridge + 10 scissor jumps + bridge block after every 75 counts, never starting a set the clock would cut. Use `--still SECONDS ...` to check frames before a full render (~5 min on 2 CPUs). Chart 1 r01 is attempt A0032.
