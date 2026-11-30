# Mark v1.6 / Look 1 Light Grey: current reference handoff

**Date:** 2026-11-29 (America/Denver)  
**Stage:** Official **Mark character version 1.6** (Charles, 2026-11-29), within the **5BX project v1.x TEST** stage. "Revision 7" is the historical internal nine-card asset filename, not the Mark version or a project v2 release.  
**Scope:** Reference images and form QA only. No generated exercise video was tested or accepted in this change.

## Owner review and result

Charles preferred the bright medium-blue tank, light neutral-grey coaches' shorts, and blue mesh shoes with yellow lace locks. He requested the four-panel face/footwear detail and corrected the nine-card exercise 2 panel: **PARTIAL SIT-UP with both legs straight**, not a bent-knee crunch. He also corrected the anatomical logo side: the small embroidered italic CFC belongs to Mark's **wearer's left-front shorts hem**, so it must be **invisible** from a right-side camera.

The four-panel close-up card and revised nine-card were visually inspected. Charles then explicitly named this selected character appearance **Mark v1.6** and requested the current hi-res PNGs and both reference cards be committed in Git so a clone is self-contained. Frames 1–5 and 7–9 were copied unchanged from the previous card revision. The new partial sit-up start and small-lift companion were generated from the prior Look 1 front/portrait and bent-knee reference, then both had the incorrect near-side CFC removed. Both corrected frames show straight legs, heels grounded, and matched blue shoes.

## Reusable files and verified SHA-256

The exact original PNGs and full ZIP remain in owner-accessible ChatGPT Library for archive. The **current individual high-resolution PNGs plus the two review cards are also checked in directly at [photo-traveler/reference/mark-v1.6/](../../photo-traveler/reference/mark-v1.6/README.md)**. The Git cards use visually equivalent standard 8-bit PNG encoding to reduce repository size; their Git SHA-256 differs from the archival cards below. Source pose PNGs are unchanged. No Git LFS is needed to inspect or use the current references.

| Artifact | Library link | SHA-256 |
| --- | --- | --- |
| Four-panel close-up (front, three-quarter, right profile, side shoe) | [Mark_Four_Panel_Closeup_v7.png](https://chatgpt.com/library?file_id=libfile_04d254bcb82481919aae93de682f2d7e&account_id=personal) | 0d1e0dbe33f3e5b282d41147aee4fb01916f578634ccb6d21f6c18745f5aee70 |
| Nine-pose reference with corrected #6 | [Mark_Nine_Pose_Reference_v7.png](https://chatgpt.com/library?file_id=libfile_e8110ea42ae48191885d0cec631c59d7&account_id=personal) | ce7c65b9f9535e53ff4c8d07ab7cfae72a972c3d549c1ee6ca939f2cb2f1fdd0 |
| Full high-resolution PNGs, detail crops, pose-6 companion and README | [Mark_Look1_HiRes_Review_v7.zip](https://chatgpt.com/library?file_id=libfile_c44690deb2388191a3622aabf076f4c2&account_id=personal) | f179306fd6ea5595edfd828a441dff7ff9486759de0f23a0819246f614defaba |

Inside the ZIP:
- 06_partial_situp_start.png, SHA-256 790afb759efed4376e1d6f62eb0cb00620651b56c5b7735a1b53c784bc4d9cfa.
- 06_partial_situp_small_lift_companion.png, SHA-256 58f935768f86b0b972c16e91e91706d892a27c15c4e184cd75e8f95f0aa65be2.
- Each individual pose and four exact close-up crops; all reference-card montages assembled without regenerating the figures.
- Previous independent package: [revision 6 ZIP](https://chatgpt.com/library?file_id=libfile_b553925c02d88191a2afa98951c393d0&account_id=personal). It retains the superseded bent-knee #6 frame for diagnostic history.

## Current browsable images in the repository

- [Nine-pose reference](../../photo-traveler/reference/mark-v1.6/00_nine_pose_reference.png)
- [Four-panel face, hair and shoe close-up](../../photo-traveler/reference/mark-v1.6/00_four_panel_detail.png)
- [Straight-leg partial sit-up START](../../photo-traveler/reference/mark-v1.6/06_partial_situp_start.png) and [small UPPER lift](../../photo-traveler/reference/mark-v1.6/06_partial_situp_small_lift_companion.png)
- [README with all individual pose links](../../photo-traveler/reference/mark-v1.6/README.md)

## Identity, outfit and anatomy lock

1. Mark looks 12–13: soft middle-school face and untoned body, short sides and slightly messy mostly straight brown hair, no ringlets, perms, shaved fade, facial hair or adult jawline.
2. Plain medium-blue tank; light-grey notched coaches' shorts, front slanted pocket opening with one **thin blue line**, construction seam not another pocket, plain rear pocket.
3. CFC in blue italics, small, **wearer's left-front hem only**. In camera-right profile and right-side floor views, this is hidden. No duplicate or near/right-side CFC.
4. Shoes are a consistent **pair**: textured blue mesh, diagonal side overlays, subtle yellow lace locks, grey socks, very light-grey slightly worn-in soles. Use the four-panel shoe close-up as the single design anchor, even if the stripe shape differs slightly in historical poses.
5. Partial sit-up starts with both legs extended flat, knees unbent, heels on the white floor, hands by thighs. The up phase raises only head, shoulders and uppermost back a few inches. Lower back, pelvis and heels stay down. Never render a bent-knee crunch or full sit-up.
6. Prone back-extension shoe contact should be checked during motion generation; a rear shoe or toe can deform at ground contact. The 22-degree right-front knee push-up retains comparable-length shins, raised feet and a youthful build.

## Production compatibility and honest status

**Important:** Existing AGENTS.md, VERSIONING.md and the Chart 1 native-source manifest still designate **Mark v1.5G** (charcoal shorts and grey/yellow shoes) as the approved *mandatory* production identity input. Charles now names the Look 1 light-grey/blue-shoe reference **Mark v1.6**, the current visual appearance. That does not automatically synchronize old production-control files. Its generation used its own previous-revision reference anchors, **not** the pinned v1.5G Drive master. Do not silently replace v1.5G or the Chart 1 EX01–EX05 inputs based on this document alone.

Before using these pixels in paid Flow/Grok video generation, reconcile Charles's latest clothing/identity preference with the current v1.5G production lock. Pin exact Drive file IDs and hashes, update the Drive traveler, master/traveler/manifest and storyboard together, and run the existing preflight. The current source PNGs and cards are committed directly in Git as requested. They have **not** been uploaded to Drive by this Git change. A merge is image-source integration, **not** video acceptance or project v2.

Prompt and edit history is in [the companion EX02 prompt and QA record](MARK_LOOK1_LIGHT_GREY_REV7_EX02_PROMPT_QA_2026-11-29.md).
