# Mark v1.6 (Look 1 asset revision 7): EX02 partial sit-up generation and QA

**Date:** 2026-11-29 America/Denver. **Stage:** project v1.x TEST only.
This log preserves the exact image-model instructions used for the corrective independent EX02 start/upper pose pair, now part of the official Mark v1.6 current reference set. It is not the current v1.5G production-input manifest.

## Inputs

1. Revision-6 frame 06_supine_situp_start.png: bent-knee error reference (SHA-256 f7276701987dc736483e9f54a251272cde2f7c331e62d30596b22757a1de8726).
2. Revision-6 frame 01_front_a_pose.png: identity/body anchor (SHA-256 1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe).
3. Revision-6 frame 05_face_master_closeup.png: face/hair anchor (SHA-256 c2344b39fee56d968b5752e6e608fa1d91f0e5cfcf222fc555d0e3e59d6a41db).
4. Each later correction used the preceding generated version as its sole edit input.

**Production-warning:** These are Look 1 revision-6 references, not the pinned v1.5G Drive master. Per current AGENTS.md, do not treat this experimental-generation method as a compliant production preflight.

## Attempt A — new flat straight-leg START

Input order: revision-6 bent-knee EX02, front anchor, face anchor.
Result: straight legs and flat back, but CFC appeared on the near/right-side shorts leg, **REJECT for logo orientation until retouch**.

~~~text
Use case: identity-preserve. Create a high-resolution photorealistic individual 5BX PARTIAL SIT-UP start pose reference, NOT a bent-knee crunch. Image 1 is the pose/wardrobe/camera edit target, but its bent legs are incorrect and MUST be changed. Images 2 and 3 are exact identity, apparent age, hair, body proportions and expression anchors for the SAME boy Mark, approx 12–13 years old. The final shot: exact side profile of Mark lying SUPINE fully flat on a seamless pure white studio floor, head toward image LEFT, shoes toward image RIGHT. Whole body visible head to toes, uncropped, long wide landscape composition (roughly 2.1:1), plenty of blank white around feet. HEAD, SHOULDERS, UPPER BACK, LOWER BACK, BUTTOCKS, BOTH STRAIGHT LEGS and HEELS all resting on the floor. Legs fully extended straight out horizontally from hips to heels, knees NOT BENT AT ALL, thighs and calves forming a straight continuous line, feet relaxed upright in matching blue low-top running sneakers. Arms relaxed straight along his sides, hands resting naturally beside upper thighs. Side view face looks upward naturally, not toward camera, calm neutral approachable. Exact blue medium-bright unringed tank, soft light grey notched coach shorts with thin blue piping ONLY on the slanted front pocket opening; small italic CFC on wearer's anatomical LEFT FRONT hem only if that surface is visible. Two normal-size matching well-worn-in-but-clean blue mesh trainers with same pattern on both shoes (moderate diagonal mesh/side stripe, NOT geometric variant), subtle warm yellow lace locks, grey socks, very pale grey outsole, slightly used fabric. Exact youthful body: average soft middle school build not taller/older/thinner or muscled, no visible body hair, short slightly messy largely straight brown top, ordinary short sides no curls, perms or locks. Natural fabric wrinkles, real skin and shoes, not wax figure. Soft contact shadows beneath entire body. Absolutely do not bend either knee, do not sit up, do not turn hips, do not put hands on knees, no mat or text. This is the bottom/start keyframe from which ONLY head and shoulders will lift slightly for a partial sit-up.
~~~

## Attempt B — small upper-back LIFT

Input order: generated Attempt A START, front anchor, face anchor.
Result: upper head/shoulder lift with straight legs, but near-side CFC remained, **REJECT for logo orientation until retouch**.

~~~text
Use case: identity-preserve, precise pose transition. Edit IMAGE 1 into a companion UPPER/PARTIAL LIFT frame of the EXACT SAME 5BX partial sit-up exercise, preserving camera, age, clothes, facial features, limb lengths, shoes and white backdrop nearly pixel-identically everywhere except the neck, head, shoulders, and upper thoracic back. Images 2–3 are authoritative identity anchors: Mark, a 12–13-year-old middle-school boy with same youthful soft physique and short messy-but-mostly-straight brown hair, no curls/perms or adult facial characteristics. Horizontal side-profile from exact same camera, head on LEFT, blue shoes on RIGHT. Both legs MUST remain fully STRAIGHT and extended horizontally along the floor exactly as in image 1; both knees absolutely unbent, ankles remain resting at same location, soles and heels planted as in bottom frame, hips/buttocks/lower back on ground. Blue mesh shoes should be identical in color, side-panel pattern, yellow lace locks, very pale grey outsole, two matching feet, no extensions or deformed shapes. Arms still straight at sides; hands sliding only minimally on shorts, not reaching toward the knees. Perform a SMALL 5BX PARTIAL SIT-UP: tuck chin slightly and lift HEAD, SHOULDERS, AND ONLY THE VERY TOP OF THE UPPER BACK a few inches off the floor, approximately 3–4 inches; lower scapulae can be barely raised, mid-back, lower back, pelvis remain on floor. This is a modest neck/upper-abdominal curl, NOT a full sit-up, NOT a raised trunk and NOT a bent-knee crunch. Gaze angled naturally toward knees without neck strain. Keep entire body fully visible, not cropped, large white negative space above, natural fabric and contact shadows, photorealistic real person not mannequin, no mat, graphics or text.
~~~

## Attempt C — retouch START logo

Input: Attempt A START only. Result: no CFC on right-side-visible shorts, straight legs and flat back preserved. **Selected revised START**; SHA-256 790afb759efed4376e1d6f62eb0cb00620651b56c5b7735a1b53c784bc4d9cfa.

~~~text
Use case: precise-object-edit. Edit this exact photorealistic image of Mark lying flat, 5BX straight-leg partial sit-up START. Make exactly ONE small correction: remove the tiny dark-blue embroidered text 'CFC' currently visible on the near/right-facing leg of his LIGHT GREY athletic shorts, near the hem above his thigh (approximately x=1060,y=590 on an 1817x? landscape source). Replace only those embroidered letters with uninterrupted matching grey woven shorts fabric, preserving natural weave, wrinkles and shading. The CFC belongs on Mark's ANATOMICAL LEFT FRONT hem, which is hidden on the far side in this RIGHT-SIDE camera view; DO NOT redraw CFC anywhere else and DO NOT move the blue piping. Preserve every other pixel as closely as possible: same younger boy's exact face, mostly straight messy hair, expression, blue tank, grey coaches shorts, pocket seam and slanted thin BLUE PIPING, black fitness wristband, body shape, straight legs, fully flat back, horizontal framing and perspective, BOTH matching blue mesh shoes with yellow lace locks, grey socks, pale grey soles, white backdrop and contact shadows. No change to pose, age, proportions, footwear or crop. No visible letters or logo on near shorts leg.
~~~

## Attempt D — retouch LIFT logo

Input: Attempt B LIFT only. Result: no CFC on near/right shorts, upper lift and straight legs preserved. **Selected revised LIFT companion**; SHA-256 58f935768f86b0b972c16e91e91706d892a27c15c4e184cd75e8f95f0aa65be2.

~~~text
Use case: precise-object-edit. Edit this exact photorealistic image of Mark completing ONLY a tiny head-and-shoulder lift with completely STRAIGHT legs in the 5BX partial sit-up UPPER phase. One correction only: REMOVE the three small dark blue embroidered letters 'CFC' from the VISIBLE near-side light GREY running shorts leg at the front hem above his thigh. Fill those tiny letters with matching grey woven shorts fabric with natural folds and shading, leaving no logo visible on near leg. The CFC belongs on his ANATOMICAL LEFT FRONT hem, which is NOT visible because we see his RIGHT SIDE in this view, so do NOT add it elsewhere. Preserve everything else exactly: middle-school 12–13yo face, short mostly straight messy brown hair, natural lifted head and shoulders, feet and legs in precisely same place, hips and lower back on floor, blue top, thin blue slanted pocket piping, wristband, both blue trainers with yellow lace locks, grey socks, pale grey soles, pure white background, side camera, framing and all shadows. Do not alter face, shoe shape, pose, age, proportions or any other clothing. No visible letters on the near shorts leg.
~~~

## Review boundary

The new card is composed from exact standalone output images. Corrected #6 contains the START result and has no visible CFC. Original 1–5 and 7–9 are byte-identical to revision 6. The four-panel close-up is direct cropping from existing portraits and the right-side standing shoe.

**Accepted for reference-card update after the owner's explicit form and logo corrections, not yet accepted as generated motion.** The LIFT frame is a rough upper-limit guide. The video must keep legs straight and show only a modest upper-body movement. Additional age drift and shoe matching need comparison with the selected identity master in any video.

See [Mark v1.6 handoff](MARK_LOOK1_LIGHT_GREY_REV7_REFERENCE_HANDOFF_2026-11-29.md).
