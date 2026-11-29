# 5BX photographic production — agent working guide

## Purpose

Create a consistent, believable, high-quality 5BX workout series and carry it through to playable finished video. The real photographic Mark character is our current direction; the historical cartoon pipeline remains available as background reference.

The team has learned a great deal from experiments. The productive habit now is **use what works, finish the next stage, and keep the exercises moving**. A good reference card and its major-pose images form a handoff to video production. They can remain settled while we work on motion, editing, timing, and the final workout. We can revisit a still when a meaningful production issue emerges.

## Project release labels (Charles directive, 2026-11-28)

**The entire photographic 5BX production program remains `v1.x` TESTING.** Baseline/prototype is **v1.0**, the first new Mark appearance sheet is **v1.1 TEST**, and the flatter-torso sheet is **v1.2 TEST**. Future refinements increment v1.n. **Do not call any current card, still, workprint, engineering PR, or generated asset project version 2.** Project **v2** is reserved for a **new finished workout video accepted by Charles and posted to his YouTube channel**; record that video URL and owner acceptance before promotion. See [VERSIONING.md](VERSIONING.md) and [Mark's v1.x trial crosswalk](sprites/docs/MARK_IDENTITY_VERSION_LEDGER.md).

**CURRENT APPROVED production identity: Mark v1.5G**, the scissor-cut-taper, white-studio four-view master, [Drive ID `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`](https://drive.google.com/file/d/1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu/view), SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`. Charles approved this exact variant on **2026-11-28**. **Previous approved baseline: v1.0**, Drive ID `1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c`, SHA-256 `d625c948f4f78fd35f75421fc62b059bb0c2adb2922b4cd20cf2a8334cd7493d` (legacy `V2` filename), is retained for historical comparison and fallback, **not** the primary generation attachment. v1.1–v1.5F and the original v1.5G TEST file are provenance/experiments; production uses the approved copy of v1.5G. Preserve historical prompts, hashes, file IDs and archival labels. Project remains **v1.x TESTING**.

## Active production-source gate (Charles directive, 2026-11-27)

**Mandatory before starting ANY new production task or Grok/Flow/image-generation job.** These are current decisions, not optional style preferences.

**Start-of-task refresh (STOP if skipped):** (a) fetch current GitHub `main` HEAD, recent commits and open PRs; (b) read current `AGENTS.md`, `CLAUDE.md`, applicable merged production docs and the newest Drive Chart 1 traveler/exercise-folder QA; (c) check whether newer completed work already solves the task, and whether open PRs contain relevant changes; (d) compare instructions and asset versions, resolve conflicts using Charles's newest explicit decisions and the approved white-reference set; (e) record the commit SHA, Drive file IDs and selected references in the handoff BEFORE submitting a generation. Do not treat open PRs as merged or auto-merge them merely because they are newer; only merge compatible, tested engineering PRs within prior authorization. No new generation or archive selection until this refresh completes.

1. **Source order:** Charles's latest explicit direction > current Google Drive `00_CHART1_TRAVELER__OPEN_FIRST.md` and its per-exercise working folder > current approved image/card and clean prompt > historical experiments. Search recent Drive and GitHub first; do not pick a reference merely because it appears in Flow/Grok history.
2. **Approved image family:** Use the current **white-background, photorealistic Mark** exercise cards and individual high-resolution poses from the designated Drive exercise folder. For Chart 1 Exercise 5b, the current set is the **six accepted white-background pose PNGs**, six-phase card, two leg-leading cards, and clean scissor prompt linked by the traveler and `QA_SCISSOR.txt`. Existing verified white-background loop footage is the first editing candidate. Verify the actual images before submission.
3. **Hard exclusion:** Do not upload, reference, condition on, regenerate from, or reuse any outdoor running-track/grass/trees assets, old marker-based track images, legacy Flow scene/video history, or rejected/archived images for new video runs. The older original V2 identity sheet with track scenery may be consulted solely for **visual comparison** while preparing a clean-background identity reference; never send the track-containing original to a video model. Charles approved clean-background Mark **v1.0** on 2026-11-27, then **promoted Mark v1.5G** as the current clean-white four-view production master on 2026-11-28 (Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`, SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`). Retain prior v1.0 (Drive `1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c`) for history/fallback and the original outdoor V2 solely for visual provenance. These remain diagnostic history only. This overrides any older traveler line or prompt suggesting outdoor references as extra conditioning.
4. **Motion:** Small, modest schoolboy exercise movements; scissor hop about 3–4 inches, correct physical near/far leg exchange, compact relaxed arm swing rather than straight shoulder-height/90-degree arms, no ballet, gymnastics, extreme split, sprint, long leap, or unnatural anatomy. Same youthful character identity, shorts, footwear, and stable camera.
5. **Presentation (current):** Finish **white-background exercise footage first**; gym integration is explicitly deferred and is not a prerequisite for the current cut. If a gym is revisited later, its back wall is **cream** with no permanent logo. Olive drab, burnt orange and cream belong on the cue cards. Put the **exercise title and instructional tip upper LEFT** and the **countdown timer upper RIGHT**. Lower-left/right CFC mark, Charles portrait or a combination remain **open design choices**; do not lock one in or cover exercise motion.
6. **Preflight evidence:** Before spending credits, record the exact Drive URL/file IDs of each chosen approved reference, prompt text and exercise/version, plus a short visual check confirming WHITE background and correct identity/poses. If any input conflicts with these rules, **do not generate**; locate the correct current working asset or report the gap. Once generated, record provider, output link and a frame-level pass/reject result. No generated video is final until Charles approves the exact output.

**Non-negotiable Mark identity attachment:** Every **individual** Google Flow/Grok/image-generation run and every retry must include the current owner-approved **white-studio four-view Mark v1.5G approved master (Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`, SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`) as an actual image input** (linked in the Drive traveler) AND the approved white-background exercise-specific pose/card input. Text descriptions, old Flow scenes, a prior generated video's first frame, or a provider's remembered actor do not count as the identity master. If the interface lacks enough input slots, HOLD and prepare a deterministic combined reference from approved images rather than silently dropping identity. Compare first/middle/last output frames with the master for the same youthful face, dark-brown hair with loose soft curls on top and a natural scissor taper on the sides (tops of the ears visible), pale untanned skin, ordinary soft roughly 13-year-old body, realistic limb proportions, blue tank, loose charcoal shorts, gray/yellow shoes and single right wristband. Reject drift to an older, muscular, gymnast, professional runner or other boy even when exercise motion is good. Do not create more identity variants as an automatic fix; use the locked master and report a genuine reference/input constraint.

## Still-image retry and writing rules (Charles directive, 2026-11-28)

- If a reference card or still is not correct and a practical next method exists, test **at least three different approaches** before putting it on HOLD. Change the method, not only a few prompt words. Check every result against Mark's identity and exercise motion. Do not start videos to satisfy this still-image retry rule.
- Keep the **exact prompt**, approved reference file IDs, output link, and a short pass/fail reason for each attempt. Save rejected examples as diagnostics. Never promote them because they look realistic. Example: [EX05A and EX05B three-attempt record](sprites/docs/MARK_V1_5G_EX05_THREE_ATTEMPTS_2026-11-28.md).
- Write the main instructions in **short, controlled English**. Use ASD-STE100 as a writing target, not a claim of formal compliance. Prefer common words, active voice, one clear action per sentence, and small tables for status. Put full prompts and technical evidence in a separate record. Be longer only when a correct handoff needs the detail.
- Stop before three attempts only when the method is unsafe, not authorized, impossible with available inputs, or no credible next method exists. State the reason and preserve the work done.

## Creative judgment and momentum

- Begin by locating the strongest existing asset, exact prompt, and most recent practical assessment. Current Chart 1 Google Drive exercise folders and loop-review links are the best starting points. Grok/Flow history and archives may be inspected for diagnostic context only; they are not sources of new-generation image inputs.
- Make routine creative, technical, and quality decisions autonomously. Good, usable movement and very high visual quality matter more than endlessly exploring alternate camera angles or trying to eliminate tiny aesthetic differences.
- Work on independent exercise activities in parallel. The existing engineering workflow currently tracks a maximum of two *registered active release jobs*; asset recovery, useful preparation, and editing on other exercises can progress alongside them.
- When a meaningful defect affects motion, anatomy, identity, usability, or final presentation, make a focused correction and resume the production flow. Keep a short factual note of the issue and outcome.
- Share concise progress with Charles: what is ready, where it lives, what is moving into the next stage, and any decision that materially changes the exercise. His early feedback is welcome, while routine intermediate choices can be completed independently.

## Production path

**Visual traveler and film storyboard are different tools (Charles clarification, 2026-11-28):**

- **Visual traveler:** Use small, low-resolution pose thumbnails and 480p flipbooks to compare attempts, choose movement phases, and track SELECTED, TEST, HOLD, or REJECT decisions. Keep prompts, reference IDs, and reasons in the related QA record. The traveler is a decision tool, not the finished visual sequence.
- **11-minute film storyboard:** [Chart 1 film storyboard](photo-traveler/chart1-storyboard.html) is the **single pane of glass** for production review. As soon as individual high-resolution stills exist, show **each selected sequence slot on the page** in actual exercise order, including deliberate frame reuses. Show the exact high-res PNG as a thumbnail, link directly to the source file, and label approval state. Include cue cards, titles/tips at upper left, timer at upper right, loops and transitions. Mark any missing Exercise 5 movement plainly as HOLD. Do not substitute a folder link or a low-resolution pose card for a high-resolution frame.
- **Handoff rule:** Whenever a chosen pose is regenerated or an alternative becomes preferred, update the film storyboard frame mapping and visible status **in the same work session** as the traveler/ledger update. Keep TEST assets out of the APPROVED set until Charles accepts them. Do not imply that storyboard inclusion is release approval. The whole photographic project stays v1.x until an accepted new video is posted to YouTube.

The top of the film storyboard must remain usable on a phone without opening each exercise folder. A one-page overview is a convenience, not a replacement for the actual on-page high-resolution frame previews.

**Low-resolution pose preview gate (Charles, 2026-11-28):** Before making high-resolution pose PNGs or commissioning new video, stitch the selected current WHITE exercise card into a short **480p still-frame flipbook** with `tools/preview_chart1_flipbook.py`. Make one for every Chart 1 exercise. Check pose order, alternating limbs, body/camera scale, face/hair identity, and obvious hard changes. Record the direct MP4 link and pass/hold in the traveler. Correct useful stills first and rerun. This is a cheap local QA video made from photographs, **not** a generated exercise video or an approval. See [Chart 1 480p flipbook QA](sprites/docs/CHART1_480P_FLIPBOOK_QA_2026-11-28.md).

**Overlap steps 1–3 (Charles, 2026-11-28):** Do not wait for the whole reference card to be final before starting its flipbook. As soon as the pose sequence is plausible, make a 480p preview while card fixes continue. Share the card and preview together so Charles can respond to both. Use both feedback streams during motion/identity QA, then revise the card and regenerate the preview as needed. Work on the next exercise in parallel when references are ready. Only the **high-resolution PNG and generated-video promotion gates** wait for the combined review; a low-res preview is always a disposable TEST, not a final video.


1. **Recover and reuse:** Find the card, individual high-resolution poses, clean exact prompts, raw video, and any three-repetition loop already created.
2. **Complete the useful reference packet:** A card can contain as many major phases as the exercise needs; create individual high-resolution poses for genuine gaps. Maintain Mark's identity, believable anatomy and joints, clear direction, shoes, and consistent scene intent.
3. **Generate or recover motion:** Use the best available Flow/Grok references and practical video settings. Approximately three coherent repetitions give the editor room to select a natural cycle.
4. **Edit and assemble:** Trim flawed frames, normalize scale, build loops and workout-length segments, retain the current white-studio footage, and add separate editable exercise title/tip (upper left), countdown (upper right), and optional subtle lower-corner branding overlays. Gym integration is deferred.
5. **File and hand off:** Keep the current assets and clean prompts in the exercise folder, with the versioned QA note and historical alternatives accessible. Make the final playable video and relevant evidence easy for Charles to review.

The original 5BX movement description and the photographic motion contracts are useful guides for form and sequencing. Character poses may use natural, age-appropriate range rather than an unnecessarily extreme demonstration.

## Evidence, review, and ownership

The existing versioned QA note and `5bx-production` handoff comment are the shared production record. Record the source asset, exact submitted prompt, provider/model/settings, relevant media link or hash, practical form observations, and next action there. Use the existing photographic index for output links.

`READY_FOR_REVIEW` describes a specific **playable MP4** with technical, identity, form, and looping evidence summarized for Charles. `DONE` is reserved for Charles's explicit acceptance of that exact finished video. A technical test and a convincing still are useful evidence, while the final visual judgment belongs to the finished motion.

Protect private source media and treat publication as a separate, explicitly accepted step. Bring a material safety, rights, access, payment, or release decision to Charles as one concrete question while other work progresses.

## Engineering references

- `sprites/docs/PHOTOGRAPHIC_PRODUCTION_STANDARD_WORK.md`: detailed historical engineering controls and QA templates; consult relevant portions when a technical question calls for them.
- `photo_motion/README.md` and `photo_motion/CHART1_MOTION_CONTRACTS.md`: motion specs, provenance, and inspection tooling.
- For repository code changes, the available verification commands are:
  - `python3 -m photo_motion validate photo_motion/specs/*.json`
  - `python3 -m unittest discover -s photo_motion/tests`
  - `python3 -m unittest discover -s sprites/tests -p 'test_photo_*.py'`
  - `python3 sprites/kit/photo_workflow.py --repo-root . --check`
  - `python3 -m photo_motion.privacy_preflight --cached --check`

These checks support reliable engineering handoffs; the creative production decisions still require human judgment, momentum, and a finished video.

