# Chart 2 — consistent apparent size within each exercise (v1.x TEST)

Date: 2026-12-01. Workstream PR #148.

## Owner observation and root cause

Charles noticed Mark seem to grow **between phases of the same exercise**—especially the prone two-leg extension and the astride jumps. This is an in-exercise camera/size continuity requirement, **not** a request to give all exercises the same framing.

**Confirmed.** The original 480p still-cut exporter took unequal source card panel crops and independently fitted each to 854×480 using `force_original_aspect_ratio=decrease`. Identical output resolution alone did not preserve the effective source-pixel-to-display-pixel camera scale. The low-res contact-sheet panel layouts had different dimensions, and some bottom-row panels depicted Mark larger in the raw pixels.

| Source phase family | Measured original subject size | Consequence |
| --- | --- | --- |
| EX01 toe press | All six crop cells ≈400×655; one fixed scale | No substantial resize issue from panel layout |
| EX02 sit-up | Head/hair width 80–85 raw px across phases | Near-consistent identity scale, independent crop resampling still avoidable |
| EX03 prone extension | Top-row body length 459–479 px; bottom lowering B04 **676 px** | Bottom row visibly grows (~41% vs opening width) |
| EX04 standard push-up | Top-row body length 510–516 px; bottom lowering U04 **697 px** | Bottom row visibly grows (~37% vs opening width) |
| EX05B astride jumps | Raw figure height 541–567 px (≈5% span) | Actor art mostly consistent; unequal panel crops/borders give a zoom-like presentation |

These measurements refer to the source low-resolution cards, not a biological change in Mark or a high-resolution art verdict.

## Corrected TEST presentation

- Rebuilt the still-frame review reel on a **fixed 854×480, 12 fps, white** canvas. All 243 frames decode cleanly; total duration **20.25 seconds**.
- EX01: one transform for all six phases. EX02: one transform for all five phases.
- EX03 and EX04: frame-specific source crop compensation **to hold the opening pose's horizontal body length fixed**, rather than independently enlarging each different-sized source panel. This changes the *display framing* only, not the source pose geometry.
- EX05B: one common source-pixel scale for all six review slots; a shared floor baseline preserves real visual elevation of airborne feet. J05 return and J01 seam reuse the exact starting pose artwork.
- Replaced the faint source-card border and background with a uniform clean white review canvas. **Raw cards remain unchanged**, with hashes and provenance preserved.

| Corrected QA target | Measured subject extent in final 480p frames |
| --- | --- |
| EX03 B01–B04 | **534, 535, 535, 536 px wide** |
| EX04 U01–U04 | **488, 487, 488, 488 px wide** |
| EX05B J01–J04 | **300, 287, 293, 290 px tall**, within ~5%, from posture/lift not applied zoom |

**Current owner-private deliverables, same established links:**

- [Scale-locked five-exercise MP4](https://drive.google.com/file/d/1xLq5SWXGdVKS64lmn167RgEF1ZoC01Ek/view), SHA-256 `2c9ea7f26805066bd597567917ae7fdae6ba98847d4ff2eceb24a6f5082ba89e`.
- [Single-pane storyboard with new scale QA section](https://drive.google.com/file/d/1kC2XkY9mYn0d0CW5t9iZU6Uzu-if48pe/view), SHA-256 `8232b2d30064312b3773e4cd680c7d7aac340d5250a65c128644b4a2a1812fbd`.
- [Scale-locked all-five still contact poster](https://drive.google.com/file/d/1K6UcTn8UmX4QCuD-gBEpFXm-9PLtGb6I/view), SHA-256 `0fd356f882b46c1126ec073d942ed3c737c320cc540c328873e2be2cc2a8751b`.

The earlier mixed EX01 source selection is **unchanged**: C Micro-Bounce at raised-arm T01/T04/T05, B at T02/T03, exact T01 as return T06. EX02–EX05B pose choices are unchanged; only review framing/matting was corrected.

## Reusable production lesson and gate

**Scale continuity must be measured within every exercise.** A common video resolution is necessary but not sufficient. Match camera position, head/torso/shoe proportions and the actor's screen-space size across phases; use raw pose crops and returned frames to measure drift. If panels have different canvas widths or actor scales, compensate at the still-cut review stage (or regenerate native poses at a fixed camera) before judging a loop. Preserve the genuine hop height and body articulation; do not force every dynamic pose to have the exact same bounding-box height.

The new reel is still **a silent hard-cut of low-resolution photographs**, not a generated moving workout or high-resolution source package. No new paid image/video generation occurred here, and Chart 2 `native_high_res_stills_allowed`, `video_generation_allowed`, and `owner_video_approval` stay **false** pending their separate gates.
