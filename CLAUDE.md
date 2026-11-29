# 5BX: project instructions

Everything 5BX lives in this repo. Do not start a new 5BX repo or copy 5BX
material into another one.

## Photographic production release labels (2026-11-28)

The **entire photographed 5BX workout-video project** is in **v1.x testing**. The working video baseline is **v1.0**. **Mark v1.5G is the CURRENT APPROVED IDENTITY MASTER**, owner-selected 2026-11-28: [white-studio production file](https://drive.google.com/file/d/1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu/view), SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`. Mark v1.0 is prior approved identity history/fallback (Drive `1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c`), and v1.1–v1.5F remain unapproved tests. **Version 2 is reserved for a new finished workout video accepted by Charles and posted to his YouTube channel.** Until that event, no still, cue card, renderer PR, internal MP4 or generated experiment qualifies as a v2 release. See [VERSIONING.md](VERSIONING.md), [AGENTS.md](AGENTS.md), and the [Mark identity trial ledger](sprites/docs/MARK_IDENTITY_VERSION_LEDGER.md).

Before any new generation, apply the [mandatory identity attachment and GitHub/Drive preflight gates](AGENTS.md): attach actual v1.5G master AND approved white exercise-specific pose/card input. Never use track assets or provider history as input. Only Charles may approve another master. Historical `v2` and `v3` suffixes in raw asset filenames are provenance identifiers, not release claims. Preserve file IDs and hashes while updating current labels. **No video generation** is authorized by the version-renaming request alone.

## Photographic pose/keyframe rule (Charles, 2026-11-28)

A pose contact sheet is **only a low-resolution selection tool**. Never require one four- or five-panel generation to be perfect. Generate separate small pose variants, crop and mix the winners, place them in temporal order, then test with a 480p still-frame flipbook. When the **poses** work, render each chosen phase as an independent native high-resolution still using the actual approved v1.5G WHITE master plus that pose reference. Preserve traceable source IDs, identity QA, right wristband and lace-lock shoes. Do not upscale a crop and call it high-res. Keep the newest best TEST frames visible in the film storyboard with HIGH-RES PENDING status until replaced. See the mandatory [AGENTS.md pose-selection workflow](AGENTS.md) and the [current owner-selected E native still flipbook](https://drive.google.com/file/d/1tqVDtYY9OlMo68D_-3MsMo_3h-V14v3y/view). Older white v1 images can guide motion geometry only; never reuse the older Mark identity.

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
