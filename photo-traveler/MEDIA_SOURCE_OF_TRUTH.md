# 5BX media ownership and production reference policy

**Owner decision: 2026-12-10.** This policy governs the production workflow for all charts.

## Responsibilities

- **Google Drive is the canonical asset library** for original high-resolution stills, individual identity references, generated clips, edited loops, transitions, final candidate videos, and archived media. Preserve stable Drive file IDs and provenance. Do not maintain a competing GitHub media collection.
- **GitHub is the canonical process and metadata repository**: production workflow, scripts, prompt versions, QA criteria, machine-readable asset registry/manifests, and production instructions. Registry entries point to canonical Drive IDs and record source relationships, model, prompt, settings, status, and QA. Existing SHA-pinned assets and executable preflight gates must be reconciled before changes; do not silently bypass checks.
- **The HTML Traveler/storyboard is the human-facing production view**: it presents linked individual stills, clip previews, sequencing, progress, and review decisions. It is not a second asset store.

## Single-image generation inputs

- **One image = one pose or one frame.** Use independently stored, high-resolution individual photographs/stills as visual references. An identity reference may be a single front, rear, side, three-quarter, or face close-up.
- **Do not use composite multi-pose cards, contact sheets, or multi-panel exercise sheets as image/video generation inputs.** They can contaminate the pose and identity. Select only the minimum individual references needed for a run, ordinarily a full-body identity image and, when useful, a face close-up and/or one exercise-specific pose.
- Preserve multi-pose cards in **archive, excluded from production generation**; do not delete originals. Composite layouts may be created later for human instruction or review, but the Traveler/storyboard already serves this function with individually linked images.
- Historical GitHub copies and documentation that show composites are **legacy reference material, not production authority**. Do not select them for a new generation run.
- This policy does not itself approve paid generation or supersede exercise-specific QA and owner acceptance gates.

## Drive archive

Mark v1.6 composite reference archive: https://drive.google.com/drive/folders/1F3dW6iRyp43fjMpadDxZ5NDheoibDZ7m

Archived on 2026-12-10: `00_nine_pose_reference.png` and `00_four_panel_detail.png`. Individual high-resolution references remain in the active Mark v1.6 reference folder.

## Migration tasks

1. Audit existing manifests, preflight scripts, and reference documentation for composite-card requirements and GitHub-media dependencies.
2. Change those references through reviewed updates while preserving SHA checks and QA gates.
3. Keep existing assets intact until their Drive IDs and exact bytes are reconciled.
4. Ensure Traveler displays the canonical individual images and media links, not newly assembled generation-input cards.
