# Cross-chart specialist-screening pilot — December 1, 2026

**Scope:** initial independent desk-based visual screening of directly retrieved contact posters for Charts 3 and 4, plus current GitHub handoff readiness across Charts 1–6. This is **not** a licensed pediatric physical therapist or physician assessment, not an actual-motion video review, and not a certification of safe exercise instruction. Specific findings are preliminary and should be checked on original source PNGs and flipbooks before changing accepted frames. No generative credits spent.

Standard: [combined specialist review](COMBINED_SPECIALIST_REVIEW.md). Reviewer perspectives: **A** = anatomy/continuity; **Y** = youth movement/form screening. Decision values: PASS / PASS WITH NOTE / CORRECT / HUMAN REVIEW / NOT EVALUATED. A chart's previous *engineering QA PASS* does not convert to either independent specialist PASS.

## Evidence actually inspected

- Chart 4: [35-slot native-source poster](https://drive.google.com/file/d/1M_JvgrKLwKt2m7A1VCi91eDMNHWwUUKE/view), original JPEG retrieved and visually inspected, representing all six exercises. [Current storyboard](https://cwarloe.github.io/5BX/photo-traveler/chart4-storyboard.html), [native reel](https://drive.google.com/file/d/1WW4QY_-zJNhzPfw9v6I30CWMsDJ2G87K/view) and [exact native manifest](chart4_native_highres_current_TEST.json) are follow-up motion/provenance evidence; this screening did **not** play and decode the MP4 or individually zoom all 29 native PNGs.
- Chart 3: [selected low-res poster](https://drive.google.com/file/d/1TSyC_P0Zgi-zo9xgMyr_xnzOw6QyrmZo/view), original PNG retrieved and visually inspected. **This poster predates EX03 replacement and omits EX03 and EX05 entirely.** The linked [EX03 B later card](https://drive.google.com/file/d/1UKxlPmGvP41u6P4TksBNu2ugMGrSDaQ7/view) has not yet been examined here. It cannot support all-six clearance.
- Charts 1, 2, 5 and 6: GitHub instructions/asset-state evidence only; source pixels not independently screened in this pass. Their specialist status is **NOT EVALUATED**, never inferred PASS.

## Initial findings — report format pilot

| Chart / phase | Perspective | Disposition | Observable finding / next action |
| --- | --- | --- | --- |
| C4 EX01 T01–T07 | A/Y | PASS WITH NOTE (static poster only) | Left/center/right reaches and restrained back reach are represented; verify temporal circling direction and consistent scale in the current native reel |
| C4 EX02 S01–S05 | A/Y | PASS WITH NOTE (static poster only) | Supported heels and full rise appear coherent; check shoulder/neck motion and body scale in native sequence |
| C4 EX03 B01–B03 | A | HUMAN REVIEW | The side-view poster makes both arms appear close to the torso rather than clearly spread as a T. May be perspective/occlusion, not a defect. Inspect individual full-resolution B01–B03 or another evidence view to distinguish |
| C4 EX03 B03 | Y | PASS WITH NOTE (static poster only) | Lift appears modest; assess lumbar extension and the actual simultaneous thigh/chest trajectory on full-resolution evidence |
| C4 EX04 P01–P05 | A/Y | PASS WITH NOTE (static poster only) | Low/mid/high/return order and toe support are apparent; check elbow path, shoulder size and waist alignment on decoded motion |
| C4 EX05 R01–R05/EXIT/REENTER | A/Y | HUMAN REVIEW | Poster alternates visible knee lifts and contains transition poses, but static panels alone cannot establish physical near/far limb continuity and grounded cadence. Use wristband, shoes and frame-by-frame sequence |
| C4 EX06 J01–J07 | A/Y | HUMAN REVIEW | Apparent crouch/leg-switch phases exist, but airborne clearance and physically correct right/left/right landing contacts cannot be established from poster thumbnails. Inspect original PNGs/flipbook before promotion |
| C3 EX01 T03/T04 | Y | PASS WITH NOTE | The center reach and press look very similar on the old selected poster; verify intentional center-press phase and reverse direction in an updated flipbook |
| C3 EX02 S01–S05 | A/Y | PASS WITH NOTE | Hands remain behind head; seated rise shown. Validate that the head is not pulled by the hands and that foot contacts are steady in motion |
| C3 EX04 P02–P04 | Y | **PASS WITH NOTE / VERIFY MOTION** | The older low-res poster shows a pike/hips-raised forehead phase, broadly matching the 1959 RCAF film at 08:32.0. The still does not establish weight borne on the head, and exact forehead-to-hand placement should not be forced. Accept a controlled descent **toward** the floor with hands planted, natural elbow alignment and no visible head loading; recheck original pixels and transitions |
| C3 EX04 P02–P04 | A | PASS WITH NOTE | Pose geometry is broadly coherent, but face/head floor clearance needs individual-resolution inspection. Check motion in the updated six-section flipbook |
| C3 EX06 H01–H04 | A/Y | PASS WITH NOTE | Half-bend and heel-rise sequence is shown; confirm knee depth and stable heel motion at full source resolution |
| C3 EX03 and EX05 | A/Y | NOT EVALUATED | Not present on retrieved old poster; EX03 B and Chart 1 run-reuse evidence require separate current review |

**These are image-screening findings, not final per-exercise dispositions.** A PASS WITH NOTE above means only that the limited static evidence showed no obvious defect on the named check. It does not certify dynamic movement or full identity consistency. The Chart 3 push-up should be screened for natural motion and absence of apparent head loading, without requiring precision that deforms the body; any actual safety uncertainty can still be escalated to a qualified professional.

## Readiness across charts

| Chart | Latest verified repo stage | Specialist gate next step |
| --- | --- | --- |
| 1 | 29-slot native-source storyboard and six flipbooks prepared for TEST motion; actual video acceptance distinct | Review current native poster/reel and frame originals; report actual anatomy/form findings |
| 2 | Pre-v1.6 pilots archived; no current v1.6 completed chart handoff identified in this pass | Verify whether a newer active Drive traveler exists, then build/review low-res composite before high-res |
| 3 | Five low-res cards TEST plus pending run reuse; no native high-res pack | Update all-six flipbook including new EX03 B; check EX04 natural pike motion without apparent head loading; do combined review |
| 4 | 35 slots, 29 native high-res PNGs, six source-verified flipbooks | Investigate EX03 arm perspective and EX05/EX06 physical continuity; then consolidated Charles pre-video review |
| 5 | Historical experimental cards only identified; no current v1.6 all-exercise handoff confirmed | Verify current Drive first; do not treat archived character as valid production input |
| 6 | Historical experimental cards only identified; no current v1.6 all-exercise handoff confirmed | Verify current Drive first; do not treat archived character as valid production input |

## Lean follow-up

1. **Close three material uncertainties only:** C3 EX04 natural pike motion and non-loaded head position, C4 EX03 actual T-arm orientation, C4 EX05–EX06 physical leg/contact continuity.
2. Do not reopen Chart 4's other well-formed candidate cards on the strength of tiny thumbnail differences.
3. Update Chart 3's combined sequence from its *latest* cards before asking for owner review or high-res promotion.
4. Use a short combined result by exercise after viewing **actual originals and MP4s**. Preserve original technical QA and keep clinical/human decisions separate.
5. Add source and timestamp/hash references to the existing traveler, not a new approval database.
