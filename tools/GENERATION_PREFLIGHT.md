# Paid image/video generation preflight

**No PASS receipt, no paid generation.** This check is required for Flow, Grok, and any image/video model using a photographic Mark asset. It does not generate media or upload anything.

1. Refresh GitHub `main`, read the latest `AGENTS.md`, `CLAUDE.md`, traveler, EX-specific QA, and open PRs. Work from the current manifest, not a Drive filename search or an old provider scene.
2. Download the exact current source files. Visually confirm the identity and required pose sequence. Record the current full commit SHA, model, exact prompt and reviewer.
3. Build a local JSON plan following the example below. Paths must refer to the **real downloaded source bytes**, not an edited screenshot, expanded crop, or a file chosen by title.
4. Run `node tools/generation-preflight.js --plan /path/to/plan.json --receipt /path/to/preflight-receipt.json`.
5. Proceed only when exit status is zero and receipt status is `PASS`. Before submitting, confirm the exact same image files are actually attached in Flow/Grok. Do not substitute another provider asset.
6. After generation, record model, output URL, credit cost, reference file IDs, prompt, frame-level QA, and owner-approval state. All outputs remain TEST until Charles accepts them.

## Mark v1.6 video plan (current, 2026-11-30)

Use the normal video plan (no `generation_mode`, or `"video_input"`). `pose_drive_ids` must equal the exercise's manifest `frames[].id` in slot order (repeated return slots included); `attached_pose_drive_ids` lists the unique IDs in first-appearance order. `local_source_files` must give a local copy of the master and every unique frame; each is checked against the SHA-256 pinned in the manifest, so `source_sha256` is not needed for these frames.

## Current Mark v1.6 video input rules

Use **only** the current v1.6 per-exercise `frames` from the active [Chart 1 manifest](../photo-traveler/chart1_v1x_native_video_inputs_TEST.json). Supply `repo_head`, `exercise`, exact current Mark identity Drive ID/SHA and actual image attachment, `pose_drive_ids` with **all** frame IDs in slot order (including repeated slots), `attached_pose_drive_ids` with unique IDs in first-occurrence order, `pose_attached_as_images:true`, actual provider/model and full prompt, full true visual/traveler/PR review, and `local_source_files` mapping every frame ID and the master ID to real local image bytes. The preflight independently matches every file against the **committed current v1.6 SHA**. It rejects an unpinned source even if its user-supplied SHA matches.

The former EX05B v1.5G example and historical frame/floor IDs are retired to the [pre-v1.6 archive](../photo-traveler/archive/PRE_MARK_V16_ARCHIVE.md); no legacy input path remains in the executable gate. Chart 1's v1.x TEST video clearance does not transfer to Charts 2–6.

A PASS is **not** proof of visual quality or final approval. It validates source identity, locally downloaded bytes, sequence, and attested review. The agent must still inspect the actual uploaded images, video results, and the current Drive/GitHub status. Do not mark a receipt PASS by changing a false review field to true without doing the check.

## Mark v1.6 single-pose candidate development (owner-authorized 2026-11-29)

Charles cleared the hold on generating **new Mark v1.6 exercise stills**. The historical EX01–EX05 video frame IDs are not current pose attachments. Use the narrow `generation_mode: "mark_v16_pose_candidate"` option for a new **single, reviewable still**, never for video or a promotion to APPROVED.

Create the same plan fields shown above with these changes:

- `generation_mode: "mark_v16_pose_candidate"`, `output_type: "single_pose_still_candidate"`, `provider: "OpenAI built-in imagegen"`, `model: "built-in imagegen"`.
- Keep `exercise` set to its actual Chart 1 key and add a short, precise `phase`.
- Replace old `pose_drive_ids` and `attached_pose_drive_ids` with `reference_drive_ids`: the ordered, distinct Drive IDs of the **current Mark v1.6 reference images** actually supplied to the image tool; set `reference_attached_as_images: true`.
- `local_source_files` must include the exact current Mark v1.6 identity master **and each referenced current asset**, with their bytes matching the SHA-256 in the committed manifest. No old v1.5G image, provider memory, video-derived image or title-only stand-in can pass.
- Preserve the usual reviewed HEAD, true visual inspection, latest traveler and PR check, and exact prompt fields. The preflight receipt has `generation_mode: "mark_v16_pose_candidate"`.

For a controlled reference to a **previous still candidate or complete low-resolution selection card**, add `supplemental_candidate` with `role: "pose_only_edit_target"`, absolute `path`, its actual `sha256`, and absolute `parent_receipt` path. The receipt must be a PASS from the same exercise and current identity. Attach the actual v1.6 master and current approved reference images as usual. This preserves candidate provenance without treating a low-res crop as a native high-resolution output or an earlier generated boy as the approved identity.

This path **does not clear the video gate**: upload, EX-specific anatomy/form QA, verified individual phase stills, coherent storyboard and owner approval are still required before paid video. Never use the candidate preflight to submit a video job.

## Mark v1.6 low-resolution exercise selection cards

**First make the full exercise cards; then select and verify pose order in 480p flipbooks; only then promote individual native high-res stills.** The [complete motion inventory](../photo-traveler/MARK_V16_CHART1_MOTION_INVENTORY.md) records every required return and the continuous running/scissor handoffs.

Use the still-candidate plan above with these card-specific changes:

- `generation_mode: "mark_v16_pose_selection_card"`
- `output_type: "low_res_pose_selection_card"`
- `motion_inventory_reviewed: true` after reading the current inventory
- `card_slots` must be the complete ordered array below for that exact exercise. The final card must **show every slot**, including intentionally repeated start positions; the list is not a request for each slot to use a different source image.
- Use `provider: "OpenAI built-in imagegen"`, `model: "built-in imagegen"`, with the exact **actual** Mark v1.6 master image attached, plus verified approved v1.6 reference images. The same SHA, current HEAD, traveler/PR, white background and actual-reference checks still apply. Do not repurpose historical v1.5G footage as current identity.
- One PASS receipt per **individual card generation or retry**. Treat cards as TEST only; this receipt never unlocks video.

| Exercise key | `card_slots` (exact ordered values) |
| --- | --- |
| `01_toe_touch` | `["T01","T02","T03","T04","T05"]` |
| `02_partial_situp` | `["S01","S02","S03","S04"]` |
| `03_alternate_prone_leg_raise` | `["L01","L02","L03","L04","L05"]` |
| `04_kneeling_pushup` | `["K01","K02","K03","K04","K05"]` |
| `05A_run_in_place` | `["R01","R02","R03","R04","R05","EXIT_TO_SCISSOR","REENTER_FROM_SCISSOR"]` |
| `05B_small_scissors` | `["ENTER_FROM_RUN","C01","C02","C03","C04","C05","EXIT_TO_RUN"]` |

The toe-touch fold must show **visibly unlocked knees**. T03 and T05 must explicitly return to the **identical T01 pose**. For the knee push-up, the true bottom K03 is **not** the previously generated midrange K02; K05 returns to the identical top K01. L04 must raise the **opposite physical leg** from L02. The EX05A/05B cards must identify the two-way transition after each 75 counted running steps and ten small hops. Running itself is continuous and needs no separately labeled static return pose.

Test unsafe cases with `node tests/generation-preflight.test.js`.

## Chart 2 Mark v1.6 low-resolution card gate (2026-11-30)

Chart 2 is a **separate workstream**. See [the initial movement inventory, form QA and exact first-card prompt](../photo-traveler/CHART2_MARK_V16_START_2026-11-30.md) and its [committed gate/slot manifest](../photo-traveler/chart2_v1x_pose_inputs_TEST.json). The current Chart 1 video authorization **does not** authorize Chart 2 video. Charles's 2026-12-01 clearance now allows **complete low-res pose-selection cards and distinct native high-res still TESTs**, never video or release. Each still requires `generation_mode:"mark_v16_pose_candidate"`, `output_type:"single_pose_still_candidate"`, a distinct `phase` from the current Chart 2 `card_slots` (not the return), and `source_card:{drive_id,sha256,path}` matching the pinned selected low-res card's actual local bytes. Attach the current Mark v1.6 master and the approved white pose anchor image(s). Repeat exact first-frame bytes for returns. Preflight PASS and still QA do not authorize video.

For a Chart 2 preflight, use `"chart": 2`, a Chart 2 `exercise` key, `generation_mode: "mark_v16_pose_selection_card"`, `output_type: "low_res_pose_selection_card"`, and **the exact `card_slots` array** from its manifest. Keep the usual provider/model, actual-image-attachment booleans, visual review, motion inventory review, latest traveler/open PR check, exact prompt, current 40-character reviewed Git HEAD, and local source image hashes. Its `reference_drive_ids` must contain **all** the exercise's named v1.6 `required_pose_anchor_files` plus the Mark v1.6 full-body identity master in `local_source_files`; the reference files must exist and match the SHA-256 values locked in the committed Chart 1 source manifest. Never replace these with a historical Chart 2 track image or current-year-looking text description. After running the check, verify that precisely these images are actually attached to the image generator.

For Chart 2 EX01, the live `required_pose_anchor_drive_ids` additionally pins the **current Mark v1.6 Chart 1 overhead T01** native frame. Its real local PNG must match the SHA-256 in Chart 1's *current* `frames`, not an archived older overhead or arbitrary image. This is an exercise-pose-only input alongside the full identity master. All exercises need the same soft, nonmuscular middle-school shoulder/arm proportions, particularly in raised-arm slots.

The executable checks that **both** manifest files are byte-identical to the current committed HEAD, and that the Chart 2 identity ID/SHA equals the approved current Chart 1 Mark v1.6 identity. It fails closed on altered slot order, absent pose anchors, historical IDs, unverified bytes, Chart 2 video, high-res stills and stale HEAD. A PASS clears only one card submission, **never the quality, motion, video or owner-release gate**.
