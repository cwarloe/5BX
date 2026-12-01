# Mark v1.6 — current light-grey reference (project v1.x TEST)

**Owner direction (2026-11-29):** This character appearance is **Mark v1.6**. The preceding nine-card archive filenames contain the internal revision number 7; this directory is the current, human-readable Mark v1.6 package. The overall 5BX workout project remains **v1.x TEST** until Charles accepts a finished video and posts it to YouTube.

## Open the visual references

[![Mark v1.6 nine-pose reference](00_nine_pose_reference.png)](00_nine_pose_reference.png)

[Four-panel identity, face, hair and shoe close-up](00_four_panel_detail.png)

The full-resolution source PNGs are committed beside this README. A fresh clone can inspect the images and use them as actual visual inputs without first retrieving the Drive archive. The two cards are losslessly compressed for normal viewing at their original pixel dimensions; they were written in standard 8-bit PNG for lighter Git checkouts. The ten individual pose/EX02 files are byte-identical to the saved v7 archive.

**Owner-accessible production handoff:** [USE THESE — Chart 1](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx) now contains the **same exact primary identity master file ID** alongside the 18 current Chart 1 stills, all with short names. The [separate identity detail/reference folder](https://drive.google.com/drive/folders/1xzHuwdO87S4oAdRJXaAGaqjtevJset31) keeps the supplementary sheets and closeups. **Primary actual-image input** remains `01_front_a_pose.png` in GitHub / `00_MARK_MASTER.png` in Drive, ID `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`, SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`.

**Chart 1 Google Flow workspace:** [Mark v1.6 CURRENT](https://flow.google.com/project/7da16cfe-a3ea-4c54-b428-f831c73e6357), with separate collections for identity, exercises and QA/rejects. The older work remains in [Pre-v1.6 Experiments](https://flow.google.com/project/21f1691f-1259-4af7-9061-61f0c5c47e23) and [Early Pose Tests](https://flow.google.com/project/4fe6e628-049a-454a-ad60-5afd49a7ecf9). None of those archived image/video bytes may be used as generation inputs. The **current Chart 1 native exercise keyframes** are now Mark v1.6 TEST and pinned by [the active manifest](../../chart1_v1x_native_video_inputs_TEST.json); all previous IDs live in the [archive](../../archive/PRE_MARK_V16_ARCHIVE.md). Charts 2–6 use this same identity, but still require their own v1.6 exercise-specific frames and review gates.

## Files and intended use

| File | Role |
| --- | --- |
| 00_nine_pose_reference.png | Nine poses in 3×3 order; #6 is the corrected straight-leg partial sit-up. |
| 00_four_panel_detail.png | Face front, three-quarter, right profile/hair, and the preferred consistent blue shoe design. |
| 01_front_a_pose.png | Full-body front age, proportions and clothing anchor. |
| 02_three_quarter_45deg.png | Standing three-quarter identity anchor. |
| 03_right_side_90deg.png | Right-side profile; CFC not visible. |
| 04_rear_full_body.png | Back-of-shorts and body reference. |
| 05_face_master_closeup.png | Main facial identity and mostly straight messy-hair anchor. |
| 06_partial_situp_start.png | **EX02 START:** flat on back, knees and legs straight, heels supported. CFC hidden. |
| 06_partial_situp_small_lift_companion.png | **EX02 UP:** only head, shoulders and uppermost back lift a few inches. Legs straight, feet and lower back supported. CFC hidden. |
| 07_prone_back_extension_start.png | Prone floor start; inspect shoe-toe contact in video. |
| 08_scissor_step_start.png | Natural scissor warmup step. |
| 09_modified_knee_pushup_start.png | 22° right-front knee push-up with feet raised and a youthful body. |

## Consistency rules

- Appearance: approximate age 12–13; ordinary soft middle-school proportions, calm neutral expression, short natural sides and slightly messy mostly straight brown top. Avoid adult muscle/jaw, curls, perms, shaved sides or hair coils.
- Outfit: solid medium-clear-blue tank; light neutral-grey notched coaches' shorts with subtle wear/wrinkles, **one thin blue stripe only along the slanted FRONT pocket opening**, and a plain rear pocket. Vertical construction seams are not pockets.
- Logo: small italic uppercase CFC on the **wearer's anatomical LEFT FRONT shorts hem** only. From camera-right profiles and right-side floor angles, it is legitimately hidden. Never duplicate on the right leg or back.
- Footwear: both shoes should be one matching pair of blue mesh trainers with the **same diagonal side stripe/overlay**, mild yellow lace locks, grey socks, pale grey lightly run-in soles. The shoe close-up on the four-panel card is the design lock. Shoe pattern differences in some historical poses are not permission for mismatched shoes in generated video.
- EX02 partial sit-up: fully straight legs throughout, heels grounded, arms at sides, lower back and hips down, small lift from neck/head/upper shoulders only. No bent-knee crunch, knees lifting, or full sit-up.
- EX04 modified knee push-up: hands and knees support the body, two similarly long lower legs and natural raised blue shoes.
- White seamless studio background; no track, grass, trees, mats or gym scene in production generation.

## Provenance and production gate

These are the selected current Mark v1.6 **visual reference** PNGs. The nine-card and four-panel composites were deterministically assembled from the standalone images. The corrected EX02 frames were reviewed for straight legs and CFC side, but no video motion has been validated.

**Current policy (Charles, 2026-11-30): Mark v1.6 only for every chart.** The active executable [preflight](../../../tools/generation-preflight.js) and [Chart 1 manifest](../../chart1_v1x_native_video_inputs_TEST.json) already pin this v1.6 master and current native sources. Previous appearance masters, floor supplements and old motion input IDs live in the [read-only archive](../../archive/PRE_MARK_V16_ARCHIVE.md), never as fallback. Chart 1 video-test clearance still requires a per-run PASS; no Chart 2–6 video authority follows from that clearance. See [Mark v1.6 handoff](../../../sprites/docs/MARK_LOOK1_LIGHT_GREY_REV7_REFERENCE_HANDOFF_2026-11-29.md) and [EX02 prompts/QA](../../../sprites/docs/MARK_LOOK1_LIGHT_GREY_REV7_EX02_PROMPT_QA_2026-11-29.md).

The wider experimental/outtake archive is retained in the [owner's Library ZIP](https://chatgpt.com/library?file_id=libfile_c44690deb2388191a3622aabf076f4c2&account_id=personal) and prior versions; those larger backups are deliberately not duplicated in Git.
