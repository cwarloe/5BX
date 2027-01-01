# Film kit: build a follow-along workout film from one settings file

One command turns finished exercise clips, narration and music into the whole film. The same files and settings always give the same film. Nothing in the assembly is left to guesswork.

It has been proven on Robbie Chart 2 only: it rebuilds that film exactly ([PROOF.md](PROOF.md)).

## Make the next film

1. **Copy `chart2.json`** to `chart3.json`. Change `chart`, `output` and the "CHART 2" wording (`cards`, `chapters`, `thumbnail`).
2. **Put the media in a `media` folder** beside the settings file: exercise clips, narration, music, sounds. Clips must be 1280x720 at 24 or 60 frames a second, already approved and already cleaned at the joins (see `CLIP_JOINING_PLAYBOOK.md`).
3. **Point each exercise at its clip and narration** and choose its title-card picture (`card_frame`).
4. **Find the narration times.** `python3 helpers/transcribe.py words.json media/aud3/*.mp3` prints when each word is said. Use it for `clips_until` and for cutting the coach calls. Listen to check.
5. **If you want facial flush,** make the cheek tracking with the repo's `head23.py` (floor exercises) or `head5.py` (standing), then look at it. Otherwise leave `flush` out.
6. **Make the thumbnail,** which is also the title card: `python3 thumbnail.py chart3.json media/thumb3.png`, then name it in `title.image`.
7. **Check first, in seconds:** `python3 build_film.py chart3.json --check`. It prints every start time and the YouTube chapters, or says exactly what is wrong.
8. **Build:** `python3 build_film.py chart3.json --out out3`. Chart 2 took about 6 minutes and up to 1.7 GB of memory. The folder gets the film, `chapters.txt`, `mix.wav` and `pic.json` (timings).
9. **Changed only the sound?** Run `--only sound`, then `--only join`. The picture is left alone.
10. **Watch the whole film** at full speed with sound. Charles decides if it is finished.

The kit must sit in the 5BX repo, or below a folder holding `data/5bx-charts.json`. It needs ffmpeg, the Gillius ADF fonts, and the Python packages `opencv-python-headless`, `numpy`, `pillow`. The thumbnail also needs `rembg`; transcribing needs `faster-whisper`; `count.py` needs `scipy`.

Quick tests, no media needed: `python3 tests/test_kit.py` or `python3 -m pytest tests`. To compare two films picture by picture: `python3 compare.py a.mp4 b.mp4`.

## Who decides what

| Scripts decide this | A person or AI decides this |
|---|---|
| Exercise times and names (read from `data/5bx-charts.json`) | Which clips are good enough to use |
| How many times a loop repeats; how many running rounds | The narration words, voice and music |
| Length of each demonstration (from the narration) | Which picture goes on each card |
| Every start time and the YouTube chapter times | Where a coach call is cut out of its recording |
| Old-film scratches, cards, fades, ending | How flushed he gets, and whether the cheek tracking looks right |
| Sound levels, music dips, footsteps, final loudness | The level numbers themselves, if they need to change |
| Stopping when a file, setting or length is wrong | Whether the finished film is accepted and posted |

## What each setting means

**Times are in seconds. Loudness is in decibels: closer to 0 is louder.** A misspelt, missing or extra setting stops the build and is named. Exercise times cannot be typed here on purpose.

| Setting | Meaning |
|---|---|
| `chart`, `output` | Chart number; name of the finished file |
| `leader` | The countdown clip |
| `title` | Title picture, how long it shows, how much to darken it |
| `opening.voice`, `voice_delay`, `after_voice` | Welcome narration, pause before it, pause after it |
| `opening.clips`, `clips_until` | Short clips shared evenly until this moment **in the narration** (Chart 2: just before "Robbie's ready"). `start` is a frame number, or seconds for the run |
| `opening.then` | Shots after that, in order. `frames` counts film frames, 24 a second. The last picture is held, and the ending uses it too |
| `cards` | Top line, seconds on screen, pause before the narrator speaks, pause after he finishes |
| `ending` | Closing narration, how long the film runs after it, and how long before its end the title card returns |
| `chapters` | Names of the first, second and last YouTube chapters |
| `thumbnail` | Main picture, faint pictures behind, sideways `shift` in pixels, the wording |

**Each exercise**

| Setting | Meaning |
|---|---|
| `kind` | `loop`: one clip repeated to fill the time. `take`: one clip already the full length. `run`: intro, rounds, finish; must be last |
| `clip`, `voice` | The clip and its narration |
| `card_name` | Only if the chart's own name is too long or you want another |
| `card_frame` / `card_second` | Picture behind the title card: film frame (24 a second), or seconds for the run |
| `demo_start_frame` | Where the black-and-white demonstration starts |
| `demo_repeat_frames` | For a `take`: the demonstration uses this many film frames, then starts again. **Make it longer than the demonstration**, or end it on a matching pose |
| `flush.track`, `start`, `end`, `patch` | Cheek tracking file; redness at start and end (0 none, 1 strong); size of the patch in pixels |
| `flush.finish_end`, `shift` | Run only: redness at the very end; small move from the tracked point to the cheek |
| `intro`, `round`, `finish` | The run's three clips |
| `jump_start`, `jump_end`, `landings_per_jump` | When the jumps happen inside one round; foot landings heard per jump (0 if his feet stay down, as in Chart 3's half knee bends) |
| `demo` | The run's demonstration: where running starts, the share of time it gets, seconds shown before the jumps |

**Sound**

| Setting | Meaning |
|---|---|
| `voice_db` | Loudness of the narrator |
| `calls.clips` | Start and end of each coach call inside one recording |
| `calls.each_exercise`, `each_round`, `once` | `[call, moment, seconds after it]`; minus means before. Moments: `start`, `middle`, `end`, `jump_start`, `jump_end`. `once` needs the full name, such as `round3.start` or `fin.start` |
| `music` | One line per piece: file, loudness, `from` and `to` moments, `offset` (where in the tune to start), `fade` in and out. `ends_at`: play the whole tune so it finishes then. `last_part`: use the end of the tune. `name`: lets another line refer to its start |
| `ducking` | How far music drops under the voice, how loud counts as voice, how long it stays down, how fast it moves |
| `projector`, `room` | Projector sound under the old film; quiet gym under the colour |
| `beep` | The countdown beep |
| `steps` | Footstep recording, where each step is in it, the landing times file, loudness, and a fixed `seed` so the small variations repeat exactly |
| `mix_gain`, `join_filter` | Level of `mix.wav`; final loudness setting for the finished file. Do not use `loudnorm` |

## Files

`build_film.py` picture and final join · `sound.py` sound · `timing.py` all the arithmetic · `settings.py` checks · `look.py` old-film look, lettering, flush, video writer · `thumbnail.py` · `compare.py` · `tests/`

`helpers/` holds scripts the repo was missing:

| File | Needed by | Checked against the original result |
|---|---|---|
| `matte_fn.py` | `thumb.py`, `thumb2.py`, `look2.py`, this kit's thumbnail | Same |
| `matte.py` | `assemble_round.py` (`hopA.npy`) | Same |
| `ends.py` | `assemble_round.py`, `finish_clip.py` (`ends/*.png`) | Same |
| `hd0.py` | `handfix.py` (`aud/a102.npy`, `aud/a108.npy`) | Same |
| `transcribe.py` | `mix.py`, `mix2.py` (`asr.json`) | Same on the two files tried |
| `cheek23.py` | `chart2.py` (`cheek23.pkl`). This step was never saved as a script; worked out from the two data files | Same to 14 decimal places |
| `count.py`, `retime.py` | Nothing imports them: stand-alone tools that were missing | Same |

Missing pieces **not** recreated:

- `plain.py` and `round2.py` open `ex5f.py`, `intro3.py` and `fin3.py`. The repo has these as `assemble_round.py`, `intro_edit.py` and `finish_clip.py`, so those names need changing.
- `intro.py` needs `round6.mp4`. No script that makes it was found.
- `chart2.py` and `board2.py` import `board.py` and `lead.py` from the Chart 1 folder; `ex1v5.py`, `ex4v6.py`, `head23.py` and several Chart 1 scripts import `steady_join.py` or `gemini_loop.py` from the folder above. They run only when copied into one folder. This kit needs none of them.

## Still specific to Chart 2

- The countdown clip, screen positions, card lettering and "THE END" timing are fixed in the code, so films look like one series.
- The steps file keeps its old part names (`p_intro`, `p2_round`, `p_fin`), listed under `steps.parts`.
- `count.py` and `ends.py` have positions and frame numbers from Robbie's Chart 1 run.
- Making loops, cleaning joins and tracking cheeks are separate jobs, done before this kit.
- The charts file must use the 5BX layout. Another workout needs its own file in that layout (`--check` reads exercise times, names and jumps from it).
