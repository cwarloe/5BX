# Robbie 1961: Flow playbook (start here for Chart 2)

**Updated:** 2026-12-30 · **Status:** Charles accepted the finished Chart 1 film on December 30, 2026 ("Fantastic. Good to go."). Not yet published.
This page covers the clip prompts for EX05 (75 counts, then 10 jumps) and the EX03 loop.
**For the whole process, from stills to finished film with sound, see [ROBBIE_FILM_WORKFLOW.md](ROBBIE_FILM_WORKFLOW.md).**

## The short version

1. **Make 2K stills in Flow first** (Nano Banana 3, 0 credits). Edit one good still into each pose so the face, kit and gym match.
2. **Animate in Flow with a start AND an end frame** (Video > Frames, Omni 1.2 Flash, 720p, x1). Turn the Flow Agent off to see the slots.
3. **Pin joins to exact frames.** Use the real last frame of one clip and the real first frame of the next.
4. **Describe poses and movement in plain words.** Never the booklet's exercise names.
5. **Ask for texture:** skin, hair, fabric, sweat. The sharpest clip was the one prompt that did.
6. **Say "normal real-life speed"** for jumps, then measure the fall and retime if needed.
7. **Then stop.** Keep the original pixels. No AI upscaling and no painted-on sweat: Charles rejected that version as waxy.

## Prompts that worked (verbatim)

All in Google Flow, project "Robbie 1961 5BX", December 30, 2026. Every one was accepted from its first take.

### Run to jumps: 3 s, 9 credits
Start: mid-run frame, his left knee up. End: jump landing, one foot in front and one behind.
> The boy is jogging lightly in place at a steady, easy pace. He takes two more small jogging steps on the same spot, his feet come together under him, then he makes one small low hop and lands softly with one foot a little in front and the other a little behind, knees slightly bent, exactly as in the end image. The movement is continuous, with no pause and no standing still. His arms stay bent and relaxed and swing naturally, close to his body. He stays on the same spot on the floor and stays the same size. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

### Jumps to run: 3 s, 9 credits
Start: the same jump landing. End: mid-run frame.
> The boy has just landed softly from a small hop, one foot a little in front and the other a little behind, knees slightly bent. He springs up lightly, brings his feet together under him, and goes straight into an easy jog in place on the same spot, lifting one foot and then the other a few inches off the floor at a steady, relaxed pace, ending exactly as in the end image. The movement is continuous, with no pause and no standing still. His arms stay bent and relaxed and swing naturally, close to his body. He stays on the same spot on the floor and stays the same size. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

### Still, looking at the camera: image edit, 0 credits
Source: a standing frame saved from an existing clip (hover the video, **Save frame**).
> Change only where he is looking. Turn his head a little so he looks straight into the camera, making eye contact, with a calm, ready expression and a hint of a smile, mouth closed, as if he is waiting for the timer to start. He is still standing relaxed with his arms down at his sides. Keep his face, hair, body, height, position in the frame, both feet, white T-shirt with navy collar and navy sleeve trim, navy shorts, white socks and navy high-top sneakers exactly the same. Keep the gym, the mat, the lighting and the camera framing exactly the same.

### Waiting, then looks away: 5 s, 15 credits
Start: looking at the camera. End: looking slightly away.
> The boy stands relaxed in the gym with his arms down at his sides, looking straight into the camera, calm and ready, waiting for the timer to start. For the first three seconds he only breathes gently, blinks once and shifts his weight very slightly, still looking at the camera. Then he smoothly turns his head and eyes a little to his left, away from the camera, his face settling into a focused look, exactly as in the end image. His mouth stays closed and he does not speak. Both feet stay planted on the same spot and he does not step, jog or raise his arms. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**Partly worked.** He glanced toward screen left first, then turned the right way. The glance was cut out in editing.
Next time write "toward the right side of the picture" instead of "his left".

### Still, tired after the workout: image edit, 0 credits
> Show the same boy right after he has finished a hard workout, tired but proud. He is still standing on the same spot, both feet in the same place, with both hands resting on his hips, shoulders a little slumped, catching his breath with his mouth slightly open and a small tired smile, looking toward the camera. His cheeks are flushed pink, his forehead has a light sheen of sweat, the front of his hair is a little damp and messy, and his T-shirt is slightly rumpled with a faint damp patch just below the collar. Keep his face, height, build, white T-shirt with navy collar and navy sleeve trim, navy shorts, white socks and navy high-top sneakers the same. Keep the gym, the mat, the lighting and the camera framing exactly the same.

### Tired finish: 5 s, 15 credits. Best clip of the set
Start: the last run frame. End: the tired still.
> The boy is at the very end of a long, hard workout. He jogs two or three last tired steps in place on the same spot, slows down and stops, letting out a big breath as his shoulders drop. He plants both feet, puts both hands on his hips and stands catching his breath, his chest and shoulders rising and falling, cheeks flushed and sweaty. Then he looks at the camera with a small, tired, proud smile, exactly as in the end image. He does not speak. He stays on the same spot on the floor and stays the same size. All movement is at normal real-life speed. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**Total: 48 credits**, no retakes.

## Why the last clip looked best

Sharpness of the unmoving wall bars, same measure on each 720p clip:

| Clip | Made in | Score |
| --- | --- | --- |
| Tired finish | Flow | 56 |
| Run | Gemini | 51 |
| Run to jumps | Flow | 47 |
| Standing intro | Flow | 45 |
| Foot switch | Gemini | 29 |

The background gain is small (about 10% over the run). His face improved far more to the eye. Charles suspects that
asking for detail on the face and body did it, and this was the only prompt that did. A 2K still alone does not
explain it: the standing intro also used one and came out softer. **Not proven from one clip.** To test it, run the
same frames twice, with and without the skin, hair and fabric wording.

## What did not work

| Tried | What happened | Do this instead |
| --- | --- | --- |
| Hard cut between the run and jump clips | Visible jump, even with a closely matched pose | Generate a transition pinned to both frames |
| Optical-flow morph where the arms differ | A ghost arm for a few frames | Morph only between near-identical poses |
| Zooming one clip to match another | Backgrounds already matched; Robbie himself was about 10% bigger | Cut him out, scale him to 91%, place him on the shared background |
| Trusting Gemini's "you have the full set" | The EX03 loop still had the old shirt with no navy collar | Check the frames of every finished loop |
| Generated jumps at the speed they came | He fell at 40-66% of real gravity and looked slow-motion | Measure, then retime (below) |
| Full-strength flush in post | Looked like sunburn and tinted the wall | Cheeks mostly, about 75% strength at most |
| AI upscale to 1080p (Real-ESRGAN), still background, sweat added in post | **Rejected by Charles, December 30:** less real, smoothed, waxy, and worse resolution to the eye | Render from the original clips (`plain.py`). For more detail, generate it that way |
| 1080p download in Flow for Gemini uploads | Only offered for clips generated in Flow | Generate in Flow. Its own 1080p option is untested here; compare one clip with Charles before using it |

## Finishing steps

**Joins.** Flow shifts color slightly. Fit each color channel to the pinned frame before joining.

**Gravity.** Robbie is 573 px tall in frame. At an assumed 1.73 m that is 331 px per meter, so gravity is 5.64 px per
frame squared at 24 fps. Fit a parabola to his waistband around the top of the jump. Speed needed = square root of
(real / measured). First jump: 1.25x. Foot switches: 1.55x. Ease in and out, and leave the run alone. Writing the
result at 60 fps avoids dropping frames.

**Keep the shoe slip.** Charles likes the small slide when his feet switch: canvas high-tops on a gym floor.

**Resolution.** Deliver at the clips' own 720p. `runsr.py`, `sweat.py` and `final.py` are kept only as a record of
the rejected version.

**Visible watermark.** Google lets you turn it off for new images and videos: Gemini **Settings > Media Watermark**.
Here the spot was filled with real floor from the finish clip, which came out without the mark. This does not remove
Google's invisible SynthID mark. Editing with ffmpeg may drop the file's Content Credentials, so say the video is
AI-made wherever that matters.

**Effort.** EX05 is the last exercise on the chart. He should start slightly flushed and build from there. Generate
him that way. Adding flush and sheen in post was part of the rejected version.

## Chart 2 plan

Read counts and targets from `data/5bx-charts.json`. Chart 2 EX05 is the same run with a different jump, with
feet moving apart and together. Describe that movement; do not use the booklet's name for it.

1. **Check the 16 existing Chart 2 stills** against the kit notes: navy collar, navy high-tops, school gym, same framing.
2. **Set his effort level per exercise before generating:** EX01 fresh, EX02 fresh, EX03 light flush, EX04 flushed with light sweat, EX05 clearly tired from the first frame.
3. **Make all stills in Flow at 2K**, one pose at a time, edited from one approved Robbie still.
4. **Give every exercise three parts:** a ready intro, the loop, and a finish that leads into the next one.
5. **Generate everything in Flow**, including the main loops, so all clips share one look and can use its 1080p option.
6. **Plan the joins first.** Write down the last frame and next first frame for each one.
7. **Put these lines in every video prompt:** locked tripod, same spot, same size, normal real-life speed, does not speak, and texture for skin, hair and fabric.

**Preflight:** `CLAUDE.md` asks for a preflight receipt before each paid generation. The four paid Robbie clips above
were made in a live session with Charles and have **no receipts**. The preflight is written around the Mark v1.6 master,
so it needs a Robbie version, or an explicit exception from Charles, before Chart 2 starts.
