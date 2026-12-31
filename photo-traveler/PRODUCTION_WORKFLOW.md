# Workout video production workflow — approved direction (2026-12-10)

This is the authoritative process for new photographic workout production. Older card-first and harvest-and-fill requirements in historical documents are superseded where they conflict. Preserve historical assets and evidence.

## Goal and priority
Deliver safe, anatomically believable, visually consistent, high-resolution, seamless workout footage. Accept natural minor deviations in range, angles and cadence; reject dangerous motion, body morphing, identity drift, abrupt lighting/camera changes and visible joins. Judge playback at normal speed first, then investigate specific defects frame by frame. Throughput is measured in accepted connected motion, not number of generated stills.

> **Kit-isolated review and generation (owner, December 12, 2026):** Keep Robbie 1961, William 1980 main, and William 1980 Alt-Kit pose sequences separate. Even within a character, never merge sub-kits or EX05A/EX05B simply to fill an apparent chronological gap. William DRAFT images are **provisional candidates within their original kit**, while REJ remains excluded from active sequences. For Robbie's unfiled Chart 2 images, map their EX/pose filenames to likely exercises but **verify the actual physical pose and sequence before promoting them**. See [Robbie and William kit-matched production notes](ROBBIE_WILLIAM_KIT_NOTES.md) for folder IDs, provisional mappings, and review QA. The same downloadable full-frame storyboard/flipbook and provenance requirements apply to every kit; the primary Mark v1.6 production identity directive remains unchanged.

## Six stages
1. **PLAN:** Translate the workout request into ordered movement units, repetition counts, timing, 3–5 *distinct* poses as needed, loop boundaries, and all transitions (including both directions when returning). Separate historical exercise name, physical visual specification and provider-specific prompt. Design compatible connection poses and motion direction before generation.
2. **PHOTOGRAPH:** Search current accepted assets first. For missing poses, generate exactly one native high-resolution image per request, sequentially, with the approved current character master and suitable exercise reference. Never generate a multi-pose card as a prerequisite. Inspect anatomy, safety, identity, scale, white background and framing. A pose is good enough when it supports a credible video; no endless cosmetic refinement.
3. **GENERATE MOTION:** Reuse suitable existing clips or generate short movement loops and planned transition clips. Record precise input images, prompt, model, settings and output. Do not require a generator to produce a full workout-length take.
4. **EDIT:** Follow the [clip-joining playbook](../tools/video_finish/CLIP_JOINING_PLAYBOOK.md) and pass its checks first. Harvest usable repetitions, construct smooth loops, connect movement units. Extract endpoint frames when helpful; enhancement/upscaling is permitted if it preserves pose and appearance, with source and derived versions linked. Use validated endpoints to condition bridge clips. Match position, movement direction, velocity, lighting and scale at joins. A matching still alone does not guarantee a seamless moving join.
5. **VALIDATE:** Review full sequence at normal speed for safety, believable anatomy, character continuity, true detail, timing and seamless joins. Diagnose failures and return *only* to the responsible stage. Repeated failures trigger method review rather than endless prompt retries.
6. **DELIVER:** Update traveler/storyboard with current accepted assets and unresolved issues; present finished TEST workout for owner acceptance. No final publication, privacy change, or new spending authorization is implied.

## Owner's visual acceptance surface — no context-switching

> **Full-frame flipbook acceptance rule (owner, December 12, 2026):** Every downloadable storyboard and flipbook must show the **entire original image** at every step, regardless of pose scale or source aspect ratio. Use a spacious, responsive viewport with `object-fit: contain` / equivalent fitting and preserve natural aspect ratio; **never** use cover-style cropping, image clipping, zoom-to-fill, or a fixed-size crop that cuts off Mark's head, hands, feet, shoes or image edges. The entire source frame must be visible simultaneously. Test poses with both unusually large and small subject scales, standing and floor exercises, desktop and narrow screens; verify full-frame visibility before handing off. The large flipbook and the thumbnail storyboard must share the exact same ordered source assets. Continue supplying a verified direct download to a browser-openable review file, with any internet/authentication dependencies disclosed.


> **MANDATORY OWNER REVIEW DELIVERABLE — December 12, 2026 (latest instruction):** When presenting any 5BX chart storyboard, pose review, flipbook, motion review, or similar HTML-based deliverable to Charles, **provide a verified clickable DOWNLOAD LINK to the actual finished file in the chat**, not merely a Google Drive file-view URL, raw HTML source, GitHub code page, or an explanation of where to find it. Package a single, browser-openable `.html` file when practical, with storyboard and playable flipbook together. The reviewer must be able to download the file and open it by double-clicking in Chrome without reading or copying source code. Verify the downloadable file exists at the exact linked path before claiming delivery. If it needs online assets, authentication, or a live connection, explicitly disclose that; favor embedded/locally usable assets where permitted. A hosted rendered storyboard portal is a useful **additional** review option, not a substitute for the downloadable artifact when a file is requested or delivered. If file creation or attachment is not possible, state that limitation clearly—never present a raw HTML page as though it were a user-friendly download. Label TEST/unapproved status accurately. **This rule overrides older 'hosted link as primary review' language elsewhere in these instructions.**



**Default for Chart 1:** [the single-glass review](chart1-review.html), reached from the [master all-chart portal](master-storyboard.html). Show the five chronological pose slots for **all six movement tracks**, and a current TEST video frame for each available clip. **The actual moving videos are retained in a private single-pane offline review kit** until the authenticated exact-asset public media gate is satisfied. Display **NO QUALIFYING VIDEO** for EX03. Review decisions are yes/no/correct with optional notes. Keep the human-facing surface **visual and concise**; move experiment history, prompt logs, exact hashes and rejected variants to linked documentation, not the top of the review page.

**Do not make the reviewer leave for Google Drive, accept an account prompt, or open separate images to understand the sequence.** Site-hosted TEST stills and single frames from the source videos are staged under `photo-traveler/media/chart1-live/`, and the exact current selection is pinned in [the self-contained review manifest](chart1_single_glass_current_TEST.json). The raw original source IDs/hashes remain traceable. Do not label motion-extracted frames as native high-resolution pose inputs. If an accepted video actor differs visibly from older posed stills, flag the discrepancy and prefer showing the actual video actor for visual review, rather than silently retaining the older stills.

Keep the historically detailed storyboard/traveler and old source manifest as read-only comparison until owner-approved promotion. Future charts should adopt the **same single-pane review pattern**, but this note doesn't authorize generating or publishing any new clips or require both vertical/horizontal formats.

## Production traveler and traceability
The traveler is the human-readable visual status board (poses, clips, stage, pass/hold, blockers, previews). A machine-readable asset registry links each short asset ID to file URI/Drive ID, SHA where available, exact prompt, provider/model/version, generation settings/seed where available, ordered reference IDs, parent/derived asset IDs, edit history and pass/reject reason. Use short filenames such as `C1_E4_K02.png` and a separate metadata record keyed by asset ID; do not pack metadata into filenames. Keep rejects and useful experiments findable but out of the active handoff. No claims of deterministic reproducibility.

Maintain a provider-specific prompt library with tested successful phrases, misleading trigger words, limb-alternation pitfalls and example asset IDs. For example, historical “scissor jump” may prompt exaggerated jumping; describe the actual low alternating fore-aft foot shuffle and opposite arm swing. Mark observations as tested only with supporting results; do not assume wording transfers across Flow, Grok or other models.

## Prompt communication: turn intent into plausible visible motion

Before any new motion generation, follow the [prompt translation playbook](PROMPT_TRANSLATION_PLAYBOOK.md) to separate historical exercise labels from *what the camera should actually see*. Use short positive action descriptions; prefer credible middle-school motion over rigid textbook ROM, while maintaining safety, identifiable exercise mechanics, correct limb identity, stable camera and clear full-body framing. Distinguish **tested provider wording** from **proposed language**. [Chart 1 natural-motion draft prompts](CHART1_NATURAL_MOTION_PROMPTS_TEST.md) are untested communication candidates, not instructions to regenerate existing acceptable work. Preserve the actual original 11:30 white-studio prototype and its [retrospective](archive/CHART1_ORIGINAL_WHITE_STUDIO_RETROSPECTIVE_2026-12-11.md) for production lessons without reusing its archived character as a current model input.

## Camera and format preferences — optional, not gates

Owner preference (2026-12-11): **When two approaches perform equally well**, lean toward a **30°–45° three-quarter view**, because it may reveal near/far limbs and movement better. A **90° side profile is equally acceptable**, and should be used whenever it produces more reliable, readable or seamless footage. Choose the camera angle by the resulting motion quality, not by doctrinal consistency. A given exercise or provider may favor a different view.

**Default output is horizontal 16:9.** Vertical is an optional format for a specific deliverable, not a parallel production requirement. **There is no requirement to generate both formats, create both camera angles, or maintain dual-format assets.** Use the one angle and format that best serve the successful footage. Consider future crop safety only when it is practically free; do not sacrifice framing, resolution, motion quality, production speed or credits for optional reframing. Record the actual tested angle/aspect ratio with each asset's prompt and outcome.

## Chart 1 identity/pose source check (December 2026)

Before starting another Chart 1 video, read the [direct Mark v1.6 pose audit](CHART1_MARK16_IDENTITY_POSE_AUDIT_2026-12-11.md). Its current source folder contains 17 high-resolution exercise PNGs while the older manifest describes 18; the current EX03 v4 and EX05B Grok keyframes do not match the pinned manifest IDs. Verify the exact selected source file IDs and hashes before preflight. This is a provenance/conditioning issue, **not a requirement to regenerate every high-resolution pose**. A multi-view identity card is supplemental appearance reference material, not a video start frame. Horizontal 16:9 remains the default; 30–45 degrees is a preference only when reliable footage results.

## Guardrails
- Current Mark v1.6 approved identity and source preflight remain required for new 5BX production; do not use archived identity images as current inputs.
- New stills are individual, not parallel. Independent non-generation tasks may be parallel.
- Reuse good existing assets and preserve originals. Do not silently replace manifests or claim unverified media was inspected.
- Chart counts/timing come from `data/5bx-charts.json`, not memory.
- Keep project in v1.x TEST; owner approval is required for finished video/publication.
- Before any paid generation follow `tools/GENERATION_PREFLIGHT.md` and applicable approval/budget limits.
- No routine low-resolution cards, composite contact-sheet generation, mandatory 480p card-selection gates, or harvest-and-fill loops. The traveler may *display* independently generated poses together without generating them together.

## Stage exit questions
PLAN: Are all movements, loops and transitions specified?
PHOTOGRAPH: Are sufficient distinct, safe, identity-consistent poses accepted?
GENERATE MOTION: Is there enough usable footage to edit each unit and bridge?
EDIT: Are loops and joins perceptually smooth?
VALIDATE: Does the entire playback pass safety and visual continuity checks?
DELIVER: Are the current assets and outstanding issues traceable, with owner review pending or recorded?

**Before any new task:** Will it materially advance a finished, usable workout video? If not, reconsider it. When new learning changes a rule, replace the obsolete rule rather than accumulating contradictory requirements.
