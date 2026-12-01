# Chart 4 — Mark v1.6 — photographic production traveler

**Status: SOURCE/POSITION LOCKED; LOW-RES EXERCISE CARDS IN PROGRESS (TEST).** No selected Chart 4 pose pack, native high-resolution stills, current flipbook, or approved video exists at this point. Do not mistake the retired outdoor-track sprite pilots for current Mark photographs.

**Open first:** [Chart 4 source/phase manifest](chart4_v1x_pose_inputs_TEST.json) · [Chart 4 booklet mechanics](../sprites/docs/CHARTS-2-6.md#chart-4-6-to-build) · [generation preflight](../tools/GENERATION_PREFLIGHT.md) · [current Mark v1.6 master](reference/mark-v1.6/01_front_a_pose.png). Review current `AGENTS.md`, `CLAUDE.md`, GitHub PRs and Drive contents again before each production stage.

**Identity:** the sole photographic source is approved Mark v1.6, Drive ID `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`, SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`. Attach its *actual PNG* alongside the specified white Mark exercise anchor at every generation. Same youthful face and soft, ordinary body, short tousled brown hair, bright-blue tank, light-gray CFC shorts, blue shoes/yellow lace details. Uniform pure white floor/background with contact shadow; realistic joint length, no inflated shoulders or posterized/cartoon styling. No outside track or legacy photo input.

## Motion inventory and selection board

| Exercise | Full low-res card phase order | Locked exercise QA | Selection |
| --- | --- | --- | --- |
| 01 Circle toe touch | T01 arms high; T02 outside left foot; T03 between feet; T04 center press; T05 outside right foot; T06 modest circular backward reach; T07 same arms-high return | 3/4 front camera; each side distinct; slight knee unlock permitted, no severe rounded spine; reverse direction in later repetitions | Pending |
| 02 Toe-reaching sit-up | S01 supine arms overhead; S02 rising; S03 reaching toward toes; S04 lowering; S05 identical supine return | Long together legs, heels on ground, natural arm length and shoulder motion, slight knee bend only if needed | Pending |
| 03 T-arm back extension | B01 prone arms in T; B02 low lift; B03 chest and both thighs modestly lifted; B04 exact return | Near-90° fixed right-facing side camera; arms spread sideways, not trailing by hips; keep hips down, no exaggerated lumbar bend | Pending |
| 04 Wide-hand push-up | P01 chest-low, wide palms; P02 mid-rise; P03 top wide toe plank; P04 mid-lower; P05 chest-low return | Full toe support, knees never down, hands noticeably wider than shoulders; chest near floor at true low, full extension at top; no limb elongation | Pending |
| 05 Waist-high stationary run | R01 grounded; R02 near knee high; R03 transfer; R04 far knee high; R05 grounded return; exit to semi-squat; reenter run | Anatomically correct **opposite physical legs**, knees toward waist, counter-swing arms, same 3/4 view; unlike Chart 1's 4-inch jog; count 75 left foot contacts per exercise switch | Pending |
| 06 Semi-squat foot-switch jump | J01 right foot leads in half crouch; J02 takeoff; J03 airborne switch; J04 left leads in crouch; J05 takeoff return; J06 airborne switch back; J07 exact starting crouch | Hands rest on knees in crouch, back straight-ish; both shoes airborne in jump; actual foot ownership switches twice; ten jumps after run set | Pending |

## Required workflow

1. Generate **entire low-resolution cards for all phases**, generally several candidate cards per exercise; label each panel clearly. Never solve one missing phase by generating an isolated high-res pose. Preserve accurate panels from earlier cards, mix-and-match by phase, and adjust only the prompt where needed. Match camera, subject size, clothing and proportions across the selected sequence.
2. Inspect a selected composite card and all phases in a 480p TEST flipbook, including the loop returns and the two-way run/jump handoff. Track each winner's parent card, SHA and preflight receipt. Low-res card cropping is for TEST selection only.
3. **Only after** all card/flipbook QA, explicitly update and commit the Chart 4 manifest to unlock native high-res; generate each distinct still from the original master and approved pose-only reference, never label an enlarged low-res crop as native.
4. Rebuild the flipbooks **from current selected native high-res PNGs**, then update the hosted storyboard, this traveler and GitHub source/Drive links together. Review image pixels and original SHA IDs, not only filenames.
5. Put only forward-facing approved deliverables in one flat Drive folder, `Chart 4 — Mark v1.6 — USE THESE`, with compact IDs such as `04_EX01_T01.png` and `04_ALL_review.mp4`. Keep rejected TEST cards and audit receipts accessible but away from the production handoff. Do not create speculative per-phase/date folders.

**Legacy mechanics only:** [prior pilot inventory](../sprites/docs/photo_batches/2026-11-26/CHART4_PILOT_INVENTORY.md) and [independent QA](../sprites/docs/photo_batches/2026-11-26/CHART4_INDEPENDENT_QA.md) document useful run-leg, floor-pose and jump errors. Their outdoor-track identity is **retired** and prohibited as image attachment. The past high-knee V1 repeated the same physical knee; the current work must check genuine near/far alternation.

**Generation gate:** the committed [Chart 4 manifest](chart4_v1x_pose_inputs_TEST.json) allows only full low-res cards. Native high-res and video remain explicitly held. A distinct `PASS` receipt from `tools/generation-preflight.js` is mandatory before **each** attempt, including retries. A PASS verifies references and process, not visual acceptance or user approval.
