# Prompt translation playbook — believable movement first

**Status:** Current guidance for planning prompts and evaluating generated video, 2026-12-11. This is a production communication method, not a new approval of any visual asset or a change of character. The [approved production workflow](PRODUCTION_WORKFLOW.md), identity preflight and no-publication rules still apply.

## The design choice

A **fitness standard** is not the same thing as an **AI generation instruction**. Keep the historical name, level counts and safety constraints in the human-facing exercise contract. Translate the desired *observable motion* into the smallest, clearest visual request the video model can perform. Ask for an ordinary 11–13-year-old doing a **recognizable, plausibly correct** movement—not a stunt performer demonstrating a mathematically perfect pose. Good motion, stable anatomy and seams matter more than perfect angle or range of motion.

This does **not** authorize mislabeled exercises, dangerous technique, physically impossible poses or failing movement. Reject: disappearing limbs, duplicated or switching legs, bent joints where harmful, loss of support, abrupt scene changes or character identity drift. Be conservative with ROM, accept natural variability.

## The translation pipeline

1. **Intent / audience (human language).** Write what the viewer should recognize, appropriate intensity for this character and what makes it safe. Example: “A middle-school boy does a light jog on the spot, not high knees.”
2. **Motor description (observable language).** Identify the torso reference position, which physical foot/hand bears weight, what moves first, what moves next, what comes back to rest, and the range in everyday words. E.g. “As one shoe lifts a few inches, the other stays planted; switch sides.”
3. **Visual and temporal anchors (model language).** Specify the actual attached current identity and opening pose; fixed camera and framing; up to 2–3 needed motion phases. Avoid giving a pile of contradictory still photos. For Grok with known working 3-keyframe pattern, tag the matching prepared keyframes *inline* where each phase is described.
4. **Generator-specific constraints (few high-value ones).** Keep exactly one character, continuous shot, visible head and shoes, grounded floor/shadow, no extra limbs. Use exact time pins only where supported by that provider and reliably needed. Avoid huge negative lists and disputed exercise vocabulary.
5. **Evaluation (outcome, not prompt).** At normal speed: looks like a child exercising; recognizable activity; distinct left/right motion; realistic stability; feet/arms/shadows consistent; no camera jumps. Then inspect frames for near/far limb identities and seams. Save an accepted part of the clip even if the whole take is imperfect.
6. **Feedback / one-variable revision.** Diagnose what failed: semantics, anatomy, insufficient anchor, framing, provider timing, camera motion, cadence or an edit seam. Change **one important thing** per retry (for example, “far leg always remains planted until near leg lands”), not a new paragraph of warnings. Prefer editing over regenerating when source movement is already correct.

**Do not send the source exercise manual, image-generation prompt, internal QA checklist and video instructions as one giant undifferentiated video prompt.** Those artifacts have different jobs. Exercise names can appear in the storyboard/title card without appearing in the generation prompt when the name encourages the wrong visual motion.

## Camera angle and aspect ratio are choices, not compliance checks

Owner preference (2026-12-11): **If multiple camera angles work comparably, favor 30°–45° three-quarter** to make opposing arms/legs, body depth and movement easier to see. Do not insist on that view: a stable **90° profile** is preferable when it is the angle that actually works. Start with the selected reference pose's successful camera, not a reflexive new angle. One scene should keep its chosen camera orientation stable.

**Default to horizontal 16:9.** Use vertical only when the particular deliverable benefits from it. **Neither a paired horizontal/vertical output nor dual-angle generation is required.** Do not add alternate deliverables or new generations simply to hedge for future formats. If possible without compromising the good source, leave enough subject margin for the target crop. When cropping would hide hands, feet or movement, keep the successful original composition. Record actual view angle and aspect ratio as part of the provider run metadata; compare output quality first.

## Identity card versus motion start frame

The [Mark 1.6 direct pose audit](CHART1_MARK16_IDENTITY_POSE_AUDIT_2026-12-11.md) distinguishes animation-stage body/face drift from existing usable source stills. When a provider supports separate reference roles, a four-panel face/side/three-quarter identity card is **appearance-only**, while a single selected action pose is the **video starting frame**. A nine-panel identity sheet should not be used as the only starting frame: generators may interpret several people or movements. Adding another identity reference to the successful three-keyframe Grok motion recipe is untested. When separate roles are unavailable, first correct the standalone action keyframes to the identity master, then retain the already tested motion prompt. Compare only one changed variable and judge normal-speed output.

## Minimal video-prompt grammar

Use this order. Not all models accept the same references or duration. This is a *template*, not a verbatim previously tested prompt.

```text
Using [specific attached current start image and identity reference], make one
continuous [provider-allowed duration] photorealistic video.

The same ordinary middle-school boy, same clothing and body proportions,
[framing and fixed camera on same background].

He [plain-language description of one recognizable movement cycle]:
[start / support] -> [moderate action] -> [return or alternate].
[Two essential continuity facts: e.g., hands and knees stay planted;
the other leg remains on the floor until the first returns.]

He keeps a comfortable, natural rhythm and remains in the same place.
Keep the whole body in view, with natural floor contact, a stable shadow and
no extra or disappearing limbs. No cuts or camera movement.
```

If output needs an indefinite loop, **do not force the model to freeze or race to its first frame at exactly 6 seconds**. Obtain several natural repetitions, then find the matching phase/velocity in post-production. A closing rest pose or a separate exercise-card transition is a production-edit decision. Exception: an exact start/end frame pin may be useful when the model actually supports it and past tests show it helps.

## Anti-trigger translation examples

| Risky or overloaded request | What to say instead | Why |
| --- | --- | --- |
| “Perfect textbook scissor jumps” | “Small quick hops, alternating which shoe is forward, landing softly with knees bent a little” | Names can evoke splits, crosses and exaggerated height. **Hypothesis**: action language lowers those errors; verify each model. |
| “Run in place, precisely 18 steps in six seconds” | “Relaxed continuous jog in place; each shoe briefly lifts and returns beneath the hips; arms move opposite the legs” | In the **documented Dec 3 Grok EX05A improvement**, Charles removed an exact 18-step demand; that take was usable. It does not prove the change alone caused the success. |
| “Front leg up, back leg down” | “The leg **closest to the camera** lifts from the hip while the far leg and shoe remain flat; lower it before the farther leg lifts” | “Front” can mean screen-right, ahead in walking, anatomical front or camera-near. |
| “Do an anatomically perfect sit-up” | “Only head, shoulders and upper back curl a few inches off the floor together, then settle back; pelvis and straight legs stay down” | The earlier full-sit-up Flow prompt generated full recovery but **overshot Chart 1's actual desired movement**. |
| “One complete push-up with ideal depth” | “From kneeling support, elbows bend and chest lowers a comfortable amount; elbows straighten; hands/knees remain planted” | Actual Flow 07 produced a plausible up/down cycle using this sort of sequence. |
| “Seamless loop, return to frame zero” | “Several steady repetitions; camera/shadow stable” and post-select a matching cut | Exact final-frame demands can introduce an artificial settle or incomplete last repetition. **Unverified generalization**; compare with pinned-return modes. |
| “Avoid a long list of 20 bad movements/limbs/poses” | State the desired motion and only the 2–4 known failure-preventing constraints | Reduces contradiction and unwanted attention to irrelevant actions; **design hypothesis**, not a measured provider law. |

## Source-grounded tested lessons (do not confuse with the original 11:30 sources)

- **Original white-studio 11:30 assembly:** [historical review and exact clip links](archive/CHART1_ORIGINAL_WHITE_STUDIO_RETROSPECTIVE_2026-12-11.md); [assembler](../video/render_white_prototype.py). Production proved that *short moving clips + frame-exact repetition + cards and countdowns* make a complete workout. Not all original generation prompts survived in linked records.
- **Flow 07 kneeling push-up (exact executed prompt):** [2026-11-25 pilot](../sprites/docs/PHOTO_FLOW_VIDEO_PILOTS_2026-11-25.md). Described elbow bend → descend → extend and planted hands/knees; generated a full cycle, but close framing was a problem in the later assembled video. This is the one directly documented source in the 11:30 assembler whose raw-generation prompt is corroborated.
- **Flow 08 full sit-up (exact executed prompt, but not the same as the original partial-sit-up salvage input):** same pilot document. Full rise and recovery worked; exercise-specific ROM was wrong for Chart 1.
- **Flow 20 low run (exact submitted prompt, not proven parent of the original `generated_video (15).mp4`):** [run pilot](../sprites/docs/photo_batches/2026-11-26/low_run_video/QA_EXACT_PROMPT.md). Positive model instructions asked for moderate alternating foot lift and fixed camera, but decoded full-motion verification was still pending.
- **Grok Dec 3 EX05A documented usable result:** [exact prompt history](https://drive.google.com/file/d/1PUxBkM8nNnBYLc73qtrZ5Fj8ZBM8sH_2/view). Three prepared stills, action descriptions inline, fixed ground/shadow, no rigid step count. The model **did not** truly finish on its start pose; editors trimmed at a better matching frame. *This is the canonical source for that tested phrase set, not the original November run clip.*
- **Grok Dec 3 EX05B documented win:** same recipe; prepared foreground-landed → quick airborne → background-landed anchors and a simple small-hop prompt. Moderately convincing movement achieved. *This is not evidence that the earlier “Man_performing_scissor_jumps” source used that prompt.*
- **GenerateVideo EX03 v9b (reported working recipe):** same Dec 3 archive; three pinned states `rest → near-leg raised → rest → far-leg raised → rest`. The originally assembled November leg-raise source and several later EX03 loops still have observable alternation errors. Do not equate “v9b working” with verified current EX03 approval.

For each generated asset record `provider`, `model`, exact submitted text, prompt version, attachment IDs/order, timing mode, original output hash, loop cut and owner verdict. Mark the phrase **TESTED POSITIVE**, **TESTED NEGATIVE**, **RELATED BUT UNMATCHED**, or **NEW CANDIDATE / NOT TESTED**. Do not transfer a model-specific success claim to another generator without a fresh outcome.

## Camera versus movement

**Side profile** names the camera view; **front/back foot exchange** and **sideways shuffle** name different physical actions. The original November EX05B footage read as a mild weight-shifting step. It is valuable evidence for gentle, natural-looking movement but is not proof of the original 5BX leg exchange. Keep these independent:

- **Fore-and-aft small hop:** foot nearest camera begins forward, alternates with farther foot in front; useful when actual front/back changes are wanted.
- **Lateral side-step:** small sideways transfers left and right; a legitimate alternate youth exercise *if explicitly selected and labeled*. Do not silently insert it under a scissor-jump title.
- **Low jog:** foot lift and opposite arm swing in place; do not confuse with horizontal camera motion.

## Review rubric (normal speed first)

Rate each as **PASS, REVISE, or HOLD**, with a note and visible evidence:
1. **Recognition:** Does the clip convey the intended action without reading its title?
2. **Age and naturalness:** Ordinary middle-school movement; no gymnastics, adult bodybuilding or implausible ROM.
3. **Anatomy / contact:** Near/far legs do not swap identities, support points remain plausible, no body growth or disappearing wristband.
4. **Continuity:** Identity, clothes, scale, camera, backdrop, shadow, light, and motion phase remain stable.
5. **Manufacturability:** A few seconds of useful movement, with matching cuts and credible entrance/exit.
6. **Safety:** Physically plausible, sensible effort and control appropriate to the actor; no harmful stress masquerading as perfect form.

**Repetition / card timing:** A production editor owns exercise duration, loop count, title, rep/step counters and break cards. Do not ask a video generator to implement the 11-minute timeline. The activity contract still determines what may be correctly labeled and displayed. This separation is the main workflow improvement.
