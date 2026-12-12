# Original Chart 1 white-studio prototype — retain the wins

**Historical review, 2026-12-11.** This is a production-learning record, **not** a proposal to reassign the current Mark v1.6 identity or regenerate from pre-v1.6 photos. Owner discussion Dec 11: the first blue-tank, charcoal-shorts white / light-gray studio film was substantially successful. Re-evaluate age/body scale and source motion on their merits. Exclude later **gym-background** A+ / D− versions from this particular baseline comparison.

## Exact baseline identified

- **Full original MP4:** [C1_White_Prototype_11m30s.mp4](https://drive.google.com/file/d/1KJ7toN0nFKI56IAgl7ZWxCwwP-tiBKem/view), Drive `1KJ7toN0nFKI56IAgl7ZWxCwwP-tiBKem`.
- **Downloaded-file SHA-256 spot-check (2026-12-11):** `57840ca02cb0a3cc1ee98adc15b5208e0d3a8e1282e01e6304af7c386fcbad61`.
- **Direct probe:** H.264 video 1280×720, 24 fps, **690 seconds**; no audio.
- **Reproducible assembler:** [video/render_white_prototype.py](../../video/render_white_prototype.py). White/light-gray seamless background; overlay exercise name, cue and countdown; opening card, five intermediate cards and closing card. It uses the actual video clips below, not a contact sheet as footage.
- **Contemporaneous QA:** [C1_v1.0_White_Prototype_review_2026-11-27.md](https://drive.google.com/file/d/1cmdLWIAePF0vA9GSnsm6r7w-LFmEsxP1/view) and [LOOP_QA_README.md](https://drive.google.com/file/d/1CGX0jM5ktvJilnXO3p4X-aRQfvaQQrOh/view).
- **Separate YouTube upload suggested by owner:** `https://youtu.be/tNZHZtD9JDE` (not independently matched by hash or frames; use Drive MP4 as reviewed baseline, do **not** assert that this YouTube upload is bit-identical).

## Exact individual input clips to preserve

| Role | Input as named in assembler | Drive ID | Notes |
| --- | --- | --- | --- |
| Toe touch | `01_Toe_Touch_3x_Loop_QA.mp4` | `1_umU6HINKorl3UiKByHNMxMNgyXqQ_eT` | 3-cycle historical loop, 14.0 s. |
| Partial sit-up | `02_Mark_White_HeadOnly_3Rep_8p5s_SALVAGE_WORKPRINT.mp4` | `1SKXu1BQ9Bd-vAEfOXwQoRLQ7PnGAHq3v` | Head-only **SALVAGE**, 8.5 s; do not promote as correctly lifting shoulders. |
| Alternating prone leg raise | `REVIEW__Mark_Alternate_Leg_Raise_Flow_3Cycles_22_5sec.mp4` | `1FA0bYUeQvd37W9o1Q3zDoZpPgAhP4DE7` | 22.5 s; source footage currently has near/far alternation concern. |
| Knee push-up | `04_Knee_Pushup_3x_Loop_QA.mp4` | `1jsIHIyiNeVifvZ6k8eV1APrCoyo8L4lg` | 17.25 s, good basic up/down movement, overly close shot. |
| Run in place | `05a_Run_In_Place_3x_Loop_QA.mp4` | `1-FQwfPkI-LPtjBcNZxnUGyi5BN-FP969` | 11.25 s; usable modest running rhythm, slower than higher-level target. |
| Scissor step | `05b_Less_Intense_Scissor_3x_Loop_QA.mp4` | `1CPSK6LYCUzuE_Ay5JP9NrmtTKEPgU575` | 11.25 s; primarily weight shift / small steps rather than distinct exchange. |

**Historical 3-cycle cut windows:** [LOOP_QA_README.md](https://drive.google.com/file/d/1CGX0jM5ktvJilnXO3p4X-aRQfvaQQrOh/view). These loops were composed from frame-exact source windows repeated three times, with **no transparent crossfade ghosts**. The 11:30 assembly repeats them to exercise durations. Raw model-generation prompts are **not** all tied to these exact source outputs; do not misattribute a later Grok/Flow prompt simply because its actor or action looks similar.

## Why the original was unusually effective

1. A coherent blue-top, charcoal-shorts middle-school-looking boy across a full self-contained workout. Ordinary body shape and restrained range of motion generally read naturally.
2. **Static side-on camera and simple light background** avoided unnecessary motion and gym compositing. This made short clips practical as reusable manufacturing inputs.
3. The **modular assembler** already handled opening, instructions, countdown, full 2/1/1/1/6-minute exercise windows, and closing without rendering 11 continuous minutes in an AI model.
4. The historically inspected three-cycle seams were good; film-wide countdown handoff worked. These are genuine accomplishments, not reasons to discard the version.
5. Segment cards deliberately avoided requiring believable cross-exercise choreographic movement. The **card** can own the transition; entry/exit poses remain optional.

## Defects — distinguish source, edit, and editorial problems

| Area | Actual legacy footage / record | Fix category |
| --- | --- | --- |
| **EX01 toe touch** | Original t=10s displays overhead reach and then folding. Contemporaneous full-cycle QA noted insufficient return/up/back-lean beats; reevaluate *full repeated cycle*, not one attractive still. | Source-beat selection / minor trim, if physically present. |
| **EX02 partial sit-up** | The source is explicitly labeled head-only salvage. Around t=134–137s the neck/head curl is visible while shoulder elevation is insufficient. | Correct source motion needed; loop repair alone cannot create actual chest/shoulder lift. |
| **EX03 alternating leg raise** | Source spot-check t=198–204s includes a prominent raised far/background leg repeated, with an intervening shallow opposing movement. Prior summary said the legs were good; owner's later normal-speed assessment and frame spot-check identify an **alternation defect**. | Source motion / near-far leg identity; not just seam editing. |
| **EX04 knee push-up** | Body descends and presses up credibly, but at t=262–267s shoes and knees crowd/clip the **left edge** of the frame, while head sits near the right. Owner describes an uncomfortably tight camera. | Replace with a wider source; shrinking a cropped frame creates margins but cannot restore missing shoes/legs. |
| **EX05A running** | t=326–332s shows a recognizable light jog with reciprocal arm action and moving legs, though cadence and lift are restrained. Historical review estimated ~48 counted steps/min vs ~80 for upper Chart 1 levels. | Keep natural rhythm; adjust cadence/height only to the user-approved desired intensity, not an exaggerated high-knee drill. |
| **EX05B scissor / sideways stepping** | t=596–602s shows mild foot/arm changes, with little clear alternating front/back flight. Older QA correctly treated it as an unproven scissor. A modest sideways/shuffle **adaptation** can be evaluated on its own merits; do not silently call a lateral shuffle verified historical front/back scissor jumps. The camera remains essentially side-profile. | Decide intended motor pattern and **describe it visually**, separately from the exercise label; test 10 complete changes with intact limb identity. |
| **Editorial transition** | Run→scissor→run was a hard cut at t=596 and 626s, without countdown cue. There was just one 30s scissor interval in 6m, not the recurring 10-switch rhythm. | Post-production/card/clock engineering, not new full-clip generation. |
| **Cards / UX** | Opening 6s, five exercise cards 4s, closing 4s. Mobile tip text small; four seconds may be too brief to reposition between upright and floor exercises. | Make card content readable, offer start pose and/or 3-2-1. |

**Critical distinction:** The user values a **natural movement believable for an ordinary 11–13-year-old** above maximizing textbook ROM or mimicking Dr. Bill Orban's diagrams. Nonetheless, limbs should remain attached, support points should make sense, near/far legs should not magically swap, and the exercise must remain recognizable. Preserve natural variability; do not mistake physically incorrect animation for a stylistic choice.

## Prompts and source-selection rules to carry forward

- Describe what an actual youth **does in visible temporal order**: start pose → simple movement → recovery. Put `same boy`, `same camera`, `same scale`, fixed floor/shadow, full body and no lateral travel (unless intentionally selected) up front.
- Specify movement with **concrete, moderate magnitudes**, not grandiose anatomy: small jog with noticeable heel clearance and alternating arms; small shoulder curl; one prone leg lifted at a time with the other planted; modest scissor exchange. Avoid stacking mutually exclusive jargon.
- **Never use a static pose gallery as proof of moving anatomy.** A perfect end-pose still does not prove the generator traveled between the two poses correctly.
- Separate a **camera-side/profile decision** from a **sideways foot movement decision**. The actor can be filmed from the side while the feet move front/back, laterally, or barely at all. Choose intentionally and label appropriately.
- Generation can use the fewest sufficient anchors; post-production owns frame-accurate trimming, looping, lighting, scale, timed cards, HUD, and 5A↔5B cue. Do not ask the generator to produce 11 minutes or elaborate between-exercise scene changes.
- Use normal-speed video first for outcome acceptance; use frame-by-frame for troubleshooting and seam/identity QA; retain both author-approved motion and source lineage.
- Favor a new source only for **unrecoverable motion defects**; use editing to improve trim, timing, loops, scale and overlays.

## Follow-up decision, not automatic retargeting

Historical boy is a **candidate to compare against Mark v1.6**, not an approved replacement. Make a matched-scale A/B sample of original blue/charcoal source and recent 1.6 video at equal on-screen boy height, same background and a similar movement beat. Rate natural age, body geometry, camera/headroom, motion mechanics, clothing continuity, ease of looping, and screen readability. Explicitly obtain owner choice before altering current production identity or reusing archived photos for generation.

**All originals preserved; no historical footages or photos are promoted to current v1.6 generation inputs by this retrospective.**
