# Robbie 1961 and William 1980 — kit-matched pose review notes

**Robbie video production: start with [ROBBIE_FILM_WORKFLOW.md](ROBBIE_FILM_WORKFLOW.md)** (how the accepted Chart 1 film was made, and what to change for Chart 2).

**Updated:** 2026-12-12 (Boise local time) · **Status:** working TEST review guidance, not an approval of stills or generated video.

## Non-negotiable production insight: kit boundaries control motion inputs

A kit is an internally consistent actor, outfit, visual setting, camera/look, and pose family meant to feed the *same* video-generation sequence. **Do not mix kits to fill a missing pose**, even when files seem to represent the same historical 5BX exercise. A mixed flipbook can look complete while the video morphs the actor, wardrobe, background, angle or body scale.

- Display a separate **storyboard and playable flipbook for each kit and each exercise**. Keep its phases in physical motion order, not merely upload-date order.
- If a source slot has no suitable image *from that same kit*, keep a clearly labeled **MISSING / NEEDS MATCHING STILL** slot. Do not silently borrow a frame from another kit.
- Keep alternate character/outfit/reference collections separately labeled. Only combine clips or poses across kits after an explicit decision to treat them as compatible, supported by visual checks; absent that decision, keep them separate.
- File names describe intended exercises/phases and are provisional evidence, **not proof of correct anatomy or motion**. Verify actual pixels before approving a pose or declaring a mapped sequence complete.
- **DRAFT means provisional, not excluded.** Show DRAFT photos in their own kit's working flipbook, with a PROVISIONAL label; they can be video-generation candidates after normal identity/form/continuity QA. **REJ** remains excluded from the active production sequence, but findable for diagnostics. Alternates should remain visible for comparisons without being silently promoted.
- A return/lowering phase may reuse the exact source still where physically correct; clearly identify reuse and check loop seams on video, not just static poses.

## Current Drive source groups (do not relabel across groups without QA)

| Character / kit | Drive folder | Observed contents | How to present |
|---|---|---|---|
| **Robbie 1961 — Chart 1** | [Robbie 1961](https://drive.google.com/drive/folders/1pJdkBKUgbI3KSuUzhStDcrVCyjH0v5fQ) | 18 Chart 1 PNGs with a few v1/v2 pose alternatives | Group by actual C1 exercise/phase; leave alternates distinct. |
| **Robbie 1961 — Chart 2 unfiled** | [Robbie - Unfiled](https://drive.google.com/drive/folders/1dFYTaTMMFPoe_NsGhBZB6dXI5oXbFmda) | 16 JPEGs named C2_EX01 through C2_EX05B | Use filename-derived exercise grouping as an *attempted match*; confirm physical sequence/pose identities visually. Never merge EX05A and EX05B automatically. |
| **William 1980 — Chart 1** | [Chart 1](https://drive.google.com/drive/folders/1X2GmTU6TsvOWTJA_DEZvJs8bbqYxvRqp) | 2 leg-raise DRAFT candidates plus 2 standing references | Keep separate from William's Chart 3 and alternate kit; no substitute for an entire Chart 1 motion library. |
| **William 1980 — Chart 3 main** | [Chart 3](https://drive.google.com/drive/folders/1fbT0rzgBnrYcTBz1erjH9KukqPKfNqet) | 23 JPEGs including DRAFT poses, alternates, and 2 rejected pike push-up images | Group by EX01–EX05, treat DRAFT as provisional, keep REJ outside the active motion flipbook. |
| **William 1980 — Alt-Kit** | [Alt-Kit](https://drive.google.com/drive/folders/1z-HZURsdQM5YEtSVKxyoycgc0UlyX4X6) | 12 images including a family/reference and alternate exercise poses | **Separate from William Chart 3 main kit**: do not use Alt-Kit poses to complete main-kit motion. |
| **William 1980 — Reference** | [Reference](https://drive.google.com/drive/folders/1Loc2rOkKvHiHqXr2O8lbQ_-HPMTZrVmM) | 17 reference sheets, outfit variants, character views | Use for identity and visual comparison, not assumed exercise motion keyframes. |

*These are folder inventory counts from the December 12 review, not verified counts of approved or distinct usable movement poses. New files may have been added since then. Read Drive live before future production.*

## Robbie's 16 unfiled Chart 2 JPEGs: initial exercise match

The filenames strongly indicate the following grouping:

- **EX01**: `C2_EX01_P01`, `P02`, `P03` — likely Chart 2 toe touch and press.
- **EX02**: `C2_EX02_P01`, `P02`, `P03` — likely full sit-up.
- **EX03**: `C2_EX03_P01`, `P02` — likely both-leg back extension.
- **EX04**: `C2_EX04_P01`, `P02`, `P03` — likely standard push-up.
- **EX05A**: `C2_EX05A_P01`, `P02`, `P03` — **its own sub-kit/sequence** until physical form is confirmed.
- **EX05B**: `C2_EX05B_P01`, `P02` — **its own sub-kit/sequence** until physical form is confirmed.

**Important correction to an earlier review experiment:** Do **not** join EX05A P01–P03 and EX05B P01–P02 into a fabricated five-step Chart 2 “astride jumps” animation simply because that adds up to five. The underlying two sequences and motion identities must first be checked individually. The historical exercise naming comes from the approved 5BX chart data, not an inferred filename expansion. No Drive files were renamed or moved by this attempted mapping.

## William's DRAFT / alternate source handling

- Main **Chart 3** DRAFTs (toe-touch overhead and center reaches, back-extension intermediate, push-up plank and low, run stride and recovery) are **provisional candidates** for their respective main-kit exercises and should play in the matching main-kit flipbooks.
- **William Alt-Kit** toe-touch reaches, sit-up, back extension, push-up and half-knee-bend/standing poses must be shown **only in Alt-Kit flipbooks**. They are **not** automatic in-between frames for the main Chart 3 sequence.
- For ambiguous files such as `Will-EX05-...`, check exercise meaning and kit ownership against live folder and source image before assigning them to a higher-confidence sequence. Don't infer a complete Chart 3 EX06 from an Alt-Kit EX05 label without review.
- The two `Will-EX04-PushUp-Pike-...-REJ.jpeg` files remain **REJECTED**, even if they resemble useful transitions.
- Never describe a mixed-kit proof-of-concept as a completed exercise storyboard or an authorized generation input.

## Human review deliverable: portable visual UI

Provide a **verified direct downloadable HTML** (or ZIP including the HTML) in the answer, not raw HTML, a Drive file-view link, or a GitHub source page as the only deliverable. For each kit, show labeled exercise sequences, current image IDs, known gaps, provisional/rejected status, and the original Drive link. The storyboard and flipbook must show the **same exact assets in the same order**.

The flipbook's main stage and thumbnails must **contain the full original frame** at all subject scales (`object-fit: contain`, no cover crop). Keep the stage generous and responsive, including standing vs. floor poses. Support Play/Pause, Previous/Next and a sensible playback speed control. Explicitly say if photos are fetched online and may require Drive authentication; merely referencing Drive thumbnails inside a local HTML file does **not** make it an offline self-contained image package. Verify actual image loading and playback where possible, and report any untested dependencies.


**Owner-facing Robbie Chart 2 layout (clarified December 12, 2026):** Present **exactly five exercise-specific flipbooks in order EX01, EX02, EX03, EX04, EX05**. Exercise 5 is **one combined EX05A → EX05B transition-review sequence** with original source labels on each frame. Do not place an extra “all exercises” montage or redundant separate EX05A/EX05B players in the main review page; retain their separate source identities in underlying metadata. Other characters/kits remain separate. This layout is for visual review, not approval of a seamless video join.

## Exploratory combined flipbooks for transitions (owner clarification, December 12, 2026)

**Preserve source-kit provenance, but permit and encourage an exploratory combined flipbook when evaluating transitions.** In particular, Robbie Chart 2 EX05A and EX05B remain separately identifiable source groups, **and** the owner wants a combined EX05A → EX05B playback showing their chronological candidate poses together. This is useful for checking whether exercise 5 is likely to connect naturally when motion clips and bridge transitions are generated. Label every frame with its source group; keep independent EX05A and EX05B sections as well. Treat the combined sequence as a transition *hypothesis*, not an already-approved merge or evidence of seamless movement. If motion reveals continuity problems, adjust the bridge, prompt, timing, or in-kit source as appropriate. Never suppress the combined preview merely because source groups must remain traceable.

## Next production QA gate

1. Read current Drive folders and provenance/kit manifests; update the asset map with exact file IDs, pose IDs, and kit IDs.
2. Confirm within each kit that the actor, clothing, backdrop, camera and body scale match; match images to the correct historical movement and physical phase.
3. Play **each exercise** in chronological order. Note missing in-kit phases, rejected poses, and inconsistent return/transition frames without filling gaps from elsewhere.
4. Generate new individual stills **only where needed** for a confirmed in-kit gap, sequentially and under the usual budget/source gates. Different characters/alternate kits may have separate identity masters; do not assume Mark v1.6 is the intended actor for Robbie/William experimental tracks.
5. Do not declare a clip/video final until tested moving continuity and owner approval are recorded.

**Scope:** These notes capture lessons and corrected selection policy. They do not change Drive organization, permissions, original assets, character identity selection for the primary Mark v1.6 track, or publication policy.

## Gemini still-image trials with Robbie’s blue-ringed shirt

December 12, 2026 · Charts 1–3 · Visually reviewed TEST stills. Motion continuity remains untested.

| Observed result | What to put in the next prompt | What to check in the photograph |
| --- | --- | --- |
| The Chart 2 overhead image already in the Gemini chat gave Chart 3 a consistent starting point. | Name the exact source frame in the same conversation. Ask for one edit and specify the fixed features: shirt rings, shoes, camera, scale, light and mat position. | Compare shoes and fingertips against the frame edges. Use the mat corners, wall bars and bleachers to spot camera drift. Robbie’s gym is intentional. |
| A request to reach the shoe produced a rounded back. Asking for a shallow hinge produced a useful halfway frame. | For the endpoint, cue hips back, knees slightly bent, torso tipping from the hips as a unit, neck aligned. Let the hands stop at lower-shin height. | Check torso angle and hand height separately. Keep a good intermediate under its own name. [Rounded take](https://drive.google.com/open?id=1apCWgLBnkuTj6_gun-MYLaqJjJqOpaBW) · [Intermediate](https://drive.google.com/open?id=16SJVRjyRyP7KXGUEZcC107YYreTNwTys) · [Left reach](https://drive.google.com/open?id=15ldkJja1Y8imdHDWbBSMizNesX05nVsA) |
| Gemini called an offset reach centered. | For center, ask for fingertips together over the visible gap between the shoes. For a side, specify both Robbie’s side and the viewer’s side. Keep each shoe on its floor mark. | Check both hands against the inside edges of the shoes. [Offset take](https://drive.google.com/open?id=114JNEj2Z7tn0E0T4Evrs-NV0s2_fEhfq) · [Corrected center](https://drive.google.com/open?id=1I93-vTgQul7ukncoEzzg2yPcRF0MmFMc) |
| Asking for natural feet left a sneaker pointing down as though Robbie were standing. | Cue a swimmer gently pointing his toes. The raised shoe continues the diagonal of its shin. Describe the grounded shoe’s toe-box contact and allow a shoe-width of lateral separation. For the reciprocal frame, say which thigh passes behind the near hip. | Trace each leg from shorts to ankle to toe, then inspect the shoes enlarged. Check that the opposite physical leg rises. [Twisted take](https://drive.google.com/open?id=17W5veLON1acLIhg7rJkfn7o45igpPjyZ) · [Near leg up](https://drive.google.com/open?id=18Qik1pSlq8EU9WkQTG43Q0RyICB-02iv) · [Far leg up](https://drive.google.com/open?id=1_TO5ha6blAfhNDSuMyHGK0dXKxkH_35v) |

Gemini’s completion text sometimes described a correction that the pixels still contradicted. Wait for the image under the newest prompt, inspect it, and record the defect before using a take as the next reference. In the synced Downloads workflow, match one completed download to its pose before starting the next. Gemini’s generic download name and numbered suffixes do not identify the exercise.

**Gemini usage observation.** Charles reported much less apparent usage pressure in this session than in his earlier sessions that reached the cap. This run used one still per request, reused images already in the conversation, and retried individual poses after visual inspection. No before-and-after quota readings, matched model settings, or per-image costs were recorded. For a future comparison, record the displayed model/mode, quota or cap notice if available, total generation requests including retries, and usable stills saved.

## William 1980 Chart 1 working reference

Use the existing slate-blue top, cream shorts, and white shoes for William’s Chart 1. For Exercise 3, use [`Will-C1-EX03-P03-LegRaise-DRAFT.webp`](https://drive.google.com/file/d/107sv3tzu5vgZVu8VnV2e_VPlRMeBuUbe/view) as the working far-leg-up reference. The flat prone start and reciprocal camera-side lift remain open. Match the reference’s framing, body scale, wristband, shoes, and light when filling those two slots.


## Robbie 1961 — Chart 1 / EX01 toe touch — Gemini video drafts (2026-12-13)

**Status: DRAFT / original MP4 download pending.** Two generated clips are visible in the Robbie 1961 Gemini conversation. Both players display 0:10 although the prompts requested about six seconds and Gemini's completion text describes six seconds. Actual MP4 duration, codec, hash and frame-level QA are not yet verified. Keep original video bytes in the private Robbie 1961 Chart 1 EX01 media archive per repository policy; register their exact Drive IDs and SHA-256 here or in the exercise asset manifest after transfer. No clip has been archived or promoted by this note.

| Proposed original filename | Segment | Review / next edit |
| --- | --- | --- |
| `Robbie-C1-EX01-Clip01-BackwardStretch-DRAFT.mp4` | Gentle backward stretch, upright to upright | Candidate for the brief backward portion of the full repetition; inspect endpoints and trim/retime as needed. |
| `Robbie-C1-EX01-Clip02-ForwardReach-DRAFT.mp4` | Forward reach and return, upright to upright | Owner: very close; ascent incorrectly sweeps arms around the body. Hands should retrace their descent path and return overhead without an outward sweep. Preserve the useful descent. |

### Verbatim submitted prompts

**Backward stretch:** Generate one playable six-second video loop, Robbie 1961, Chart 1 Exercise 1, gentle backward stretch only. Attached image 1 is the exact upright start and finish; image 2 shows the shallow peak. Begin with both shoes flat and arms overhead. Lift his chest slightly, let shoulders and hands move a little behind his hips, then return to the exact upright posture. One unhurried repetition. At the end his feet, hands and posture match frame one for a seamless loop. Locked camera and unchanged vintage gym, mat, shirt, face and shoes. Entire body visible, silent, no titles. Use six seconds if available.

**Forward reach:** Generate a playable video, around six seconds. Robbie 1961 Chart 1 Exercise 1 forward reach and return. Match attached upright arms-overhead photo as the exact opening and closing posture. Keep his feet planted apart in the same spots. Hips move back and both knees bend slightly as he hinges forward from the hips, spine long, hands reaching down between his shoes to ankle height or lower. Reach once, then smoothly rise to upright with arms overhead. Hold briefly there for an edit join. Preserve the same face, shirt, shoes, mat, gym and fixed full-body camera. One continuous motion, silent.

### Later editing experiment (not performed)

- Preserve original MP4s unchanged and generate a separately named DRAFT edit.
- Extract the successful descent and test reversing it for the ascent, avoiding duplicated turnaround frames and checking believable cloth/body motion. Match the upright overhead endpoint to the backward stretch.
- Make the backward reach brief relative to the forward reach; connect the two parts into one smooth repetition, then test at least three consecutive cycles. Check hands, feet, identity, framing and velocity across joins before promotion.
- Do not spend additional generation credits merely to repair a potentially editable segment. No new generation, release approval or publication is implied.

## Robbie 1961 — Chart 1 Gemini video loops: what worked (2026-12-23)

Status: TEST. Loops for EX01 (toe touch + backward stretch), EX02 (partial sit-up), EX03 (alternating leg raise) and EX04 (knee push-up) were built from Gemini clips and reviewed by Charles in chat. They are not accepted finals and are not yet archived to Drive. Tool: Gemini web app, **Helium** mode, video generation in the chat (10.0 s, 1280×720, 24 fps, 240 frames, silent).

### The gym background is not a problem in Gemini

Gemini generated Robbie's stills in the 1961 school gym and then animated them with the gym intact. Every clip measured under 0.5 px of camera drift across all 240 frames (phase correlation). No white-studio plate, cut-out or compositing step was needed. This is the opposite of the Flow/white-background route in `tools/video_finish/`. For Robbie, generate the still in the gym and animate the still.

### Prompt format that works

One standalone prompt, in a **fresh chat**, with **only one image attached**: the pose the exercise starts and ends on. Structure:

1. `Generate one 10-second photorealistic video based on the attached photo of a boy [doing X] on a mat in a 1961 school gym.`
2. Opening pose, described literally: `The video opens on exactly this position: …`
3. `Hold still for N seconds.` Then the movement, described body part by body part, with its limit: `rising to exactly the position shown in the photo and no higher`.
4. A count: `Exactly one lift.` / `exactly two knee push-ups at a steady, even pace`.
5. Return: `ending in exactly the position shown in the photo. Hold still for the final N seconds.`
6. What must not move: `His knees and hands stay in the same spots on the mat…`
7. Fixed footer: `Locked tripod camera: no zoom, no pan, no drift. Keep the boy, his navy Chuck Taylor high-top sneakers, white T-shirt with navy trim, navy shorts, the mat and the gym exactly as they look in the photo. Silent, one continuous shot.`

Kit fix that worked on stills: add `His shoes are Chuck Taylor high tops` to the image prompt.

### What did not work, and why

| Result | Cause | Rule |
| --- | --- | --- |
| Asked for a variation in the same chat; got the previous clip back almost pixel for pixel (`e636fc4e`). | Gemini reused its own earlier video in the conversation. | Any new take runs in a fresh chat. To use an edited still, put it in Drive first, then attach it from Drive. |
| Front-leg images attached for a far-leg prompt; wrong leg lifted. | The other leg's images were in context. | One image only: the peak pose of the limb being animated. Never mention the other leg. |
| Lifts went too high, then bounced. | No ceiling on the movement. | `to exactly the height in the photo and no higher`; hold at both ends. |
| Frozen-looking body in the two-rep push-up. | Prompt only described the push-up. | Ask for small independent movement: feet flex or wiggle, ankles cross and uncross, a breath and a slight shift at the top. It reads as far more real. Too much is possible (feet dropped at the end of `66f55e97`), so use the part before it happens. |
| Image edit "make his legs full size" barely changed the legs. | Edits keep the composition; the legs were roughly right. | Judge proportions in the video, not the still. Remake from scratch if a still is really wrong. |
| First request sometimes refused ("I'm having a hard time…"). | Intermittent. | Click Try again once. |

Chart 1 note: the boy is a beginner. Uneven depth between reps (one shallow push-up among three) is acceptable and helps it look real.

### Editing: from a 10-second clip to a minute

Charles's rules: use the **full** movement, keep the natural body motion, no bounce, no unneeded pause. Tool: `tools/video_finish/gemini_loop.py` (seam search, drift check, optical-flow morph, fixed-length output, seam contact sheet).

- **Seam:** pick the best-matching rest frames near the start and end, and join with an 8–10 frame optical-flow morph at rest. A plain crossfade ghosts.
- **Don't trim reps to make the seam easy.** For EX04, a segment chosen only for its seam score cut the reps to half depth, and alternating forward/reversed plays threw away the natural motion. Both were rejected. Loop the whole clip forward, ending just before any end-of-clip settling.
- **Speed:** EX01 played at 1.5× with the pause at the top removed. Charles: "doesn't need to go so slow".
- **Bounce:** when a take rises past the target, use the clean rise and its time-reverse as the descent rather than the take's own descent.
- **Two clips, one movement** (EX01 toe touch → backward stretch; EX03 front leg → back leg): trim each to rest, morph rest to rest between them, and morph back to the first frame.
- Always check a contact sheet across the seam before handing off.

### Clips used (Charles's Downloads, synced to Drive "Downloads")

| Exercise | Source clip | Cut | Output |
| --- | --- | --- | --- |
| EX01 | `3a7440d4` toe touch + `89bf1138` backward stretch | A[18:172] → 6-frame morph → S[24:107] → 8-frame morph → A[18], 1.5× | `C1_EX01_Robbie_ToeTouch_BackStretch_LOOP.mp4` (7.0 s) |
| EX02 | `65822a82` (Drive `13V3kHl0t6kEtyqEVP4bBja5Qp86yVzEI`), SHA-256 `8aa39b8284e4b9f1…` | full clip 36→204, 10-frame morph | `C1_EX02_Robbie_PartialSitUp_LOOP.mp4` (7.5 s) |
| EX03 | "ROBBIE LEG RAISE USE THESE": `FRONT_LEG UP` + `0743ba1e` back leg | front rest + rise + reverse; morph; back B[59:193]; morph | `C1_EX03_Robbie_Alternating_HighTops_LOOP.mp4` (11.4 s) |
| EX04 | `66f55e97`, SHA-256 `34dce2634626eae5…` (three reps, natural foot motion) | frames 0→185, 10-frame morph | `C1_EX04_Robbie_KneePushUp_LOOP.mp4` (8.2 s), `_1min.mp4` |

EX04 still: the leg-proportion edit is in Drive Chart 1 as `C1_EX04_P01_Robbie.jpeg` (`1XxDBh6kmH3gYkP_qIkSLQ1g-k9IjSIcA`, SHA-256 `50616d22d8c9c7fb…`).

### Verbatim prompts that produced usable clips

**EX02 partial sit-up** (attached `C1_EX02_P02_Robbie` only): Generate one 10-second photorealistic video based on the attached photo of a boy on a mat in a 1961 school gym. The video opens with him lying flat on his back on the mat, head resting on the mat, legs straight, arms along his sides. Hold still for 2 seconds. Then he lifts his head and shoulders off the mat to look at his heels, rising to exactly the position shown in the photo and no higher. Hold briefly, then lower his head and shoulders back down until he is lying flat again. Hold still, lying flat, for the final 2 seconds. Exactly one lift. Arms stay along his sides, and his legs and feet stay flat on the mat the whole time. Locked tripod camera: no zoom, no pan, no drift. Keep the boy, his navy Chuck Taylor high-top sneakers, white T-shirt with navy trim, navy shorts, the mat and the gym exactly as they look in the photo. Silent, one continuous shot.

**EX04 knee push-up with natural movement** (attached `C1_EX04_P01_Robbie.jpeg` only, fresh chat): Generate one 10-second photorealistic video based on the attached photo of a boy doing knee push-ups on a mat in a 1961 school gym. The video opens on exactly this position: knees on the mat, lower legs raised with his feet in the air behind him, arms straight, hands flat on the mat under his shoulders. He does exactly two knee push-ups at a steady, even pace, lowering his chest until it nearly touches the mat and pushing back up until his arms are straight, ending in exactly the position shown in the photo. He looks alive, not frozen: his raised feet and lower legs move a little on their own the whole time, independent of each other and of his body. One foot flexes or wiggles, his ankles cross and uncross slightly, his lower legs sway a little. At the top of each push-up he settles for a moment with a small breath and a slight shift of his shoulders and head. Keep these movements small and natural. His knees and hands stay in the same spots on the mat, and his body stays straight from head to knees during each push-up. Locked tripod camera: no zoom, no pan, no drift. Keep the boy, his navy Chuck Taylor high-top sneakers, white T-shirt with navy trim, navy shorts, the mat and the gym exactly as they look in the photo. Silent, one continuous shot.

Gemini gave three push-ups, not two. Count instructions are approximate; the clip was still usable.

### Practical notes for running Gemini through Claude in Chrome

- A fresh chat defaults to Helium; attach from Drive (+ → Add from Drive → search the exact filename). The picker sometimes hangs on skeleton tiles; close it and reopen.
- New downloads are hardlinked for the first minute or so and can't be staged from the PC. Wait about 40 seconds, or fetch the Drive copy.
- Edited images can take a long time to reach Drive. Upload the still to the Chart folder through the Drive connector instead of waiting.
- The video download arrow appears on hover; if a click doesn't produce a file, have Charles click it.

### Drive copies (TEST) — 2026-12-23

Folder: [Robbie 1961 › Chart 1 Videos - Robbie TEST](https://drive.google.com/drive/folders/1gXy4vocnN1Dzf9AhURw6MOwozblspjFK)

| File | Drive ID | SHA-256 |
| --- | --- | --- |
| `C1_EX01_Robbie_ToeTouch_BackStretch_LOOP.mp4` | `1AB4R-AfEGkfJr82olZxv8RTYd5_wm9JO` | `c5e28d1a89ec8c72…` |
| `C1_EX02_Robbie_PartialSitUp_LOOP.mp4` | `1a5AdML6CXNzFcm_WKVrdEJEMLN5hyPUT` | `b72c2d9793fc72d0…` |
| `C1_EX03_Robbie_Alternating_HighTops_LOOP.mp4` | `1NuoJenv1FzBqWII0c8XmyWN2VzQsPQU0` | `f0f3f563875cf677…` |
| `C1_EX04_Robbie_KneePushUp_LOOP.mp4` | `1ar5PfKFGDulsHNt_DVORSCVIAjZKMmka` | `ee904ccbe1b580ee…` |
| `C1_EX04_Robbie_KneePushUp_1min_Mixed.mp4` (re-encoded under the connector's ~7 MB upload limit) | `1nkw3hiAiToArvx7Gv44HeTjJh8ZmFiDr` | `89b643bbb2d43dee…` |

### Mixed minute: calm first, lively reps later (Charles's idea)

Two takes of the same push-up, mixed:

- **Calm:** `30d6005f` (two reps, little foot movement). Its second rep, A[88:156], loops almost invisibly (seam difference 2.5).
- **Lively:** `66f55e97` (three reps, feet moving on their own).

Layout: about 24 s of calm reps, then lively pairs inserted at roughly 24–29 s, 38–47 s and 52–60 s, separated by calm reps, so the movement increases toward the end of the exercise. Joins use the closest matching frames between the two takes (A146→B92, B198→A93, B185→B0, B98→A90; differences 3.9–5.1) with 10-frame optical-flow morphs. Recipe and frame plan: `calm*7 + L1 + calm + L2 + L1`, where `L1 = A[88:146] → B[92:198] → A[93:156]` and `L2 = A[88:146] → B[92:185] → B[0:98] → A[90:156]`.
