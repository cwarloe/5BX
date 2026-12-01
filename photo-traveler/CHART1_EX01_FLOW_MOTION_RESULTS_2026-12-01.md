# Chart 1 EX01 toe touch — Google Flow motion results

**Status: TEST.** Take 2 is the current best EX01 motion candidate. It is **not** an owner-approved finished video. Date: December 1, 2026 UTC (November 30 in Boise).

## Summary

| Take | Result | Main reason | Flow location |
|---|---|---|---|
| 1 — calibration pass | **Output not used** | Bend too shallow (hands at knees), rounded back, no backward reach | Collection `90 — QA & Rejected Tests`, renamed `EX01 take1 REJECT - too shallow, no back reach` ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/9f698784-63ca-4491-a49d-1ba1e5dcc9e1)) |
| 2 | **TEST PASS** (one crop fix) | Deep hinge to shoes, flat back, soft knees, visible small back lean, loops | Collection `01 — Toe Touch` ([open](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357/edit/73ea18ac-adc1-416a-a16c-9fc555c301d0)) |

Charles's first reaction to take 2: "freaking brilliant … way beyond my expectations." This is positive feedback, **not** final video acceptance.

Credits: 2 × 27 = **54** of the 300-credit Chart 1 test budget.

## The method: two passes per exercise (expected, not a failure)

Plan on **two takes per exercise**. Take 1 is a **calibration pass**: it shows what the model does by default with a faithful first prompt. Take 2 corrects exactly what take 1 got wrong. Budget 54 credits per exercise; a third take is the exception.

| Step | What to do | EX01 example |
|---|---|---|
| 1. Load inputs | Attach the Mark v1.6 master first, then the unique pose references in sequence order. | Master, T02 bend, T01 overhead, T04 back reach |
| 2. Calibration prompt | Use the runbook prompt for the exercise as written, with one line that maps each reference image to its phase. | Take 1 prompt below |
| 3. Generate take 1 | One 720p, 9 s clip. | 27 credits |
| 4. Frame review | Scrub at about 1 s steps. Check identity, camera, framing, feet, loop end, then **each phase of the exercise against its reference**. Write PASS/FAIL per item. | Identity PASS; depth FAIL; back reach FAIL |
| 5. Diagnose the cause | Name the probable cause for each FAIL, not only the symptom. | Three reps in 9 s rushed the motion, so it went shallow and skipped the back reach. |
| 6. Correction prompt | Rewrite, do not tweak: fewer reps, numbered phases tied to references, a stated depth target and its opposite, a ban on each observed failure, short holds, loop instruction. | Take 2 prompt below |
| 7. Generate take 2 | Same inputs, same settings. Put it in the exercise collection. | 27 credits |
| 8. Frame review and file | Same review as step 4. Name and file both takes: winner to the exercise collection, calibration take renamed and moved to `90 — QA & Rejected Tests`. Record both prompts here. | Take 2 TEST PASS |

Fix small visual defects (for example, stray studio equipment at the frame edge) in post-production, not with another paid take.

## Settings (both takes)

Google Flow project [5BX Chart 1 — Mark v1.6 — CURRENT](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357). Video · Ingredients · **Omni 1.2 Flash** · 16:9 · 720p · 9 s · x1 · 27 credits.

## Inputs (both takes, in this order)

| Slot | Flow asset name | Intended source | Manifest ID |
|---|---|---|---|
| 1 | Boy standing in athletic wear | Mark v1.6 front A-pose master | `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8` |
| 2 | Boy bending over in exercise pose | EX01 T02 knee flat-back | `1LYQzfEohWip47CFuTWfYwY1INHoTNbwj` |
| 3 | Boy with arms raised | EX01 T01 arms overhead | `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH` |
| 4 | Boy stretching arms upward | EX01 T04 backward reach | `1DqPkZbTRQh_58bfjkmKcolVvV0PN3S23` |

Charles uploaded the four images to Flow. They match the manifest images **by visual check only**. Flow shows generic asset names, so the SHA-256 match was not verified.

## Process gap (record honestly)

`tools/generation-preflight.js` was **not** run, and there is **no PASS receipt** for either take. This does not follow the CLAUDE.md/AGENTS.md gate. Before EX02, run the preflight for each job and keep the receipt. Optional: back-fill a receipt for EX01 if the original bytes can be compared.

## Take 1 prompt — calibration pass (output not used)

> A realistic twelve-year-old boy identical to the supplied Mark v1.6 reference (front standing image) performs three smooth repetitions of a simple standing toe-touch exercise in nine seconds. Use the other images as pose guides: arms straight overhead is the start and return pose, the bent-forward image is the bottom of the toe touch, the slight lean-back with arms overhead is the backward reach. Fixed tripod camera, three-quarter-to-right profile, whole body including hands and shoes inside frame, pure white studio. Begin feet comfortably apart, hands reaching straight overhead. Hinge slowly forward from the hips, knees noticeably but gently bent, back long and neutral, fingertips hang near shoelaces without forced floor contact or stretched arms. Return to the exact overhead pose, then a small balanced upward-and-backward reach without overextension, then return overhead; repeat this cycle three times. Feet never travel; face, shoulders, clothes, watch and shoes never change. Natural ordinary middle-school build, no big deltoids, no camera movement, no text, prop, mat, second person or jump.

Frame QA (about 1 s steps): identity, white studio, locked camera, planted feet and overhead loop end all good. **Failures:** bottom stops at knee/mid-shin; back rounds instead of hinging; arms swing forward to horizontal and return overhead, with **no** backward lean.

## Take 2 prompt — TEST PASS

> The same twelve-year-old boy from the front standing reference image (identical face, hair, blue tank top, light-grey shorts, black watch, blue shoes) performs exactly two slow, deliberate toe-touch repetitions in nine seconds, about four and a half seconds per repetition. Fixed tripod camera, three-quarter view facing frame right, whole body always in frame, pure white studio, feet planted shoulder-width apart and never moving. Each repetition: (1) start standing tall with both arms straight overhead, matching the arms-overhead reference; (2) hinge deeply forward at the hips with knees softly bent, back flat and long, head in line with the spine, until the fingertips reach down to the tops of the shoes, matching the bent-forward reference exactly, and hold that low position for a brief moment; (3) rise smoothly back to arms straight overhead; (4) clearly lean the upper body slightly backward with arms overhead, hips pushed a little forward, matching the lean-back reference, and hold briefly; (5) return to upright arms overhead. The bottom position must be low: hands at the shoes, not at the knees. The backward lean must be clearly visible. No rounding the back, no swinging arms forward, no camera movement, no text, props, mat, other people or jumping. Ordinary slim middle-school build. End in the exact starting pose so the clip loops.

Frame QA (about 1 s steps): bottom at ~2 s and ~6 s with fingertips at the shoes, flat back, soft knees; overhead with small back lean at ~3–4 s and ~8 s; starts and ends overhead. Identity, outfit, camera, framing and planted feet are stable.

**Defect:** black light-stand legs are visible in **both lower corners for the full clip**. Remove with a small crop in `tools/video_finish/`. Do not spend credits to fix it.

**Minor:** the backward lean is small. It is acceptable for TEST.

## What worked — use for EX02–EX05B

1. **Fewer, slower reps.** Two reps in 9 s (about 4.5 s each) gave full range. Three reps in 9 s gave shallow, rushed motion.
2. **Numbered phase list.** Write each phase as a numbered step and name the reference image for it ("matching the bent-forward reference").
3. **State the depth target and its opposite.** "Hands at the shoes, not at the knees" fixed the shallow bend.
4. **Ban the observed failure.** "No swinging arms forward" plus "clearly lean … and hold briefly" produced the back reach.
5. **Short holds** at the end positions make each phase readable.
6. **List identity items** (face, hair, tank, shorts, watch, shoes) in the first sentence.
7. **End with "End in the exact starting pose so the clip loops."**
8. **Add to future prompts:** "seamless white cyclorama, no light stands or studio equipment visible."

## Next steps

1. Download the take 2 MP4 unchanged. Archive it to the Drive EX01 folder with this prompt and QA.
2. Crop the corners and build the loop in `tools/video_finish/`.
3. EX02 partial sit-up: run the preflight, then apply the lessons above.
