# Provider prompt library (current)

The tested phrases, misfiring words and provider behaviour that the [Production Workflow](PRODUCTION_WORKFLOW.md) calls for. Only things a real result supports go here, each with the asset that shows it. The session diaries behind it ([GROK_IMAGINE_PLAYBOOK.md](GROK_IMAGINE_PLAYBOOK.md), [grok-log/](grok-log/README.md)) stay as history. When a new result contradicts a line here, replace the line.

## 1. Describe the movement, never the exercise (owner, 2026-12-10)

The 1950s exercise names cue the wrong motion and add nothing. Prompts describe only what the body physically does: start position, which limb moves, where it goes, how far, how fast, and what stays still. The exercise name stays in the charts file and the traveler, not in the prompt.

| Don't write | Write instead (plain movement) | Status |
|---|---|---|
| scissor jump(s) | standing, one foot a short step forward and the other a short step back, then a quick small hop that swaps them; feet stay under the hips, land softly, arms bent and swinging opposite to the legs | wording from Dec 9 bridges; Grok and Flow still overshot on "hop" when the word *scissor* was present (see 4) |
| astride jumps / spread eagle / jack jumps | describe the exact foot positions and arm positions at each end and say how high the feet leave the floor | untested; write it this way first |
| alternate leg raise | lying on his back, legs straight; he lifts his right leg straight up to about 45 degrees and lowers it to the floor; the left leg stays flat on the floor | untested; use the hub method (3) |
| sit-up with twist | lying on his back, knees bent; he curls up and turns so his right elbow moves toward his left knee, then lowers back down flat | untested; use the hub method (3) |
| stationary run / run in place | jogging in place, feet lift a few inches and land under his hips, never stepping forward or sideways; arms bent and swinging opposite to the legs | tested: Flow `49a42a22` jogs cleanly (but see 2, build) |

Words that have misfired: *scissor*, *jump*, *astride*, *spread eagle*, *burpee*, *5BX*. Avoid them; say the motion.

## 2. Provider behaviour (tested)

- **Stills provider: Google Nano Banana (owner decision, 2026-12-10).** Charles: very quick, very good and consistent for exercise poses, so new individual stills go to Nano Banana first. In Flow it is the image model ("Nano Banana 3", 1K/2K). Record each still in the attempt catalog with `--provider nanobanana` so its strengths and failures build up here.

- **Grok Imagine (`imagine_x_1` video, `imagine_h_1` image)** holds Mark's build well when the master leads. **Its camera follows the body**: measure drift and fix it with `tools/video_finish/lock_camera.py`. Use the per-image roles (First, Last, Loop) for endpoint control.
- **Google Flow (Omni 1.2 Flash, Frames mode, 720p, 8 s, x1 = 24 credits)** lands exactly on pinned Start/End frames, and its camera barely drifts (zoom correction under 1 %). **It thins Mark**: longer, narrower legs and arms, even with right-build start/end frames (`Boy_jogging_in_place_49a42a22`, compared with the scissor WIN in the T1-T2 folder). Its white has a faint green cast (corner 240/252/244 against 250/253/251); correct with a per-channel gain. Use Flow for short bridges where both ends are pinned. **3-second bridges (9 credits each) are the sweet spot**: they land on both pinned frames and are too short for build drift or turning (A0022/A0023). Don't use it for long sections whose build has to match Grok clips.
- **Flow mid-clip drift**: with both ends pinned, the middle can wander. In the scissor-to-run bridge `0eabe522` he turned toward the camera halfway through, so only the first second was usable. Harvest the part you need; don't expect the whole 8 s to be good.
- **1080p**: Grok offers 1080p only for text-only prompts. Flow's download menu offers a 1080p upscale of any clip. Upscale once, on the approved assembly.

## 3. Methods that worked

- **Generate the second motion from a frame of the first.** Take the frame where the two motions should meet, from an accepted clip, and give it as *both* Start and End to the new generation. The new clip starts and ends on that frame, so it joins the old clip invisibly in both directions. Chart 1 EX05: scissor WIN frame 52 → new run, joins at IoU 0.88 and 0.84, no transition clips (`C1_EX05_NewRun-from-Scissor_Run-Scissor-Run_TEST.mp4`).
- **Hub method for alternating limbs (owner, 2026-12-10).** Pick one neutral frame where the body rests between sides (legs flat, lying back, standing). Generate the right-side movement with that frame as Start and End, then the left side with the same frame as Start and End. The clips chain in any order and for any number of reps. Never mirror a clip to get the other side: that also flips the wristband, the CFC and the camera.
- **Long single-side takes are frame banks (owner, 2026-12-10).** 5–10 s of one leg going up and down gives several reps and endpoint candidates for one generation. Harvest the cleanest rep in the edit, and pick the hub frame from inside the clip if it beats the planned one.
- **Frames as stills.** A frame pulled from an accepted clip is a valid endpoint or hub. If it needs to be sharper, run an image-model pass ("same photo, sharper detail, change nothing", 2K), then verify with `tools/video_finish/still_check.py` (outline, height, floor, position, build) and look at the wristband, CFC and body hair at 100 %. Use the original frame if the check fails.
- **Direct cut between matching loops.** When two accepted clips share angle, build, background and scale, `tools/video_finish/join_finder.py` finds the best cut. Mid-hop cuts at IoU ≈ 0.75 read as a natural pose change (`C1_EX05_ApprovedRun-ApprovedScissor-DirectCut_TEST.mp4`).

## 4. Pitfalls (tested)

- **Facing direction must match before anything is joined.** The approved EX05A run loop faced the camera and the EX05B scissor faced three-quarters left. Every bridge then had to invent a body turn, which is where the models broke (camera drift, thickening, foot errors). Check connection compatibility in PLAN.
- **Build comes from the master, not from generated stills.** Videos copy the body from their stills. Measure limb widths as a percentage of height against the master (mid-thigh 7.0–7.2, knee 6.5–6.6, calf 5.4–5.5, upper arm 4.7–4.9; ±10 %) before using a still.
- **Armpit hair can be invisible at reduced size.** Inspect raised-arm stills at 100 %. Regenerate, never inpaint.
- **Grok copies a wrong CFC from a reference still** even when the prompt contradicts it. The edit-box instruction "Remove the blue CFC lettering from the shorts … Change nothing else" fixes it without moving the camera.
- **Don't composite onto a new background (owner, 2026-12-11).** A plate added after generation, studio or white, reads as a green screen because the lighting, shadow and floor contact weren't generated together. Keep each clip's own generated studio and only colour-match the clips (`tools/video_finish/grade_match.py`). If a real setting is ever needed, generate Mark in it.
- **Left/right leg ownership in a side view (Chart 1 EX03, Dec 11).** Asking for the "NEAR leg, the leg closest to the camera" with "the far leg stays flat" did produce the front leg (A0024). Tell legs apart by the raised thigh: in front of the floor leg = near/front, behind the shorts = far/back. Check every segment you splice, not just the new clip. A loop built from two front-leg segments (A0025) looked like "the same leg every time". The owner's eye at normal speed is the final check.
- **Cut-out halos.** Don't cut a person out before generation. Use raw frames and do any background work once, on the finished video. Flat-field or threshold whitening of grey frames bleaches skin and shirt highlights.
