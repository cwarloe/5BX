# Chart 1 · Mark v1.6 · current native-source flipbooks (November 30, 2026)

**Status: source/preview reconciliation PASS; visual motion continuity remains v1.x TEST.** All six movement tracks were rebuilt as 854×480 **still-frame** MP4 flipbooks from 18 distinct selected native high-resolution PNGs reused across 29 ordered slots. These are hard-cut QA animatics, **not generated motion**. The current sources and SHA-256 values are locked in [the machine-readable handoff](chart1_native_flipbooks_current_TEST.json) and checked against the [film storyboard](chart1-storyboard.html) and [pose traveler](chart1.html) with:

The [combined 26.1-second current native-source TEST reel](assets/mark-v16-review/chart1-six-native-current-480p-test.mp4) is embedded prominently on the storyboard and [backed up in Drive](https://drive.google.com/file/d/1Of9vIWONP79M37heM6Z555HNkc2dF1ph/view); the older 43.7-second low-resolution reel is preserved behind a historical disclosure. On November 30 EX01 was rebuilt for the improved knee-bent T02 source; on December 1 **all six native flipbooks and the combined reel were rebuilt again** to incorporate a revised EX04 midpoint. The combined reel concatenates the six exact per-exercise native flipbooks, not new or interpolated motion.

`node tools/verify_native_flipbook_handoff.js --csv-dir /path/to/rendered-csv-folder`

| Exercise | Fresh **native-source** 480p TEST | Per-frame source SHA-256 CSV | Remaining review |
| --- | --- | --- | --- |
| EX01 — toe touch | [MP4](https://drive.google.com/file/d/1HzQIryWjVrCXNS3iBTfT2WO4MqI4qtKo/view) | [CSV](https://drive.google.com/file/d/1mOXvbCz1QJfvjrvNwTBpeF2fJQ5I8Ibr/view) | T01/T03/T05 exact narrow-shoulder overhead frame; T02 is assistant-selected neutral-back bent-knee native retake; owner/motion QA pending |
| EX02 — partial sit-up | [MP4](https://drive.google.com/file/d/1KtpZyBbeJyTtxLG8T48monqoK8dQp8WN/view) | [CSV](https://drive.google.com/file/d/1SXzRSTvdD0ud98DIyYvt3OxIAT2ptSFn/view) | New native S02 small intermediate head curl; confirm relative lift and identity |
| EX03 — prone alternate leg raise | [MP4](https://drive.google.com/file/d/1lXGtgxNwnCe6QP0Oz-nnBV1faXPoVQrC/view) | [CSV](https://drive.google.com/file/d/1b48m4RXjEvqXdngB4715FfkMv4a0zQDH/view) | Preserve near-90° side camera; physical near/far leg and continuity QA |
| EX04 — kneeling push-up | [MP4](https://drive.google.com/file/d/18uQyA6xLpxNbXxL3cS_D8lV6fmwrSm-Y/view) | [CSV](https://drive.google.com/file/d/1aD-2QgoFRFi-lV_O7py8foPsDRSO_HqN/view) | **New higher K02 reused as exact K04**, deep K03 remains; check directional join |

## December 1 EX04 higher-midpoint full-card retake — current TEST

The prior K02/K04 looked almost as low as the true bottom K03. We retained the approved K01 (apparent shin-size variation comes from perspective and bent lower legs) and K03, then generated **two complete five-slot low-resolution cards** under independent PASS preflights, preserving the same Mark v1.6 boy and camera. [Card A](https://drive.google.com/file/d/1vmr4UGazxsDfb0IpL9PFDPM4nsLq-BJ4/view) and [Card B](https://drive.google.com/file/d/118_fqbPjA-NJd17wPu0VL-GGocZ95jiM/view) were compared; **Card B's higher K02** was selected and mixed into the [complete five-slot selection card](https://drive.google.com/file/d/1UT-g5EhpmmHlRM7WKHkQ6w2FGFKF__d2/view). The whole selection was inspected as a 480p still-frame sequence before high-resolution generation.

The newly generated independent **native high-resolution K02** is [Drive PNG](https://drive.google.com/file/d/17pn5Vym4T5QzoDyDxRykW205S3LyFwDB/view), 1774×887, SHA-256 `7a8c50d6312e9bbad8d5e91f1a6cc4d4e2ddf8b235d2a7235d4b1780748f9183`. EX04 order is **K01 → new K02 → unchanged deep K03 → the exact same new K02 → the exact same K01**. The former too-low K02 remains in [Archive — Older Stills](https://drive.google.com/drive/folders/1i6eNkFNNI3NhTAGqFCBWrP5dd8rxg3Qu) as a comparison only. The new K02 is assistant-selected TEST, not owner-approved motion.

After updating the [canonical manifest](chart1_v1x_native_video_inputs_TEST.json), all **six** 854×480 still-source MP4s, all **six** per-slot SHA CSVs, and the **combined** 26.1s MP4 were regenerated from pinned native sources and updated **in place** in Drive (13 preserved file IDs). New EX04 MP4 SHA-256 `8f6f4d89abb8e7f042ac0637e4895015c56fe6203072283056aaa56f5ca18707`; EX04 CSV SHA-256 `d6d6ebb93e51fc1d855eb483fdc58d1f65f1a62cb7a06d4f91735859c9ab898b`; combined reel SHA-256 `e3bc9fc50ea505c3027c78517dab4af8cbb9cfd0da388620d34613cc0151ab73`.

For a short current handoff, use [**00 USE THESE - Chart 1**](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx) with **one approved identity master + exactly 18 current high-res native stills**. Source files were moved with Drive IDs unchanged and given short `04_K02.png`-style names. QA records stay in [Workroom — Cards and QA](https://drive.google.com/drive/folders/1xnJWdN60DOLc3NtURuBVN3pIh5lC-9SN). Backgrounds are nearly white, not proven literal #FFFFFF; pure white is the target for new renders, and optional color normalization must create a separately verified derivative rather than silently altering pinned source hashes.
| EX05A — low run | [MP4](https://drive.google.com/file/d/1_8roLQ6SjX_zW55pbkl_fNrTBXqYb6VS/view) | [CSV](https://drive.google.com/file/d/1JKUsfrBWN5w_70w8jwReP1Hn6KLMUVNq/view) | R04 provisional reuse of R02; 75-step run → ten-hop scissor handoff |
| EX05B — small scissor hops | [MP4](https://drive.google.com/file/d/1u8IUbfF90azuVLqNvq_kF6XOxD21IuwW/view) | [CSV](https://drive.google.com/file/d/1NP5spZ7-NgrZLfka5sNmve1vHG2LxXcu/view) | C02 reused at C04 while direction reverses; return to run remains motion QA |

## November 30 EX01 T02 bent-knee/neutral-back three-card retake — current TEST

Charles requested **two or three more complete exercise cards**, with T02 knees visibly bent, fingertips closer to the floor, and back not rounded. We generated **three different complete five-phase low-resolution cards** against the approved Mark v1.6 identity master and right-side reference, with the earlier PASS-provenance Card C as pose-only template, each under its own fresh PASS preflight:

| Full five-pose low-res card | Full-card test | Decision |
| --- | --- | --- |
| [Card A](https://drive.google.com/file/d/1AkcmcU3CpM-2gI2vWg9cIapfkGDV2B_W/view) | [PASS receipt](https://drive.google.com/file/d/1NkHL3OxZvw-ll0Di8BevB8TM3mo5LdC-/view) | Good knee bend and flatter back, fingertips near floor |
| [Card B](https://drive.google.com/file/d/1oNt-IMWn_TZFKxpo0_YkYp3A_8EUQ_Xp/view) | [PASS receipt](https://drive.google.com/file/d/1s0eG0Rf9BhyMRv-g_5xvAnEHCUBI4JYV/view) | Fingers on floor, but more forced-looking reach |
| **[Card C](https://drive.google.com/file/d/1ERmxXT9uoEQIBVYDaWKdoBYY8uXVb1PT/view)** | [PASS receipt](https://drive.google.com/file/d/18YBvkBMRHhlu1nb0kPVx78M1AHvvqmnx/view) | **Chosen**: moderate knee flexion, hip hinge, neutral back, hands by shoes without insisting on floor contact |

The **whole C five-slot sequence** was viewed and rendered as a [4.5s low-res 480p flipbook](https://drive.google.com/file/d/1KNY4Sgua1Aj_16y-_FgX4XrWGh19q_m9/view) before high-resolution T02 work. The chronological preview uses T01→T02→exact T01→T04→exact T01. Two fresh **native** high-resolution T02 attempts used selected whole Card C with PASS provenance:

- [First new native attempt](https://drive.google.com/file/d/1NS3q5cqka6dFoL-ol9eHY5_9bY2tkThs/view) — **HOLD**, upper-arm length/proportions looked questionable; [PASS receipt](https://drive.google.com/file/d/1-StJuPfipIiYS4mtc7OhjP5Tajk4nuHp/view). It is *not* the current T02 source.
- **[Second native T02](https://drive.google.com/file/d/1LYQzfEohWip47CFuTWfYwY1INHoTNbwj/view)** — **assistant-selected active TEST**, a better knee bend and much flatter spine, with hands above/near shoelaces rather than forced contact; [PASS receipt](https://drive.google.com/file/d/1g1esAbdievJu90pXrWsbhM7ucjxFHQ2g/view). Native 1024×1536, SHA-256 `66e0f69590e2992a0920a759fa7f80fb7afb685f7c06a8cab4a41f6b1daae210`.

Only T02's **active native PNG ID and SHA** changed. T01/T03/T05 still reuse exact identical SHA `69310d6ccdbd2c7d144751789886cb0c79140aecc80b97383fc532222bfbaecc`; T04 still uses `49ae7b57d04f7022c05035447fe59854f1b7e6cf83ff3759943dec54ce4f7721`. The EX01 native 854×480 three-cycle flipbook (3.0 seconds, 15 ordered instances) and combined six-exercise native 854×480 test reel (26.1 seconds) were rebuilt from the source manifest; the active Drive MP4 and CSV objects were updated in place, preserving current links. The native MP4 SHA is `da80bd1f766fcbd226b6675425590c002a54cf0406dddedcd508fd6df6ee497f`; combined MP4 SHA is `1181878b93325a1f245584172dfbb448e0f33d382893ca5f60709eaf439f9d99`.

**This is a source selection by the assistant under Charles's explicit instruction, not Charles's new visual approval, finished exercise motion, or v2 release.** The previously Charles-selected relaxed-reach C is preserved below as historic selection/comparison.

## Historical EX01 T02 native high-resolution correction (earlier November 30)

The original high-res [T02 floor-touch render](https://drive.google.com/file/d/1DRNHOvGFENSdBFuJNj61lWk9vEYNq9jE/view) stretched Mark's apparent shoulder-to-finger length and used closer framing than the approved [five-panel Card C](https://drive.google.com/file/d/1NWA4RrzOFhjtmlzArGw_7PPGDkIUHn_P/view). The historical prompt incorrectly insisted that fingertips **must touch** the floor. Charles clarified the card's comfortable forward bend and natural-length arms were correct; touching the floor was not important.

Three additional native high-res TEST renders used the exact current Mark v1.6 identity master, 90° right-side anchor and intact raw Card C as pose-only provenance, each under its **own PASS preflight**:

| Candidate | Native PNG | PASS receipt | Decision |
| --- | --- | --- | --- |
| A — natural-reach first pass | [PNG](https://drive.google.com/file/d/1hqSImHmRMovmGH9pV1T-NUvImXiGMDJS/view) | [receipt](https://drive.google.com/file/d/1GqLKs9OLzrNnq2f1bw5QQzcMg1q0FXWY/view) | Retained comparison, not selected |
| B — closer card/fingertip reach | [PNG](https://drive.google.com/file/d/1xz1yYhRewwyHAxAkjYDbkekiQ0MzyIvD/view) | [receipt](https://drive.google.com/file/d/1h_d242j51TnikETLdgnd61sy-rLRpk17/view) | Hold: arms/deltoids still look too enlarged |
| **C — relaxed reach** | **[selected PNG](https://drive.google.com/file/d/1eOxq7vw00AKRnQCu7yP4pCsSPV4z-rX-/view)** | [receipt](https://drive.google.com/file/d/14XbQJ_Ej0SoxFRdmPEdQr6oyFfKQDUyy/view) | **Charles: “C is great”** · native phase source selected |

Previously owner-selected T02 C SHA-256 `46255af3102ca3a82c9fd86dcecd667d34ed2aa23edc177a8e21c179049cced7` (1024×1536) is **now a preserved historical comparison**, not the active source after the retake above. T01/T03/T05 all reuse the *same existing current v1.6 leaner-shoulder overhead-arm* native file, Drive ID `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH`, SHA-256 `69310d6ccdbd2c7d144751789886cb0c79140aecc80b97383fc532222bfbaecc`. T04 is unchanged. The former overly dramatic floor-touch native is archived as a diagnostic.

## EX02 S02 gap closed at native candidate stage

Before this pass the selected four-panel low-res card had S02, but the central high-res native folder contained S01/S04 and S03 **only**. The recovered older partial-situp files were not proof of an independent S02 current Mark v1.6 source. A new full native [S02 small-head-curl TEST](https://drive.google.com/file/d/1QHsRddcH8x6r12WJjuWPRJYXp6EmlugW/view) (1816×866; SHA-256 `af67bf0c11ad65f4f61f79bcc7aa384d7b31199a06cd81bf5d84f44b58871e56`) was generated with current master + approved flat/partial-lift side references, [plan](https://drive.google.com/file/d/1_AU8GNPWcBjsE6vqNV_xi-WcbD-C3Y0T/view) and [PASS receipt](https://drive.google.com/file/d/1ILbjRNDBumMplFe71scP7DTH7ZU8qlOX/view). It appears smaller than S03 while leaving legs straight and heels down; its frame-level QA remains TEST, not an owner acceptance of a finished video.

## Closeout rule and preserved evidence

The old low-resolution card-selection flipbooks are still useful historical motion-selection tests; **never call them the current native high-res-source flipbooks** after individual stills change. As the **last step** before completing the storyboard/traveler handoff, rebuild the affected native MP4s, inspect the resulting sequence, record source SHA evidence, run the checker and update all active links together. Return slots reuse identical native files. Distinct directional transitions (EX05A R04, EX05B C04) remain flagged for later motion-specific QA.

The **[one flat current high-res PNG folder](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx)** contains exactly 18 selected sources plus the approved v1.6 master. The [older source folder](https://drive.google.com/drive/folders/1i6eNkFNNI3NhTAGqFCBWrP5dd8rxg3Qu) holds old comparison stills only; [Workroom — Cards and QA](https://drive.google.com/drive/folders/1xnJWdN60DOLc3NtURuBVN3pIh5lC-9SN) retains plans/receipts, six MP4s and six source CSVs. All of this is project **v1.x TEST**. No Flow video, workout release or project v2 is claimed.
