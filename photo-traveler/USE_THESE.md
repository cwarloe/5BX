# Chart 1 · current files to use (v1.x TEST)

**Start here:** [00 USE THESE - Chart 1, Google Drive](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx).

The folder is intentionally flat. It contains one approved `00_MARK_MASTER.png` plus the **18 distinct current native high-resolution PNGs** listed below. A phase used more than once in a sequence must use the **same file**, not a new lookalike. The [source manifest](chart1_v1x_native_video_inputs_TEST.json) controls exact file IDs, SHA-256 hashes and all 29 chronological uses.

| Exercise | Distinct source files | Chronological use |
| --- | --- | --- |
| 01 Toe touch | `01_T01.png`, `01_T02.png`, `01_T04.png` | T01 → T02 → T01 → T04 → T01 |
| 02 Partial sit-up | `02_S01.png`, `02_S02.png`, `02_S03.png` | S01 → S02 → S03 → S02 → S01 |
| 03 Alternate leg raise | `03_L01.png`, `03_L02.png`, `03_L04.png` | L01 → L02 → L01 → L04 → L01 |
| 04 Kneeling push-up | `04_K01.png`, `04_K02.png`, `04_K03.png` | K01 → **K02 higher midpoint** → **K03 bottom** → exact K02 → exact K01 |
| 05A Run in place | `05A_R01.png`, `05A_R02.png`, `05A_R03.png` | See source manifest for 5 slots |
| 05B Scissor hops | `05B_C01.png`, `05B_C02.png`, `05B_C03.png` | See source manifest for 5 slots |

**Preview and review:** [Hosted storyboard](https://cwarloe.github.io/5BX/photo-traveler/chart1-storyboard.html#v16-native-sequence) · [Current six-exercise 480p still-frame reel](https://drive.google.com/file/d/1Of9vIWONP79M37heM6Z555HNkc2dF1ph/view) · [Chart 1 workroom — cards, plans and QA](https://drive.google.com/drive/folders/1xnJWdN60DOLc3NtURuBVN3pIh5lC-9SN) · [Archive — older high-res still candidates](https://drive.google.com/drive/folders/1i6eNkFNNI3NhTAGqFCBWrP5dd8rxg3Qu).

K01 was intentionally retained: its bent lower legs recede under a fixed camera and can appear smaller without indicating an actor change. The former K02 was too deep; the current K02/K04 is a newly generated, higher midpoint. Low-resolution multi-pose cards and native flipbooks are QA tools, **not finished motion video**. Current motion work for Chart 1 is in [RECIPE_keyframe_loop.md](RECIPE_keyframe_loop.md): working GenerateVideo recipes for EX01, EX02 v2, EX03 v9b and EX04, and solved Grok Imagine loops for EX05A and EX05B. The EX01 loop **Needs work**: the feet slide, to be cleaned in the repo loop script. The Chart 1 storyboard plays these six loops as animated WebP previews so they work on a phone in HTML Preview and on GitHub Pages; the source MP4s stay in `assets/mark-v16-latest/`. For EX02 video, use `02_S03_v2_higher_lift.png` in place of packet `02_S03.png`. That loop **Needs work**: the shadow moves during the rep, to be fixed later by locking or compositing a constant shadow. For EX04 video, use `04_K02_v2_matched.png` and `04_K03_v2_matched.png` in place of the unmatched packet files. That loop **Needs work**: a zoom or scale wobble where the floor appears to move under him, to be fixed in post with a scale lock. Web-sized copies of those fixed stills and their before-and-after views are in [assets/mark-v16-latest/](assets/mark-v16-latest/). Web-sized preview loops of each are in [assets/mark-v16-latest/](assets/mark-v16-latest/). The draft transition stills (RUN_LOOP_START, SCISSOR_START, AIR) are in the [EX05 transitions kit](https://drive.google.com/drive/folders/1LlF4eCamDOHVRTNFAlxYvSxY_4GFO0pL). Transitions are next, still draft. All of Chart 1 remains **v1.x TEST** until Charles accepts the assembled session.

Naming preference (advisory): short chart/exercise/phase names, one easy-to-find current folder, and recognizable archives. Avoid date-based folder trees and tiny one- or two-file subfolders unless they have a real operational purpose; use Drive's timestamps for chronology. The [AGENTS.md](../AGENTS.md) rule is guidance, not a gate.
