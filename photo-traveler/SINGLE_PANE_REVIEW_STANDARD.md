# 5BX single-pane visual review standard — Charts 1–4 (TEST)

## Owner-selected review pattern

The owner-provided `5BX_Chart1_Visual_Review_OFFLINE.html` is the **reference UX** for chart review. Preserve these features in future travelers:

- Each movement has its own section, in chronological order, with all currently selected pose slots visible together.
- Automatically playing, pausable pose flipbook derived from the exact selected sequence. Explicitly distinguish still-frame animation from a generated motion clip.
- Current qualifying movement video **in the same pane** when its exact asset is available and approved for that review distribution; otherwise clearly state **NO VERIFIED EMBEDDABLE MOTION CLIP**. Never substitute older, wrong-limb or dissimilar-actor footage.
- Separate yes / needs-change decisions for **stills** and **video**, optional correction notes, and one **Copy my decisions** action. Browser-local feedback is not owner approval.
- Visible TEST/HOLD labels, source traceability, and no publication implication.
- Prefer an actual standalone offline kit with media embedded whenever authorized bytes are available, but never claim an external-thumbnail page works offline.

## Current Chart 2–4 implementations

| Chart | Source mapped | Review | Remaining gap |
|---|---|---|---|
| 2 | 26 native still slots from `chart2-storyboard.html` | [Chart 2 single-pane](chart2-review.html) | Locate/reconcile current motion MP4s before embedding video. Drive thumbnails require access and internet. |
| 3 | 30 selected low-resolution cropped pose slots from `chart3-storyboard.html` | [Chart 3 single-pane](chart3-review.html) | Current source sheets are cropped; native final poses and qualified motion videos remain unverified. |
| 4 | 35 chronological slots (29 distinct native sources) from `chart4_native_highres_current_TEST.json` | [Chart 4 single-pane](chart4-review.html) | Native stills only; no approved current moving footage or public media package. |

These lightweight webpages intentionally link the existing canonical Drive stills and never copy/reclassify them as approved publication assets. **They are not offline equivalents** of the supplied Chart 1 bundle. This avoids unapproved public redistribution of private photographic or video media. If a Drive thumbnail is inaccessible, retain an explicit source link in the original storyboard; do not claim the pose is visible to every visitor.

For updates, reconcile source IDs, SHA-256 where available, exact sequence and QA record from the underlying authoritative manifest. Keep production evidence and rejected attempts outside the high-level reviewer surface. Keep Chart 4 alternate-actor experiments separate from the Mark 1.6 production sequence.

## PR acceptance gates

1. Each link opens the intended chart; chronological pose count remains 26 / 30 / 35.
2. Flipbook pauses/resumes and includes return/repeated phases.
3. Stills/video judgments and notes persist only in browser local storage, and copied decisions are readable.
4. Missing videos are clearly marked; no still-reel is labeled completed motion.
5. No media permissions, privacy controls, spending, or final publication changed.

This standard extends `PRODUCTION_WORKFLOW.md`; it does not supersede its asset-handling, approved-identity, sequential-generation or video QA rules.
