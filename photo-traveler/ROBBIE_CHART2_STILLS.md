# Robbie 1961: Chart 2 stills (audit and prompts)

**Updated:** 2026-12-30 · **Status:** TEST. Audit of the 16 existing Chart 2 stills, and the prompts for the replacement stills. Nothing generated yet.
Read first: [ROBBIE_FLOW_PLAYBOOK.md](ROBBIE_FLOW_PLAYBOOK.md) and [ROBBIE_FILM_WORKFLOW.md](ROBBIE_FILM_WORKFLOW.md).
Chart 2 movements come from `data/5bx-charts.json` (chart id 2).

## Audit of the existing 16 stills (Drive: Robbie 1961 › Chart 2)

The kit is right in all 16: white T-shirt with navy collar and sleeve trim, navy shorts, white socks, navy Chuck Taylor high-tops, 1961 school gym. Two gyms are in use: the wall-bar gym for standing exercises (EX01, EX05) and the bench gym for floor exercises (EX02-EX04). Keep each exercise in one gym.

| Exercise | Keep | Problem | Fix |
| --- | --- | --- | --- |
| EX01 toe touch | `C2_EX01_P01` (arms up, start) | `P02` and the Straight Back TEST stop at shin or ankle height; Chart 2 needs a floor touch. `P03` is upright, not a backward bend. | New floor touch and new backward bend, both edited from `P01`. |
| EX02 sit-up | `C2_EX02_P01` (lying flat) | `P02` and `P03` have knees bent sharply (chart: slightly), and the mat and camera move in every frame. | New upright sit, edited from `P01`. Optional halfway frame. |
| EX03 back extension | none as is | Hands lie beside the thighs, not palms under the thighs. Mat moves between `P01` and `P02`. | Edit `P01` to put palms under thighs, then make the lift from that. |
| EX04 push-up | `C2_EX04_P01` (arms straight) | Mat and camera move between all three. No chest-on-mat start, which the chart counts every rep. | Edit `P01` for effort, then make the chest-on-mat frame from it. |
| EX05 run and jumps | `C2_EX05B_P01` as the framing anchor | Jump arms are about 45° above level (chart: slightly above shoulder height). No tired look. Frames shift left and right. | Tired anchor, then jump landing and mid-run frames from it. |

Rule learned again: a pose sequence for one video must be made by editing **one** anchor still, so the mat and camera stay put. Separate generations drift.

## Effort per exercise (playbook)
EX01 fresh · EX02 fresh · EX03 light flush · EX04 flushed, light sweat · EX05 clearly tired from the first frame.

## Tool
Google Flow, project "Robbie 1961 5BX", image edit with Nano Banana, 2K, 0 credits. One pose per request. Attach only the named source still. Check every result against the chart wording before using it as the next source.

## Fixed ending for every prompt (KIT)
> Keep his face, hair, build, height, position in the frame and the white T-shirt with navy collar and navy sleeve trim, navy shorts, white socks and navy Chuck Taylor high-top sneakers exactly the same. Keep the gym, the mat, the lighting and the camera framing exactly the same. Natural skin, hair and fabric texture, photographic detail.

## Prompts, in order

### EX01 (source `C2_EX01_P01_Robbie.jpg`, fresh)
**C2_EX01_P02_Robbie_FloorTouch:** Change only his pose. He bends forward from the hips with both knees slightly bent and his back naturally rounded, head relaxed down, and touches the wooden floor with the fingertips of both hands, between and just in front of his shoes. His fingertips are clearly in contact with the floor. Both feet stay flat on exactly the same spots as in the photo. + KIT

**C2_EX01_P03_Robbie_BackBend:** Change only his pose. He stands on the same spots with both arms straight overhead and leans gently backward from the upper back, hips pushed slightly forward, chin lifted, eyes looking up, arms reaching up and a little behind his head. A clear but comfortable backward bend for a teenager, knees soft. Both feet stay flat on exactly the same spots. + KIT

### EX02 (source `C2_EX02_P01_Robbie.jpg`, fresh)
**C2_EX02_P02_Robbie_SitUpright:** Change only his pose. He has sat up from lying on his back to sitting fully upright on the same spot on the mat, his back straight and vertical, head up. His legs stay almost straight with the knees only slightly bent, both heels resting on the mat far from his hips, feet about six inches apart. His arms reach forward, hands resting just above his knees. His hips stay on exactly the same spot on the mat. + KIT

**Optional C2_EX02_P03_Robbie_Halfway:** Same source. He is halfway up: shoulders and upper back raised off the mat so his back is at about 45°, chin tucked, arms reaching forward past his hips, legs almost straight with knees slightly bent, heels on the mat. + KIT

### EX03 (source `C2_EX03_P01_Robbie.jpg`, light flush)
**C2_EX03_P01_Robbie_PalmsUnder:** Change only his arms and hands. He lies face down on the mat, legs straight and together, forehead resting on the mat. His arms lie straight along his body with both palms flat on the mat under the fronts of his thighs, so his thighs rest on his hands. His cheeks are lightly flushed. + KIT

**C2_EX03_P02_Robbie_Lift** (source: the palms-under result): Change only his pose. He lifts his head, shoulders and chest off the mat and lifts both straight legs together off the mat at the same time, so both thighs rise clearly off his palms. His hands stay flat on the mat in the same spots where his thighs were. His knees stay straight and his body forms a gentle curve, looking slightly forward. + KIT

### EX04 (source `C2_EX04_P01_Robbie.jpg`, flushed, light sweat)
**C2_EX04_P01_Robbie_Effort:** Change only his skin and hair. Keep the pose exactly. His cheeks are flushed pink, there is a light sheen of sweat on his forehead and the front of his hair is a little damp. + KIT

**C2_EX04_P02_Robbie_ChestDown** (source: the effort result): Change only his pose. He has lowered himself so his chest touches the mat, his elbows bent and close to his sides, palms flat under his shoulders in the same spots, his body still straight from head to heels on his toes, hips low and in line, head slightly up. + KIT

### EX05 (source `C2_EX05B_P01_Robbie.jpg`, clearly tired)
**C2_EX05_P01_Robbie_TiredStand:** Change only how tired he looks. Keep the pose exactly: standing with feet together and arms at his sides. He has been running in place for several minutes: cheeks flushed, forehead and temples damp with sweat, the front of his hair damp and messy, mouth slightly open as he breathes hard, a faint damp patch below the collar of his T-shirt. Not sunburned. + KIT

**C2_EX05_P02_Robbie_JumpOut** (source: tired stand): Change only his pose. He has just landed from a small jump with his feet apart, a little wider than his shoulders, knees slightly bent, both feet flat on the floor. His arms are straight and raised out to the sides to just above shoulder height, palms down. Same tired face. His body stays centered on the same spot. + KIT

**C2_EX05_P03_Robbie_Run** (source: tired stand): Change only his pose. He is jogging in place on the same spot: his left knee lifted so his left shoe is about four inches off the floor, right foot flat, arms bent and swinging close to his body. Same tired face. + KIT

## Video joins this sets up (for later, Flow start and end frames)
EX01: P01 → P02 → P01 → P03 → P01. EX02: P01 ↔ P02. EX03: P01 palms-under ↔ P02 lift. EX04: P02 chest down ↔ P01 arms straight. EX05: P01 stand → P03 run (loop) → P01 stand → P02 jump out ↔ P01.
Each clip uses frames from one anchor, so no cut-out or rescaling is needed (the Chart 1 white-flash cause).

## Review of Charles's Dec 30 evening drafts (checked 2026-12-31)

Flow outputs are named after their **source** file, not the result (for example `C2_EX01_1_arms_up…` is a floor touch). Rename by what the picture shows.

| File in Drive Downloads | Shows | Verdict |
| --- | --- | --- |
| `C2_EX01_1_arms_up.jpg_b92c6ec1` | Floor touch, knees soft, fingertips at the floor, wall-bar gym, same framing as `C2_EX01_P01` | **Keep** as the floor touch |
| `C2_EX02_2_halfway.jpg_e77993b0` | Lying flat, legs straight, bench gym | **Keep** as the lying start. Not a halfway frame |
| `C2_EX03_1_face_down.jpg_ed205043` | Face down, hands beside the hips | **Redo**: palms must be under the thighs |
| `C2_EX04_1_top.jpg_b5ea793b` | Arms straight on toes, same mat and framing as the EX03 still | **Keep** as the top |
| `C2_EX05_4_jump_start.jpg_0d162acb` | Feet together, arms down, light flush, wall-bar gym | **Keep** |
| `C2_EX05_5_jump_out.jpg_f2ee053e` | Feet apart, arms straight out at about shoulder height, same framing as jump start | **Keep** |
| `Teenage_boy_sitting_up_on_7f32aa3e.mp4` + `Teenage_boy_lying_on_mat_e02246a0.mp4` | 3 s each, lie to sit and sit to lie, full upright, legs nearly straight | **Keep** (pair) |
| `gemini_generated_video_941c1c49.mp4` | 10 s, two full sit-ups from seated | **Keep** |
| `gemini_generated_video_4bd8e818.mp4` | 10 s, rises only about halfway | **Reject** for Chart 2 (partial sit-up) |
| `gemini_generated_video_b1430e5e.mp4` | 10 s, arms up, floor touch, small backward lean | **Keep** |
| `gemini_generated_video_f1f5694f.mp4` | 10 s, head, chest and both legs lift together; hands beside thighs | **Check**: movement right, hands not under thighs |
| `gemini_generated_video_854fb7fc.mp4` | 10 s, full push-ups on toes; chest close to mat, touch not seen | **Check** |
| `gemini_generated_video_c7dba99b.mp4` | 10 s, run in place, wall-bar gym; looks fresh; visible Gemini mark bottom right | **Check**: not tired yet |

Still missing: looks-at-camera still, tired-finish clip, jump clip between the two jump stills, and (if wanted) palms-under back extension.
Rebuilt storyboard: `tools/video_finish/robbie_c2_full/C2_Robbie_Storyboard_v2_TEST.html` (5 placeholders left, down from 15).

## Robbie's build for Charts 1-2 (Charles, December 31)

Charles: in Charts 1 and 2 Robbie is not yet in shape. Not fat; "probably a little bit tipped to the scrawny side", which is why he starts working out as he hits puberty. He is not already a fit athlete.

The size check is already done on `robbie-gemini-loop-lessons` (`ROBBIE_CHART2_PREP.md`, "Build check against real boys"): his thigh, calf, arm and waist sit at the median for 14-15 (CDC 1999-2002 survey). Size is not the problem; the visible muscle definition is what reads as trained, mostly in the sit-ups.
For new stills and clips: aim slightly below the median (thigh about 0.50-0.55 of his head height on screen, as when standing), and ask for "slim, slightly skinny teenage build, soft untrained legs and arms with no visible muscle definition".
