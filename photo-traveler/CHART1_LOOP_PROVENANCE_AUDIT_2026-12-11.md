# Chart 1 — Edited loop provenance audit (2026-12-11)

**Scope:** the six `C1_EX...LOOP...Mark1.6_TEST.mp4` outputs in the current Traveler, not all historical motion tests. **Drive holds the actual media.** This is an evidence-and-gaps ledger, not a claim of source-byte verification or finished-video approval.

## Evidence types and limits

- **Output file ID and name:** established by Drive folder listing and the Dec 10 [rename ledger](CHART1_DRIVE_RENAME_LEDGER_2026-12-10.md).
- **Edit recipe:** the Drive [loop_report.json](https://drive.google.com/file/d/1IVGYbV1XcCSvBoXE1QghNu4PAEco2sMI/view) records internal source labels, selected zero-based frame-window endpoints, and seam metrics. It **does not give the full source MP4 Drive ID, hash, editor invocation, or parent-child proof**. Seam scores measure cut continuity, not anatomy or identity.
- **Original-generation recipes:** the Drive [keyframe loop recipe](https://drive.google.com/file/d/1PUxBkM8nNnBYLc73qtrZ5Fj8ZBM8sH_2/view) documents precise still→prepared-keyframe→Grok-input relationships for 5A and 5B, plus earlier generation approaches. This verifies a *documented generation recipe*; it does not establish the parent of the edited loop without matching source IDs/hashes.
- **Legacy pipeline:** [tools/video_finish/config.json](../tools/video_finish/config.json) records six earlier source Drive IDs and video finish windows. These should **not** be blindly assigned as the parents of the *current* Dec 10 edited loops: they are a different workstream and source-window set.

## Current edited loop assets

| Track | Current edited output Drive ID | Loop-report source label / frames [start,end] / cycles | Still links in current Traveler | Provenance conclusion |
|---|---|---|---|---|
| EX01 toe touch | `1rPxOj7pLFvDJVG6MGswWu1s04Iutetp-` | `ex01_clean` / 41–140 / 4 repeats | P01, P02, P04 | **PARTIAL:** editing window recorded; raw source file ID and individual still→video relationship not proven. Separate selected review loop `1Io73JlJrZdarBiihRR-pFCKqClBu7Z_Z` is displayed in Traveler; it is *not automatically the same file as this edited-loop output*. |
| EX02 partial sit-up | `1qyQGF-dhjmC8HSiJvF1INuYUCbHtlbCj` | `ex02_trim` / 5–71 / 6 repeats | P01, P02, P03 | **PARTIAL:** frame-window recipe, no raw source MP4 ID verified. Separate selected review loop `13ojqavZZeAEzM5hx_8aHmcre71Gq2weA` is displayed in Traveler. |
| EX03 alternate leg raise | `1pnmzpdF76ne7PaF7pejM2BTfBXGR292k` | `ex03_join` / 0–384 / 2 repeats | P01, P02, P03 | **PARTIAL / HOLD:** frame window exists but no source-file ID/hashes for `ex03_join` in the report. Viewer reports rear leg lifted twice and wristband disappears on changeover. Earlier, separately recorded Flow leg raise source: `1qsoEJseKk2mBahA_vHEKKGNfc8-HLjBd` with 3-cycle derivative `1FA0bYUeQvd37W9o1Q3zDoZpPgAhP4DE7` ([QA record](https://drive.google.com/file/d/1QFw9JGOE6WQmsn4q8qBRkZx7KMnCopok/view)); **do not equate that older derivative with this current edited file without matching hashes**. |
| EX04 knee push-up | `1CEwpp42APSzbH0f5sUvkzwBJFn6HO8gB` | `ex04_trim` / 49–142 / 4 repeats | P01, P02, P03 | **PARTIAL:** source window exists; seam reported a slight hitch. The Traveler displays a *different* selected 60s review loop `12o31M75e2jHs2z3IIjVgUykwtSU5vWtU`; do not conflate. |
| EX05A run | `1YsdCulYEC6E9UWfdDii3xc6AXjRbuMu0` | `ex05a_trim` / 118–145 / 14 repeats | P01, P02, P03 | **RECIPE VERIFIED; OUTPUT PARENT UNVERIFIED:** Grok prep stills `1p0Jl52RAvNlRJPM-muh-I3tpvKQ-nV7f`, `10fH_B9qZCDOSjb1sQzZ5trW-JrwdnHN9`, `1uLOwhDPboU8w3l35IrpdqMAaStQn6WPv` derive from the displayed P01/P02/P03 IDs (documented in recipe). Need the precise Grok output ID and hash to assert edited-loop parentage. |
| EX05B small scissor hops | `16z1or13D6EFBC4HkoPRoOfiiG48X0biK` | `ex05b_trim` / 104–149 / 8 repeats | P01, P02 | **RECIPE VERIFIED; OUTPUT PARENT UNVERIFIED:** Grok input keyframes `1pfLQRBnGHZsnkcvrXM7rq9hvqHodM2ml`, `1lroqKD7mbL3F27q9cKs6zlkA6x46O6v5` (additional airborne pose **not shown** in current two-pose shortlist), `1wTMby2EqmCLISF91XuQqkA0vLyV6Ts6S`. Original Grok win `1V-ntbmVaVNCS1oZzT_OpXpnHoxSZhEi7`; need byte/parent matching to edited output before labeling its derivative verified. |

**Important Traveler nuance:** EX01, EX02, and EX04 display selected review loops in the current top panel, while the edit report covers *other* current edited-loop files. This is not an error in the user's existing assets; it is why names and timing alone cannot establish lineage.

## Required reconciliation — before setting a source link to VERIFIED

1. For each current output, record raw parent MP4 ID/URL and SHA-256; record whether `ex01_clean`, `ex02_trim`, `ex03_join`, `ex04_trim`, `ex05a_trim`, `ex05b_trim` are raw source files or already edited intermediates.
2. Recover edit code/command, frame ranges, output hash, transitions and any enhancement step. Confirm `loop_report.json` describes **the exact output object**, not just a same-named local predecessor.
3. Only mark a still as **USED IN GENERATION** when the provider/job or prepared-input recipe explicitly ties its Drive ID (or verified hash) to that exact video source. Otherwise keep **DISPLAYED POSE REFERENCE**.
4. Fix EX03 with consistent near/far leg order and visible wristband on the same physical wrist, then normal-speed visual QA and a full 5A/5B join QA. No new paid generation/publishing implied.

**Status:** audit completed to evidence available on Dec 11; no reclassification of TEST, no video replacement or media deletion.
