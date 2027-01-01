# Robbie Chart 2: stills and narration prep

**Updated:** 2026-12-31 · **Status:** TEST. Draft 3 built (14:02, `C2_FULL_Robbie_Chart2_TEST.mp4`). **Waiting for Charles to watch it.** Not posted.

Source stills: Drive folder [UPLOAD TO FLOW - Robbie Chart 2 stills](https://drive.google.com/drive/folders/1XJfsvLWKUw_tgrIgh4mJfILfUBobjX1U) (16 files, `C2_EX01_1_arms_up.jpg` and so on).
Edits are saved as the newest version of each picture in the Flow project "Robbie 1961 5BX". Nano Banana 3, 2K, 0 credits each.

## Six fixes

| Still edited in Flow | Change | Takes |
|---|---|---|
| `C2_EX01_2_bend` | Fingertips on the floor in front of the shoes. **Use `Gemini_Generated_Image_695762cd290ef5a9.jpeg`** (made in Gemini by Charles), not version 2 of this picture, whose hands are too long | 2 |
| `C2_EX02_2_halfway` | Lies flat on his back. **This new version replaces `C2_EX02_1_lying`,** whose framing did not match the other two | 1 |
| `C2_EX03_1_face_down` | Navy collar added | 1 |
| `C2_EX04_3_bottom` | Chest on the mat | 1 |
| `C2_EX05_4_jump_start` | Feet together, arms at sides | 1 |
| `C2_EX05_5_jump_out` | Landed, arms slightly above shoulder height | 2 |

**The original halfway sit-up is still needed as the middle pose.** Pick the older version of `C2_EX02_2_halfway` for it.

## What worked in the prompts

- Start with "Change only his ...", then describe the new position in plain words.
- List what stays: face, hair, build, each piece of clothing, gym, lighting, camera position and framing.
- Say where the hands and feet are, and what they touch.
- For arm height, name a body part: "fingertips at the height of his mouth" worked. "Slightly higher than his shoulders" came out level with the top of his head.
- To match framing, edit the neighboring pose from the same exercise instead of fixing the odd one out.
- Flow cannot read from Drive. Files must be downloaded, then uploaded with the + menu.

## Check hand size on every reaching pose

Charles spotted that Robbie looked stretched when touching the floor. Measured at 1280 px wide, same camera, by hand, about 4 px either way (left / right arm):

| | Arms up | First touch | Chosen touch |
|---|---|---|---|
| Sleeve to wrist | 145 / 137 | 142 / 134 | 140 / 133 |
| Wrist to fingertip | 56 / 52 | 74 / 68 | 72 / 65 |

The arms were right and the hands were long: the model stretches fingers to reach a target. About 60 px is realistic for his height. Ask for more knee bend, say "his arms, hands and fingers stay exactly the same length and size", and measure before approving. If his hands seem to grow in the clip, remake this still with a deeper bend.

## Clip wording: poses, not energetic verbs

Charles, December 30: describe the poses, and leave out words that exaggerate the movement. He asked to try Gemini first because it is included in his plan.

- Exercise 1, Gemini take 1 asked for "a small springy bounce" between the floor touches. **Robbie hopped.** The booklet's "press (bounce) once" means reaching down a second time with both feet planted.
- Take 2 wording: "Staying folded over, he raises only his shoulders and arms slightly, so his fingertips lift about a hand's width off the floor, then he smoothly reaches down and presses his fingertips to the floor a second time. ... his hips and knees stay still, and the soles of both shoes stay flat on the floor."
- Avoid: bounce, springy, spring, hop, snap, swing. Give a position, a distance and what stays still.

## Exercise 1 form (Charles, December 30)

Booklet: "Feet astride, arms upward. Touch floor and press (bounce) once then stretch upward and backward bend. Do not strain to keep knees straight."

- **Safe form beats an exact floor touch.** He folds at the hips with a flat back. A rounded back is worse than missing the floor.
- A slight knee bend is fine. Fingertips just above the floor are fine.
- The press is barely a movement. **Do not ask the video model for it.** Generate one plain fold and return, then add the press in editing by replaying a few clean frames at the bottom (`tools/video_finish/robbie_c2_full/press.py`, about an inch).
- All earlier bend stills, including `Gemini_Generated_Image_695762cd290ef5a9.jpeg`, have a rounded back and are replaced.
- Still wording that gave a flat back: "folded forward from his hip joints with a long, flat back. From his tailbone to the back of his head is one straight line ... His hips are pushed back behind his heels ... His chest is open and his shoulders are drawn back ... His knees have a slight, soft bend. His neck is in line with his back."

### Exercise 1 stills now in Flow (saved as versions of `C2_EX01_1_arms_up.jpg`, 0 credits)

| Version | Pose | Use |
|---|---|---|
| Original | Arms up | Yes |
| First edit | Flat-back fold, hands at the lower shins | **Yes** |
| Second edit | Asked to go lower; reached the floor but his back rounded again | No |
| Third edit | Lean back of a few degrees, chin slightly raised | **Yes.** Replaces `C2_EX01_3_back_bend.jpg`, which leaned too far |

- Charles prefers **making stills in Flow** (free, high resolution) even when Gemini makes the video.
- The back bend is small: "just a bend back before the movement is completed."
- Gemini cannot make video in a chat that has been editing images. Start a new chat and attach the finished stills.
- Gemini suggested one Flow clip from arms up to the fold with the whole repetition in the prompt. That cannot work, because the clip must end on the fold. Use two clips: arms up to fold, then fold to lean back.

### Exercise 1 result (TEST, waiting for Charles's final look)

Charles suggested reusing the rejected Gemini clip. It worked: `gemini_generated_video_b1430e5e.mp4` has a real floor touch with bent knees before and after the hop. `ex1cut.py` removes the hop and gives exactly two touches with a small lift between them and a small lean back. Forward frames only, about 7.3 s a repetition. **Check a rejected clip frame by frame before generating a new one.**

- Exact order: 6-38, 69-75, 91-98, 67-75, 91-155, 188-222, then back to 6, with short blended joins.
- First version read as three or four touches because of a near-touch before the join and a dip while he paused at the bottom. Both were cut.
- Also made in Flow, not used yet: floor touch with a flat back, knees about halfway to a squat, hands 61/63 (correct size). It is the fifth version of `C2_EX01_1_arms_up.jpg`.
- Narration line 1 re-recorded: "bounce" became "lift up a little". The first recording was also approved.

### Kit check

`C2_EX04_1_top.jpg` had a low-top near shoe. Fixed in Flow (version 2, 0 credits). Check collar, sleeve rings and high-tops on every still before animating.

### Sending Flow stills to Gemini

Download at 2K from Flow. The file syncs to Drive "Downloads" in under a minute. In a new Gemini chat choose + > Add from Drive and paste the Drive link. **Wait until the picture itself shows before sending.**

## Do not alter the Flow page

On December 30 Flow refused a generation ("unusual activity", human check would not load) after the page had been changed by script to enlarge a picture. Zoom with screenshots only. If that message appears, stop and let Charles run it.

## Clips used (18 Flow credits in total)

| Exercise | Source | Made in | How it was cut |
|---|---|---|---|
| 1 Toe touch | `gemini_generated_video_b1430e5e.mp4` | Gemini | `ex1cut.py`, `c2build14.py`: hop removed, two floor touches |
| 2 Sit-up | `Teenage_boy_lying_on_mat_e02246a0.mp4`, `Teenage_boy_sitting_up_on_7f32aa3e.mp4` | Flow, 9 credits each | `c2build2.py`: up, then down |
| 3 Back extension | `gemini_generated_video_f1f5694f.mp4` | Gemini | `c2build3.py`: both reps |
| 4 Push-up | `gemini_generated_video_854fb7fc.mp4` | Gemini | `c2build14.py`: both reps |
| 5 Run and jumps | Chart 1 run + `gemini_generated_video_c7dba99b.mp4` | Gemini | `round5.py`: 75 counts, three jumps repeated to ten, back to the run |

All source clips are in Charles's Downloads and synced to Drive. Build order: `c2build*.py`, `round5.py`, `thumb2.py`, `chart2.py`, `mix2.py`, then the ffmpeg join in ROBBIE_FILM_WORKFLOW.md, then `qa2.py`.

### What the clips taught us

- **Start from a picture where his face is clear.** The sit-up started from the lying picture came back as a different, younger boy. Rejected: `4bd8e818`.
- **Gemini stops short of a pose it cannot see.** Starting from the sitting picture kept his face but he never lay flat. Rejected: `941c1c49`. Flow with both end pictures fixed it first time.
- **Use Gemini for movements that start and end in one pose. Use Flow when both ends must be exact.**
- **One clip can hold the whole transition.** Starting Exercise 5 from a real run frame (`C1_EX05_T1_START_run_Robbie.png`) gave run, jumps and run again at one size. The Chart 2 jump stills show him about 5% smaller, so they were not used in the video.
- Say "teenage boy" and "same face, age, hair, height and build".
- Turn on Create video if the Videos label is missing under the prompt.

### Known differences from the booklet

- Exercise 1: his upper back still rounds a little at the floor. A flat-back still exists in Flow if it needs redoing.
- Exercise 3: his hands are beside his thighs, not under them as the narration says.
- Exercise 5 runs about 6:20 so that every round keeps its full count.

## Charles's review of draft 1 (December 31): changes in progress, not approved

He called it a good prototype, draft 1. He asked for a flatter back and less jerkiness in Exercise 1, slimmer thighs in the sit-up, and optionally palms under the thighs in Exercise 3. He should look like a 15 or 16 year old a month or two into training.

**Leg size, as a share of head height in the same frame** (by hand, about 4 px either way):

| | Chart 1 sit-up | Chart 2 sit-up |
|---|---|---|
| Thigh below the shorts | 0.64 | 0.66 |
| Middle of the thigh | 0.52 | 0.58 |
| Calf | 0.45 | 0.48 |
| Hip to knee on screen | 1.85 | 1.31 |

Standing: 0.51 and 0.50. The feet-first camera angle shortens the thigh, which makes it look heavy. **Chart 1's side view is the safer angle for sit-ups.** Ask for "slim, average teenage legs with little muscle definition".

- **Slimmer legs without regenerating:** `slim.py` narrows the legs with one fixed warp for every frame. It works only because the camera and his legs stay still. Run `slimrun.py`.
- **Exercise 1 jerk:** in the small lift, his hands went from full speed to a stop and back. `ex1smooth.py` slows and eases it. It does not flatten his back. That needs a new clip from the flat-back still.

### Build check against real boys (December 31)

Estimates only: single frames, hand-read edges, front width plus side depth treated as an oval, and an assumed height of 171 cm. Allow about 10% either way. Medians are from CDC Advance Data 361 (1999-2002), ages 14 / 15. No 1960s girth table was found; boys then were probably leaner.

| | Robbie | Median 14 / 15 |
|---|---|---|
| Thigh, just below the shorts, Chart 1 sit-up | 47 cm | 48.5 / 49.6 (measured higher up, at mid-thigh) |
| Same, Chart 2 sit-up | 48 cm | |
| Calf | 35-36 cm | 35.6 / 35.8 |
| Upper arm | 27 cm | 27.0 / 27.6 |
| Waist, over clothing | 76 cm | 75.0 / 76.4 |

- His size is ordinary. **The muscle definition in the legs is what reads as trained**, most of all in the Chart 2 sit-up.
- Slimming previews: Chart 1 `slim1.py` (thigh 0.54 of head height, about 43 cm). Chart 2 `slim.py` at 1.0 (0.55, 43 cm) or 1.45 (0.50, 41 cm). Charles leans toward 1.45. Not final.
- Prompt wording for new stills: "slim, average teenage build, soft untrained legs with no visible muscle definition, legs the same thickness as in the attached standing picture".

## Draft 2 (December 31): waiting for Charles

`C2_FULL_Robbie_Chart2_TEST.mp4`, 14:02. TEST, not posted. Flow credits for Chart 2 so far: 36.

- **Exercise 1 remade with a flat back** (`ex1v3.py`). Flow clips `Teenage_boy_bending_forward_917619f9.mp4` (down) and `Teenage_boy_standing_up_3e3e4d1a.mp4` (up), 9 credits each, both preflight PASS. The two touches come from Gemini `3c69febf`, the small lean from Gemini `b1430e5e`. One rep is 8.6 s, so 14 reps in two minutes, the booklet's D- count.
- **Exercise 2** uses `slim.py` at 1.45 (Charles leaned toward the slimmest).
- **Exercise 3** keeps the clip. The narration now says "hands down by your thighs" and "clear of the mat". One Flow edit to put his palms under his thighs barely changed the hand, so it was dropped. This differs from the booklet, which puts the palms under the thighs.

### What we learned

- **Gemini with one bent-over picture invents a different standing boy** (face, height, longer shorts). Adding standing pictures as a follow-up in the same chat did not fix it: rejected `c36d75c8`. The movement was right both times.
- **Fix: pin both ends in Flow.** Then use only the parts of the Gemini clip near its starting picture, where he is still himself.
- **Flow's picker offers only the selected version of a picture.** To use two versions of one picture, hover the version in the history and choose "Save to projects". It becomes its own picture.
- Flow's 3-second clips are slow for this movement. Playing them about 1.35 times faster looks natural.
- If Gemini seems stuck on "generating", refresh the page.

### Draft 2 Exercise 1 rejected by Charles; redone as `ex1v4.py` (TEST, waiting for him)

- **Why it failed:** the lean-back came from a different clip. His face, head size and arms changed at the top ("almost a body transformation").
- **Rule: never join two different clips while he is standing or moving.** Pin both clips to one picture and meet there. Now `Teenage_boy_standing_up_0e5afcef.mp4` (floor to lean-back) and `Teenage_boy_folding_forward_17872a2c.mp4` (lean-back to floor) meet at `C2_EX01_3_back_bend.jpg`. 12 credits each, 60 in total for Chart 2.
- **Check joins with big close-ups in order (`big.py`), not a small contact sheet.** The small sheet hid this problem.
- **Do not speed clips up by blending frames.** Fast hands get a double image. `ex1v4.py` holds real frames on a 60 fps timeline instead.
- His upper back still rounds briefly on the way down. A second take with firmer wording was refused by Flow ("unusual activity", refund promised). We stopped there. The prompt is in `receipt_EX01_lean_to_floor_take2.json`.
- The film is not rebuilt yet. `chart2.py` expects a 24 fps `L1.mp4`; this clip is 60 fps, so handle it like `round5.mp4`.

### Exercise 1, next version: `ex1v5.py` (TEST, waiting for Charles)

He saw a shift, a colour change and a background flash as the hands leave the floor. Causes and fixes are in the [clip-joining playbook](../tools/video_finish/CLIP_JOINING_PLAYBOOK.md). One rep is 7.93 s, 15 in two minutes. The other exercises were steadied with the same tool. Draft 3 of the full film (14:02) uses all of them. Flow credits for Chart 2: 60.

## Storyboard

`tools/video_finish/robbie_c2_full/board2.py` builds `C2_Robbie_Storyboard_TEST.html` (47 frames, about 13:39). Run `thumb2.py` first for the title card. Both use the helper scripts in `robbie_c1_full` and a `c2/` folder of stills.
- Reuses approved Chart 1 clips for his look at the camera, first jog steps, tired finish and smile. Same gym, same kit.
- The six new stills in it are screen captures, so they look softer than the 2K versions in Flow. **Use the Flow versions for video and the final thumbnail.**

## Audio

ElevenLabs flow "Robbie Chart 2 - 5BX film audio", 2,176 credits. Same narrator and tags as Chart 1. A transcript matched the script; nobody has listened to it yet.
New background tune, 130 s: "Light 1950s exercise-film background music, a jaunty strolling tune at about 104 BPM. Plucky ukulele-style rhythm guitar, walking upright bass, brushed snare, whistling-style piccolo, muted trumpet and xylophone trading short playful phrases. Cheerful, steady and unobtrusive, with consistent energy, no long intro and no big climax. Warm vintage mono recording." Plan: alternate it with the Chart 1 tune. Reuse the Chart 1 fanfare, run track and sound effects.

## Narration (original wording, approved)

- **Opening:** Welcome back! So, you've finished Chart One. Well done! That took some doing. Now it's time to step up to Chart Two. The same five exercises, the same eleven minutes, and just a little more to ask of you. Robbie's ready. He's been practicing! Take it at your own pace, and if you run short of breath, ease up, and carry on when you're ready. All set? Then let's begin!
- **1:** Exercise number one: toe touching! Two minutes. Feet apart, arms up high. Bend down and touch the floor, bounce, and touch it once more. Then stretch up tall, and bend gently backward. Don't strain to keep those knees straight. And... begin!
- **2:** Exercise number two: the sit-up! One minute. Lie flat on your back, arms at your sides. Now sit all the way up, and lower yourself down again. Keep your feet on the floor. You can hook them under a chair if you need to, and let those knees bend a little. And... begin!
- **3:** Exercise number three: the back extension! One minute. Roll over, face down, with your palms under your thighs. Now raise your head, your shoulders, and both legs, all together! Keep those legs straight, and lift your thighs clear of your hands. And... begin!
- **4:** Exercise number four: the push-up! One minute. No knees this time! Hands under your shoulders, and up you go, on your palms and your toes. Keep your back straight, then lower down until your chest touches the floor. And... begin!
- **5:** And now, the big one! Exercise number five: running in place. Six minutes. Lift your feet about four inches, and count each time your left foot lands. At seventy-five, stop for ten jumps. Jump your feet apart and swing your arms out, just above your shoulders. Jump back together, and that's one! Then it's right back to the run. Here we go!
- **Calls:** Halfway there! Keep it steady. / Ten seconds to go! / And rest. / Ten jumps! Out, and in! / And back to the run! / Last round! Finish strong!
- **Close:** And there you have it! Chart Two, all eleven minutes of it. Fine work, Robbie! And fine work, you. Same time tomorrow?

### Exercise 4, deeper push-up (accepted Dec 31)
Fourth version, `ex4v6.py`: opening five and the last effort are the parts Charles approved in version three. The middle is new true-speed footage (mid_rest, mid_rest_long). 11 push-ups in 60 s. Chart 2 total 228 credits. mid_slow was made but not used (too shallow). Earlier versions rejected: 1 slid the feet, 2 shimmered, 3 stretched the middle.
Idea from Charles: carry the flush across the whole workout, strongest at the end of the run and the hands-on-knees finish.

### Draft 4 of the full film: ACCEPTED by Charles, Dec 31, 2026 ("This is fantastic. Let's roll with it.")
Not posted yet, so the project stays v1.x. He posts it himself.
14:05. Exercise 4 push-ups approved by Charles in their single-exercise version ("pretty dang awesome"); in the film only the cheek colour at the start is slightly warmer, to follow exercise 3. Gradual flush added to exercises 2, 3, 5 and the finish. Other exercises checked for stretched footage: none (about 24 new pictures a second). Joins 0.33 or less, -19.9 LUFS.

### YouTube package (Dec 31)
`tools/video_finish/youtube_pack.py` with `robbie_c2_full/chart2_youtube.json` makes the title, description, chapters, tags, pinned comment and captions from the film's own timings. Answer **Yes** to YouTube's AI question.

### Music
Same as Chart 1: fanfare, closing, run tune, and the background tune in exercises 1 and 3 and the run introduction. New for Chart 2: the background tune in exercises 2 and 4. Plan: keep the fanfare and narrator as the series sound, and add one new background tune per chart. ElevenLabs Music terms checked Dec 31, 2026: the Creator plan allows commercial online use without a credit line; film, TV and radio are excluded.

### Corrected copy
`C2_FULL_Robbie_Chart2_Corrected_TEST.mp4` fixes two small faults in the accepted film: see `tools/video_finish/filmkit/PROOF.md`. The captions file matches the corrected copy.

### Next films
Build with `tools/video_finish/filmkit` (one settings file per film), not with the one-off `chart2.py` and `mix2.py`.
