# Robbie Chart 2: stills and narration prep

**Updated:** 2026-12-30 · **Status:** TEST. Script approved by Charles and narration generated December 30, 2026. Storyboard built and **waiting for his approval**. No video made.

Source stills: Drive folder [UPLOAD TO FLOW - Robbie Chart 2 stills](https://drive.google.com/drive/folders/1XJfsvLWKUw_tgrIgh4mJfILfUBobjX1U) (16 files, `C2_EX01_1_arms_up.jpg` and so on).
Edits are saved as the newest version of each picture in the Flow project "Robbie 1961 5BX". Nano Banana 3, 2K, 0 credits each.

## Six fixes

| Still edited in Flow | Change | Takes |
|---|---|---|
| `C2_EX01_2_bend` | Fingertips on the floor in front of the shoes | 1 |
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
