# Grok Imagine playbook — prompts, settings, results and lessons

Started 9 December 2026 (America/Boise). This file records every Grok Imagine run that produced a usable clip or still, and every path that failed, so the next session can repeat a win instead of rediscovering it. Add to it after each session. The Chart 1 EX05A/EX05B loop recipes stay in [RECIPE_keyframe_loop.md](RECIPE_keyframe_loop.md).

All outputs below are **v1.x TEST**. Charles alone accepts finished video.

## Standing rules learned this session

1. **Mark is a 12–13-year-old boy with no body hair** (Charles, Dec 9). Any still or clip that shows armpit or body hair is rejected. Put this sentence in every Mark prompt: `a 12-year-old boy with a slim, pre-teen build and completely smooth, hairless skin: no armpit hair, no body hair anywhere.` Raised-arm and hands-behind-head poses are the risk cases; zoom on the underarm before accepting.
2. **Regenerate the whole image; do not inpaint the problem** (Charles, Dec 9). A Grok edit that "removes armpit hair" washed out that part of the body instead of producing natural skin. Regenerate the full still with the corrected prompt, then regenerate any video made from it.
3. **Stills first, then video.** Follow the AGENTS.md order: low-res card, then 480p flipbook, then one native still per pose (one request at a time), then video with every still tagged. Going straight to video from one start image made Grok invent poses (see failures 1 and 2).
4. **Check every take against `data/5bx-charts.json` before calling it usable.** Read the exercise's `start`, `movement` and `notes` text, then check the frames. Owner rules in AGENTS.md override the 1950s book where they conflict. Example: the Chart 1 scissor jumps use compact arms per Charles's Nov 28 rule, not the book's shoulder-high arms.
5. **Attach the Mark v1.6 master** (`1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`) to every Mark video, as the Drive file `5BX Chart 3 - Video Prompts.txt` requires.
6. **Preflight gap:** the Dec 9 runs did **not** use `node tools/generation-preflight.js`. Run it before the next paid generation, as CLAUDE.md requires.

## Tool and settings (what "worked on" means)

- **Tool:** Grok Imagine at `https://grok.com/imagine`, Charles's account, driven from Claude in Chrome. Grok does not show a model version in the UI, so there is none to record. Record the date with each run.
- **Video mode:** 720p, 6 s (the minimum), 16:9. Upload the stills, then type `@` in the prompt box and pick `Image 1`, `Image 2`, and so on to tag each still inline at the sentence that describes that pose. The first uploaded image is the start frame.
- **Image mode:** set the aspect ratio to **16:9** before submitting. It defaults to Auto, and a portrait reference then gives a portrait output. There is a Speed / Quality 2.0 toggle; the stills below came from the default after clicking Quality.
- **Regenerate** (right panel on a result page) reruns the same prompt and inputs for another take. Each take is a separate generation.
- **Weekly limit:** after about 12 video generations on Dec 9, Grok showed "halfway through your weekly limit." Plan takes accordingly.
- **Loading Drive stills into Grok without manual uploads:** see [tools/grok_bridge/README.md](../tools/grok_bridge/README.md).

## Working recipes

### Chart 3 EX02 — sit-up, hands behind head (Take C, Dec 9) — USABLE TEST

Book text (`5bx-charts.json`, chart 3, exercise 2): back lying, feet 6" apart, arms clasped behind head, knees bend slightly; sit up to vertical, keep feet on floor.

**Still S01 (lying start).** Image mode, 16:9. Uploads: `Image 1` = Mark supine anchor (Drive `13Broo4HlT5DpWFxy6ryamlUxkc_KXGWH`), `Image 2` = Mark master.

```
One single photorealistic photograph, one person, one pose, not a collage. Keep exactly the camera, true side view, distance, scale, framing, white studio floor and lighting of @Image1 , with his head on the left side of the picture and feet on the right. Same boy as @Image2 (face, age, slim build, blue tank, gray shorts, black wristband, blue shoes). Pose: lying flat on his back on the floor, feet about six inches apart with heels on the floor, knees bent only slightly, fingers interlaced behind his head, elbows out to the sides resting near the floor, head resting on the floor. Whole body visible with wide white margins. No text or labels.
```

Result: Grok post `92aa6f74-2216-4244-be29-47e318a01238`. Drive: `Chart 3 - Ex 2 - Sit-Up S01 - Mark 1.6 - Grok native TEST.jpg` in Chart 3 - Mark 1.6 Drafts. Underarm checked clean. The body fills most of the frame width, so margins are tight.

**Still S03 v2 (vertical seated).** Image mode, 16:9. Uploads: `Image 1` = S01 above, `Image 2` = Mark master.

```
One single photorealistic photograph, one person, one pose, not a collage. Keep exactly the camera, true side view, distance, scale, framing, white studio floor, lighting and the exact foot position of @Image1 ; same boy as @Image2 , a 12-year-old boy with a slim, pre-teen build and completely smooth, hairless skin: no armpit hair, no body hair anywhere. Change only the pose: he has sat all the way up to a vertical seated position, torso upright, fingers still interlaced behind his head with elbows out to the sides, hips and heels in the same place on the floor, legs nearly straight with knees only slightly bent, feet flat on the floor, facing the right side of the picture. Same body size and scale as the lying boy in the first image. No text or labels.
```

Result: Grok post `21a068ac-4e17-4122-ad67-05d4dbb8312a`. Drive: `Chart 3 - Ex 2 - Sit-Up S03 v2 no body hair - Mark 1.6 - Grok native TEST.jpg`. The first S03 (`a68cd7d8-…`, made without the age and no-hair sentence) showed armpit hair and is rejected.

**Video.** Video mode, 720p, 6 s, 16:9. Uploads in order: `Image 1` = S01, `Image 2` = S03 v2, `Image 3` = Mark master.

```
Static locked-off camera, true side view, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio floor and background, small natural contact shadow. The exact same 12-year-old boy as @Image3 , slim pre-teen build, completely smooth hairless skin with no armpit or body hair. He starts lying on his back as in @Image1 , fingers clasped behind his head, elbows out, feet slightly apart and grounded, legs nearly straight. He smoothly sits up all the way to the vertical seated position of @Image2 , hands staying behind his head the whole time, without pulling on his neck, lifting his feet, or swinging his arms forward, then lowers smoothly back down to lying flat. Two complete controlled repetitions in the six seconds, starting right away. Hips and heels stay in the same place; the camera never moves. Same blue tank, gray shorts, black wristband, blue shoes; no extra limbs. He ends in the same pose as the first image @Image1
```

Result: Grok post `ef6732b3-5bd9-405d-b8a5-87c97e0552ea`, 6 s, two full reps starting and ending flat, hands behind head throughout, legs nearly straight, camera locked, underarms clean in close-up frames at the top of each rep. Drive: `Chart 3 - Ex 2 - Sit-Up Hands Behind Head - Mark 1.6 - Grok TEST Take C.mp4` in Chart 3 - Mark 1.6 Drafts.

What made the difference: the phrase **"hands staying behind his head the whole time"** and **"starting right away."** Take A (same idea without them) dropped the hands at the top and idled 1.3 s. Take B kept the hands but used the older S03 with armpit hair, so it is rejected.

### Chart 4 EX05 — waist-high stationary run (Dec 9) — USABLE TEST

Book text: count a step each time the left foot touches the floor; lift knees waist high.

Video mode, 720p, 6 s, 16:9. Uploads: the four native Chart 4 stills from `chart4_native_highres_current_TEST.json`: `Image 1` = `04_EX05_R01.png` (`1TvDpp6pL_DfNNzA5FgEDSY0BufCe_att`), `Image 2` = R02 (`1UVWGI40E3NoduR_25ejJnvg8WwH4nr3s`), `Image 3` = R03 (`1nzs0cLkmknkbAKYBQGMWxHejZMkaH2Gn`), `Image 4` = R04 (`1Uv99BnnFSC-1kWZjFquA8k1rSnhGpIBg`). The master was not attached on this run; attach it next time.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy runs in place with high knees, in a relaxed, natural, energetic way, with no pauses and no travel forward (and the ground does not move under him, the shadow is constant): he starts in the @Image1 position with both feet under his hips. His right knee drives up toward waist height as in @Image2 , the right foot comes down under the hip as in @Image3 , then his left knee drives up toward waist height as in @Image4 , and comes down again, then he keeps running in place in that same cycle, right knee, left knee, alternating every step with the opposite physical leg. Knees rise toward waist height on every step. Feet land under the hips, never stepping forward and never moving sideways. Arms stay bent and swing naturally in opposition to the legs, with no flailing. Same three-quarter view the whole time, he never turns. Slight natural body bounce, upright torso, no big back bend. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs. He keeps an even rhythm, starting and ending in the same pose as the first image @Image1
```

Results (Drive, Chart 4 - Mark 1.6 Drafts): Take A `624bf710-bb22-4daf-8cc1-bd5f180108a8` goes straight into high knees; Take B `b1495aad-7861-49f3-ae7f-edbd3129d5e4` starts from standing. Both stay in place, keep the three-quarter view and reach near waist height. **Still to check:** true left/right leg alternation in playback, and underarm hair (these were made before the no-body-hair rule).

### Chart 1 T1 run → scissor and T2 scissor → run (Dec 9) — DRAFT TEST

Prompts: the T1 and T2 prompts in [RECIPE_keyframe_loop.md](RECIPE_keyframe_loop.md#transitions-run---scissor-draft-untested), used as written. T2 had one addition after the first failed take: `arms never reach out to the sides. He stays in the same three-quarter view the whole time and never turns to face the camera.` Stills: `T_RUN_LOOP_START` (`1X2ruwtBc_KRd83VP2nNoVvj-QB35S829`), `T_SCISSOR_START` (`1wQR9XM_hzDDaRgj3JljynUfSNjM5SG3n`), `05B_KF2_AIR` (`1Dkt89wvFz1nDsCGi_gKZjmuFTR1MYbmR`).

| Clip | Take | Grok ID | Verdict |
|---|---|---|---|
| T1 | A | `269d1e74-e294-473b-8662-4c7352408c31` | Draft keeper. Jogs then settles into front-to-back stances; small scale wobble around 0.2 s. Drive: Chart 1 Grok Transitions |
| T1 | B | `b21e9b30-7775-41e6-a78f-9751c24a67d1` | Reject: turns to face camera, arms fling out wide |
| T2 | A | `26c3c618-5e65-4699-af91-26870c7b83db` | Draft keeper. Strides are longer than the run loop; trim. Drive: Chart 1 Grok Transitions |
| T2 | B | `299496ff-…` | Reject: wide split for 2.5 s |
| T2 | C | `44431f31-…` | Reject: wide side squat stance |

T2 takes B and C read `T_SCISSOR_START` as a wide stance. If T2 is rerun, describe the start stance as "about one shoe length front to back" in words.

### Chart 3 EX03 — back extension, hands behind back (Dec 9) — DRAFT TEST, two flawed takes

Book text: front lying, hands interlocked behind the back; lift head, shoulders, chest and both legs as high as possible; keep legs straight, raise chest and both thighs completely off floor.

**Still B01 (prone start).** Image mode, 16:9. Uploads: `Image 1` = Mark prone anchor (Drive `109IDtjt8fcqfAesEUsDB-F5PjXYlZklI`), `Image 2` = Mark master. This wording returned an image; the earlier wording "fingers interlocked behind his lower back resting on his buttocks" returned nothing.

```
One single photorealistic photograph, one person, one pose, not a collage. Keep exactly the camera, true side view, distance, scale, framing, white studio floor and lighting of @Image1 , head on the right side of the picture and feet on the left. Same boy as @Image2 , a 12-year-old boy with a slim, pre-teen build and completely smooth, hairless skin: no armpit hair, no body hair anywhere. Pose: lying face down flat on the floor for a back-extension exercise, legs straight and together, both hands clasped together resting on his lower back just above the waistband of his shorts, elbows bent and relaxed, chin just above the floor, chest and thighs resting on the floor. Whole body visible with wide white margins. No text or labels.
```

Result: Grok `dfb7d6da-7b14-4071-bd1d-70d2703466b1`, accepted. Drive: `Chart 3 - Ex 3 - Back Extension B01 - Mark 1.6 - Grok native TEST.jpg`.

**Lifted still (B03): failed twice** (`3757a8aa-…` barely lifted; `2489f5b4-…` from the card-referenced retry came back flat and slow). See failure 8. The video below therefore uses the selected low-res card's lifted panel (Drive card `1UKxlPmGvP41u6P4TksBNu2ugMGrSDaQ7`, bottom-left quarter, cropped in the page) as the tagged top position. That is a pose reference for video only, not a native still.

**Video Take A.** Video mode, 720p, 6 s, 16:9. Uploads: `Image 1` = B01, `Image 2` = card B03 crop, `Image 3` = Mark master.

```
Static locked-off camera, true side view, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio floor and background, small natural contact shadow. The exact same 12-year-old boy as @Image3 , slim pre-teen build, smooth hairless skin. He starts lying face down as in @Image1 , hands clasped together on his lower back, legs straight and together. Back extension: he lifts his head, shoulders and chest and both straight legs at the same time, until his chest and both thighs are clearly off the floor as in @Image2 , holds briefly, then lowers everything together back to the floor. Hips stay on the floor, hands stay clasped on his lower back, legs stay straight and lift together, never one at a time, gaze down so the neck is not strained, no extreme arch. Two or three smooth controlled repetitions in the six seconds, starting right away. The camera never moves. Same blue tank, gray shorts, black wristband, blue shoes; no extra limbs. He ends in the same pose as the first image @Image1
```

Result: Grok `54910df2-6f3c-463c-8752-5168de1983eb`. Two reps, hands stay clasped, legs together and straight, camera locked. **Flaw:** the legs lift very high (about 45 degrees) while the chest barely leaves the floor.

**Video Take B** (resubmitted Take A's prompt from its result page): Grok `75e51736-3739-4a3d-ad3f-7777769de597`. The chest lifts more, but the knees bend; the book says keep the legs straight.

Both are in Chart 3 - Mark 1.6 Drafts as TEST. A third prompt asking for "both ends of his body lift evenly ... the feet rise only about a foot off the floor" never generated (see failure 9). Next try: a fresh session with that wording.

### Chart 3 EX05 — half knee bends (Dec 9) — NOT YET

The H01 still request (Mark master + the selected card's H01 panel, Drive card `1olAfVvxeEl1nJkSpc7oQ1WGU7oZ0iPn_`) returned, after a long delay, a boy standing straight with hands on hips: no knee bend. Grok `0e179bf6-2bcf-4a3a-a4df-82f337ddc75c`, rejected. A video from the two card panels (H01 half bend, H03 upright on toes) did not generate (failure 9). The prompt is in this session's log; rerun it in a fresh session.

### Chart 3 EX01 — toe touch stills (Dec 9) — PARTIAL, PAUSED

Charles has this exercise covered elsewhere (Dec 9), so the work is paused. Two usable native stills exist in Chart 3 - Mark 1.6 Drafts: **T01** overhead start (Grok `54f18d9a-43c8-40c5-9bf9-cb1e68f1706f`, uploads master + Chart 1 T01 `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH` + selected card `1uo5xMcGwHNGwuYm9QRvPZeuRXGvvn2Fx`) and **T04** center press (Grok `4208aed7-cb3b-4821-9e01-6f8e33748817`). See failure 3 for the side touches.

### Chart 2 clips found already in the Grok library (Dec 9)

Matched to Drive by exact byte size, then filed in Chart 2 stills and prompts (`1XLaZbJfHz7f9pE59NpGJSgEhxyQHeVyW`): full sit-up takes A (8 s) and B (10 s), and toe touch with arms overhead takes A and B (10 s each). The file `Chart 2 - Ex 1 - Toe Touch - Mark 1.6.mp4` has the same byte size as the Chart 1 `EX01_toe_touch_TEST_loop.mp4`, so it is probably a renamed copy, not a Chart 2 clip. The Chart 2 back extension, push-up and astride jump sources are in Charles's synced Downloads folder, not 5BX Video.

## What does not work (do not retry)

1. **One start image plus a text prompt for a multi-position exercise.** Grok invents the motion. Chart 3 toe touch from the Chart 1 T01 alone touched center only, put the hands on the head and came out portrait.
2. **Video before stills on a new exercise.** Same cause as 1. Make and check the stills first.
3. **Sideways bends in Grok image mode (left or right toe touch).** Four tries: editing T01, a new still with the card panel as pose reference, and a new still with T01 and T04 as camera references. Every time Grok swung the camera to a side or three-quarter view, and once reached the wrong side. Centered and upright poses hold the camera; lateral bends do not. Use another tool for lateral poses.
4. **Grok's edit box for a pose change.** "Describe your edit" plus Apply re-renders from a new camera angle. Use a fresh image request with the accepted still attached as the camera reference instead.
5. **Inpainting to remove body hair.** Washes out the area. Regenerate (rule 2).
6. **Pressing Escape or browser Back on a Grok result page.** Escape jumps to the Imagine home; Back reloads the page and wipes anything loaded by script. Use the sidebar Imagine link.
7. **Back-extension still with "fingers interlocked behind his lower back resting on his buttocks"** (Dec 9). Returned no image. The wording "both hands clasped together resting on his lower back just above the waistband of his shorts" worked.

8. **Grok image mode for "lifted" or "bent" poses.** The back extension top (chest and legs up) came back flat or barely lifted, and the half knee bend came back standing straight. Upright, lying-flat and seated poses worked. For lifted or bent positions, tag the low-res card panel in the video prompt instead, or use another still tool.
9. **Silent non-generation late in the day.** Several submissions cleared the prompt box and produced nothing, and one image appeared only after several minutes. Each time, the Glasp browser extension's panel had popped open while typing. It seems to fire on repeated `Down` key presses in the `@` picker and takes focus. Close the Glasp panel and confirm the prompt and chips are intact before submitting, or turn off Glasp on grok.com. Resubmitting a working prompt from its own result page (the send arrow under the video) did generate.
10. **Assume a still request is slow, not blocked, before retrying.** Check the Library a few minutes later before spending another credit.

## Session log

| Date | Chart / exercise | Kind | Takes | Keepers |
|---|---|---|---|---|
| 2026-12-09 | C1 T1 | video | 2 | A (draft) |
| 2026-12-09 | C1 T2 | video | 3 | A (draft) |
| 2026-12-09 | C4 EX05 run | video | 2 | A, B |
| 2026-12-09 | C3 EX01 | video | 1 | none |
| 2026-12-09 | C3 EX01 | stills | 7 | T01, T04 |
| 2026-12-09 | C3 EX02 | stills | 3 | S01, S03 v2 |
| 2026-12-09 | C3 EX02 | video | 3 | C |
| 2026-12-09 | C3 EX03 | stills | 4 | B01 |
| 2026-12-09 | C3 EX03 | video | 3 | A, B (both flawed drafts) |
| 2026-12-09 | C3 EX05 knee bends | still + video | 2 | none |
