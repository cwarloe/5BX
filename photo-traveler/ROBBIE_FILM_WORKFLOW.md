# How the Robbie Chart 1 film was made (repeat this for Chart 2)

**Finished:** December 30, 2026 · **File:** `C1_FULL_Robbie_Chart1_TEST.mp4`, 14:03, 1280x720, 60 fps
**Owner decision:** accepted by Charles on December 30, 2026: "Fantastic. Good to go." He then asked for the hand fix and the matching title card, both added the same day. Not posted to YouTube yet, so the project stays v1.x under [VERSIONING.md](../VERSIONING.md).

Clip prompts: [ROBBIE_FLOW_PLAYBOOK.md](ROBBIE_FLOW_PLAYBOOK.md). Scripts, narration, music prompts and sound levels: [robbie_c1_full](../tools/video_finish/robbie_c1_full/README.md).

## Workflow, in order

1. **Reuse first.** List the approved stills and loops, then generate only what is missing.
2. **Make stills** in Google Flow, editing one good still into each pose so face, kit and gym match.
3. **Animate** in Flow with a start and an end image, one movement per clip, camera locked.
4. **Make each exercise loop.** The first and last frames must match closely enough to repeat unseen.
5. **Join clips on exact frames.** If two clips do not meet, generate a short transition between the real last frame and the real first frame.
6. **Fix motion, not pixels.** Time jumps against real gravity, and pin planted feet so they do not glide.
7. **Get exercise times** from `data/5bx-charts.json`, and round to whole repetitions.
8. **Write the narration** from the chart's own instructions. Use the 1959 film for structure and tone only; the wording is ours.
9. **Generate audio** in ElevenLabs: narration, opening theme, exercise music, run music, sound effects.
10. **Transcribe the narration** to check every word and get word times. Those times set the length of each demonstration and place key shots.
11. **Build the picture**, then the sound mix, then join them without re-encoding the picture.
12. **Check:** still frames across the whole film, sound level by section, and a transcript of the finished mix.
13. **Charles watches it** at full speed with sound and decides.

## Film structure (first cut; see the revised cut below)

| Part | Picture | Sound |
|---|---|---|
| Countdown, 8 s | First cut only: our own 8-to-3 film leader | Projector, one beep |
| Titles, 8.5 s | "Robbie in Chart One", then the YouTube thumbnail design in black and white | Brass fanfare |
| Opening, about 32 s | Black-and-white clips; he looks at the camera on "Say hello to Robbie" | Narration over theme |
| Each exercise | Card, black-and-white demonstration, cut to colour right after "begin!" | Instructions, then music and coach calls |
| End, 17 s | Tired finish, "Well done", "The End" | Closing line, last bars of the theme |

## Revised cut: the one to post (14:05, rendered December 30, 2026)

Charles approved the storyboard, then the film was rendered from it. The full render still needs his viewing. Do this for Chart 2: **storyboard first, render second.**
- **Start:** timing target 1.7 s, punched dots 0.3 s, then 3-2-1. Modeled on the 1959 film's own leader, drawn by us (`lead.py`).
- **Title card** for 8 seconds, matching the 8-second fanfare.
- **Opening clips** in workout order, then he looks at the camera, jogs, catches his breath and smiles, each on its matching line.
- **Exercise cards** say only "Chart 1" and the exercise name. No card says "Robbie"; the narrator introduces him.
- **Ending** follows the 1959 film: he looks pleased, the title card returns, "The End" appears over it, fade to black. The last 11 seconds leave room for YouTube end-screen links.
- "Chart 1", not "Chart One", on every card and the thumbnail.

Build order: `chart1.py full` (demonstrations and exercise loops), `board.py` (storyboard), `cut2.py` (final picture), `mix.py` (sound), then the join command in the script README.
Chapters: 0:00 titles, 0:13 meet Robbie, 0:44, 3:11, 4:29, 5:53, 7:16 exercises 1-5, 13:47 end.

## What worked

- **Black and white for teaching, colour for doing.** The cut tells the viewer when to start.
- **The narrator:** ElevenLabs "Andrew - Fifties Announcer", short friendly sentences. Every line was used from its first take.
- **Period sound with a plain job:** theme for the opening, light tune for exercises 1-4, big band building through the run.
- **Coach calls** at halfway, ten seconds left, rest, the ten jumps, back to the run and last round.
- **Footsteps placed from his actual foot landings**, kept quiet.
- **Original pixels.** The plain render beat the upscaled one, which looked waxy.
- **A standing start and a tired finish**, so he does not begin or end mid-stride.
- **Foot slide on the first jump only.** One slip looks real; the same slip every time looks like a loop.
- **A short picture-only preview** before the full build.

## Fix next time

### White flash by his face during the jumps
Charles saw it in the finished film and chose not to redo it.

**Likely cause:** the jump clip had him at a slightly different size, so he was cut out, scaled to 0.91 and placed on the run's gym. Near the top of a jump his head crosses the bright window, and scraps of the original clip's window came along with the cut-out: a bright sliver beside his jaw and thin lines above his hair, for a few frames. Clear examples are at 81.83 s and 82.88 s of `p2_round.mp4`; the jump section repeats, so the flash does too.

**Prevention, best first:**
1. Generate jumps from a start frame taken from the run clip, so size and background already match and no cut-out is needed.
2. Frame the shot with plain wall, not a window or lamp, behind his head at the **top** of the jump.
3. If a cut-out is unavoidable, enlarge the head area and look at **every** frame at each jump peak. Remove anything not attached to him, and trim the edge where it crosses the window.

Our check used stills several frames apart, so it missed this. Fast movement needs every frame checked.

### Doubled hand in the EX01 loop
Frames 103-106 of the toe-touching loop (about 1/6 second, once per 7-second repeat) show his raised hand twice, from a blended join between poses that did not match. **Fixed December 30, 2026** before posting: `handfix.py` cuts him out of the clean frames on each side (102 and 108), moves the arms between the two poses with matched points, and places him on the clean gym. **Prevention:** blend only near-identical poses; otherwise use a generated transition. Check every frame of a join, hands included, before repeating a loop.

### Smaller notes
- Exercises 2-4 reuse parts of one tune. Consider a second tune for Chart 2.
- 28 of the 146 run steps per round were placed by even spacing because the far foot was hard to track.
- Do not use automatic loudness (`loudnorm`) on the final mix; it flattened voice against music. Use the fixed level in the script README.
- The picture build should run alone. Other heavy work at the same time ran out of memory and stopped it.

## YouTube thumbnail

`thumb.py` makes it from the EX01 loop. "5BX" is the headline and "Chart One" the second line; "11-minute" goes only in the bottom strip (Charles: 5BX matters more than the 11 minutes). Keep the bottom-right corner clear for YouTube's time stamp. For Chart 2, change the chart name and pose.

## Posting to YouTube

Robbie looks like a real person, so answer **Yes** to the AI question in YouTube Studio during upload (Attributes > **AI use**; older screens call it **Altered content**). Say it in the description too.

## Cost

- **ElevenLabs:** about 5,700 credits for all narration, music and effects.
- **Google Flow:** the four EX05 clips were 9, 9, 15 and 15 credits; stills were free.

## Chart 2 setup

- **Stills and draft narration: [ROBBIE_CHART2_PREP.md](ROBBIE_CHART2_PREP.md)**
- Allow `elevenlabsusercontent.com` in claude.ai Settings > Capabilities (done December 30, 2026).
- Audio originals are in the ElevenLabs flow "Robbie Chart 1 - 5BX film audio".
- Keep the same narrator, countdown, card style and music family so the charts feel like one series.
- **Open question for Charles:** the generation preflight in `CLAUDE.md` is written for Mark v1.6. Robbie needs his own version or a recorded exception before new paid clips.
