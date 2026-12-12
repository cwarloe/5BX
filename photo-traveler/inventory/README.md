# 5BX Video — authoritative Drive asset inventory and deduplication report
**Snapshot:** 2026-12-12 · **Scope:** [5BX Video Drive root](https://drive.google.com/drive/folders/1x7ZrBMan7-jSXgYnZeOZzmEc_of0sRzE) and all its traversable descendants · **Status:** inventory and equal-size hash audit complete; **conservative duplicate cleanup performed**; visual video QA and historical reference remediation remain open.

## Reconciliation
| Measure | Verified |
|---|---:|
| Folders traversed | **160** |
| Files found in snapshot | **2,714** |
| MP4s (video/mp4) | **396** |
| PNG + JPEG | **1,680** |
| Equal-size files individually checked for SHA-256 | **805** |
| Confirmed identical SHA-256 content groups | **303** |
| Copies beyond one per identical-content group | **447** |
| Recoverably moved to Drive Trash | **67** |
| Exact duplicates deliberately retained pending role/reference checks | **380** |
| Folder traversal errors | **0** |
| Hash lookup unavailable | **1 Google-native document** (no binary SHA from Google) |

**Important limits:** This is a full traversal of the named 5BX Video root, **not** a search across every unrelated top-level Drive location that happens to contain “5BX”. Hash querying covers every equal-size collision candidate in this tree; files of unequal byte size cannot be SHA-identical. The source-name classifications in the manifest are *inferences*, not visual identity/quality approvals. Only four Chart 3 original-to-canonical duplicate mappings were physically reorganized. Files in Trash are recoverable; **none permanently deleted**.

## Files and what each proves
- [Full source-ID asset manifest](ASSET_MANIFEST_20261212.json): 2,714 records with Drive ID, original or current relative path, MIME, size, candidate chart/exercise, actor guess, role guess, available SHA-256, canonical redirect and deletion state.
- [Raw folder tree](drive-tree-20261212.json): pre-cleanup 160-folder snapshot, required for reconstructing original paths.
- [MP4 SHA-256 verification](video-hash-audit-20261212.json): all 62 same-size MP4 candidates, 29 confirmed duplicate groups.
- [Other-file SHA-256 verification](other-hash-audit-20261212.json): 743 candidates, 274 confirmed duplicate groups.
- [Canonical/duplicate decision table](DEDUPE_CANONICAL_PLAN_20261212.json): complete 447-redundant-copy table, including which copies must stay for current references, identity masters, pose roles or history.
- [Chart 3 consolidation log](dedup-actions-20261212.json), [same-folder legacy cleanup](SAFE_ARCHIVE_DEDUP_20261212.json), [additional obvious copies](SAFE_EXTRA_DEDUP_20261212.json): 67 recoverable actions with source ID redirects.

## Major candidate-video findings (still need content QA)
**Chart 2 — important moving sources** (not the 480p still-cut review reels):
- `Chart 2` folder: Toe Touch Grok Takes A and B; Full Sit-Up Take A; Take B explicitly says CREEPY.
- `New Videos that might work`: Astride Jumps 10 Reps; Exercise 5B Jumps; “Exercise 3 Pushups” (but push-ups are Exercise **4** in current Chart 2 storyboard; numbering conflict).
- A `Chart 2 - Ex 1 - Toe Touch` clip located in `Chart 1` is SHA-identical to a Chart 1 toe-touch clip, a warning against classifying by filename alone.

**Chart 3 — newly found moving sources** in `Chart 3 - Mark 1.6 Drafts`:
- EX02 Sit-Up Take G raw and camera-lock variant.
- EX03 Back Extension edited Loop A, Takes D/E, earlier Takes A/B.
- EX04 Chin–Forehead Push-Up Take A.
- Half Knee Bends Loop A and Takes A/B: files say `C3_EX05` but the current chart's half knee bends are **EX06**. Do not automatically treat them as the stationary run EX05.
- EX01 and EX05 still need motion identification/acceptance. Historical 480p `LOW_RES_SELECTION` clips are still-source reels, not generated motion.

**Chart 4 — NEW finding:** `Chart 4 - Mark 1.6 Drafts` contains `C4_EX05_Run_TakeC_headroom_grok_d2d272d2_TEST_raw.mp4`, plus two `Chart 4 - Ex 5 - Waist-High Run` Grok Takes A/B. These are **motion candidates**, not absent; the Chart 4 `native_flipbook` and combined `480p_TEST` files are still-source review renders. Other Chart 4 exercises still require candidate identification.

## Duplicate actions actually completed
1. **Four exact-hash Chart 3 video copies:** kept the Drive IDs already used by the traveler, moved those canonical originals from `New Videos that might work` into `Chart 3 - Mark 1.6 Drafts`, and trashed four identical copies there. Source IDs in the traveler did **not** change.
2. **Forty-five exact-hash legacy Grok Archive suffix copies:** trashed while retaining a matching SHA-256 canonical file **in that same archive folder**.
3. **Eighteen more obvious Grok Archive / William 1980 copy-suffix files:** trashed, retaining corresponding canonical bytes and file ID mappings.

**Why 380 identical copies remain:** Some are placed in separate exercise-phase slots, or are copies of the required Mark identity master in working folders. Removing the physical file could break old Drive links, a prompt-generation input bundle, or a historical traveler even if identical bytes survive elsewhere. One retained copy is explicitly referenced by a current storyboard. The full record is marked `hold_intentional_identity_master`, `hold_named_pose_or_provenance`, `keep_pinned_reference` or `hold_reference_review`; **these are not silently called safe deletions**.

## Canonical naming (new files and logical aliases; don't bulk-rename old IDs)
Use a stable path with actor/version and exercise code:
- `Chart 3 - Mark 1.6 Drafts/C3_EX04_P02_Mark16_TEST.jpg` — chronological still / pose.
- `Chart 3 - Mark 1.6 Drafts/C3_EX04_LOOP_TakeA_Mark16_TEST.mp4` — a short generated motion loop.
- `Chart 2/C2_EX05_FULL_60s_Mark16_TEST.mp4` — assembled duration, distinct from loop.
- `C1_EX05_TRANS_RunToScissors_TakeA_TEST.mp4` — a connector rather than a loop.

Use the **Drive ID** as the stable key, never the basename alone. Keep `source_drive_id`, `source_sha256`, `chart`, `exercise`, `pose/clip ordinal`, `actor`, `source prompt`, `role=STILL/LOOP/TRANSITION/FULL/STILL_REEL`, `status=CANDIDATE/USED/HOLD/REJECT/APPROVED`, and `canonical_drive_id` (when redirected). Preserve source lineage before merging video takes. No new media generated and no publishing/privacy settings changed.

## Remaining gates
- **Media inspection:** decode and visually classify unidentified MP4s; filename/size/hash alone cannot determine pose, actor, frame quality, seamless joins or correct movement. Current tool access did not provide a video-frame inspection workflow.
- **Reference impact:** check historical Drive documents, source manifests, and published/offline travelers before trashing the remaining 380 exact-content copies. Preserve intentional slot duplicates rather than deleting them solely because their bytes match.
- **Production traveler:** source each thumbnail and animated flipbook from the same selected still IDs. Attach a *verified actual motion clip* only to the exact matching exercise, and display video in the large side-by-side pane.

**Deletion policy:** recoverable Trash only; no permanent deletion. The audit and old-to-canonical redirects remain available even for removed copies.
