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

## Plan format: historical EX05B video example (not current v1.6 input)

Replace `<CURRENT_MAIN_FULL_COMMIT_SHA>` with the reviewed commit SHA. The three unique pose files below are attached in their first-occurrence order even though the logical five-phase sequence repeats two of them.

```json
{
  "repo_head": "<CURRENT_MAIN_FULL_COMMIT_SHA>",
  "exercise": "05B_small_scissors",
  "identity_master_drive_id": "1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu",
  "identity_master_sha256": "e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa",
  "identity_attached_as_image": true,
  "pose_drive_ids": [
    "1KPg1BpbJKJ63gxj6zWDyVM9Cv7mvIaBl",
    "1UiBAkRttCAbWcwvEErEVoBZM4SPqsm5q",
    "1h_IDXEh0XLp00FYqM9dU9YZRZ3vx-tpq",
    "1UiBAkRttCAbWcwvEErEVoBZM4SPqsm5q",
    "1KPg1BpbJKJ63gxj6zWDyVM9Cv7mvIaBl"
  ],
  "attached_pose_drive_ids": [
    "1KPg1BpbJKJ63gxj6zWDyVM9Cv7mvIaBl",
    "1UiBAkRttCAbWcwvEErEVoBZM4SPqsm5q",
    "1h_IDXEh0XLp00FYqM9dU9YZRZ3vx-tpq"
  ],
  "pose_attached_as_images": true,
  "provider": "Flow",
  "model": "Omni 1.2 Flash",
  "prompt": "Exact prompt sent to the model, at least 20 characters.",
  "latest_traveler_reviewed": true,
  "open_prs_reviewed": true,
  "visual_review": {
    "white_background": true,
    "correct_mark": true,
    "correct_pose_order": true,
    "reviewer": "Agent or human who actually inspected the images"
  },
  "local_source_files": {
    "1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu": "/absolute/path/to/approved-mark-v1.5G.png",
    "1KPg1BpbJKJ63gxj6zWDyVM9Cv7mvIaBl": "/absolute/path/to/31-original.png",
    "1UiBAkRttCAbWcwvEErEVoBZM4SPqsm5q": "/absolute/path/to/05-original.png",
    "1h_IDXEh0XLp00FYqM9dU9YZRZ3vx-tpq": "/absolute/path/to/28-original.png"
  }
}
```

The validator checks the actual local bytes against the approved Mark and EX05B source hashes. Other exercises require a reviewer-supplied `source_sha256` map of their originals and local source files. Merely asserting that an ID is correct is insufficient.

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

Chart 2 is a **separate workstream**. See [the initial movement inventory, form QA and exact first-card prompt](../photo-traveler/CHART2_MARK_V16_START_2026-11-30.md) and its [committed gate/slot manifest](../photo-traveler/chart2_v1x_pose_inputs_TEST.json). The current Chart 1 video authorization **does not** authorize Chart 2 video. Chart 2 currently allows **complete low-resolution pose-selection cards only**, not a standalone high-res still or video.

For a Chart 2 preflight, use `"chart": 2`, a Chart 2 `exercise` key, `generation_mode: "mark_v16_pose_selection_card"`, `output_type: "low_res_pose_selection_card"`, and **the exact `card_slots` array** from its manifest. Keep the usual provider/model, actual-image-attachment booleans, visual review, motion inventory review, latest traveler/open PR check, exact prompt, current 40-character reviewed Git HEAD, and local source image hashes. Its `reference_drive_ids` must contain **all** the exercise's named v1.6 `required_pose_anchor_files` plus the Mark v1.6 full-body identity master in `local_source_files`; the reference files must exist and match the SHA-256 values locked in the committed Chart 1 source manifest. Never replace these with a historical Chart 2 track image or current-year-looking text description. After running the check, verify that precisely these images are actually attached to the image generator.

The executable checks that **both** manifest files are byte-identical to the current committed HEAD, and that the Chart 2 identity ID/SHA equals the approved current Chart 1 Mark v1.6 identity. It fails closed on altered slot order, absent pose anchors, historical IDs, unverified bytes, Chart 2 video, high-res stills and stale HEAD. A PASS clears only one card submission, **never the quality, motion, video or owner-release gate**.
