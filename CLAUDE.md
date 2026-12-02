# 5BX: project instructions

Everything 5BX lives in this repo. Do not start a new 5BX repo or copy 5BX
material into another one.

## Artifact definitions and stage isolation (owner clarification, December 1)

**A pose card is not a storyboard. A storyboard is not generated art.** Do not send the end-to-end chart request, the master hub layout, the words "storyboard page", or web/UI instructions to an image generator. Treat each image request as a narrowly scoped manufacturing operation:

1. **Full low-res pose card:** one exercise only, all chronological poses for that exercise, separately spaced on a white photographic background, at consistent camera and scale. No other exercises, website mockup, navigation, heading/banner, arrows, instruction captions, infographic, poster or simulated interface. Optional short phase IDs only. Each retry covers the whole exercise.
2. **Selected low-res sequence:** compare full candidate cards, retain good panels, crop and mix winners, then render the 480p still-cut flipbook and verify sequence/form. A generated multi-exercise summary is neither a complete exercise card nor a selected sequence.
3. **Native high-res source:** one distinct selected pose per separate generation, using the actual identity master, correct white exercise anchor and selected pose crop. No cards, text, UI or upscaled crops. Exact return slots reuse the same PNG bytes.
4. **Storyboard:** a real HTML review page assembled in code from the verified original native PNG IDs/hashes and chronological phase map. Embed the exact-source combined flipbook; link every pose to the private full-size original. Update the existing master hub to show the chart. Only present the chart as ready after all native sources, sequence/form QA, flipbook and hosted navigation checks are complete. Internal preparation pages may exist earlier, clearly labeled incomplete; do not present them as owner-ready.

### Optional whole-chart concept study (owner feedback, December 1)

A whole-chart illustrated concept board can be useful as an **optional early diagnostic**, not a required production stage or substitute for the single-exercise cards. Two unexpected Chart 6 overview generations yielded promising high-knee posture, chest-slap flight and airborne toe-touch silhouettes. Charles liked the overall presentation and specifically noted the pike sit-up was not a true pike. Treat these observations as motion/communication ideas only: the actor/outfit was wrong, reverse-clasp and prone press mechanics were misread, and the second board was canceled/incomplete. The airborne jump also needs feet-together pike geometry rather than a straddle, and the push-up needs both hands off the floor for the chest slap. Do not use these pixels as approved Mark v1.6 inputs.

Possible benefit (hypothesis, not a confirmed cause): concise descriptions of the six related exercise families and clear start/peak/return comparisons encourage recognizable poses. Apply those principles to individual full exercise cards with actual verified Mark master and correct white exercise anchor attached. Do not request another multi-exercise mockup as a production card, nor let an optional concept study delay the standard workflow. The built-in generator returned no reproducible exact prompt/seed for these attempts; the broad-context explanation is a working hypothesis. Record actual attachment evidence, exact prompts and results in future deliberate trials.

Diagnostic examples retained privately: [A](https://drive.google.com/file/d/1vbOPJ9JIIDIcbkvDacJVfccR9LGVY9zm/view), [B — canceled/incomplete](https://drive.google.com/file/d/1vENsD2Uw9U6ahRz0dohwRVGdJYFitXQ_/view). Neither is a real interactive HTML storyboard, a selected full pose card, a native source, or ready for video.

**Reference transport is a separate gate from file access.** Reading, displaying, downloading or hashing the approved master and anchor does not establish that the generation model received them. Every generation submission must include those actual images using a supported reference-attachment path. Record source IDs and how the tool accepted them; verify the first complete card against the originals. Reject wrong identity, clothing, form or output type. Do not infer successful attachment from a source file in the workspace, a screenshot, a URL, a text description or a generated result.

**Manual preflight exception (owner approved for Chart 6 still development, December 1):** If the automated script cannot execute, document all substantive checks for each attempt, including current reviewed commit, exact source IDs/hashes, image inspection, complete ordered phase prompt, provider, attachment evidence and reviewer. Label the receipt MANUAL PASS only when every substantive check passes; do not claim a script PASS. This is not an exception to actual reference attachment, form QA, native-source lock, paid video approval or public release. Stop an individual attempt if its attachment cannot be established; use a supported path rather than repeatedly generating generic images.

## Photographic production release labels (updated 2026-11-29)

The **entire photographed 5BX workout-video project** remains **v1.x TESTING**, with working prototype baseline **v1.0**. **Mark v1.6 is the sole owner-selected generation identity for every chart (1–6), with no old-identity fallback (Charles, 2026-11-30).** Medium-blue tank, light-grey coaches' shorts with wearer-left-front CFC and blue shoes/yellow lace locks. The full-body master is [Drive ID 1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8](https://drive.google.com/file/d/1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8/view), SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`; **the active master and 18 Chart 1 native stills are together** in [the flat 00 USE THESE folder](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx) and [its simple guide](photo-traveler/USE_THESE.md). The 12 source PNGs/cards are preserved in [GitHub](photo-traveler/reference/mark-v1.6/README.md) and the [older Drive reference folder](https://drive.google.com/drive/folders/1xzHuwdO87S4oAdRJXaAGaqjtevJset31). Earlier identity trials and old Chart 2–6 cards are [ARCHIVED](photo-traveler/archive/PRE_MARK_V16_ARCHIVE.md) for provenance/form study, **not usable image-generation inputs**. **Project v2** remains reserved for a completed video accepted by Charles and posted to YouTube. See [VERSIONING.md](VERSIONING.md) and [AGENTS.md](AGENTS.md).

Before any new generation, apply the [mandatory GitHub/Drive preflight and actual image attachment rules](AGENTS.md): attach the **actual Mark v1.6 master** plus the correct clean white exercise-specific pose. **Chart 1** manifest now pins the owner-reviewed Mark v1.6 native frames by ID/SHA for its six exercises; its historical pre-v1.6 fields are in the separate archive. **Only Chart 1 v1.x TEST video runs** are cleared (Charles, 2026-11-30); Charts 2–6 require fresh v1.6 card/pose QA and independent video gates. Every Flow/Grok run needs its own PASS; outputs stay TEST until Charles accepts them. Keep older prompts/hashes/IDs in the archive; no image bytes from those takes may condition current generation. Historical `v2`/`v3` raw-art suffixes do not change project version labels.

## Photographic pose/keyframe rule (Charles, 2026-11-28)

**Owner review delivery rule (December 1):** Use the [hosted Master Storyboard Review](https://cwarloe.github.io/5BX/photo-traveler/master-storyboard.html) as the primary owner review link. Every staged chart must open a rendered hosted storyboard from this hub, with its current flipbook, selected poses and QA notes. Do not send raw Drive HTML or GitHub source code as the review page. Keep private media permissions unchanged. Synchronize the hosted chart page and hub on each update, and verify the deployed navigation; disclose any deployment or authenticated playback limitation. This does not authorize publication of final video.

The selected chart must display its full pose storyboard inside the master page, not just a status summary or a flipbook. For native-still charts, show each chronological pose as a large preview, with an obvious way to inspect the exact original PNG at full size. Preserve repeated slots and exact image IDs. Low-resolution-only charts must be labeled as such. Do not report high-resolution images as rendered until authenticated previews have been checked.

A pose contact sheet is **only a low-resolution selection tool**. Never require one four- or five-panel generation to be perfect. Generate **complete low-res exercise cards in each retry** (five poses for EX03), using the same actor and camera but altering the prompt to improve weak slots. Crop and mix winners from several full cards, place them in temporal order, then test the complete low-res selection with a 480p still-frame flipbook. **Do not use exploratory high-resolution singles to solve a low-resolution pose gap.** When the **entire selected card** works, render each distinct chosen phase as an independent native high-resolution still using the actual approved v1.6 WHITE master plus that pose reference. Preserve traceable source IDs, identity QA, right wristband and lace-lock shoes. Do not upscale a crop and call it high-res. Keep the newest best TEST frames visible in the film storyboard with HIGH-RES PENDING status until replaced. See the mandatory [AGENTS.md pose-selection workflow](AGENTS.md) and the [current owner-selected E native still flipbook](https://drive.google.com/file/d/1tqVDtYY9OlMo68D_-3MsMo_3h-V14v3y/view). Older white v1 images can guide motion geometry only; never reuse the older Mark identity.

**Harvest-and-fill rule:** Once two candidate cards exist, build a single all-panels comparison board (ten panels for two five-pose cards), choose the best match for each slot across cards, and test the mixed sequence at 480p. **Keep every good pose.** If one or more positions remain missing, alter the prompt and generate **another complete low-res exercise card** at the same camera, add all its panels to the bank, and remix—do not throw out existing winners. Repeat as needed. Native individual high-res generation begins **only after** the full selected low-res card and 480p sequence work. A new rear/foot-end angle is diagnostic-only unless Charles approves a camera change. See [the mandatory harvest-and-fill loop](AGENTS.md#mandatory-harvest-and-fill-loop-before-more-pose-generation).

**Final flipbook lock (Charles, Nov 30):** The low-res selection flipbook is the *first* sequence gate; the **last step before completing any updated storyboard/traveler handoff** is to regenerate the **native high-res-source 480p flipbook** from the exact current 29-slot source map, reusing the identical source PNG for return slots. Inspect the new flipbook, write the per-slot PNG-ID/SHA-256 manifest and update the current links on both GitHub pages and the Drive open-first traveler together. EX01's overhead arm raise must use the current less-muscular/narrower-shoulder native T01 in T01/T03/T05; its latest T02 is the assistant-selected new bent-knee neutral-back retake (older Charles-selected relaxed-reach C preserved for comparison). EX04 K02/K04 now use the same newly rendered **higher midpoint**, while K01 and K03 are unchanged. The current 26.1-second test reel was rebuilt for all six exercises and Drive MP4s/CSVs updated in place. An old flipbook is never silently carried into a new storyboard revision. Historical low-res preview links remain but are explicitly labeled.

## Current selected EX05A/EX05B image inputs (2026-11-28)

- **EX05A running:** [six native 1672×941 stills](https://drive.google.com/drive/folders/1_MWX3u34BqT91A0peNQsBeJ9a1mX5-AZ), frames 29–34. Video model must bridge 31→32 and 34→29. See [handoff](sprites/docs/EX05A_RUN_NATIVE_SIX_FRAME_HANDOFF_2026-11-28.md).
- **EX05B scissors:** Charles selected [E = #31→#05→#28→#05→#31](https://drive.google.com/drive/folders/14BEoGqt6rC544paemJlsYyB_YxLYo-aG). Three native PNGs cover five slots. See [handoff](sprites/docs/EX05B_E_NATIVE_KEYFRAMES_HANDOFF_2026-11-28.md).
- [Canonical machine-readable video input manifest](photo-traveler/chart1_v1x_native_video_inputs_TEST.json) and [single-page film storyboard](photo-traveler/chart1-storyboard.html) control the current frame IDs. Old four-frame and six-frame experimental card links in archived QA documents are history only.

## Layout

| Path | What it is |
|---|---|
| `index.html`, `app.js`, `sw.js`, `styles.css` | The workout app (PWA). Stays at the repo root so existing home-screen installs keep working |
| `data/5bx-charts.json` | **Single source of truth** for every rep count, step target, time and chart description. The app, the game and the video builder all read it |
| `figures/` | Booklet exercise illustrations |
| `tests/` | End-to-end tests for the workout app (`npm test`) |
| `video/` | Chart video builder (`video/chart.py`) |
| `game/` | The arcade game (TanStack/Vite). Its own instructions: `game/AGENTS.project.md` |
| `sprites/` | The sprite kit: builds the exercise video from pose strips, makes the ChatGPT/Grok prompts and batches, keys sheets, checks backgrounds. Start at `sprites/OVERVIEW.md` |
| `sprites/qc-line/` | A second, smaller pipeline (sheet QC, cut-out manifest, he/she prompt tokens, mats drawn in code). To be ported into the kit, then deleted |
| branch `sprite-boy-demo` | The built 5BX Workout Mixer demo page (generated; about 57 MB, not on `main`). Hosted on Cloudflare Pages at https://workout-mixer.pages.dev/, not on GitHub Pages; how to refresh it is in `sprites/OVERVIEW.md` |
| `tools/video_finish/` | Turns a white-background clip into a looping gym video at the reference proportion: loop finder, measuring, person cut-out, placement, checks. Settings and per-clip data in its `config.json`; order of steps, rules and known mistakes in its `README.md` |
| `specs/` | Feature specs (see below) |
| `.github/workflows/pages.yml` | Publishes the app at `/5BX/` and the game at `/5BX/game/` |

Large raw art (ChatGPT batches, rejected takes, source sheets) does not go in
this repo. It lives in the Google Drive folder **Sprite Art 5BX Workout**; see
`ART.md` for the index. Only art the app, game or video actually uses is
committed here.

## Rules

- Never type chart numbers from memory; read `data/5bx-charts.json`.
- `sw.js` ignores everything under `./game/`. Keep it that way, or a visit to
  the game overwrites the workout app's offline home page.
- After any change to app files, bump `CACHE` in `sw.js`.

## Spec-driven development

Use a full spec where shared design and acceptance evidence materially reduce
rework: substantial cross-component or user-facing changes, risky behavior,
or multi-agent handoffs needing more than a PR description. For small,
reversible, preauthorized changes, a clear PR and reproducible tests are
sufficient even when several files change or the behavior is testable.
Full guide: https://github.com/cwarloe/lessons-learned/blob/main/SPEC_DRIVEN_DEVELOPMENT.md

- Specs live in `specs/<feature-slug>/` (requirements.md, design.md, tasks.md).
  Start a new one by copying `specs/_template/`.
- Before writing code for a feature, read its spec. If there is no spec and the
  change qualifies, write `requirements.md` first. For a new, unapproved feature,
  wait for Charles to approve the requirements before design and implementation.
  For a feature already inside an **explicitly approved workstream**, an agent
  may continue through design, tasks, tests and a low-risk engineering PR without
  repeating that approval ceremony. Record the approved scope and acceptance
  evidence in the spec or PR; new material scope changes still require approval.
- Dependent tasks run in order. Independent tasks may run in parallel when file
  ownership and integration are clear; check each task off in its completion
  commit.
- If the code needs to differ from the spec, update the spec first.
- A feature is done when every acceptance criterion maps to a passing test or a
  named manual check.

This procedural exception never overrides `AGENTS.md`: Charles still accepts
each final exercise video, and historical motion/safety, avatar identity,
paid usage, private-data access and public release decisions retain their
separate approval boundaries. A passing test or an agent's assertion cannot
stand in for the owner decision.

## Executable preflight is mandatory

Before **each** paid generation or retry, read [`tools/GENERATION_PREFLIGHT.md`](tools/GENERATION_PREFLIGHT.md), refresh the current repo/Drive sources, inspect image content, and run `node tools/generation-preflight.js --plan <local-plan.json> --receipt <receipt.json>`. **Do not submit without a PASS** for the exact approved Mark master, ordered exercise images, verified source hashes, current commit and reviewed prompt. Old Drive folders and filename matches are not approval. Keep the receipt and a separate post-generation QA outcome; Charles alone approves finished videos. If exact source bytes are unavailable, stop instead of bypassing the check.

## Optional camera and alternation techniques (Chart 1 EX03, owner feedback Dec 1)

When a video model struggles to distinguish alternating limbs, compare a fixed true side view with mild headward and footward oblique views (up to 25 degrees for this experiment). A subtle natural upper-body counter-shift or head turn can clarify limb ownership; preserve the prescribed arm position and grounded pelvis. Keep shoes full-length with relaxed toe-only floor contact, no crushing or club-foot silhouettes. Slightly unequal lift heights are acceptable. Inspect actual near/far limb ownership rather than labels. Keep camera and scale fixed within a selected sequence; do not mix incompatible viewpoints. Owner liked the diagnostic tests and judged at least one pair of opposite lifts usable; this is not native-source or video approval. The bent-arm rear-oblique experiment is a camera lesson only. [Test cards](https://drive.google.com/drive/folders/1xnJWdN60DOLc3NtURuBVN3pIh5lC-9SN). Preserve current native manifest and flipbook until a replacement sequence passes the normal gates.
