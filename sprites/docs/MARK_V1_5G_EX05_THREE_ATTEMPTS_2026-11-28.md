# Chart 1 - three attempts for each unfinished leg sequence

> **ARCHIVED — superseded 2026-11-30.** Attempt history/form lessons only. New work across all charts uses actual Mark v1.6, never these old source images. [Archive policy](../../photo-traveler/archive/PRE_MARK_V16_ARCHIVE.md).

Date: November 28, 2026 (Denver). Status: **All six attempts are diagnostics. None is approved.** No video was made.

## Source check

- GitHub `main` before generation: `75bd8946a4fcde1c0ce2557fc79d67a83a4296e1`. Read `AGENTS.md`, `CLAUDE.md`, open work items, the current Drive traveler, and the card QA ledger.
- Identity input on **every** attempt: approved Mark v1.5G WHITE master, Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`, SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`.
- Run pose input: white four-phase card, Drive `1RmI2f8kKtRStcL9M596yHIFr8pXP3nGe` (camera and motion guide only).
- Scissor pose input: white six-phase card, Drive `11-qZjVdIGFykAHoyeBRGyXNKGj2OmT2y` (stride and camera guide only).
- Attempt 3 used an extra red/blue leg diagram. It is a diagnostic, not a production character source.
- Image method: ChatGPT built-in image generation, white studio stills. No Flow or Grok credits and no videos.

## Results

| Exercise | Attempt | Method | Result | Keep for production? |
| --- | --- | --- | --- | --- |
| Run (05A) | 1 | Two opposite steps in one prompt | Both panels seem to raise the near leg. | No |
| Run (05A) | 2 | One far-leg step | The raised leg still appears near the camera. | No |
| Run (05A) | 3 | Two steps with a red/blue leg guide and sock stripes | Sock colors switch, but the body pose repeats. Color alone does not prove leg ownership. | No |
| Scissor (05B) | 1 | Two opposite landing stances in one prompt | The lead leg appears unchanged. | No |
| Scissor (05B) | 2 | One far-leg-leading stance | The image looks plausible, but one frame cannot prove the near/far swap. | No |
| Scissor (05B) | 3 | Two stances with a red/blue leg guide and sock stripes | The color marks switch. The leg geometry remains almost the same. | No |

## What worked

- The white studio stayed clean.
- The face, hair, clothes, and shoes stayed reasonably close to Mark v1.5G.
- Small color marks helped expose a false success: the model can change a stripe without moving the correct leg.

## Age drift - what we observed

Some Exercise 5 retries look older than the approved Mark master. The jaw or brow can look harder. The shoulders and arms can look stronger. **Every retry in this batch used the approved v1.5G master again.** We did not feed one generated retry into the next.

Possible causes, **not proven facts**:

- The older white pose cards may pull the body toward an older or more athletic look.
- A new camera angle and a hard leg pose force the model to rebuild the body.
- A long prompt may not preserve every identity detail while the model tries to fix the legs.

Use this check after each image: same face shape and freckles, same hair taper, soft jaw, narrow shoulders, plain untoned arms, flat torso, same shoes and right wristband. Reject age drift even if the foot pose looks good. Use a verified pose source for geometry. Keep the approved v1.5G master as the identity source. Do not use rejected pixels as reference input.

## What to try next

1. Use a real, simple pose source that already shows the correct left/right leg positions. A short human demonstration or a controlled 3D rig may be better than text or a stick diagram.
2. Make one high-quality still for each opposite position. Check the legs **before** making a multi-panel card.
3. Use the approved Mark master with every attempt. Keep age and body checks separate from movement checks.
4. Do not start videos. Keep 05A and 05B on HOLD until a real leg swap is visible.

The exact submitted text for every attempt is in `prompts/`. The images are in this folder. Do not reuse rejected image pixels as new production inputs.

## Exact generation prompts

These prompts are long because the leg ownership and identity rules are explicit. The short results above are the human review.

### EX05A Attempt 1 - paired steps

```text
Use case: photorealistic-natural. Asset: 5BX Chart 1 Exercise 05A v1.x two-frame diagnostic still, white studio. Image 1 is the approved Mark v1.5G four-view identity master and controls face, age, body, hair, outfit, and shoes. Image 2 is an older white running card, used ONLY for side-on camera perspective and the idea of running in place, NOT for identity or the exaggerated high knee.
Create TWO photos side by side. Same ordinary 12–13-year-old pale, soft, non-athletic middle-school boy Mark, same exact height and camera, facing screen right, 3/4 side view. His small scissor-cut taper, soft brown curls, freckles, blue matte tank, loose charcoal shorts, gray shoes with restrained yellow lace locks, black band on HIS RIGHT wrist are consistent.
LEFT PHOTO: Mark stands with his ANATOMICAL LEFT shoe fully planted on the white floor; his ANATOMICAL RIGHT shoe is the ONLY raised shoe, ankle about FOUR INCHES above the floor, right knee naturally bent. Camera looks at Mark from his RIGHT side, so the RIGHT raised shoe is nearer the camera.
RIGHT PHOTO: Exact opposite physical leg ownership: Mark's ANATOMICAL RIGHT shoe is fully planted; his ANATOMICAL LEFT shoe is the ONLY raised shoe about FOUR INCHES, knee bent. This left raised shoe is farther from the camera and partly hidden behind the front leg. Both legs must visibly change their roles.
Neither image is a high-knee drill. His head is in frame, body proportion about seven heads tall, relaxed small arm swing, no defined deltoids, no muscles, no tan, no adult face. Pure white seamless studio with contact shadows. No text, lines, labels, graphics or props. Two distinct opposite planted-foot poses, not two copies of one pose.
```

### EX05A Attempt 2 - single far-side step

```text
Use case: photorealistic-natural. Make ONE standalone full-body white-studio diagnostic still of Mark doing a tiny running-in-place step. Image 1 is the exact owner-approved Mark v1.5G master and controls identity, hair, body, clothes, footwear, skin. Image 2 is an older white run card for relaxed running stance only; it has a known repeated-leg error, so do not copy its raised-leg identity.
Camera: from Mark's RIGHT-rear quarter, looking toward his right cheek as he faces screen right. This camera sees his RIGHT leg nearest the viewer, and sees his LEFT leg farther away. Place the anatomical RIGHT LEG nearest the viewer fully straight and weight-bearing with the RIGHT SHOE FLAT on the floor. Place the anatomical LEFT LEG on the far side, raised with its LEFT SHOE about four inches above the floor and slightly forward of the planted right shoe so the far shoe is visibly separate, left knee softly bent. The near right shoe must NOT lift. One grounded foot, one opposite airborne foot. Full body and both shoes entirely visible.
Subject: ordinary pale 12–13-year-old middle-school boy, exact soft youthful face and haircut from master, loose charcoal shorts, medium-blue tank, pale soft arms, gray lace-lock shoes with muted yellow detail, one black band on HIS RIGHT wrist. Relaxed small natural arms; no sprint/high-knee exercise, no V-taper, no muscular shoulders, no tan. Pure white seamless with only slight floor contact shadow. No labels, panels, props, or logos. Generate one distinct frame, not a sequence.
```

### EX05A Attempt 3 - color pose guide

```text
Use case: photorealistic-natural. Diagnostic 2-panel image for 5BX Chart 1 run-in-place. Three attached images: (1) Mark v1.5G approved white studio identity master, ABSOLUTE authority for person; (2) older white running card as general camera/framing reference only, NOT raised-leg identity or athlete body; (3) SIMPLE RED/BLUE POSE DIAGRAM, ABSOLUTE authority for which ANATOMICAL leg is raised in each panel. Translate Image 3's colored stick legs into real photographic legs.
Make two full-body photographs, LEFT panel pose A and RIGHT panel pose B as drawn in Image 3. Both show same ordinary 12–13-year-old Mark facing screen right with camera at his RIGHT side, white studio, blue tank, charcoal loose shorts, gray youth lace-lock running shoes, dark socks, black RIGHT wristband. In left panel the anatomical RIGHT/near leg raises softly, and anatomical LEFT/far shoe plants flat. In right panel the anatomical LEFT/far leg raises softly, and the anatomical RIGHT/near shoe plants flat. Opposite foot must visibly switch. Raise foot only about 4 inches; bend knee naturally, no high-knee action. The running arms have small relaxed swing; no muscles or mature jaw.
For this diagnostic ONLY, add a thin RED strip on the RIGHT sock and a thin BLUE strip on the LEFT sock in both panels, so a reviewer can track each leg. Other than these tiny sock strips, keep authentic dark socks, original gray shoes and muted yellow lace locks. Do not copy pose guide as drawn figure: deliver photorealistic Mark, no text, borders, labels, arrows or props. Same camera, same scale, head and feet entirely visible. Reject repeated near-leg lift.
```

### EX05B Attempt 1 - paired lead stances

```text
Use case: photorealistic-natural. Asset: 5BX Chart 1 Exercise 05B v1.x two-frame diagnostic pose sheet. Image 1 approved Mark v1.5G four-view identity master governs face/age/build/outfit. Image 2 older white six-phase scissor sequence guides the SIDE CAMERA and small fore-and-aft step only; do NOT repeat its leading-leg error or overly athletic arms.
Create TWO full-body white-studio photographs side by side, same subject Mark and camera, right-facing profile seen from his right side. An ordinary slightly soft 12–13-year-old boy, pale face with freckles, short scissor-taper brown loose curls, soft untoned arms, blue tank, loose charcoal shorts, gray lace-lock shoes and black wristband on RIGHT wrist. Head and shoes entirely visible.
LEFT PANEL: The right leg, which is NEAR the camera, leads forward to SCREEN RIGHT, right shoe flat on floor. The anatomical left leg, farther from camera, trails behind to SCREEN LEFT, toe lightly on floor. Moderate comfortable stride, not a split.
RIGHT PANEL: Reverse the legs, not the camera: the LEFT leg farther from camera must lead forward to SCREEN RIGHT, with left shoe flat on floor. The RIGHT leg NEAR the camera must trail behind to SCREEN LEFT, toe lightly on floor. This means the nearer thigh and nearer shoe shift to the REAR in the second image. Show clear occlusion and natural depth ordering, not mirrored copies.
Keep both feet on ground. These are two opposite landing stances only; no midair frame yet. Small relaxed counterbalancing arms below shoulder height, no 90-degree pose, no gymnast leaps. Same soft middle-school body, no visible muscles, no tan, no long rigid legs. Pure white studio. No text, labels, arrows or props.
```

### EX05B Attempt 2 - single far-leading stance

```text
Use case: photorealistic-natural. Make ONE standalone full-body white-studio diagnostic landing pose for a gentle scissor hop. Image 1 is the approved Mark v1.5G master and controls identity, age, proportions, hair, clothes and shoes. Image 2 is an older six-pose white scissor sheet for stride size and camera distance only; its leading-leg alternation is unreliable, so you must not copy the near-leg-forward stance.
Mark faces screen RIGHT, camera at waist height from his RIGHT-rear quarter. His anatomical RIGHT leg and black wristband RIGHT arm are NEAR the camera. The RIGHT leg must TRAIL BEHIND his hip toward SCREEN LEFT. Its RIGHT SHOE rests lightly on the toes at SCREEN LEFT, right heel slightly raised. His anatomical LEFT leg must LEAD in FRONT of his hip toward SCREEN RIGHT, farther from the camera, LEFT SHOE planted flat at SCREEN RIGHT. Viewer must see right trailing thigh/shoe in the near foreground and left leading thigh/shoe farther away, clear depth order. This is the opposite of right-leg-forward stance. Both feet grounded, comfortable modest stride, no airborne split, no run, no athletic lunge. Compact arms lower than shoulder height, torso upright.
Same ordinary 12–13-year-old pale, untoned, soft-faced Mark, freckles, modest loose curls with scissor taper, blue tank, charcoal shorts, gray youth lace-lock shoes, right wristband. Head and both shoes visible, pure white studio. No text, labels, props, or other subjects. Generate one correct opposite landing stance.
```

### EX05B Attempt 3 - color pose guide

```text
Use case: photorealistic-natural. Diagnostic 2-panel image for 5BX Chart 1 gentle scissor hops. Three images attached: (1) approved Mark v1.5G four-view white studio MASTER controls identity, build, face, hair, skin, outfit; (2) older six-pose white scissor card for comfortable stride/camera only, its repeated leading-leg error must NOT be copied; (3) RED/BLUE TWO-STANCE POSE GUIDE controls exact anatomical leg order.
Translate the two colored skeletal stances in Image 3 into two realistic full-body photographs of SAME ordinary 12–13-year-old Mark, facing screen RIGHT, camera from his RIGHT side, white seamless background. Panel A: ANATOMICAL RIGHT/NEAR leg forward to screen right, right shoe flat, LEFT/FAR leg behind, left toe touching. Panel B: ANATOMICAL LEFT/FAR leg forward to screen right, left shoe flat, RIGHT/NEAR leg behind, right toe touching. The two stance silhouettes must be opposite: red right leg goes from FRONT in A to BACK in B while blue left leg goes from BACK in A to FRONT in B. Do not simply mirror the whole person or change camera. Small comfortable stride, soft bent knees, upright body, arms below shoulder height.
For diagnostic tracking ONLY, put a narrow RED stripe on the RIGHT dark sock and a narrow BLUE stripe on the LEFT dark sock, same colors in both panels. Keep all shoes gray with yellow lace locks, no other clothing edits. Same youthful soft-faced pale Mark with modest curls and scissor taper, no defined arms, no athletic legs, no tan, no head shrink. Full head and both shoes within frame. No text, labels, borders, arrows or diagram graphics in photographic output.
```
