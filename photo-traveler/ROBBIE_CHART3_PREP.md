# Robbie Chart 3: plan for the follow-along film

**Written:** December 31, 2026 · **Status:** PLAN ONLY. Nothing generated, no credits spent, nothing committed.

- **First pass:** up to 10 new pictures (0 credits each in Flow) and 15 new clips, **282 Flow credits**. Allow about 400 with retakes.
- **Hardest part:** Exercise 4, the chin-forehead push-up.
- **Check first:** Charles's Drive already holds a set of Robbie Chart 3 pictures from December 13. They could replace several of the new ones. They have since been checked: see the update below.

**Words used here.** A *pin* is a picture a clip must start or end on. A *guide* is a picture used to judge a pose, for the storyboard, or as a backup pin. A *rep* is one full repetition.

## Update, same evening: the December 13 pictures have now been checked

Seen by eye, and hands and shoes measured with `tools/video_finish/checks/check_pictures.py` (limit 4 px at 1280 wide). The rest of this plan was written before this check; where they differ, **this section wins**.

| Picture | Verdict | Why |
|---|---|---|
| EX04 P01 (arms straight) | Not needed | Same pose as the approved Chart 2 top; that one has the right high-tops |
| EX04 P02 (chin low, in front of hands) | **Use as guide.** Replaces S6 | Visible hand and both toes within 1 px of the approved top. Near shoe looks low-cut: fix before using it as a pin |
| EX04 P03-Alt (hips high, forehead behind hands) | **Use as guide.** Replaces S7 | Visible hand and both toes within 2 px. Same shoe fix. Hair touches the mat: the clip prompt must say just above it |
| EX04 P03 | Reject | Hands have moved off the mat |
| EX05B P01 and P02 (hands on hips, half knee bend) | **Use.** Likely replace S8 and S9 | Both shoes match exactly (0 px). Feet are a little apart, booklet says together. Still to check: his size against the run footage |
| EX02 P01 and P03 (lying, sitting, hands behind head) | **Possible pins.** May replace S3 and S4 | Shoes match within 2 px. But his face is turned away when sitting, so start and end on **lying** (P01), where the face is clear. Chart 2 had an identity problem from a lying start: test one clip first |
| EX03 P01 (face down, hands behind back) | Fix | Good position, but his eyes are closed and he looks asleep |
| EX03 P02 (raised) | **Use as guide** | Good shape and height, high-tops right |
| EX01 P02, P03, P04 (left, centre, right reach) | Reject | Hands stop at the shins, back rounds, and shoes are 13 to 22 px away from the approved lean-back picture. Make S1 and S2 as planned |

**Effect:** new pictures drop from 10 to about 5 (S1, S2, a fixed EX03 P01, S10, and a shoe fix on the push-up guides if they are needed as pins). Clip count and credits do not change.

## Chart 3 at a glance

All numbers and quotes come from `data/5bx-charts.json`: `charts[id=3].exercises`, `charts[id=3].levels`, and `timing.secondsPerExercise`. Total 660 seconds. Times are the same as Chart 2.

**1. Toe touching** · 120 seconds · 24 to 30 reps (D- to A+); Chart 2 was 14 to 30
- `start`: "Feet astride, arms upward."
- `movement`: "Touch floor 6\" outside left foot, again between feet and press once then 6\" outside right foot, bend backward as far as possible, repeat, reverse direction after half the number of counts."
- `notes`: "Do not strain to keep knees straight, return to erect position."
- Fields that differ from Chart 2: `movement`, `notes`
- Chart 2 `movement` was: "Touch floor and press (bounce) once then stretch upward and backward bend."

**2. Sit-up, hands behind head** · 60 seconds · 20 to 32 reps (D- to A+); Chart 2 was 10 to 23
- `start`: "Back lying, feet 6\" apart, arms clasped behind head. Allow knees to bend slightly."
- `movement`: "Sit up to vertical position, keep feet on floor, hook feet under chair, etc., only if necessary."
- `notes`: (empty)
- Fields that differ from Chart 2: `name`, `start`, `movement`, `notes`
- Chart 2 `movement` was: "\"Sit up\" to vertical position, keep feet on floor even if it is necessary to hook them under a chair."

**3. Back extension, hands behind back** · 60 seconds · 29 to 47 reps (D- to A+); Chart 2 was 13 to 33
- `start`: "Front lying, hands interlocked behind the back."
- `movement`: "Lift head, shoulders, chest and both legs as high as possible."
- `notes`: "Keep legs straight, and raise chest and both thighs completely off floor."
- Fields that differ from Chart 2: `name`, `start`, `movement`, `notes`
- Chart 2 `movement` was: "Raise head, shoulders, and both legs."

**4. Chin-forehead push-up** · 60 seconds · 15 to 24 reps (D- to A+); Chart 2 was 9 to 20
- `start`: "Front lying, hands under the shoulders, palms flat on floor."
- `movement`: "Touch chin to floor in front of hands - touch forehead to floor behind hands before returning to up position."
- `notes`: "There are three definite movements: chin, forehead, arms straightened. DO NOT do in one continuous movement."
- Fields that differ from Chart 2: `name`, `start`, `movement`, `notes`
- Chart 2 `movement` was: "Straighten arms to lift body with only palms and toes on the floor. Back straight."

**5. Stationary run** · 360 seconds · 400 to 550 steps (D- to A+); Chart 2 was 335 to 500
- `start`: "Count a step each time left foot touches floor. Lift feet approximately 4 inches off floor."
- `movement`: "After every 75 steps do 10 \"half knee bends\". Repeat this sequence until required number of steps is completed."
- `notes`: "Half knee bends - Feet together, hands on hips, knees bent to form an angle of about 110 degrees. Do not bend knees past a right angle." / "Straighten to upright position, raising heel off floor, return to starting position each time." / "Keep feet in contact with floor - the back upright and straight at all times."
- `jumpName`: "half knee bends" (Chart 2: "astride jumps"); `jumpEvery` 75, `jumpCount` 10
- Fields that differ from Chart 2: `movement`, `notes`

| Level | Ex 1 | Ex 2 | Ex 3 | Ex 4 | Ex 5 steps |
|---|---|---|---|---|---|
| D- | 24 | 20 | 29 | 15 | 400 |
| D | 24 | 21 | 30 | 15 | 415 |
| D+ | 24 | 22 | 31 | 15 | 430 |
| C- | 26 | 23 | 33 | 16 | 450 |
| C | 26 | 24 | 34 | 17 | 465 |
| C+ | 26 | 25 | 35 | 17 | 480 |
| B- | 28 | 26 | 37 | 18 | 490 |
| B | 28 | 27 | 39 | 19 | 500 |
| B+ | 28 | 28 | 41 | 20 | 510 |
| A- | 30 | 30 | 43 | 21 | 525 |
| A | 30 | 31 | 45 | 22 | 540 |
| A+ | 30 | 32 | 47 | 24 | 550 |

The booklet drawings (`figures/c3e1.png` to `c3e5.png`) match the text. I viewed all five.

### The main change is pace

| Exercise | Lowest Chart 3 count | Seconds per rep that needs | What Chart 2's film shows |
|---|---|---|---|
| 1 | 24 | 5.0 | 7.9 s, 15 reps |
| 2 | 20 | 3.0 | 6.1 s, 10 reps |
| 3 | 29 | 2.1 | about 4 s, 16 reps (8 loops of 2) |
| 4 | 15 | 4.0 | 11 push-ups with pauses |
| 5 | 400 steps | see Exercise 5 | 4 rounds of 75 |

So Chart 3 cannot be Chart 2 footage with different arms. The clips below pack more reps into each clip so that he moves at a natural brisk pace.

**About the finished Chart 2 film:** its run is 4 rounds of 75, about 300 counts plus a few steps in the intro and finish. Chart 2's lowest level is 335. This is my reading of the scripts and step file, not a count from the video. Nothing needs redoing, but **the YouTube text should not say the film completes a Chart 2 level.**

## Pictures that already exist

**Robbie Chart 3 set on Drive**, folder ID `1EuInCsk613sfQmI5qZABRA_J5SyW3k4d`, made December 13. I saw file names only:

- `C3_EX01_P01` to `P05` (marked TEST), plus a left-reach intermediate and two rejects (rounded back, hands offset)
- `C3_EX02_P01` to `P03`; `C3_EX03_P01` and `P02` (`P03` is in a different folder)
- `C3_EX04_P01` to `P03`, plus `P03-Alt`
- `C3_EX05A_P01` and `P02`; `C3_EX05B_P01` and `P02`

They are older than the Chart 2 fixes, so expect some with a low-top shoe, a missing navy collar, a rounded back, long fingers, or a different camera position. The kit notes say the left and right reaches stopped at lower-shin height. Keep any that pass; they are still unapproved. Use only Robbie files: the William and Mark Chart 3 pictures in Drive are separate characters.

**Before any picture becomes a pin, check:** navy collar, navy sleeve rings, high-tops on both feet, face, slim build, hand size, flat back, and hands and shoes in the same pixels as the picture it will meet.

## Exercise 1: Toe touching

**Reuse:** the lean-back picture (`EX01_lean_back`, `c2/flow/C2_EX01_3_back_bend.jpg`) is the pin for both ends. The flat-back floor touch (`EX01_flat_touch`, `c2/F_EX01_flat.jpg`) is the guide for the middle touch. I compared the shoes in these two by eye at 3x: they line up within roughly 3 pixels. No Chart 2 clip can be reused, because none reaches to the sides.

**Left and right:** he faces us, so his left foot is on the **right** side of the picture. The prompts use picture sides on purpose.

**Clips:** two, one for each direction. The booklet says to reverse direction at half the count, and footage must not be played backwards, so each direction needs its own clip.

**The centre press** is not in the prompts. Three touches, a stand and a lean already fill 6 seconds, and Chart 2 showed that asking for the press causes trouble. If the middle touch comes out long enough, hold it slightly with his own forward footage. Do **not** copy `press.py`: it plays frames backwards. If there is no usable press, leave it out and say so.

**Timing:** 120 s / 24 reps = 5.0 s each, so a 6 s clip needs 1.2x speed, using real frames held on a 60 fps timeline. Chart 2's toe touch used up to about 1.35x for most of its movement.

**Form and safety:** the risk is twisting with a rounded back. Safe version: knees well bent, hips back, chest and shoulders turning as one piece. **Booklet conflict:** "bend backward as far as possible" becomes a lean of a few degrees, as in Chart 2. Charles wants a real floor touch; knee bend does not matter.

| Likely fault | Check |
|---|---|
| Touches the wrong side first, or only two places | Write down the order of touches from a frame sheet |
| Back rounds on the side reaches | Large close-ups at each touch; straight line from hips to head |
| Fingers stretch to reach | Wrist to fingertip about 60 px at 1280 wide (Chart 2 measure) |
| Shoes slide or turn | `check_slide.py` with new start points, under about 5 px |
| Different boy when he stands | Same face, head size and arms at start, middle and end |

**Backup plan:** pin S1, `EX01_flat_touch` and S2. Lean to left 3 s, left to right through the centre 4 s, right to lean 3 s: 30 credits per direction, 60 for both. Only do this if the shoes in S1 and S2 match the lean-back picture within about 5 px.

### Still prompts

**S1_left** · guide + backup pin · edit from `c2/F_EX01_flat.jpg` (Flow: `C2_EX01_1_arms_up.jpg`, version 5)
> Change only the direction he is reaching. He is still bent forward from his hip joints with a long, flat back, his hips pushed back and both knees well bent. His chest and shoulders are turned together toward the right side of the picture, and the fingertips of both hands rest on the bare floor about a hand's length outside the shoe that is on the right side of the picture. His head is in line with his spine and he looks at his hands. Both shoes stay flat in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

**S2_right** · guide + backup pin · edit from same picture as S1
> Change only the direction he is reaching. He is still bent forward from his hip joints with a long, flat back, his hips pushed back and both knees well bent. His chest and shoulders are turned together toward the left side of the picture, and the fingertips of both hands rest on the bare floor about a hand's length outside the shoe that is on the left side of the picture. His head is in line with his spine and he looks at his hands. Both shoes stay flat in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

### Clip prompts

**EX01_left_first** · 6 s · 18 credits · start `EX01_lean_back`, end `EX01_lean_back`
> The teenage boy does one complete slow bend at a calm, even pace. He comes up to standing tall, pushes his hips back, bends both knees early and tips forward from his hip joints with a long, flat back. He touches the floor with his fingertips in three places, one after the other: first outside the shoe on the right side of the picture, then between his shoes, then outside the shoe on the left side of the picture. His chest and shoulders turn together toward each place. Then he stands up with a flat back, his arms rise in front of him until they are straight overhead, and he leans back a few degrees to exactly the same position he started in. Both shoes stay flat on the floor in exactly the same spots the whole time. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX01_right_first** · 6 s · 18 credits · start `EX01_lean_back`, end `EX01_lean_back`
> The teenage boy does one complete slow bend at a calm, even pace. He comes up to standing tall, pushes his hips back, bends both knees early and tips forward from his hip joints with a long, flat back. He touches the floor with his fingertips in three places, one after the other: first outside the shoe on the left side of the picture, then between his shoes, then outside the shoe on the right side of the picture. His chest and shoulders turn together toward each place. Then he stands up with a flat back, his arms rise in front of him until they are straight overhead, and he leans back a few degrees to exactly the same position he started in. Both shoes stay flat on the floor in exactly the same spots the whole time. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

## Exercise 2: Sit-up, hands behind head

**Reuse:** no clip, because the arms are different in every frame. The Chart 2 sitting and lying pictures are the pictures to edit from.

**Why start and end on sitting:** his face is clear there. In Chart 2, a clip started from the lying picture came back as a different, younger boy.

**Timing:** 60 s / 20 reps = 3.0 s each. Chart 2's sit-up took 6.1 s, so this is twice as quick. Two reps per 6 s clip at 1.2x, plus one rest clip at true speed, gives about 22.

**Form and safety:** pulling on the head strains the neck. Hands rest lightly, elbows wide, chin off the chest. Slightly bent knees are in the booklet, so no conflict. The booklet drawing shows straight legs; follow the text.

| Likely fault | Check |
|---|---|
| Does not go all the way down (Gemini did this in Chart 2) | Look at the lowest frame of every rep: shoulders and hands on the mat |
| One sit-up, or three, in place of two | Count them |
| Hands come apart or melt into his hair | Close-ups of head and hands every 6 frames |
| Heels lift or slide | `check_slide.py` with points on the heels, under about 5 px |
| Thighs look heavy | Compare with the standing picture. `slim.py` only works if his legs stay still |

**Backup plan:** pin S3 and S4: down 3 s, up 3 s, 18 credits. This is what worked in Chart 2, but it gives only one slow rep.

### Still prompts

**S3_sit** · **pin** · edit from `c2/flow/C2_EX02_3_sitting.jpg`
> Change only his arms. Both hands are behind his head with the fingers loosely linked, resting lightly on the back of his head without pulling. His elbows point out to the sides. He still sits upright with a tall, straight back, his chin level and his whole face clearly visible. His knees keep their slight bend, his heels rest on the mat in exactly the same places, and his feet are a few inches apart. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

**S4_lying** · guide + backup pin · edit from `c2/EX02_lying_v2.jpg`
> Change only his arms. He still lies flat on his back. Both hands are behind his head with the fingers loosely linked, and his elbows are out to the sides, resting on or close to the mat. The back of his head rests on his hands. His knees keep their slight bend and his heels rest on the mat in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

### Clip prompts

**EX02_two_reps** · 6 s · 18 credits · start `S3_sit`, end `S3_sit`
> The teenage boy does two full sit-ups, one after the other, at the same steady pace. Each time he lowers his back, then his shoulders, until he is lying flat with the back of his hands on the mat, then raises his upper body from his hips until he is sitting upright with a tall, straight back. His hands stay lightly behind his head with the fingers linked and his elbows out to the sides; his hands do not pull his head, and his chin stays off his chest. His heels stay on the mat in exactly the same places and his knees keep their slight bend. He ends in exactly the same position he started in. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX02_rest** · 8 s · 24 credits · start `S3_sit`, end `S3_sit`
> The teenage boy is getting tired partway through his sit-ups. He lowers himself until he is lying flat and takes two breaths, his chest rising and falling a little. Then he raises his upper body from his hips until he is sitting upright, lowers himself flat once more, and comes up again with steady effort to exactly the same position he started in. His hands stay lightly behind his head with the fingers linked and his elbows out to the sides; his hands do not pull his head, and his chin stays off his chest. His heels stay on the mat in exactly the same places and his knees keep their slight bend. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

## Exercise 3: Back extension, hands behind back

**Reuse:** no clip, because his hands are beside his thighs in Chart 2. The Chart 2 face-down picture is the one to edit from.

**Timing:** 60 s / 29 reps = 2.1 s each, the fastest floor exercise. Three lifts per 6 s clip at about 1.1x plus one rest clip gives about 30.

**Form and safety:** **Booklet conflict:** "as high as possible" with fast repeats loads the lower back and neck. Safe version: chest and thighs just clear of the mat, neck in line, no yanking on the arms. Chart 2's top position was already high enough; do not ask for more.

| Likely fault | Check |
|---|---|
| Chest lifts but legs do not, or one leg leads | Frame sheet at each top: light visible under both thighs |
| Lifts shrink from first to third | Measure head and shoe height at each top |
| Linked fingers turn into one lump or extra fingers | Enlarge the hands in the still first, then every 6 frames |
| His whole body slides on the mat | `check_slide.py` with points on the shorts |
| Reads as rocking | Watch at full speed: there must be a flat moment between lifts |

Gemini (in his plan, no Flow credits) is a fair first try here: this movement starts and ends in one pose, which is where Gemini did well in Chart 2.

### Still prompts

**S5_prone** · **pin** · edit from `c2/flow/C2_EX03_1_face_down.jpg`
> Change only his arms and the angle of his head. He still lies face down on the mat with both legs straight. His arms are behind him and his fingers are linked together, resting on the back of his shorts just below his waist, with his elbows slightly bent and his shoulders relaxed. His neck is in line with his back, with his chin just above the mat and the side of his face clearly visible. His legs and shoes stay in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

### Clip prompts

**EX03_three_lifts** · 6 s · 18 credits · start `S5_prone`, end `S5_prone`
> The teenage boy does three small, smooth lifts at a steady pace. Each time he raises his head, shoulders, chest and both straight legs together until his chest and thighs are just clear of the mat, then lowers them together until he is lying flat. His hips and stomach stay on the mat in the same place. His hands stay linked behind his back and his arms stay relaxed. His neck stays in line with his back and he looks at the mat a little way in front of him. He ends in exactly the same position he started in. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX03_rest** · 8 s · 24 credits · start `S5_prone`, end `S5_prone`
> The teenage boy is getting tired. He lies flat on the mat and takes two breaths, his back rising and falling a little. Then he does two small lifts: each time he raises his head, shoulders, chest and both straight legs together until his chest and thighs are just clear of the mat, then lowers them together until he is lying flat. His hips and stomach stay on the mat in the same place. His hands stay linked behind his back and his arms stay relaxed. His neck stays in line with his back. He ends in exactly the same position he started in. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

## Exercise 4: Chin-forehead push-up

**Reuse:** the approved top picture (`EX04_top`, `c2/EX04_top_v2.jpg`) is the pin for every clip. The approved Chart 2 push-up clips cannot stand in for this movement, because the hips never lift.

**What it should look like:** the 1959 film stills in `docs/reference/rcaf-1959-stills/` (`ex4-c3-chin-08m30s6.png`, `ex4-c3-forehead-08m32s0.png`) and the booklet drawing agree: straight body with chin low in front of the hands, then hips high with the head down behind the hands, then back to the top. Charles's December 1 note on the Mark version also asked for high hips, "like downward dog". Use these as guides for position only; never as generation inputs.

**Timing:** 60 s / 15 reps = 4.0 s each, with no time to rest. With real pauses, expect about 11 to 13. See decision 1.

**Form and safety:** the risk is body weight on the head and neck. **Booklet conflict:** it says touch the chin and forehead to the floor. Safe version: both stop just above the mat; hands and toes carry the weight. The neck stays long, and the back stays flat in the hips-high position.

| Likely fault | Check |
|---|---|
| Skips the forehead part and does a plain push-up | Three separate positions must be visible on the frame sheet |
| Blends into one swooping movement | Booklet says "DO NOT do in one continuous movement". Look for a short stop at each position |
| Hands or toes slide as the hips go back | `check_slide.py`: 1 to 4 px was the approved Chart 2 result |
| Head bends sharply or presses into the mat | Close-ups of the neck in every frame of the hips-high part |
| Forehead lands in front of the hands | Compare with the film still |
| Arms grow or shoulders bulk up | Compare sleeve to wrist with the top picture |

**Order:** make `EX04_rep_a` only. If it fails, try `EX04_rep_b` once. Make the rest and hard clips only after one normal rep is right.

**Backup plan:** pin S6 and S7: top to chin 3 s, chin to forehead 3 s, forehead to top 3 s, 27 credits a rep. Hands and toes must match in all three pictures within about 5 px, or the clips will slide them.

**Fatigue pattern:** steady reps, short rest clip, a few more, rest clip again, one or two more, then the hard clip once at the end. No clip stretched.

### Still prompts

**S6_chin** · guide + backup pin · edit from `c2/flow/C2_EX04_3_bottom.jpg`
> Change only how far forward and how low he is. His body is one straight line just above the mat, with his shoulders a little in front of his hands, his elbows bent close to his ribs, and his chin just above the mat in front of his fingertips. His neck is long and in line with his back. His palms are flat on the mat in exactly the same places, and the toes of both sneakers are on the mat in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

**S7_forehead** · guide + backup pin · edit from `c2/EX04_top_v2.jpg`
> Change only the position of his body. His hips are lifted high, so his body makes an upside-down V. His back is long and flat from his hips to his shoulders, and his knees are soft. His elbows are bent, his head hangs down between his upper arms with his chin gently tucked, and his forehead is just above the mat behind his hands, not pressing on it. His hands and toes carry his weight. His palms are flat on the mat in exactly the same places, and the toes of both sneakers are on the mat in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

### Clip prompts

**EX04_rep_a** · 6 s · 18 credits · start `EX04_top`, end `EX04_top`
> The teenage boy does one push-up with three separate parts, at a calm, even pace. First he bends his elbows and lowers his whole body in one straight line, moving slightly forward, until his chin is just above the mat in front of his hands. Next he lifts his hips high and back into an upside-down V with a long back, tucks his chin gently, and brings his forehead to just above the mat behind his hands; his hands and toes carry his weight and his head does not press on the mat. Last he straightens his arms and lowers his hips until his body is one straight line, in exactly the same position he started in. His palms stay flat on the mat and the toes of both sneakers stay planted on the mat in exactly the same spots the whole time; only his ankles bend. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX04_rep_b** · 6 s · 18 credits · start `EX04_top`, end `EX04_top`
> The teenage boy does one push-up in three clear steps with a very short stop after each. Step one: with his body in one straight line he lowers himself until his chin is just above the mat in front of his fingertips. Step two: his hips rise high and move back, his back stays long, and his tucked head comes down between his arms until his forehead is just above the mat behind his hands, without pressing on it. Step three: his hips come down and his arms straighten until he is in exactly the same position he started in. His palms stay flat on the mat and the toes of both sneakers stay planted on the mat in exactly the same spots the whole time; only his ankles bend. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX04_rest** · 8 s · 24 credits · start `EX04_top`, end `EX04_top`
> The teenage boy is tired partway through his push-ups. He stays at the top with his arms straight, looks down at the mat and takes two breaths to gather himself, his back and shoulders rising and falling a little. Then he does one push-up in three parts: he lowers his straight body until his chin is just above the mat in front of his hands; he lifts his hips high and back, and brings his tucked forehead to just above the mat behind his hands without pressing on it; then he straightens his arms and lowers his hips until he is in exactly the same position he started in. His palms stay flat on the mat and the toes of both sneakers stay planted on the mat in exactly the same spots the whole time; only his ankles bend. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX04_hard** · 6 s · 18 credits · start `EX04_top`, end `EX04_top`
> The teenage boy is tired and does one last push-up in three parts. He lowers his straight body with control until his chin is just above the mat in front of his hands. He lifts his hips high and back, and brings his tucked forehead to just above the mat behind his hands without pressing on it. Then he straightens his arms with real effort, his arms trembling slightly and his jaw set, and lowers his hips until he is in exactly the same position he started in. The effort is small and realistic. His palms stay flat on the mat and the toes of both sneakers stay planted on the mat in exactly the same spots the whole time; only his ankles bend. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

## Exercise 5: Stationary run

**Reuse:** the standing intro (`p_intro.mp4`) and the gym plate. The finish (`c2/fin5_s.mp4`) can be reused if Charles does not want the new ending. The side-jump footage cannot be used.

**The existing run is too slow for Chart 3.** Chart 2's round has 147 recorded steps in about 80.6 seconds, or about 55 left-foot landings a minute. Chart 3 starts at 400. To fit 400 plus five sets of knee bends into about 6:20 he needs about 85 a minute. Speeding the old clip up about 1.5 times would look rushed, so I recommend a new run clip.

**Plan for the exercise:** 75 counts then 10 half knee bends, five times (375), then the last 25, then the finish. That follows the data file's `tipCountingSteps` ("finishing up with any left over steps"). Estimate: 400 / 85 = 4:42 of running, plus about 1:40 for knee bends and stops = about **6:22**.

**Pins:** `RUN_82` is frame 82 of `p2_round.mp4`, where the Chart 2 intro hands over to the run and where the finish begins. Every clip here starts or ends on it or on S8, so they all meet on identical pictures. Edit S8 from that frame, **not** from the Chart 2 jump stills, which show him about 5% smaller.

**Ten bends:** the clip asks for five; use it twice. AI clips miscount, so cut on the standing moments and count ten in the finished film. The 12-second `jumpWindowSeconds` in the data is the app's pacing aid, not a booklet number.

**Form and safety:** knees no deeper than a right angle (booklet: about 110 degrees), knees over toes, back upright. Heels lift only as he reaches full height; the front of the shoe stays down. No conflict with safe form.

| Likely fault | Check |
|---|---|
| Turns into a full squat or a jump | Measure the knee angle at the lowest frame; front of both shoes never leaves the floor |
| Knees fall inward | Front view at each lowest frame |
| Heels never lift | Close-up of the shoes at each top |
| Run clip comes out at the wrong pace | Count left landings in the 8 s; about 11 is the target |
| Same 8 seconds repeated looks like a loop | If it shows, make a second run take (24 more credits, or Gemini) |
| His size changes between run and bends | Measure head to shoe on both sides of each join, within about 1% |
| Window flash by his face | Check every frame at the top of each bend |

### Still prompts

**S8_hips** · **pin** · edit from frame 82 of `p2_round.mp4` (the run frame, his size in the run)
> Change only his pose. He stands tall and still on the same spot, with both feet flat on the floor and close together, his legs straight, and both hands resting on his hips with his elbows out to the sides. He looks straight ahead in the same direction as before, mouth closed. He stays exactly the same size in the picture. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

**S9_bend** · guide + backup pin · edit from S8
> Change only his legs and hips. His feet are close together and flat on the floor in the same places. His knees are bent about halfway, clearly less than a right angle, and point the same way as his toes. His back is upright and straight, his hands are on his hips, and his head is level. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

**S10_finish** · **pin** (if Charles wants the new ending) · edit from last frame of `p_fin.mp4`
> Change only his pose and expression. He has just finished a long workout. He is bent forward a little from his hips with a long back, both hands resting on his thighs just above his knees, his arms straight and his knees soft. His head is lifted and he looks into the camera with a small, tired, happy smile. His cheeks are flushed pink. Both shoes stay flat on the floor in exactly the same places. Keep his face, hair, age, height and slim average teenage build the same, with slim soft legs and arms and no visible muscle definition. Keep the white T-shirt with navy collar and navy sleeve rings, navy gym shorts, white socks and navy high-top sneakers on both feet. His arms, hands and fingers stay exactly the same length and size. Keep the gym, the mat, the lighting, the camera position and the framing exactly the same.

### Clip prompts

**EX05_run** · 8 s · 24 credits · start `RUN_82`, end `RUN_82`
> The teenage boy runs lightly in place at a brisk, steady pace, close to three steps every second. His feet lift only about four inches off the floor, one after the other, and land softly under him. His arms stay bent and relaxed and move naturally, close to his body. He stays on the same spot on the floor and stays the same size. The movement is continuous, with no pause, and he ends in exactly the same position he started in. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX05_run_to_stand** · 3 s · 9 credits · start `RUN_82`, end `S8_hips`
> The teenage boy runs in place for two or three more light steps on the same spot, slows down and stops with his feet close together and flat on the floor. As he stops he places both hands on his hips and stands tall, exactly as in the end image. He stays on the same spot and stays the same size. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX05_bends** · 8 s · 24 credits · start `S8_hips`, end `S8_hips`
> The teenage boy does five half knee bends, one after the other, at the same steady pace. Each time he bends his knees about halfway, clearly less than a right angle, with his knees pointing the same way as his toes and his back upright and straight. Then he straightens his legs, his heels lift an inch off the floor as he reaches full height, and his heels come down again. His hands stay on his hips and his head stays level. His feet stay close together in exactly the same spots and the front of each shoe never leaves the floor. He ends in exactly the same position he started in. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX05_stand_to_run** · 3 s · 9 credits · start `S8_hips`, end `RUN_82`
> The teenage boy lowers his hands from his hips, bends his arms, and goes straight into a light run in place on the same spot, lifting one foot and then the other about four inches off the floor, ending exactly as in the end image. The movement is continuous, with no pause. He stays on the same spot and stays the same size. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

**EX05_finish** · 6 s · 18 credits · start `RUN_82`, end `S10_finish`
> The teenage boy is at the very end of a long workout. He runs two last tired steps in place, slows down and stops with both feet flat on the floor. He bends forward a little from his hips with a long back, rests both hands on his thighs just above his knees and takes two deep breaths, his shoulders rising and falling. Then he lifts his head, looks at the camera and gives a small, tired, happy smile, exactly as in the end image. He stays on the same spot and stays the same size. Same teenage boy, same face, age, height and slim build the whole time. Natural skin, hair and fabric detail. Everything happens at normal real-life speed. He does not speak. The camera is on a locked tripod and never moves or zooms. The gym, mat and lighting do not change.

## Narration

Source: the approved Chart 2 wording in `ROBBIE_CHART2_PREP.md`, checked against the transcript in `aud2/asr.json`. Two things to know: the recorded line 1 says "lift up a little and touch it once more", and line 3 was re-recorded after that transcript was made, so the transcript still has the old wording.

**Keep as recorded:** "Halfway there! Keep it steady." / "Ten seconds to go!" / "And rest." / "And back to the run!" / "Last round! Finish strong!" Also the fanfare, both exercise tunes, the run tune and the sound effects.

**Record new: 7 lines and 2 calls.** Drafts, for Charles to approve. Same narrator ("Andrew - Fifties Announcer") and model as before.

- **Opening:** Welcome back! So, you've finished Chart Two. Well, that's something to be proud of! Now it's time for Chart Three. The same five exercises, the same eleven minutes, but a little quicker, and a few new twists. Robbie's ready. He's been working hard! Now remember, Robbie's here to show you how. The count is up to you, so go at your own pace, and if you run short of breath, ease up. All set? Then let's begin!
- **1:** Exercise number one: toe touching! Two minutes. Feet apart, arms up high. Bend those knees, and touch the floor outside your left foot, then between your feet, then outside your right foot. Now stretch up tall, and bend gently backward. Halfway through, we'll start from the other side. And... begin!
- **2:** Exercise number two: the sit-up! One minute. This time, your hands go behind your head. Lie flat on your back, and let your knees bend a little. Now sit all the way up, and lower yourself down again. Keep your feet on the floor, and don't pull on your neck. And... begin!
- **3:** Exercise number three: the back extension! One minute. Roll over, face down, and clasp your hands behind your back. Now raise your head, your shoulders, your chest, and both legs, all together! Keep those legs straight. Just clear of the mat is plenty. And... begin!
- **4:** Exercise number four: here's a new one! The chin-forehead push-up. One minute. Lower your chin toward the floor, in front of your hands. Now lift your hips, and bring your forehead down behind your hands. Then straighten your arms. Chin, forehead, up! Keep the weight on your hands, never on your head. And... begin!
- **5:** And now, the big one! Exercise number five: running in place. Six minutes. Lift your feet about four inches, and count each time your left foot lands. At seventy-five, stop for ten half knee bends. Hands on your hips, back straight, bend your knees about halfway, then up you come, onto your toes. Then it's right back to the run. Here we go!
- **Close:** And there you have it! Chart Three, all eleven minutes of it. That's hard work, Robbie, and well done! And well done, you. Same time tomorrow?
- **New call, Exercise 1 halfway:** Halfway there! Now start from the other side.
- **New call, knee bends:** Ten knee bends! Hands on your hips!

If the centre press ends up in the film, add "press once more" to line 1. If the new ending is used, "And rest" still fits. ElevenLabs cost: Chart 2's whole audio job was 2,176 credits including a new tune, so expect less. That is an estimate.

## What is fixed to Chart 2 in the scripts

Put these in one settings file per chart (for example `chart3.json`), and copy the scripts rather than editing the finished Chart 2 versions.

| File | Written in for Chart 2 | Becomes |
|---|---|---|
| `chart2.py` | Folders `c2/`, `c2a/`, `aud2/` | Chart folders |
| | `L1_v5`, `L2_s`, `L3_s`, `L4_v6`, `round5_s`, `intro5_s`, `fin5_s` | Clip list per exercise |
| | "CHART 2" on cards; exercise names list; title card image | Chart number; names from the data file (film currently says "Running in place", data says "Stationary run") |
| | `FL` flush levels and face sizes; run .35 to .75; finish .75 to .60 | Flush table |
| | `L2clip`, `hero1` to `hero4`, start points 14, 10, 8, 20, and the 13.9 s opening cue | Key-frame and cue table, set from the new transcript |
| | One loop repeated for exercises 1 to 3; finished take only for exercise 4 | A finished take for exercises 1 to 4, since all now change partway |
| | Rounds worked out from total time | 5 rounds of 75, plus the last 25 |
| `mix2.py` | Coach-call cut times (0 to 2.0, 2.6 to 4.05, and so on); `calls` file | Call table from the new transcript |
| | Jump call placed on `js` and `je`; landing code 9 | Knee-bend call; no landing sounds |
| | `R[2]` halfway call and `R[3]` last-round call | Worked out from the number of rounds |
| | Same halfway call for exercises 1 to 4 | Different one for exercise 1 |
| | Music start points and 370 s run tune | Check against new lengths |
| `round5.py` | All frame numbers; three jumps repeated to ten | Rewrite for run, stop, bends, run |
| `head23.py`, `head5.py` | File names and face start points | Settings |
| `flush.py` | Nothing | Reuse as is |
| `ex4v6.py` | Clip names, mat outline, face start point, order of reps | Copy as the pattern for exercises 2, 3 and 4 |
| `check_slide.py` | Four hand and toe points for the push-up | One set per exercise |
| `seams.py`, `qa2.py`, `thumb2.py`, `board2.py` | File names, check times, "CHART 2", poses | Settings |
| `tools/robbie-preflight.js` | `rel` points to `chart2_flow_inputs_TEST.json` | Take `--chart 3`, allow only known files, default to Chart 2 |
| | One budget figure inside the manifest | New `chart3_flow_inputs_TEST.json` with its own budget and Charles's approval words |

`steady_join.py`, `steady.py`, `steady_long.py`, `check_loop.py`, `blend_loop.py`, `film.py` and `lead.py` can be reused; the area he moves in and the clip names are given when you run them.

**Leave these to fixed code, not to judgement each time:** rep counts and times read from the data file, credit total, picture fingerprint (SHA-256) check, banned prompt words, slide measurement, join measurement, rep count in each finished take, and a check that no clip plays backwards or is slowed down.

## Order of work

1. Charles answers the decisions below.
2. Look at the December 13 Drive pictures. Keep, fix or reject each one.
3. Make the missing pictures in Flow, one at a time. Pins first: S3, S5, S8, then S10 if wanted. Guides only as needed.
4. Add the Chart 3 manifest and the preflight setting, and commit them. The preflight needs a committed manifest.
5. **Exercise 4 first:** one clip, 18 credits. It decides whether the plan holds.
6. Finish Exercise 4 and send **that one exercise** to Charles.
7. Then exercises 1, 5, 3 and 2, each checked before the next. Exercise 1 is the second hardest.
8. Record narration. Make the storyboard with real times.
9. Build flush: none in exercise 1, rising slowly, strongest at the end of 4, the end of the run and the finish.
10. Build the film, mix, run all checks, send it to Charles. TEST until he accepts it.

## Cost

Flow charged 3 credits a second in every Chart 2 plan (3 s = 9, 4 s = 12, 6 s = 18, 8 s = 24 at 720p).

| Exercise | New pictures | New clips | Credits, first pass |
|---|---|---|---|
| 1. Toe touching | 2 | 2 | 36 |
| 2. Sit-up, hands behind head | 2 | 2 | 42 |
| 3. Back extension, hands behind back | 1 | 2 | 42 |
| 4. Chin-forehead push-up | 2 | 4 | 78 |
| 5. Stationary run | 3 | 5 | 84 |
| **Total** | **10** | **15** | **282** |

- Chart 2 used 228 credits for 17 paid clips, and several were not used in the film. Allowing about 40% for retakes gives **about 390**.
- Without the new ending: 264. With the run and back extensions made in Gemini: about 198 (also without the new ending).
- Charles said on December 31 that he had 690 credits usable until January 8. Some of Chart 2 was made after that, so **check the balance in Flow first.**

## Decisions for Charles

1. **Match the counts, or keep a natural pace?** He has said reps should stay inside the chart's range. *Recommendation:* meet the lowest level (24, 20, 29 and 400 steps) in exercises 1, 2, 3 and 5, and let the push-ups fall to about 11 to 13 instead of 15, so the pauses are real and the form is safe. The narrator says the count is up to you.
2. **Chin and forehead: touch the mat or stop just above it?** *Recommendation:* just above, with no weight on the head.
3. **New ending, hands on knees, then looks up and smiles?** This was his idea. *Recommendation:* yes, one picture and one 18-credit clip.
4. **A new, quicker run clip?** *Recommendation:* yes. Keep the same intro.
5. **Budget.** *Recommendation:* a limit of 400 credits for Chart 3, with a stop after the first Exercise 4 clip. No approval to spend on Chart 3 is recorded.
6. **Narration drafts above.** *Recommendation:* approve the wording before recording.

## Not found or not checked

- The December 13 Robbie Chart 3 pictures: names and dates seen, **images not seen**. What each one shows is a guess from its name.
- Current Flow credit balance.
- Whether Flow can do three touches, two sit-ups, three lifts or five bends correctly in one clip. **None of these prompts has been tested.** Chart 2 only proved one rep per pinned clip.
- Whether 1.1x to 1.2x speed will look natural here. Chart 2 used more in Exercise 1, but these movements differ.
- Left-foot rate of the old run is worked out from the step file. 28 of the 146 run steps per round were placed by even spacing, according to the workflow note.
- Shoe alignment between the two Exercise 1 pictures was judged by eye.
- Form notes come from the project's rules, the booklet and the 1959 film. No coach or clinician has reviewed them.
- The brief calls Charts 1 and 2 approved. The repo copy of `ROBBIE_CHART2_PREP.md` still says Chart 2 is waiting for Charles; it needs updating.
- `GENERATION_PREFLIGHT.md` blocks Chart 3 video, but that section is for Mark. Robbie uses `robbie-preflight.js`. No written Chart 3 clearance for Robbie was found.
