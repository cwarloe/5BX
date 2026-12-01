# Chart 2 EX01 — C raised-arm / B bend selection (v1.x TEST)

> **Newer owner decision 2026-12-01:** Charles visually prefers the COMPLETE [B Soft Knees test card](https://drive.google.com/file/d/1YG36ERUlw3s6Z9mJzHB8Uno83O8vGT6A/view), including its small center micro-bounce. Use full B as the EX01 high-resolution still pose source and keep raised-arm shoulders soft/ordinary. The mixed C/B option documented below is an earlier comparison, not the current high-res source. Charles also explicitly authorized generating all five exercises' individual native high-resolution still TEST images; he did not authorize any exercise motion video or publication.

Date: 2026-12-01. Branch `feat/chart2-mark-v16-test-kickoff`.

## Decision

Charles corrected the priority: **the raised-arm silhouette is the deciding feature**. The complete `C Micro-Bounce` card made Mark's arms/deltoids and apparent shoulders look less bulky; the bent positions from `B Soft Knees` were already judged good. There is no request to artificially narrow anatomy. Keep the approved ordinary 12–13-year-old Mark v1.6 body and face.

| Phase | Harvested source | Reason |
| --- | --- | --- |
| T01 overhead | C, panel 1 | Slimmer relaxed raised-arm silhouette |
| T02 fold | B, panel 2 | Good reach, barely unlocked knees |
| T03 small center press | B, panel 3 | Distinct small bounce, no forced floor reach |
| T04 rise overhead | C, panel 4 | Preserve soft shoulder contour |
| T05 gentle backward extension | C, panel 5 | Avoid muscular deltoid drift |
| T06 full return | Exact T01 pixels | Stable loop seam, not independent card panel 6 |

The original [B card](https://drive.google.com/file/d/1YG36ERUlw3s6Z9mJzHB8Uno83O8vGT6A/view) (SHA-256 `59b50b2f3e2f62bd7ad9bc9fd67954f9ffd4f65112936f3f9f05248783559c6a`) and [C Micro-Bounce card](https://drive.google.com/file/d/15R6224XcgezjIunXGrJWzBkcLZAHMtv3/view) (SHA-256 `085cfc2ded1efbde795b547d3ebb201c19434e0ada8dd0ec0c50fc6dc91c5d4d`) stay unchanged in private Drive for provenance. The previously provisionally favored E-overhead variant remains an alternate, not the current selection.

## Current test artifacts

| Artifact | Private Drive link | SHA-256 |
| --- | --- | --- |
| Mixed six-cell low-res card | [EX01 selected](https://drive.google.com/file/d/13bKCZEUNvmA46h1m1sTRI7uo9oxrWSAg/view) | `b3e1fecc6a3ba45d07db5c3021a9ee5e54868348adeae738616372bb70fd4021` |
| Six-phase 480p still-cut | [EX01 clip](https://drive.google.com/file/d/1rOOYCbpH3oWYnVXwcZGbUkqxAPX8iePl/view) | `25973c30ff14a0162b285068b80481befa2890d41d8e85388dd5546cdc591446` |
| Combined five-exercise 480p review | [Current reel, same established Drive ID](https://drive.google.com/file/d/1xLq5SWXGdVKS64lmn167RgEF1ZoC01Ek/view) | `e50d547b73b9ad51ac24d799bd8c56b25e88565c4a75e391392cee808540adc5` |
| All-five card poster | [Current poster, same established Drive ID](https://drive.google.com/file/d/1sg4bpv9OM6kP_BQFKbUffGApz5hdLQy-/view) | `b255d68e1a02b0b3038ddfafdd209ed753897f9292e267455b74c39b6616cc04` |
| Standalone one-pane HTML | [Current storyboard, same established Drive ID](https://drive.google.com/file/d/1kC2XkY9mYn0d0CW5t9iZU6Uzu-if48pe/view) | `c02352236763a47e38b4f364138e4bbac89497a6db2f0288542ac55de93eed05` |

Existing combined video duration remains 20.25 seconds. `ffmpeg -v error` decoded the new video without error; 6 EX01 × 0.75s, same remaining four exercise chapters. HTML contains one inline MP4 and all five raw card images, so it is self-contained. Google Drive file revisions preserve the previous E-overhead review.

## Unchanged gates

- **No native high-resolution still or real motion video generated here.** These are 480p still hard-cuts, not exercise motion.
- Chart 2 manifest still has `native_high_res_stills_allowed:false`, `video_generation_allowed:false` and `owner_video_approval:false`. Do not bypass the gate. Independently compare identity/form and authorize a separate gate revision before native still generation.
- The historical booklet says straight knees. Charles's slight knee unlock is an explicit contemporary demonstration adaptation; do not represent it as verbatim Orban instruction.
- Preserve original Mark v1.6 master identity image on every future paid generation. No previous-character or track assets.
