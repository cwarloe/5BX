# Clip check: is this raw clip worth editing?

Checks a raw white-background Mark clip from Grok or Flow **before** anyone trims, loops or edits it, and writes a one-page pass/warn/fail report. It replaces eyeballing every take for the basic problems.

```bash
python3 tools/clip_qa/clip_qa.py incoming/run_take3.mp4
python3 tools/clip_qa/clip_qa.py incoming/run_take3.mp4 --pose standing --view side
python3 tools/clip_qa/clip_qa.py incoming/*.mp4 --out qa_reports/
python3 -m unittest discover -s tools/clip_qa/tests
```

For each clip it writes `<name>.qa.md` (the page to read), `<name>.qa.json` and `<name>.qa.png` (a contact sheet; flagged frames have a red border). The exit code is 1 if anything FAILS, so it can gate a batch.

## What it checks

| Check | When | Fails or warns when | Why |
|---|---|---|---|
| Background | always | **FAIL:** a channel is under 235, or channels differ by more than 6 (tinted) | The cue cards and renders assume pure studio white; a lavender-gray test sheet showed against the white panels |
| Framing | always | **FAIL:** hair or feet touch the frame edge in any sampled frame. **WARN:** body touches a side edge | Same rule as `tools/video_finish`: hands may leave the frame, the head may not |
| Frame jumps | always | **FAIL:** a frame-to-frame change over 4x the clip's median | Catches cuts, glitches and teleports |
| Loop point | always | **WARN:** slight hitch at the best joint. **FAIL:** visible jump | Reuses `video_finish`'s loop finder and thresholds; prints the ready `loop` entry for its `config.json` |
| Outfit colours | always | **WARN:** tank or shorts colour more than 45 (RGB distance) from the v1.5G master | Catches the paler-shirt and gray-blue-shorts drift seen in the 2026-11-25 pilots |
| Heads tall | `--pose standing` | **WARN:** outside 6.6–7.4 | 7.5+ reads 15 or older (the v1.0 master); under 6.6 reads like a little kid |
| Belly line | `--view side` (Mark facing right) | **WARN:** belly more than 1.2% of body height past the chest line | v1.5G is 0.4%; the rev 1 paunch was 1.6% |

All thresholds are in [`config.json`](config.json), each with where it came from. Change values there, not in the code. Targets follow `claude/Mark_Target_Spec.md` in the 5BX Claude project and the v1.5G master (SHA-256 `e1bd9294…`).

## Reading the results honestly

- **Heads tall is pose-sensitive.** Use `--pose standing` for clips where he stands upright: start frames, toe touch, run. Running and stepping poses bend a knee, so they read about 5% short. Hair volume adds about ±0.3.
- **First real test (2026-11-28):** `05A_RUN_SOURCE_USER_VIDEO17_WHITE.mp4` (made from the v1.0 master) passed background, framing, jumps and outfit. The loop finder picked frames 80–171, the same cut already recorded in `video_finish/config.json`. It measured **about 5.9 heads tall**, so the video model drew Mark with a bigger head than his master (about 7.4). That is the kind of drift this check is for.
- **A pass is not approval.** It means the clip is worth a person's time. Form (the defining beat of each exercise) still needs a person, and Charles accepts final videos.

## How it works
Mark is any pixel that differs from the border's background colour by more than 28 in some channel. Gray shoes still count; the soft floor shadow doesn't. There's no segmentation model, so it runs in seconds. The hair is the largest dark-brown area (the black wristband is too small to win), and the chin is where the silhouette narrows to the neck.
