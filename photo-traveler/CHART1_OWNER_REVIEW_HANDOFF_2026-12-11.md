# Chart 1 — Owner visual review handoff (2026-12-11)
> **Updated visual-review front door (December 12):** [Open the one-pane no-Drive Chart 1 review](chart1-review.html) or choose Chart 1 on the [master portal](master-storyboard.html). All selected stills appear together on the public page; the five moving clips are in the **private self-contained offline HTML review** delivered through ChatGPT, not on public GitHub Pages until owner media approval. **EX01** now uses visual stills extracted from the selected slimmer Mark 1.6 video instead of the broader-lat older pose photos. This document retains the previous December 11 selection and PNG manifests for source history; it is not the live front-end instruction.


**Open either page:**
- **[Storyboard — all six current review tracks](chart1-storyboard.html#owner-review)** (recommended)
- [Traveler — same synchronized review data](chart1.html#owner-review)

This review UI displays **one selection manifest**, [`chart1_owner_review_selected_TEST.json`](chart1_owner_review_selected_TEST.json), rather than separately hardcoding image sets into two webpages.

## Owner review procedure

1. Scroll through the six exercise cards in this **one** page. Each shows the actual selected native high-resolution poses in chronological order. Click a thumbnail to select a phase; click the big image to open the exact full-size source in Google Drive.
2. Click **Play flipbook** for a non-interpolated still-image sequence. It repeats the exact selected poses including identical return source images. **This is not the generated moving-video clip**.
3. In the right column, click **Play video on this page** to load the best currently available TEST motion candidate into an on-page Drive player, or use the **Open MP4 in Drive** fallback. For **EX03**, the video panel explicitly says **No qualifying video / HOLD**. A flawed diagnostic clip remains linked but is not recommended.
4. Compare face, hair, youth build, clothing, wristband, scale, near/far limbs, natural movement and how the clip actually loops. Choose **Agree / Needs changes / Hold** and optionally enter notes under each exercise.
5. Click **Copy all review decisions** and paste into the ongoing ChatGPT conversation. Choices are saved **locally in that browser**; they are not submitted automatically to GitHub or Drive.

## Current human review choice

| Exercise | Pose set | Best accessible motion MP4 / verdict |
| --- | --- | --- |
| EX01 toe touch | Existing T01/T02/T04; exact resets. | [Edited LOOP02](https://drive.google.com/file/d/1rPxOj7pLFvDJVG6MGswWu1s04Iutetp-/view), TEST. |
| EX02 partial sit-up | Existing S01/S02/S03, exact flat return. | [Edited LOOP02](https://drive.google.com/file/d/1qyQGF-dhjmC8HSiJvF1INuYUCbHtlbCj/view), TEST. |
| EX03 prone alternating leg raise | Later v4 **rest, FAR, rest, NEAR, rest**; exact v4 sources with verified SHA-256s. | **NO QUALIFIED VIDEO**; only [failed diagnostic](https://drive.google.com/file/d/1pnmzpdF76ne7PaF7pejM2BTfBXGR292k/view). |
| EX04 knee push-up | Existing K01/K02/K03, symmetrical return. | [Assembled full 60-second MP4](https://drive.google.com/file/d/12o31M75e2jHs2z3IIjVgUykwtSU5vWtU/view), TEST; also [edited short loop](https://drive.google.com/file/d/1CEwpp42APSzbH0f5sUvkzwBJFn6HO8gB/view). |
| EX05A run | Existing R01/R02/R03; identity similarity needs judgment. | [Edited LOOP01](https://drive.google.com/file/d/1YsdCulYEC6E9UWfdDii3xc6AXjRbuMu0/view), TEST, identity and foot-height QA. |
| EX05B scissors | Grok kit near-landed, **AIR C04**, far-landed; actual landed stills are not the older pinned C01/C03. | [Edited LOOP01](https://drive.google.com/file/d/16z1or13D6EFBC4HkoPRoOfiiG48X0biK/view), TEST, identity and true hop QA. |

**Source selection is PROVISIONAL, not automatically approved.** The motion candidate and the pose images alongside it are **not asserted to share exact upstream generation parents**. The best accessible Drive loops are not necessarily the locally enhanced 1080p copies, which are **not in Drive**. The active old manifest and earlier hosted combined 26-second MP4 remain unchanged to preserve historical provenance.

### Why 30 slots rather than 29?

The former November 30 sequence contained **29** slots for 18 distinct native poses. For the owner review we show five visible chronological positions for **every** exercise, including a return-through-the-middle S02 phase in EX02: 6 × 5 = **30**. The number of **distinct still images remains 18**. This change improves visual review and does **not** silently rewrite the old 29-slot film production manifest or the earlier QA checker.

## Reproduce the pose flipbooks in Python

The browser uses [`chart1-owner-review.js`](chart1-owner-review.js) and the source manifest to play the exact same five image slots for each track. The existing [Python still-flipbook renderer](../tools/preview_chart1_flipbook.py) is wrapped by [`tools/render_chart1_owner_review.py`](../tools/render_chart1_owner_review.py), which verifies all 18 source PNG SHA-256s and renders six 480p MP4s, six source CSVs, and optionally a combined reel.

Save the 18 exact original full-resolution PNGs into one local folder (names don't matter; no extra identity or historical inputs needed), then run from the repo root:

```bash
python tools/render_chart1_owner_review.py \
  --source-dir "/path/to/downloaded/18-PNGs" \
  --output-dir "/tmp/chart1-owner-qa" \
  --combined
node tools/verify_chart1_owner_review.js
```

The Python script matches SHA-256 against `chart1_owner_review_selected_TEST.json`, rejects any missing source, and invokes the established still-frame renderer once per exercise. These Python MP4s are **QA animatics**, not fluid AI-generated exercise video. Do not replace good moving clips with pose-frame dissolves. The browser flipbooks do not require those MP4s to have been uploaded; they display the selected PNGs directly from Drive.

## Maintenance rule

After owner review, update source selection only with a traceable Drive ID, exact PNG hash, source description and reason; preserve the previous version in git history. Link accepted motion video IDs separately; do not imply native stills were used to generate an MP4 without parent provenance. Update the two front-end pages through the shared JSON and one shared renderer, not by manually forking their contents. No video publication, billing or image generation follows from a review verdict alone.

**Default:** horizontal 16:9. **Angle:** 30°–45° favored only when comparably effective, 90° welcome. Neither dual angle nor dual aspect output is a requirement.
