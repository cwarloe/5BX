# Exercise 5 transition handoff and traveler — v1.x TESTING

Updated 2026-11-28. **Superseded as the live transition path on 3 December 2026.** The current draft T1 (run to scissor) and T2 (scissor to run) Grok Imagine kit, prompts and stills are in [EX05 transitions Grok Imagine kit](https://drive.google.com/drive/folders/1LlF4eCamDOHVRTNFAlxYvSxY_4GFO0pL) and in [photo-traveler/RECIPE_keyframe_loop.md](../../photo-traveler/RECIPE_keyframe_loop.md). For T1, `@image2` should be SCISSOR_START (Drive `1wQR9XM_hzDDaRgj3JljynUfSNjM5SG3n`). Charles runs Grok Imagine. The November 28 cue-card plan, older stills and prompt seeds below are kept as history. Do not rename any asset version 2 until a new finished video is accepted and posted.

## Current plan (November 28, historical)

Keep the production simple. Between 75 two-count running-in-place steps and 10 scissor hops, show a short cue card with the next starting pose. Do not require a seamless animated exercise-to-exercise transition for the current release.

The working [one-page transition traveler](https://drive.google.com/file/d/1Rylbrgh-qhROeAnvDHbKU9zJbYXQrIFQ/view) shows the card and both optional four-step changeovers. The [transition test folder](https://drive.google.com/drive/folders/1-69E-DOlS6F_m-BJIxxqJe8k77E0qSBy) holds individual images. Every image is **TEST ONLY**.

## Four storyboard anchor images

| ID | Meaning | Current image | PNG status |
| --- | --- | --- | --- |
| A | Last frame of run before scissors | [High-detail A](https://drive.google.com/file/d/1U84tN-IfP0BwMKxeIdt3Ylt7YiVsWeZL/view) | Generated as a square still; not yet approved or framed for video |
| B | First scissor stance after run | [High-detail B](https://drive.google.com/file/d/1D0QQH2HMjztGOdfmudyAfFxmiw1cGB2f/view) | Generated as a square still; not yet approved or framed for video |
| C | Last scissor stance before run | [Source crop C](https://drive.google.com/file/d/1J6bD4-_cwElzD3fzfIpHlzyT_chJHVi_/view) | Needs individual high-resolution generation if used |
| D | First running stance after scissors | [Source crop D](https://drive.google.com/file/d/1xoabLIcgYeWxACCqkhz4bkHvE4jr4IMZ/view) | Needs individual high-resolution generation if used |

Pairs: **A → B** for run to scissors; **C → D** for scissors to run.

Reference sequence cards: [Run → scissors](https://drive.google.com/file/d/12SN1ORTbzyptbD_E6k-jsBDNqTnVt4ZF/view) and [Scissors → run](https://drive.google.com/file/d/1QoaH_zmW9UD6dyDi33MpVRS7LrI2J_SM/view). A simple [scissor cue card](https://drive.google.com/file/d/1bG43CiN5EuqTH8VDau0Pz7s4p8Ggwnol/view) uses olive, orange and cream. None are approved final assets.

## Traveler and storyboard rule

Every storyboard row should show:
1. Source still or current master ID, plus exact image link.
2. State: **GENERATED TEST**, **SELECTED FOR PNG**, or **APPROVED**. Never confuse these.
3. Whether a separate full-resolution PNG is required.
4. For any transition: the **last frame before it**, **first frame after it**, and which two anchor images define it.
5. Camera view, Mark scale, white background, and any continuity note.

An approved reference card does not automatically mean its individual full-resolution photos have been generated or approved. Keep both states visible.

## Optional future video workflow

This is for a later continuous-video version, **not the current release**:

1. Generate and review the repeatable exercise motion.
2. Choose the exact **last frame of that loop** before writing a transition prompt. A guessed generic end pose is not enough.
3. Choose the next activity's first approved frame.
4. If Grok or Flow supports the needed image-guided extend operation, extend from that exact ending frame for roughly 4–6 seconds toward the next pose. Keep the same Mark, camera, light, screen-right direction, outfit, and scale. Let feet, knees, arms, and momentum change gradually.
5. Inspect the seam, hand/foot anatomy, age drift, and final frame. Reject a hidden hard cut or sudden camera change. Record the actual accepted last frame and resulting next start frame.
6. If this path is not clean, use the simple cue card. No exercise-to-exercise video transition is required today.

### Future prompt seed — run to scissors

> Extend the accepted final running frame toward approved scissor starting frame B over a short, natural changeover. Mark slows his easy jog, lowers the raised foot, brings his feet near each other, opens his relaxed arms outward about 45 degrees for balance, then makes a small split stance. Keep the same youthful Mark from the approved v1.5G white master, the same fixed 35–45-degree three-quarter camera, white background, full-body scale, shoes, wristband, clothing and lighting. No hard cut, body teleport, extra limb, adult physique, track, jump stunt or new camera.

### Future prompt seed — scissors to run

> Extend the accepted last scissor frame C toward approved first running frame D. Mark finishes a small hop, lets his feet gather under him, folds his arms gradually from relaxed balance to easy running elbows, then starts a comfortable jog-in-place step. Preserve the same boy, white studio, camera, scale, contact shadow, face, shoes and right wristband. The movement should flow, not cut or transform suddenly.

Use these as prompts only after the correct actual final loop frame and next start image are known. A loop's true ending determines what comes next.

## Mandatory identity gate for individual PNG generation

The transition traveler uses **pose candidates**, not final identity references. Some generated stills have extra-tight curls, excessive hair volume, or slight face/age changes. These are known defects, even where the motion pose is useful.

For **every** new individual high-resolution PNG:
1. Attach the current approved Mark v1.5G white-studio master (Drive ID `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`) as an actual image reference. Do not rely on words, a source-card crop, or a remembered description instead.
2. Use the selected storyboard image **only** for joint positions, camera, scale, light and framing. It must not override the approved boy's face, haircut or body.
3. Require the master’s soft youthful face and lighter, natural loose curls. Keep the sides and back short with a gentle scissor-cut taper, ear tops visible, no high skin fade, no bulky or tight ringlets, and no fluffy neckline.
4. Compare the resulting **face and hair directly with the master**, plus age/build, right wristband, lace-lock shoes and full-body proportions. Mark failed details as TEST ONLY and rerun just that still, without rebuilding an entire movement card.
5. Log the exact master ID, pose image ID, prompt, result link and QA state in the traveler. Only a passed high-resolution PNG may enter a video generation handoff.
