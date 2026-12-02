# Chart 1 — Google Flow motion results, all six exercises

**Status: TEST.** Every Chart 1 exercise now has usable generated motion. None of this is an owner-approved finished video. Date: December 1, 2026 UTC (November 30–December 1 in Boise). EX01 detail: [EX01 record](CHART1_EX01_FLOW_MOTION_RESULTS_2026-12-01.md).

Charles authorized the full Chart 1 run without per-exercise check-ins (2026-11-30, 23:28 Boise).

## Results

| Exercise | Use | Takes | Credits | Post-production needed |
|---|---|---|---|---|
| EX01 toe touch | take 2 ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/73ea18ac-adc1-416a-a16c-9fc555c301d0)) | 2 | 54 | Crop light stands in lower corners |
| EX02 partial sit-up | take 1 ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/0855a086-8ac1-4a7b-8cb1-558e4d20c947)) | 1 | 27 | Trim first ~2.75 s (still); 2-rep loop |
| EX03 prone leg raise | take 5 back leg ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/6ba3c7fa-885b-4674-a1b4-086c09948c37)) + take 4 front leg ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/cfa60f1c-ef83-45d9-955c-af8f2b449d1a)), both Frames mode | 5 | 105 | Join: take 5 up → reversed → take 4 up → reversed (same framing, no scale matching needed) |
| EX04 knee push-up | take 1 ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/ceecf794-e127-4b12-8d66-a38759356670)); take 2 alternate ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/814024cb-217f-4019-aa4d-5fcb39d6d8c3)) | 2 | 54 | Loop at the top position |
| EX05A run in place | take 2 ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/2146af5c-aa62-4ba7-b0f2-37bd76755459)), master only | 2 | 54 | Trim first ~2 s; loop on matching foot contact |
| EX05B scissor hops | take 2 ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/a746e810-758e-45c4-9156-8c39e0e2607d)), master + C01 + C03 | 2 | 54 | Trim first ~1.5 s; full-res leg-exchange check |
| **Total** | | **15** | **375** | |

Settings: Omni 1.2 Flash, 16:9, 720p, x1. Ingredients mode, 9 s, 27 credits, except EX03 takes 4–5 (Frames mode, 4 s, 12 credits each).

## Inputs and preflight

- Source files: Charles's synced Drive folder `00 USE THESE - Chart 1` (19 PNGs). All were SHA-256 checked against the manifest. 18 matched. **EX04 K02** did not: the old file was renamed `04_K02_OLD.png` and replaced. The manifest now points to the new K02 (`17pn5Vym4T5QzoDyDxRykW205S3LyFwDB`, SHA `7a8c50d6…9183`).
- Uploaded to Flow under their file names (for example `04_K02.png`). Every Ingredients run attached the Mark v1.6 master plus that exercise's unique frames in sequence order.
- `generation-preflight.js` **PASS for every Ingredients run** after EX01. Receipts and exact prompt files: [`receipts/2026-12-01/`](receipts/2026-12-01/).
- **Gaps:** EX01 takes 1–2 had no receipt. EX03 takes 4–5 (Frames mode) have no receipt, because the script does not cover Frames mode and it had no master slot. It used white-padded 16:9 copies of L01/L02/L04 (padding only), stored in Drive `00 USE THESE - Chart 1/_derived_padded_16x9/`.

## Lessons for the next chart

1. **Omni holds the first frame.** Without timing, the first 2.5–3 s were still (EX02, EX03). Write **timestamps** ("0 to 1 second … 1 to 4 seconds …") and "start moving within the first second." This fixed EX03 and EX04.
2. **Two passes per exercise** is the norm. Three exercises passed on take 1 once the lessons were in the first prompt.
3. **Side-view near/far leg:** the model lifts the far (hidden) leg every time and ignores "near leg". Text prompts did not reliably choose the leg (Charles's review: takes 2–3 lift the front leg, not the back leg the prompt asked for at times). Use **Frames mode for each leg**: start = rest L01, end = L04 (back leg up) and, separately, end = L02 (front leg up). Then join them back leg first, as Charles suggested.
4. **Approved stills win over text.** EX04 matched K01's folded-hip top position even when the prompt asked for a straight board. Fix the still, not the prompt.
5. **Frames mode crops to 16:9.** Pad wide images with matching white first.
6. Put "seamless pure white studio … no light stands" in every prompt. Only EX01 take 2 showed stands; none appeared after this line was added.

## Next steps

1. Download the selected originals unchanged and archive them in the Drive exercise folders with prompts and QA.
2. Post-production in `tools/video_finish/`: trims, EX01 crop, EX03 join, loops, title/tip upper left, timer upper right, white background.
3. Assemble the Chart 1 workprint. **Charles reviews the exact final workout** before YouTube or any project-v2 promotion.
4. Optional: regenerate EX04 K01 with a straighter knee-plank, then rerun EX04 (27 credits).

## Per-take QA log

## EX02 take 1 — TEST PASS (trim)
- Flow: collection 02 — Partial Sit-up, edit/0855a086-8ac1-4a7b-8cb1-558e4d20c947; renamed "EX02 take1 TEST PASS - trim first 2.75s"
- Preflight: PASS (out/02_partial_situp_t1_receipt.json)
- QA (0.75 s steps): 0–2.75 s lies still; curl 1 peaks ~4.25 s, curl 2 peaks ~7.25 s, lying flat at 5.75 s and end. Shoulder blades just clear floor, chin tucked, legs straight, heels down, lower back down, hands slide toward thighs. Identity/outfit stable, side camera locked, no light stands. Asked for 3 reps; got 2 plus dead time.
- Post: trim 0–2.75 s → ~6.25 s, 2-rep loop (starts and ends flat).
## EX03 take 1 — calibration pass (output not used)
- Flow: collection 03, edit/024cd2b8-8648-49d4-9a46-03f0b1773ef4. Preflight PASS (out/03_..._t1_receipt.json)
- QA: 0–2.75 s static (head/chest already slightly up). ~3.5 s BOTH feet lift a little (FAIL: bilateral). 5.75–7.25 s one leg lifts too high (~35–45°) with slightly bent knee. Second-leg raise never happens (FAIL). Ends flat. Identity, camera, white studio OK; no light stands.
- Cause: model spends ~3 s on the first frame (also seen in EX02), leaving no time for two phases; "few inches" and "near/far leg" too vague.
## EX03 take 2 — partial (far-leg segment usable)
- Flow: collection 03, edit/74ee1fe5-105c-4f89-b5ee-095c9a84a307. Preflight PASS (t2 receipt)
- QA: timing fixed — rest 0–1.25 s, lift 2–2.75 s, rest 3.5–5 s, lift 5.75–6.5 s, rest 8 s–end. One leg up at a time, knee straight, hips down, white studio, no stands. FAIL: both lifts are the FAR leg (raised thigh behind the flat near leg, matches L04, not L02). Lift ~25–30°, higher than 6 in. Brief both-feet-up moment ~7.25 s while lowering.
- Usable: 0–4.5 s as the far-leg rep segment.
## EX03 take 3 — method change: near-leg-only clip to join with take 2 far-leg segment
- Take 3: edit/1aeae3ca-ade9-4379-9f87-65871c9012bd. Preflight PASS (t3). QA: still lies still until ~4.5 s; one lift only (~5.5–7 s), and it is again the FAR leg (near thigh flat in front). Near-leg instruction ignored. Not used.
- Diagnosis: from this side camera the model consistently lifts the occluded far leg; text cannot force the near leg.
## EX03 take 4 — Frames mode L01 -> L02 (forces near-leg end pose)
- Take 4 (Frames mode, 4 s, 12 credits): edit/cfa60f1c-ef83-45d9-955c-af8f2b449d1a. Start = 03_L01_pad169.png, End = 03_L02_pad169.png (white-padded 16:9 copies of manifest L01/L02; padding only, original pixels unchanged; stored in Drive "00 USE THESE - Chart 1/_derived_padded_16x9"). No master image slot in Frames mode; identity comes from the v1.6 native frames themselves. Preflight script does not cover Frames mode — NOT RUN for this take; recorded as a gap.
  Prompt: "The boy lying face down slowly lifts his near leg, the leg closest to the camera, straight up off the floor with the knee locked straight, while his far leg stays flat on the floor. Smooth, slow, controlled lift that reaches the end pose and holds it still for the last half second. Hips and stomach stay on the floor, head lifts only slightly. Fixed tripod camera, no camera movement, seamless pure white studio, no light stands. Same boy, same clothes, same proportions throughout."
  QA: rest 0–0.5 s; NEAR leg rises 1.5–2.5 s (raised thigh in front of flat far leg, matches L02); holds to 4 s. Knee straight, hips down. Minor: far foot briefly lifts a little ~1.5 s. TEST PASS as near-leg segment.
- EX03 assembly plan: [take 4 forward 0–4 s] + [take 4 reversed] + [take 2 0–4.5 s far-leg rep]. Match scale/position of take 4 to take 2 in post.
- EX03 credits: 27+27+27+12 = 93.
## EX04 take 1 — calibration pass (output not used)
- Flow: collection 04, edit/ceecf794-e127-4b12-8d66-a38759356670. Preflight PASS (t1, manifest with new K02).
- QA: starts moving promptly (timestamp timing works). Two reps: low ~2.25–3 s and ~6.5 s; top 0–1.5 s, 4–5 s, end. Low position good (chest near floor, body fairly straight). FAIL: at the top the hips fold up with knees under the hips (all-fours), so shoulders–hips–knees is not a straight line; hips hinge every rep. Identity, white studio, camera, no stands OK.
- Take 2 (prompt stressing straight board): edit/814024cb-217f-4019-aa4d-5fcb39d6d8c3. Preflight PASS (t2). QA: same as take 1 — two reps (low ~2.5 s, ~6.5 s), clean top/bottom, ends at top; top hips still folded.
- Finding: the approved K01 still itself shows hips folded/knees nearly under hips; the model follows the approved reference over the text. Both takes match approved K01–K03 → TEST PASS per approved stills. Primary: take 1. If a straighter knee-plank is wanted, regenerate K01 first; more video credits will not fix it.
## EX05B take 1 — TEST PASS
- Flow: collection 05B, edit/6fea9996-82ff-4505-884e-e642deea0515. Preflight PASS (05B t1).
- QA (0.5–1 s steps, low-res scrub): still ~0–1.25 s, then small hops (~3 in) with airborne frames ~2 s, ~4 s, ~7 s; split stance alternates (~1.5 s, 5 s, 8 s); feet within ~one shoe length; arms bent, low, opposite swing; stays on the spot; camera locked; white studio; no stands. ~5–6 hops in 9 s (fewer than the 0.8 s rhythm asked). Physical near/far leg exchange per hop should get a full-res motion check in post.
- Post: trim the first ~1.25 s still lead-in.
## EX05A take 1 — TEST PASS
- Flow: collection 05A, edit/e2d6b6dc-a817-4f23-8690-2b6d19d1e06f. Preflight PASS (05A t1).
- QA (0.5–1 s steps, low-res scrub): still ~0–1 s, then steady easy jog in place to the end: alternating foot contacts, low heel lift, bent arms with compact opposite swing, no drift, no high knees, camera locked, white studio, no stands.
- Post: trim first ~1 s; find a loop point on matching foot contacts.


- Take 5 (Frames mode, 4 s, 12 credits): edit/6ba3c7fa-885b-4674-a1b4-086c09948c37. Start = 03_L01_pad169.png, End = 03_L04_pad169.png. Prompt: "The boy lying face down slowly lifts his back leg, the leg farther from the camera, straight up off the floor with the knee locked straight, while the front leg nearest the camera stays flat on the floor the whole time. Smooth, slow, controlled lift that reaches the end pose and holds it still for the last half second. Hips and stomach stay on the floor, head lifts only slightly. Fixed tripod camera, no camera movement, seamless pure white studio, no light stands. Same boy, same clothes, same proportions throughout."
  QA: rest 0–0.5 s; back leg rises from ~1 s, peaks a little high ~2.5 s, settles to the L04 pose and holds; front leg flat in front the whole time; knee straight, hips down. TEST PASS (back-leg segment).
- Charles correction (2026-12-01 00:08): takes 2–3 lift the FRONT leg, not the back leg as first logged above. Final EX03 = take 5 (back) + take 4 (front), both Frames mode; take 2 is no longer used.

## Charles review 2026-12-01 00:26 — EX05A and EX05B rerun

- **EX05A take 1 rejected by Charles:** it reads as running forward on a moving floor, a shuffle. Cause: R01–R03 are stride poses (one leg reaching forward, one back). **Take 2** attached the master only. The prompt said knees lift under the body and feet land on the same footprint. QA: stands ~0–2 s, then knee-lift jog in place (knee up ~2.75 s, ~6.25 s), body stays over one spot, arms pump. Candidate; Charles to confirm the feel.
- **EX05B take 1 rejected by Charles:** the middle airborne reference (C02) made the model stop mid-scissor. **Take 2** attached master + C01 + C03 only, with continuous hops and every landing a split stance. QA: still ~0–1.5 s, then alternating split stances from ~2 s to the end, close feet, bent low arms. Candidate; Charles to confirm.
- Preflight for both reruns: **FAIL only on the attachment-set rule** (fewer frames than the manifest, by owner direction). All SHA checks passed. Receipts kept.
- Lesson: **do not attach stride or mid-air pose stills for cyclic moves.** The model treats each still as a stop. For running in place, use the identity master plus words. For scissors, give only the two landing stances.

## EX03 take 6 — back leg only, start and end raised (Charles, 2026-12-01 06:42)

- Charles deleted the front-leg (L02) padded image so only the back-leg pose remains. Frames mode, 9 s, 27 credits. Start = End = Flow asset "Boy exercising on white background", the back-leg-raised image. Prompt: lower back leg 0–2 s, rest 2–3 s, lift and hold 3–5.5 s, lower 5.5–7 s, lift and end raised 7–9 s; front leg never moves.
- Flow: edit/09d3e5de-a129-44c1-a7e2-95c88689ae20.
- QA: **motion is right.** Only the back leg moves: down (flat ~1.5–2.5 s), up (~4–5 s), down (~6.5 s), up (~8 s to end). Front leg stays flat, hips down. **Framing fails:** the frame is zoomed in, head cut off at the right edge and feet at the left. The asset was not the full padded 16:9 copy, so Flow cropped it to fill the frame. Not usable as is.
- Fix: same prompt with the real padded `03_L04_pad169.png` as start and end, so the whole body is in frame.
- Flow showed a "running low on credits" banner after this run.

## Post-production — white TEST loops (2026-12-01)

Charles downloaded the selected originals into Drive `00 USE THESE - Chart 1`. The loops are in `00 USE THESE - Chart 1/Edited TEST loops 2026-12-01/` (720p, 24 fps, about 15 s, white background).

| Loop | Source and edit | Cycle | Joint |
|---|---|---|---|
| EX01 toe touch | take 2; light stands and left pole painted out per frame from the neighbouring backdrop (`clean_ex01.py`) | 4.12 s | 1.14 smooth |
| EX02 partial sit-up | take 1, first 2.75 s trimmed | 2.75 s | 0.88 smooth |
| EX03 leg raise | take 5 back leg forward + reversed, then take 4 front leg forward + reversed (rest frames differ by 2.1/255) | 16.0 s | 1.32 smooth |
| EX04 knee push-up | take 1, first 1 s trimmed | 3.88 s | 1.86 slight hitch |
| EX05A run in place | take 2, first 2 s trimmed | 1.12 s | 1.09 smooth |
| EX05B scissor hops | take 2, first 1.5 s trimmed | 1.88 s | 1.12 smooth |

Loop points come from `tools/video_finish` `find_loop` (window 2, cover 0.5), with per-clip minimum cycles in `receipts/2026-12-01/make_loops.py`. The existing `config.json` clip entries describe the older pre-v1.6 clips and were not used or changed. No gym composite yet. Renaming the originals in Drive failed because the desktop shell could not mount the Google Drive folder, so they keep Flow's names.

## Combined specialist screening of the generated motion (2026-12-01)

Per [COMBINED_SPECIALIST_REVIEW.md](COMBINED_SPECIALIST_REVIEW.md), step 3 (after actual generated motion). **AI screening of real decoded MP4 frames, not credentialed human review.** The evidence was the white TEST loops (`Edited TEST loops 2026-12-01`, [Drive folder](https://drive.google.com/drive/folders/1q6wghBJn1OeWOukDPG0Kf_iB7ltpocz0)): per-exercise sheets of about 24 frames per cycle, loop-seam frames, and full-cycle leg close-ups for EX03, EX05A and EX05B. Role A and Role B ran as two separate reviewers that did not see each other's results. The coordinator then checked the EX05A and EX05B concerns at full resolution.

| Exercise | A — anatomy and consistency | B — youth movement safety | Combined | Smallest next action |
|---|---|---|---|---|
| EX01 toe touch | PASS | CORRECT: forward bend and overhead reach present; backward bend not visible (f28–f56 upright reach) | **CORRECT** | Regenerate with a small, clearly visible backward lean (not a forced arch); keep everything else |
| EX02 partial sit-up | PASS | PASS (6-inch foot spacing not judgeable from a side view) | **PASS** | — |
| EX03 alternate leg raise | PASS WITH NOTE: ownership correct (far leg, then near leg); pelvis rolls at the back-leg peak | PASS WITH NOTE: both legs alternate; back-leg lift much higher than front, more lower-back arch | **PASS WITH NOTE** | Optional: lower, matching back-leg height |
| EX04 knee push-up | PASS | PASS WITH NOTE: hips fold at the top (matches approved K01); chest-to-floor not confirmable | **PASS WITH NOTE** | A straighter knee-plank needs K01 regenerated first |
| EX05A stationary run | PASS WITH NOTE: uneven knee drive | CORRECT: left knee lifts (f5–f13); right leg only heel-rises (f19–f26) | **CORRECT** | Confirmed at full res (f8–f12 vs f20–f24). Regenerate or edit for an equal right-foot lift of about 4 in |
| EX05B scissor hops | HUMAN REVIEW: lead-leg switch unconfirmable at panel size | CORRECT: same leg leads at f0 and f22; arm reach not matched to legs | **CORRECT** | Confirmed at full res: the split stances at f0 and f22 have the same lead leg (airborne frames f17/f28/f39 do occur). Regenerate so the lead leg alternates |

Nothing hazardous or impossible for an ordinary 12–13-year-old was found. Seams are smooth for all six. Charles still accepts or rejects each final video.

## White-background versions (2026-12-01)

Per the AGENTS.md white-studio direction. `receipts/2026-12-01/whiten.py` fits a smooth quadratic backdrop per clip from backdrop pixels of the median frame. It lifts backdrop-like pixels to white by flat-field division and blends anything that differs from the backdrop (Mark, hair edges, contact shadow) back to its original value. These are separate `_WHITE` files; the loops and Flow originals are untouched. Measured: backdrop mean 225–249 → 253–254; pixels classed as subject changed by 0.0 in every clip. The visual before/after check showed a white seamless background, unchanged Mark and a kept small floor shadow. The white files were sent to Charles in chat because the desktop link disconnected before they could be written to Drive.

## Charles-supplied EX03 candidate clips (2026-12-01 evening)

Charles generated extra EX03 clips himself and put them in `00 USE THESE - Chart 1`. Agent QA (pulled through the Drive connector):

- `1053788995_1796169333310516.mp4` and `1053788995_1796169373511984.mp4`: **byte-identical duplicates** (SHA-256 8564a0da…). 1280×720, 8 s. Two lifts, at ~1.7–2.3 s and ~4.3–5.0 s. **Not usable:** the lift is very high (~45–60°) with a clearly bent knee. The flat leg wears **black socks and grey shoes** (off-model; Mark has grey socks and blue shoes), and the second lift shows a grey sock and blue shoe, so the footwear changes mid-clip. Both lifts appear to come from behind the flat leg, so alternation is not demonstrated. Mark is small in frame.
- `365658119_1796169319035992.mp4`: **portrait 720×1280**, 8 s. Two lifts, at ~1.7–2.3 s and ~4.7–5.3 s. **Not usable:** both lifts look like the same leg; the lift is very high (~60°), higher than the current loop's back leg, which was already flagged; Mark fills only a thin band at the bottom of a portrait frame, so a 16:9 crop would mean heavy upscaling.
- `Boy_lifting_leg_on_floor_4e10c307.mp4` (new copy): the existing EX03 take 5.
- **Correction (agent re-check at full resolution, after Charles's prompt):** `365658119` **does alternate**. Lift 1 (~f30) is the near leg (raised shorts panel in front); lift 2 (~f100) is the far leg (raised thigh from behind the flat near leg). The earlier "same leg" call came from low-res panels and was wrong. `1053788995` also alternates, but its socks and shoes are off-model.
- **EX03 v2 loop built from `365658119`:** a ~93 px vertical camera tilt in the first 2 s was cancelled per frame (alignment on arm/chest edges). Then a 720×580 band was cropped, the backdrop whitened (subject delta 0.01), the band scaled 1.24× and padded to 1280×720 white. Cycle f19–f171 (6.33 s), with a 6-frame seam blend (joint 2.62 → 0.29). Drive: [EX03_leg_raise_v2_TEST_loop_WHITE.mp4](https://drive.google.com/file/d/1zcmXOX7uPRqqbCGAyWMXvifjSkrf1BdU/view). Parameters: `receipts/2026-12-01/ex03_v2_loop.json`.
- **Screening of the v2 loop (independent Role A / Role B):**
  - A: PASS WITH NOTE. Same Mark throughout, on-model footwear, alternation confirmed (near leg f12–48, far leg f84–118), no warping from stabilization or scaling; a faint cross-fade ghost at hair and chin around f147–f151.
  - B: **CORRECT**. Alternation, straight knees, palms and control are good, but both lifts reach roughly 50–70° of hip extension with pelvic roll and lower-back hyperextension, against the booklet's modest lift (~15–25°). The head barely lifts.
  - Combined: **CORRECT.** On safety this is worse than the current loop, where only the back leg was high. The current EX03 loop stays in the storyboard. v2 is kept as an owner-review candidate.
- **EX03 v3, capped (Charles, 2026-12-01 21:01):** "take out the top end … I actually want a little bit of exaggerated movement … it does roll the hips slightly, and that's kind of the goal." Built from the stabilized v2 frames. Each lift plays up to about 55% of the peak rise (98–100 px of 181–189 at 640 px; roughly 30°), holds 5 frames, then plays the same frames reversed. Frames above the cap are removed. Cycle 4.17 s; rest-pose junctions 2.78 and 3.26 and loop joint 2.62 ("slight hitch" range, rest pose only). Parameters: `receipts/2026-12-01/ex03_v3_capped.json`. **Storyboard EX03 card now shows v3 with status OWNER REVIEW.** Lift height and hip movement are an owner-directed stylistic choice. Agent screening of the full-height version (CORRECT) stays on record; v3 has not been re-screened.
- **EX03 v4, slowed (Charles, 21:08: "slow it down … extra frames at the peak … at the bottom … people just don't move that quickly"):** v3's lift segments are motion-interpolated to half speed (ffmpeg `minterpolate` mci/aobmc, bidirectional); each lowering is the reversed lift. Peak hold is 12 frames (0.5 s). Before each lift there are 36 rest frames (1.5 s), made by ping-ponging real rest frames to keep natural micro-motion. Cycle 7.33 s. Frame check: clean, except a faint double shoe outline on single interpolated frames (for example f41). Parameters: `receipts/2026-12-01/ex03_v4_slow.json`. **The storyboard EX03 card now shows v4 (OWNER REVIEW).**
- Smallest fix for either loop: Frames-mode runs (rest → each leg's pose) with the lift capped so the thigh just clears the palms, plus a small head lift.

## Exact prompts (Ingredients runs)

### EX02 take 1

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) performs exactly three slow, controlled straight-leg partial sit-ups in nine seconds, about three seconds per repetition. Exact side view, fixed tripod camera, his head toward frame left and his feet toward frame right, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Each repetition: (1) start lying flat on his back with both legs straight, heels on the floor, arms resting along his sides, matching the lying-flat reference; (2) slowly curl his head and the tops of his shoulders a small amount off the floor, chin slightly tucked, matching the small head-lift reference; (3) continue a little higher until his shoulder blades just clear the floor, hands sliding a few inches toward his knees, lower back staying on the floor, matching the higher-lift reference, and hold briefly; (4) lower slowly all the way back to lying flat and rest for a moment. Legs stay straight and still, heels never lift. This is a small partial curl, not a full sit-up: he must not sit upright, bend his knees, reach his knees or jerk his neck. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. End lying flat in the exact starting pose so the clip loops.

### EX03 take 1

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) performs exactly two slow, controlled alternating straight-leg raises lying face down, in nine seconds. Exact side view, fixed tripod camera, his head toward frame right and his feet toward frame left, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Each cycle: (1) start lying face down, both legs straight and resting on the floor, hands under the front of his thighs, chin near the floor, matching the face-down rest reference; (2) slowly lift the leg nearest the camera straight up a few inches with the knee locked, head and chest lifting slightly, hips and stomach staying on the floor, matching the first leg-raise reference, and hold briefly; (3) lower that leg all the way to the floor; (4) slowly lift the other leg, the one farther from the camera, straight up a few inches, matching the second leg-raise reference, and hold briefly; (5) lower it all the way back to the face-down rest. Only one leg is up at a time; never lift both legs together, never arch into a superman, never bend the knee, twist the hips or slide forward. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. End in the exact face-down starting pose so the clip loops.

### EX03 take 2

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) lies face down and does one slow raise with each leg, one leg at a time, in nine seconds. Exact side view, fixed tripod camera, his head toward frame right and his feet toward frame left, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start moving within the first second; no long pause at the start. Timing: 0 to 1 second, rest face down with both legs flat on the floor, matching the face-down rest reference. 1 to 4 seconds, lift only his RIGHT leg, the leg nearest the camera, straight up about six inches with the knee locked straight and toes pointed, hold it for a moment, then lower it fully to the floor, matching the first leg-raise reference. 4 to 5 seconds, rest with both legs flat. 5 to 8 seconds, lift only his LEFT leg, the leg farther from the camera, straight up about six inches with the knee locked straight, hold for a moment, then lower it fully, matching the second leg-raise reference. 8 to 9 seconds, rest with both legs flat. While one leg is up, the other leg stays flat on the floor. Head and chest lift only slightly; hips and stomach stay on the floor. Never lift both legs at once, never bend a knee, never lift a leg higher than about six inches, never arch into a superman. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. End face down in the exact starting pose so the clip loops.

### EX03 take 3

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) lies face down and slowly lifts ONLY his NEAR leg, the leg closest to the camera, twice, in nine seconds. Exact side view, fixed tripod camera, his head toward frame right and his feet toward frame left, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start moving within the first second. Timing: 0 to 1 second, rest face down with both legs flat, matching the face-down rest reference. 1 to 4 seconds, lift the near leg straight up about eight inches with the knee locked straight, hold for a moment, lower it fully to the floor. 4 to 5 seconds, rest. 5 to 8 seconds, lift the same near leg again the same way, hold, lower fully. 8 to 9 seconds, rest. The lifted leg is IN FRONT of the other leg, closer to the camera, and partly hides the flat leg behind it, exactly as in the near-leg raise reference where the raised thigh is in front. The far leg behind stays completely flat on the floor the whole time. Use only the face-down rest reference and the near-leg raise reference for the pose; do not copy the far-leg raise reference. Head and chest lift only slightly; hips and stomach stay down. Never lift both legs, never bend the knee, never lift higher than about eight inches. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. End face down in the exact starting pose.

### EX04 take 1

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) does exactly two slow, controlled kneeling push-ups in nine seconds. Three-quarter side view, fixed tripod camera, his head toward frame right, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start moving within the first second; no long pause at the start. Knees and hands stay planted on the same spots the whole time, feet lifted behind him. Timing: 0 to 1 second, top position with arms straight and a straight line from shoulders through hips to knees, matching the arms-straight reference. 1 to 2.5 seconds, bend both elbows evenly through the midway position, matching the midway reference, down to the low position with his chest close to the floor, matching the low reference. 2.5 to 4 seconds, press back up through midway to arms straight. 4 to 5 seconds, brief pause at the top. 5 to 8 seconds, repeat the same push-up down and up. 8 to 9 seconds, hold at the top. Body stays straight: no sagging stomach, no hips piking up, no toes-on-floor full plank, no elbows bending backward, no sliding. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build with small soft shoulders. End at the top with arms straight, the exact starting pose, so the clip loops.

### EX04 take 2

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) does exactly two slow, controlled kneeling push-ups in nine seconds. Three-quarter side view, fixed tripod camera, his head toward frame right, whole body always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start moving within the first second. Set-up: knees on the floor well BEHIND his hips, hands flat on the floor directly under his shoulders, feet lifted behind him. His body is one straight rigid board from his knees through his hips to his shoulders and head, like a plank from the knees, in every frame. The hips never fold or rise; the hips move down and up only together with the chest. Timing: 0 to 1 second, top position, arms straight, straight board, matching the arms-straight reference. 1 to 2.5 seconds, bend both elbows evenly through the midway reference down to the low reference, chest close to the floor. 2.5 to 4 seconds, press back up to arms straight, body still a straight board. 4 to 5 seconds, brief pause at the top. 5 to 8 seconds, repeat the same push-up. 8 to 9 seconds, hold at the top. Knees and hands never move. No hips piking up, no sitting back toward the heels, no sagging stomach, no toes-on-floor full plank, no sliding. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build with small soft shoulders. End at the top in the exact starting pose so the clip loops.

### EX05A take 1

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) jogs gently in place for nine seconds. Three-quarter front view facing toward frame right, fixed tripod camera, whole body including both shoes always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start jogging within the first half second; no pause at the start. Easy, steady, low stationary run at about eighty steps per minute: one foot lands under his hips while the other heel lifts a few inches behind him, then they swap, matching the three running references in order. Alternate left and right foot contacts evenly the whole time. Arms bent at about ninety degrees, compact natural opposite arm swing close to his sides, hands relaxed. He stays on the same spot: no forward drift, no jumping, no high knees, no sprinting, no arms crossing his chest, no turning. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. Keep the same rhythm to the last frame so the clip loops seamlessly.

### EX05A take 2 (master only)

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) jogs on the spot for nine seconds. Three-quarter front view facing toward frame right, fixed tripod camera, whole body including both shoes always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start jogging in the first half second and never stop. This is jogging IN PLACE, not running forward: his body stays exactly over the same spot on the floor and does not travel at all. Each step, one knee lifts up in front of him to about hip-height halfway, the foot rising about six inches straight up under his body, then that foot comes straight back down onto the SAME footprint while the other knee lifts. Feet only move up and down, never forward or backward; no stride, no reaching leg, no pushing off behind him. A light springy rhythm, about two steps per second, both feet briefly light on the floor. Arms bent at about ninety degrees pumping forward and back opposite to the knees. The floor is plain and still; nothing moves except the boy. No shuffling, no sliding feet, no treadmill, no forward drift, no turning. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. Keep the same rhythm to the last frame so the clip loops.

### EX05B take 2 (master + C01 + C03)

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) does continuous small scissor hops in place for nine seconds. Three-quarter front view facing toward frame right, fixed tripod camera, whole body including both shoes always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start hopping in the first half second and never stop or pause. The two split-stance references show the two landing positions: one foot about one shoe length in front of the other, then the opposite. On every hop he springs a few inches off the floor and switches his legs in the air, landing in the opposite split stance, then immediately springs again and switches back. Bouncy, continuous rhythm, about one hop every 0.7 seconds, about twelve hops in total. Never land or stand with feet side by side; every landing is a split stance with the other foot in front. Feet stay close: never more than one shoe length apart front to back, no wide splits or lunges. Arms relaxed and bent, swinging slightly forward and back opposite to the legs, below shoulder height. He stays on the same spot. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. Keep the same rhythm to the last frame so the clip loops.

### EX05B take 1

> The same twelve-year-old boy from the front standing reference image (identical face, messy brown hair, blue tank top, light-grey shorts, black wristband, blue shoes) does small scissor hops in place for nine seconds. Three-quarter front view facing toward frame right, fixed tripod camera, whole body including both shoes always in frame, seamless pure white studio floor and background, no light stands or studio equipment visible. Start hopping within the first half second. Steady rhythm of about one hop every 0.8 seconds. Each hop: from a short split stance with one foot about one shoe length ahead of the other, matching the split-stance reference, make a small hop about three inches off the floor, matching the airborne reference, switch the two legs in the air, and land softly in the opposite split stance, matching the opposite-stance reference. Then hop again and switch back. Feet stay close: never more than one shoe length apart front to back, no wide splits, no lunges. Arms relaxed and bent, swinging slightly forward and back opposite to the legs, below shoulder height, never straight out, never crossing the chest. He stays on the same spot: no drifting, no turning, no ballet, no extra legs. No camera movement, no text, props, mat, other people. Ordinary slim middle-school build. Keep the same rhythm to the last frame and end in the starting split stance so the clip loops.

