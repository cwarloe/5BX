# Chart 2 EX05B astride-jump Mark v1.6 — first two low-res cards

Date: 2026-11-30. **TEST / CONDITIONAL STILL REVIEW, not independent motion/form QA or owner video approval.** All generated images used the exact approved [Mark v1.6 front](../../reference/mark-v1.6/01_front_a_pose.png) and [three-quarter](../../reference/mark-v1.6/02_three_quarter_45deg.png) white reference PNGs (local SHA checks and individual card PASS receipts). Neither old track-based Chart 2 card #22 nor any v1.5G image was attached. Work performed against reviewed Git commit `39df8d9189297af16e16c136f38f2c762926aca7`, with archive-cleanup [PR #149](https://github.com/cwarloe/5BX/pull/149) reviewed but not yet merged.

## Evidence and exact files

| Attempt | Owner-private source | Exact SHA-256 | Visual disposition |
| --- | --- | --- | --- |
| A, five-phase low-res PNG | [Card A](https://drive.google.com/file/d/1FeZLPoA4hyvZrFGn3kNKp83OLQUYvxc0/view) | `2120ff02f4db5d0de04df6f7e05cf9721e098a2bf5da602727bd0290e3ad5ab2` | **HOLD for panel harvest:** poses visible, but adjacent arms/shoes overlap crop cells. |
| A crop diagnostic | [A 480p still flipbook](https://drive.google.com/file/d/1isKB0AL0vyiLW1c-Be8nUWB-lP39C8uz/view) | `08e3820950b75ed3bac95e58c1070586c8d10019c5d8cd5f1f0fcc20f3775dea` | **FAIL diagnostic:** J02 crop has a neighboring outstretched arm and cuts off a shoe; do not use this as selected pose proof. |
| B, five independent-cell low-res PNG | [Card B](https://drive.google.com/file/d/1JueTlvtGFOusYs14G_IecgyHnQdBQDP9/view) | `2389287b7ee20551566e0aa3b783daa3c93fb0ac1cb372f75adb1331f1037df4` | **Preferred low-res TEST candidate:** visible vertical cell boundaries, full shoes/head/hands, three grounded poses, two airborne poses; no neighboring-panel bleed. |
| B selected repeat flipbook | [B 480p still flipbook](https://drive.google.com/file/d/1tyzeWc6ketQjiKZSRbx9LKWcbyNbyLbL/view) | `d928811b66b6fc8ad491fa0257d89bbe8bf7aa7ed850f4a79bef5efc527fc5d6` | **TEST, not continuous motion:** J01 → J02 → J03 → J04 → exact J01 reuse → J01 loop seam; hard cuts only. |

All four objects are in the new [private Chart 2 v1.6 pose-review folder](https://drive.google.com/drive/folders/1UiXklO2z1b9deSm6AWVTN3i8L-KipSbG), which inherits the unshared 5BX Drive archive parent. No sharing/publication settings were changed.

## QA for B after actual visual inspection

- **Positive:** Same plausible early-teen Mark look with blue tank, light-grey shorts, blue/yellow-lock shoes, small wearer-left CFC, same wristband and a clean white seamless backdrop. Front-facing camera makes lateral spread visible. All five panels are physically separated and preserve head/hand/shoe margins.
- **J01:** Both feet together on floor, arms down; acceptable grounded start.
- **J02:** Both shoes visibly airborne, legs opening laterally, arms moving outward; plausible first jump still.
- **J03:** Both feet visibly astride and grounded, straight arms slightly above shoulder level; correct target pose in a single still.
- **J04:** Both shoes visibly airborne, narrower gap between legs than J02, arms lowering; plausible second return jump still, but *time-directed inward travel is not proven by one photograph*.
- **J05:** The originally rendered last panel resembles J01 but is not pixel-identical. **Selected** slot J05 intentionally reuses the **exact same J01 crop** in the diagnostic flipbook, with identical camera and contact shape. J05→J01 is an exact still-repeat seam. This is source reuse, not proof of an actual looped jump.
- **Open form/QA:** A low-res still contact and hard-cut flipbook cannot independently prove bilateral landings, two physical airborne trajectories or stable identity frame-to-frame. No independent video QA has declared `READY_FOR_REVIEW`; no video generation or owner approval exists. The front-view B card is preferable to the planned slight oblique because it shows lateral foot spread clearly, but the final production camera remains a review choice.

**Technical flipbook QA:** B is 854×480, 4.5 s, H.264 video-only MP4 (no audio stream), decode to null completed with no reported errors. This checks file integrity, not exercise motion. A was similarly decoded and intentionally retained as a reject diagnostic.

## Handoff / next tasks

1. Preserve Cards A and B and exact PASS plan/receipt pairs. Treat B as preferred low-res, not an approved native high-res source.
2. Run a separate skeptical motion/form and identity QA review. If accepted, extract/use B's distinct J01–J04 pose cells as **pose-only guides** and generate individual high-res v1.6 stills. Keep J05 the identical J01 source; do not use an upscale crop as native high-res.
3. Build the correct 75-step low-run → ten astride repetitions → resume-run handoff only after the current Chart 1 Mark v1.6 four-inch run is itself movement-verified. Chart 2 video gate stays closed until the native frames and independent QA are ready.
4. EX01 has a v1.6 overhead source in Chart 1's native manifest, but the Chart 2 card preflight currently pins only standing identity poses; extend its anchor gate to the **actual vetted overhead PNG** before EX01 generation. EX02/EX03/EX04 can start complete low-res cards from their current v1.6 supine/prone floor anchors with separate preflight receipts.
