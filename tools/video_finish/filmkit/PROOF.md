# Proof: the kit rebuilds the finished Chart 2 film exactly

December 31, 2026. Command: `python3 build_film.py chart2.json --out out1`

| Compared with the finished film | Result |
|---|---|
| Section timings, `c2a/pic.json` | Identical file, 54 entries |
| Picture, every decoded frame | 50,683 of 50,683 identical |
| `c2a/mix.wav` | Identical file, every sample |
| Finished sound track | 39,597 of 39,597 blocks identical |
| `C2_FULL_Robbie_Chart2_TEST.mp4` | **Identical file, byte for byte** |
| Thumbnail from `thumbnail.py` | 0 pixels different |

`C2_FULL...mp4` SHA-256 `6186b59c7e5e9b0b10e36503bea27c063709056050196b239b427a50424944e5`
`mix.wav` SHA-256 `23a288848be54f5edfc60ea51988610aa8edeb793cf119aa9b06b2ef882aafb5`

## Built three times

Build 2 ran from a separate folder holding only the kit's top-level scripts, `chart2.json` and the charts file, with the media folder named on the command line. Build 3 used the final version of the scripts. All 29 output files matched across all three builds.

- Time: 5 to 6 minutes on 2 processors.
- Memory, largest single process: picture 220 MB, sound 1.7 GB. Clips are read one frame at a time.
- The title section encoded on 1 processor matched the 2-processor version, because the encoder's thread count is now fixed.

## Not proven

- Every build ran on this one machine. Another version of ffmpeg, OpenCV or NumPy, or another type of processor, may change tiny details. Versions here: ffmpeg 6.1.1, OpenCV 5.0.0, NumPy 2.5.5, Pillow 13.0.0, Python 3.13.18.
- No other film has been built. Chart 3 settings were only run through `--check`, using Chart 2's clips.
- The countdown clip `aud/h_leader.mp4` is reused, not redrawn.
- The tests cover settings, timings, chapters and cues. They do not look at pictures or listen to sound.

## A fault in the finished film, kept so the match is exact

At about 5:56 the push-up demonstration jumps: his elbows go from bent to straight in one frame, 0.4 seconds before the colour section starts. The demonstration lasts 309 film frames but the settings repeat after 300. Setting `demo_repeat_frames` to 400 stops the repeat; that change has not been rendered.

## Repeat it

    python3 build_film.py chart2.json --out again
    python3 compare.py again/C2_FULL_Robbie_Chart2_TEST.mp4 /home/claude/w/C2_FULL_Robbie_Chart2_TEST.mp4
    cmp again/mix.wav /home/claude/w/c2a/mix.wav
    cmp again/pic.json /home/claude/w/c2a/pic.json

`inputs.sha256` lists the exact media files used (run `sha256sum -c ../inputs.sha256` inside `media`).

## Corrected film, built later the same evening

`chart2_corrected.json` removes the push-up demonstration jump at 5:56 and the last "And back to the run!" before "And rest." Compared with the accepted film: 31 of 50,683 frames differ (5:56.0 to 5:56.5), sound differs only from 13:39.3 to 13:43.4, timings are identical. Waiting for Charles to choose it over the accepted version.
