# Chart 1 · Mark v1.6 · current native-source flipbooks (November 30, 2026)

**Status: source/preview reconciliation PASS; visual motion continuity remains v1.x TEST.** All six movement tracks were rebuilt as 854×480 **still-frame** MP4 flipbooks from 18 distinct selected native high-resolution PNGs reused across 29 ordered slots. These are hard-cut QA animatics, **not generated motion**. The current sources and SHA-256 values are locked in [the machine-readable handoff](chart1_native_flipbooks_current_TEST.json) and checked against the [film storyboard](chart1-storyboard.html) and [pose traveler](chart1.html) with:

The [combined 26.1-second current native-source TEST reel](assets/mark-v16-review/chart1-six-native-current-480p-test.mp4) is embedded prominently on the storyboard and [backed up in Drive](https://drive.google.com/file/d/1Of9vIWONP79M37heM6Z555HNkc2dF1ph/view); the older 43.7-second low-resolution reel is preserved behind a historical disclosure. The combined reel is a concatenation of the exact six new per-exercise native flipbooks, not new or interpolated motion.

`node tools/verify_native_flipbook_handoff.js --csv-dir /path/to/rendered-csv-folder`

| Exercise | Fresh **native-source** 480p TEST | Per-frame source SHA-256 CSV | Remaining review |
| --- | --- | --- | --- |
| EX01 — toe touch | [MP4](https://drive.google.com/file/d/1HzQIryWjVrCXNS3iBTfT2WO4MqI4qtKo/view) | [CSV](https://drive.google.com/file/d/1mOXvbCz1QJfvjrvNwTBpeF2fJQ5I8Ibr/view) | T01/T03/T05 exact narrow-shoulder overhead frame; owner selected T02 C; review movement/scale |
| EX02 — partial sit-up | [MP4](https://drive.google.com/file/d/1KtpZyBbeJyTtxLG8T48monqoK8dQp8WN/view) | [CSV](https://drive.google.com/file/d/1SXzRSTvdD0ud98DIyYvt3OxIAT2ptSFn/view) | New native S02 small intermediate head curl; confirm relative lift and identity |
| EX03 — prone alternate leg raise | [MP4](https://drive.google.com/file/d/1lXGtgxNwnCe6QP0Oz-nnBV1faXPoVQrC/view) | [CSV](https://drive.google.com/file/d/1b48m4RXjEvqXdngB4715FfkMv4a0zQDH/view) | Preserve near-90° side camera; physical near/far leg and continuity QA |
| EX04 — kneeling push-up | [MP4](https://drive.google.com/file/d/18uQyA6xLpxNbXxL3cS_D8lV6fmwrSm-Y/view) | [CSV](https://drive.google.com/file/d/1aD-2QgoFRFi-lV_O7py8foPsDRSO_HqN/view) | Distinct deep K03, K02 reused for ascent K04; check scale and directional join |
| EX05A — low run | [MP4](https://drive.google.com/file/d/1_8roLQ6SjX_zW55pbkl_fNrTBXqYb6VS/view) | [CSV](https://drive.google.com/file/d/1JKUsfrBWN5w_70w8jwReP1Hn6KLMUVNq/view) | R04 provisional reuse of R02; 75-step run → ten-hop scissor handoff |
| EX05B — small scissor hops | [MP4](https://drive.google.com/file/d/1u8IUbfF90azuVLqNvq_kF6XOxD21IuwW/view) | [CSV](https://drive.google.com/file/d/1NP5spZ7-NgrZLfka5sNmve1vHG2LxXcu/view) | C02 reused at C04 while direction reverses; return to run remains motion QA |

## EX01 T02 native high-resolution correction

The original high-res [T02 floor-touch render](https://drive.google.com/file/d/1DRNHOvGFENSdBFuJNj61lWk9vEYNq9jE/view) stretched Mark's apparent shoulder-to-finger length and used closer framing than the approved [five-panel Card C](https://drive.google.com/file/d/1NWA4RrzOFhjtmlzArGw_7PPGDkIUHn_P/view). The historical prompt incorrectly insisted that fingertips **must touch** the floor. Charles clarified the card's comfortable forward bend and natural-length arms were correct; touching the floor was not important.

Three additional native high-res TEST renders used the exact current Mark v1.6 identity master, 90° right-side anchor and intact raw Card C as pose-only provenance, each under its **own PASS preflight**:

| Candidate | Native PNG | PASS receipt | Decision |
| --- | --- | --- | --- |
| A — natural-reach first pass | [PNG](https://drive.google.com/file/d/1hqSImHmRMovmGH9pV1T-NUvImXiGMDJS/view) | [receipt](https://drive.google.com/file/d/1GqLKs9OLzrNnq2f1bw5QQzcMg1q0FXWY/view) | Retained comparison, not selected |
| B — closer card/fingertip reach | [PNG](https://drive.google.com/file/d/1xz1yYhRewwyHAxAkjYDbkekiQ0MzyIvD/view) | [receipt](https://drive.google.com/file/d/1h_d242j51TnikETLdgnd61sy-rLRpk17/view) | Hold: arms/deltoids still look too enlarged |
| **C — relaxed reach** | **[selected PNG](https://drive.google.com/file/d/1eOxq7vw00AKRnQCu7yP4pCsSPV4z-rX-/view)** | [receipt](https://drive.google.com/file/d/14XbQJ_Ej0SoxFRdmPEdQr6oyFfKQDUyy/view) | **Charles: “C is great”** · native phase source selected |

Selected T02 C SHA-256 `46255af3102ca3a82c9fd86dcecd667d34ed2aa23edc177a8e21c179049cced7` (1024×1536). T01/T03/T05 all reuse the *same existing current v1.6 leaner-shoulder overhead-arm* native file, Drive ID `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH`, SHA-256 `69310d6ccdbd2c7d144751789886cb0c79140aecc80b97383fc532222bfbaecc`. T04 is unchanged. The former overly dramatic floor-touch native is archived as a diagnostic, not the current T02 selection.

## EX02 S02 gap closed at native candidate stage

Before this pass the selected four-panel low-res card had S02, but the central high-res native folder contained S01/S04 and S03 **only**. The recovered older partial-situp files were not proof of an independent S02 current Mark v1.6 source. A new full native [S02 small-head-curl TEST](https://drive.google.com/file/d/1QHsRddcH8x6r12WJjuWPRJYXp6EmlugW/view) (1816×866; SHA-256 `af67bf0c11ad65f4f61f79bcc7aa384d7b31199a06cd81bf5d84f44b58871e56`) was generated with current master + approved flat/partial-lift side references, [plan](https://drive.google.com/file/d/1_AU8GNPWcBjsE6vqNV_xi-WcbD-C3Y0T/view) and [PASS receipt](https://drive.google.com/file/d/1ILbjRNDBumMplFe71scP7DTH7ZU8qlOX/view). It appears smaller than S03 while leaving legs straight and heels down; its frame-level QA remains TEST, not an owner acceptance of a finished video.

## Closeout rule and preserved evidence

The old low-resolution card-selection flipbooks are still useful historical motion-selection tests; **never call them the current native high-res-source flipbooks** after individual stills change. As the **last step** before completing the storyboard/traveler handoff, rebuild the affected native MP4s, inspect the resulting sequence, record source SHA evidence, run the checker and update all active links together. Return slots reuse identical native files. Distinct directional transitions (EX05A R04, EX05B C04) remain flagged for later motion-specific QA.

The [single high-res PNG folder](https://drive.google.com/drive/folders/1i6eNkFNNI3NhTAGqFCBWrP5dd8rxg3Qu) contains the selected 18 unique sources plus preserved TEST/HOLD comparisons. The [review folder](https://drive.google.com/drive/folders/1xnJWdN60DOLc3NtURuBVN3pIh5lC-9SN) retains new plans/receipts, six MP4s and six source CSVs. All of this is project **v1.x TEST**. No Flow video, workout release or project v2 is claimed.
