# Checkpointed still-image QA — all six charts

Scope: selected high-resolution stills only. This process is separate from video, clinical exercise safety, and publication approval. Use the current Mark v1.6 identity master (or explicitly authorized alternate actor for a separate experimental stream). Never silently mix identities. Do not use rejected frames, archived versions, card crops, or video frames as native sources.

## Review order

1. Inventory current chart folders; record filenames, source IDs, dimensions and SHA-256. Note missing poses and derived/matched files rather than calling them native. Verify the identity reference. Deduplicate identical shared poses by hash while preserving chart-specific coverage.
2. Build non-destructive comparison sheets of one exercise at a time, normally 2–4 distinct poses. Include the identity reference or view it alongside. Preserve aspect ratio and originals. Review at comparable head/torso scale; use source-resolution crops for ambiguous features. Do not mistake camera angle, clothing folds or foreshortening for anatomy drift.
3. Evaluate character appearance (face/hair), apparent age (target visual specification, not exact age inference), body build/muscularity, head/body and limb proportions, anatomical coherence (hands, feet, joints, limb ownership), and wardrobe/footwear. Hidden features are not assessable. Compare with same-angle anchors when possible.
4. Record each exercise immediately in a cumulative checkpoint table: chart, exercise, still count, source filenames/hashes, character, age, build/proportions, anatomy, wardrobe, overall rating, specific phase/observation, confidence and recommended action. Record reviewer identity and evidence inspected. Do not imply independent review if the same assistant performed it.
5. Rate Pass (no material visible defect), Minor drift (possible/subtle; inspect, usually retain), Correct (material issue or ambiguity needing resolution), or Not assessable (missing/occluded/unavailable). Separate confirmed defects from perspective-dependent suspicions. For multi-phase poses, verify limb ownership and consistency across phases; no inference about actual motion from stills alone.
6. Once all exercise groups are checkpointed, compare corresponding exercises and reusable poses across charts. Prioritize the smallest targeted replacement; preserve owner-selected good poses. Missing sets are completion work, not failed character QA.
7. Parallelize independent source retrieval or exercise-group review if genuinely available, but commit each result independently; do not block the chart report on a failed group. Resume at the next unfinished exercise after interruption. Mark outstanding scope explicitly; no fictitious pass or delegated review.
8. Save the consolidated private review table and source inventory. Keep private image bytes and Drive identifiers out of public documentation. Apply corrections only with appropriate generation authorization and re-review affected poses. This protocol does not modify existing preflight gates, owner approval, spending, release or versioning.

## Minimal checkpoint

| Chart | Exercise | Source/phase | Character | Age appearance | Build/proportions | Anatomy | Wardrobe | Rating | Evidence/action |
|---|---|---|---|---|---|---|---|---|---|
| Cn | EXnn | filename/hash | Pass/Minor/Correct/N/A | ... | ... | ... | ... | ... | concrete visual finding |
