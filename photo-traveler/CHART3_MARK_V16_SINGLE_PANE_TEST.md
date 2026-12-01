# Chart 3 — Mark v1.6 — one-page production traveler

**Status: FOUR LOW-RES EXERCISE SEQUENCES IN TEST / ONE PROVIDER HOLD / ONE RUN REUSE CHECK.** Project version `v1.x TEST`. Low-res cards, an initial still-cut preview and a private single-pane review now exist. **No Chart 3 native high-resolution still pack or owner-approved video exists yet.**

**Open first (private):** [Current interactive single-pane review](https://drive.google.com/file/d/1HJ__Q0LRmOZoqbUH4t77a8-jyq6nAA7-/view) · [Four available exercise flipbooks combined, 480p TEST](https://drive.google.com/file/d/148k-hcuMNO_JY89Cr_x8GAv92NeRobS1/view) · [Selected low-res pose poster](https://drive.google.com/file/d/1TSyC_P0Zgi-zo9xgMyr_xnzOw6QyrmZo/view) · [All raw cards and QA in the private workroom](https://drive.google.com/drive/folders/1iGaLbQozlKN5yrhsTj-tqHPiAmU_Wy5O). These links are owner-accessible review artifacts, not public source images or final Flow uploads.

**Identity:** use actual [Mark v1.6 front master](reference/mark-v1.6/01_front_a_pose.png) in every generation, with an approved white exercise-specific pose anchor. Keep the same face, apparent age 12–13, modest shoulder proportions, blue tank, light grey CFC coaches' shorts, matching blue shoes and yellow lace locks, and clean white field. No past Mark image input.

**Booklet:** [Chart 3 exact movements](../sprites/docs/CHARTS-2-6.md#chart-3-5-to-build). **Generation gate:** [Chart 3 source/phase manifest](chart3_v1x_pose_inputs_TEST.json), with mandatory [preflight](../tools/GENERATION_PREFLIGHT.md). The master is pinned by Drive ID `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8` and SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`.

## Workboard (all phases must be inspectable)

| Exercise | Full low-res card order | Form / QA lock | Current stage |
| --- | --- | --- | --- |
| 01 Three-point toe touch | T01 arms-up; T02 left; T03 between; T04 center press/bounce; T05 right; T06 slight back bend; T07 original arms-up | Three-quarter front shows lateral reaches; modest knee unlock; reverse direction after half reps, reusing same selected frames in reverse sequence; avoid exaggerated spinal flexion | **A selected low-res TEST; T03/T04 differentiation still subtle** |
| 02 Sit-up hands behind head | S01 supine; S02 rise; S03 seated vertical; S04 lower; S05 S01 repeat | Hands joined behind head, feet down, knees may bend slightly; same body size/angle in all phases | **A low-res TEST selected** |
| 03 Back extension hands behind back | B01 prone; B02 small lift; B03 head/chest/both legs raised; B04 B01 repeat | Hands stay interlocked behind back; both legs rise together, hips on ground, believable neck and shoe soles | **Provider output safety block; no card** |
| 04 Chin-forehead push-up | P01 top plank; P02 chin in front of hands; P03 shift; P04 forehead behind hands; P05 P01 repeat | Realistic human joints and controlled neck movement. Form review required before video; no forced extreme range | **B low-res TEST selected; form QA pending** |
| 05 Run in place, ~4 in | R01–R05, transition to half-knee bends and back to running | **Reuse current Chart 1 Mark v1.6 native run** only after source SHA, anatomy, on-screen scale and transition QA | **Reuse QA PENDING** |
| 06 Half knee bends | H01 half bend; H02 rise; H03 stand tall on toes; H04 H01 repeat | Hands hips; feet together; bent-knee angle about 110°, never below 90°; natural heel lift | **B low-res TEST selected; heel rise visible** |

## Production steps / acceptance gates

1. **Harvest low-res cards** (complete chronological poses for each exercise); aim for two complementary runs before selecting, preserve winning panels even if another panel repeats a leg.
2. **Select and mix winners** across full cards. Assemble every phase in the table; use the identical source PNG for exact return poses. Make one readable combined raw card poster.
3. **Build 480p test flipbooks** for all six, with a single continuous all-six review reel. Normalize Mark's on-screen size *within* an exercise, not merely the 854×480 output dimensions. Check age, limb geometry, shoes, pockets and CFC side.
4. **Unlock high-res only after selected-card QA.** Native high-res still for every distinct selected pose, generated from the attached exact Mark v1.6 master plus its phase reference. White seamless background, natural contact shadow, consistent view, actor placement and body scale. Never upscale low-res crops and call them native.
5. **Rebuild flipbooks from the exact selected native PNGs**, not the historical card crops. Stage one flat **`Chart 3 — Mark v1.6 — USE THESE`** folder with `00_MARK_MASTER.png`, straightforward numbered phase PNGs, combined review MP4 and one single-pane storyboard. Keep prompts, receipts and rejected candidates in the traveler/workroom, not in the bulk Flow handoff.

**Current gate:** low-res exercise-card generation allowed with a per-card `PASS` receipt. Seven raw cards were completed and one EX03 attempt was output-blocked by the image service safety check (request ID `933828af-02a1-4cd5-947b-6853763c0724`). The draft 854×480, 24 fps combined still-cut reel is **18.71 seconds**, covering EX01, EX02, EX04 and EX06 only. It has **not** passed the all-six scale/form gate; a contact-sheet label artifact remains in one EX02 preview crop. EX05 must be reconciled against the current Chart 1 v1.6 native run sources. The committed manifest deliberately holds native high-res still promotion until the complete low-res selection and flipbook pass. Chart 3 paid video generation and final video approval remain on HOLD. Do not bypass the service block or imply the missing EX03 has been produced.
