# Paid image/video generation preflight

**No PASS receipt, no paid generation.** For Chart 6 still development only, the owner has authorized a documented manual preflight when the script cannot execute. Every substantive check remains mandatory, including evidence of actual reference-image attachment. Label this MANUAL PASS rather than a script PASS; no exception to video/publication gates. See AGENTS.md. This check is required for Flow, Grok, and any image/video model using a photographic Mark asset. It does not generate media or upload anything.

## Chart 4 Mark v1.6 artwork (Chart 4 TEST)

Use `"chart": 4`, the committed [Chart 4 source and phase manifest](../photo-traveler/chart4_v1x_pose_inputs_TEST.json) and the [Chart 4 production traveler](../photo-traveler/CHART4_MARK_V16_SINGLE_PANE_TEST.md). Read the [booklet Chart 4 mechanics](../sprites/docs/CHARTS-2-6.md#chart-4-6-to-build), including actual waist-high knee alternation and the jump's switched lead foot, before asserting `motion_inventory_reviewed:true`.

**Current permitted stage:** `generation_mode:"mark_v16_pose_selection_card"`, `output_type:"low_res_pose_selection_card"`, and the exact complete `card_slots` array for the requested Chart 4 exercise. Attach the real SHA-checked Mark v1.6 front master and that exercise's white Mark v1.6 anchor, with both IDs in `local_source_files`, and the exercise-specific anchor in `reference_drive_ids`. Use `provider:"OpenAI built-in imagegen"` and `model:"built-in imagegen"`. All current HEAD, white visual QA, prompt, traveler, open PR, actual attachments, and per-attempt receipt rules still apply.

**Selected low-res QA completed:** The [exact selected frame hash lock](../photo-traveler/chart4_lowres_selected_TEST.json) pins all 35 sequential TEST slots and the six winning complete cards. The reviewed Chart 4 manifest now permits **native high-res still development only**, with `generation_mode:"mark_v16_pose_candidate"`, `output_type:"single_pose_still_candidate"`, a `phase` exactly matching a key in the selected frame lock, and `supplemental_candidate` referencing that exact phase's SHA and a prior same-exercise full-card PASS receipt. Attach the actual approved master and exercise-specific white Mark anchor as well as the selected low-res crop, using that crop solely for pose direction. Do not upscale it or claim it is native high-res. Return/reuse slots are not re-generated.

**Paid video remains prohibited** regardless of plan flags; fresh native high-res assets, rebuilt 480p reels, form QA and separate owner clearance are needed. Historical Chart 4 outdoor-track sprite assets may inform *textual mechanics* only, never actual image reference inputs. Generate multiple whole cards and mix panels before progressing; never use high-res one-offs to repair the low-res sequence.

---

## Chart 3 Mark v1.6 artwork (Chart 3 TEST)

Set `"chart": 3` in the preflight plan to use the separately committed [Chart 3 source/phase manifest](../photo-traveler/chart3_v1x_pose_inputs_TEST.json). Chart 1 plans keep the default (omitted `chart` or `"chart": 1`). Read the [Chart 3 single-pane traveler](../photo-traveler/CHART3_MARK_V16_SINGLE_PANE_TEST.md) and the booklet's [Chart 3 instructions](../sprites/docs/CHARTS-2-6.md#chart-3-5-to-build) before affirming `motion_inventory_reviewed`.

- **First stage only:** `generation_mode: "mark_v16_pose_selection_card"`, `output_type: "low_res_pose_selection_card"`, `exercise` equal to one of the six keys in the Chart 3 manifest, and `card_slots` copied in full from that exact manifest. Include the exact white v1.6 master and this exercise's specified `pose_anchor_drive_id` as *actual attached images*; each must be referenced in `local_source_files` and match its committed SHA-256. `reference_drive_ids` must include the exercise-specific anchor (even if also the master). Use the built-in imagegen provider/model pair.
- **After selected-card QA only:** Set `native_high_res_stills_allowed` to `true` in the Chart 3 manifest in a reviewed commit, and use the same image attachments with `generation_mode: "mark_v16_pose_candidate"` plus `phase` and `supplemental_candidate` with a prior same-Chart-3 per-card PASS receipt. These outputs remain TEST until visual QA.
- **Video is not yet authorized:** The Chart 3 path explicitly blocks `video_input` regardless of plan flags. The Chart 1 video clearance is not transferable.

Every plan still requires the **current repo HEAD**, reviewed PRs, current Drive traveler, exact full prompt, visual check, model/provider, and a **fresh receipt for every attempt**. A source file with the right filename but wrong bytes fails.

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
