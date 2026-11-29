# Paid image/video generation preflight

**No PASS receipt, no paid generation.** This check is required for Flow, Grok, and any image/video model using a photographic Mark asset. It does not generate media or upload anything.

1. Refresh GitHub `main`, read the latest `AGENTS.md`, `CLAUDE.md`, traveler, EX-specific QA, and open PRs. Work from the current manifest, not a Drive filename search or an old provider scene.
2. Download the exact current source files. Visually confirm the identity and required pose sequence. Record the current full commit SHA, model, exact prompt and reviewer.
3. Build a local JSON plan following the example below. Paths must refer to the **real downloaded source bytes**, not an edited screenshot, expanded crop, or a file chosen by title.
4. Run `node tools/generation-preflight.js --plan /path/to/plan.json --receipt /path/to/preflight-receipt.json`.
5. Proceed only when exit status is zero and receipt status is `PASS`. Before submitting, confirm the exact same image files are actually attached in Flow/Grok. Do not substitute another provider asset.
6. After generation, record model, output URL, credit cost, reference file IDs, prompt, frame-level QA, and owner-approval state. All outputs remain TEST until Charles accepts them.

## Plan format: EX05B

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

Test unsafe cases with `node tests/generation-preflight.test.js`.
