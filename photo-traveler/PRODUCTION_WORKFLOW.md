# Workout video production workflow — approved direction (2026-12-10)

> **Proven recipe for assembling a chart from accepted loops:** [RECIPE_CHART_ASSEMBLY.md](RECIPE_CHART_ASSEMBLY.md) (Chart 1, owner-approved workflow, 2026-12-11). Use it as the baseline for Charts 2–6; other approaches are welcome if they are catalogued and compared against it.

This is the authoritative process for new photographic workout production. Older card-first and harvest-and-fill requirements in historical documents are superseded where they conflict. Preserve historical assets and evidence.

## Goal and priority
Deliver safe, anatomically believable, visually consistent, high-resolution, seamless workout footage. Accept natural minor deviations in range, angles and cadence; reject dangerous motion, body morphing, identity drift, abrupt lighting/camera changes and visible joins. Judge playback at normal speed first, then investigate specific defects frame by frame. Throughput is measured in accepted connected motion, not number of generated stills.

## Six stages
1. **PLAN:** Translate the workout request into ordered movement units, repetition counts, timing, 3–5 *distinct* poses as needed, loop boundaries, and all transitions (including both directions when returning). Separate historical exercise name, physical visual specification and provider-specific prompt. Design compatible connection poses and motion direction before generation. **Connection compatibility check:** both sides of every join must share facing angle, build, background, scale and camera height; if they don't, fix that first (Chart 1 EX05 lost a night to a camera-facing run joined to a three-quarter scissor). For alternating limbs, choose a neutral **hub** pose that both sides start and end on.
2. **PHOTOGRAPH:** Search current accepted assets first. For missing poses, generate exactly one native high-resolution image per request, sequentially, with the approved current character master and suitable exercise reference. Never generate a multi-pose card as a prerequisite. Inspect anatomy, safety, identity, scale, white background and framing. A pose is good enough when it supports a credible video; no endless cosmetic refinement.
3. **GENERATE MOTION:** **First read the attempt catalog** for this movement and provider (`python3 tools/attempts.py lookup --unit ...`) and apply its lessons; after each attempt, add a record whatever the outcome ([registry/README.md](registry/README.md)). Ladder: try one long 10–15 s take that might loop as is; if not, harvest it; then fill gaps with hub or pinned-bridge clips. Reuse suitable existing clips or generate short movement loops and planned transition clips. Record precise input images, prompt, model, settings and output. Do not require a generator to produce a full workout-length take. Prefer **long single-movement takes (5–10 s) as frame banks**: one side of an alternating movement, one bridge, one loop. Condition new motion on frames from accepted clips: give the hub or join frame as both Start and End so the new clip joins the old one in both directions; generate each side of an alternating movement from the same hub frame; never mirror a clip to make the other side.
4. **EDIT:** Harvest usable repetitions, construct smooth loops, connect movement units. Extract endpoint frames when helpful; enhancement/upscaling is permitted if it preserves pose and appearance, with source and derived versions linked. Use validated endpoints to condition bridge clips. A frame pulled from an accepted clip may be sharpened or upscaled with an image model, then verified unchanged with `tools/video_finish/still_check.py` and a 100 % look at wristband, CFC and body hair. Find cut points with `tools/video_finish/join_finder.py`; remove camera drift with `tools/video_finish/lock_camera.py`. Match position, movement direction, velocity, lighting and scale at joins. A matching still alone does not guarantee a seamless moving join.
5. **VALIDATE:** Review full sequence at normal speed for safety, believable anatomy, character continuity, true detail, timing and seamless joins. Diagnose failures and return *only* to the responsible stage. Repeated failures trigger method review rather than endless prompt retries.
6. **DELIVER:** Update traveler/storyboard with current accepted assets and unresolved issues; present finished TEST workout for owner acceptance. No final publication, privacy change, or new spending authorization is implied.

## Production traveler and traceability
The traveler is the human-readable visual status board (poses, clips, stage, pass/hold, blockers, previews). A machine-readable asset registry links each short asset ID to file URI/Drive ID, SHA where available, exact prompt, provider/model/version, generation settings/seed where available, ordered reference IDs, parent/derived asset IDs, edit history and pass/reject reason. Use short filenames such as `C1_E4_K02.png` and a separate metadata record keyed by asset ID; do not pack metadata into filenames. Keep rejects and useful experiments findable but out of the active handoff. No claims of deterministic reproducibility.

Maintain a provider-specific prompt library ([PROMPT_LIBRARY.md](PROMPT_LIBRARY.md)) with tested successful phrases, misleading trigger words, limb-alternation pitfalls and example asset IDs. For example, historical “scissor jump” may prompt exaggerated jumping; describe the actual low alternating fore-aft foot shuffle and opposite arm swing. **Rule (owner, 2026-12-10): prompts describe only the physical movement, never the historical exercise name or source.** Mark observations as tested only with supporting results; do not assume wording transfers across Flow, Grok or other models.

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
