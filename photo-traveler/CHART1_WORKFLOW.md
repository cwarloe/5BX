# Chart 1: pose traveler to film storyboard (v1.x)

This is the current photographic workflow. All new stills are **TEST ONLY** until Charles accepts them. Project v2 remains reserved for an accepted workout video posted to YouTube.

**Before selecting or promoting any Mark v1.6 exercise still, use the [complete Chart 1 motion/pose inventory](MARK_V16_CHART1_MOTION_INVENTORY.md).** It lists all chronological slots, including repeated return-to-start positions, visibly unlocked knees during EX01 forward fold, the missing EX03 opposite-leg raise, EX04 true bottom push-up, and the EX05A↔EX05B run/scissor handoffs. A beautiful collection is not complete until these checks are covered on low-res cards and tested in 480p flipbooks.

## Two review tools, two different jobs

| Tool | Use it for | Images on screen |
| --- | --- | --- |
| [Pose decision traveler](chart1.html) | Compare pose cards and attempts, check 480p movement previews, record SELECTED / TEST / HOLD / REJECT decisions and prompts. | Small, low-resolution thumbnails. |
| [11-minute film storyboard](chart1-storyboard.html) | Review the **intended finished workout** in order: selected individual poses, cards, timer, loop points, transitions, and clear gaps. | The actual chosen high-resolution PNG files displayed as thumbnails. Each frame opens its source PNG. |

**Mandatory handoff:** When a chosen high-resolution pose is created, corrected, or replaced, update its image, position, link, and visible status **in the film storyboard in the same work session**. Updating a folder or text ledger alone is incomplete. The storyboard is the single place Charles should need for production review.

## Still-image production steps

```mermaid
flowchart TD
  A["Check latest GitHub and Drive instructions"] --> B["Choose low-res pose sequence"]
  B --> H["Inventory every existing card panel"]
  H --> I["Mix and match selected frames"]
  I --> C["Make 480p still-frame flipbook"]
  C --> D{"All slots usable?"}
  D -->|No| J["Keep winners; generate missing options"]
  J --> H
  D -->|Yes| E["Generate individual high-res PNGs"]
  E --> F["Check Mark identity and anatomy"]
  F --> G["Update film storyboard and QA ledger"]
```

1. **Preflight.** Check GitHub main HEAD, commits, open PRs, `AGENTS.md`, `CLAUDE.md`, the current Drive traveler, and the locked white-studio Mark v1.6 master. Do not use historical track/outdoor or rejected actor images for generation.
2. **Pose decision and mandatory harvest-and-fill loop.** Retrieve all existing candidates and put every panel on one comparison board. **Two five-panel cards mean ten panels to examine first.** Score each panel against each required slot for correct anatomical movement, stable camera, identity and neighboring motion. Harvest the best matches from **different cards**, reuse exact return/rest images, and assemble the chronological low-res card. Check its 480p still-frame flipbook. **Keep all winners** when a slot is still weak or missing. Then generate a targeted single pose, short option card or another full card—as useful—to fill only the remaining slot(s), add its panels to the bank, and remix. There is no fixed card count. Do not restart an otherwise working exercise or change its established camera merely because an individual card was defective. A diagnostic different-angle study must not enter the selected motion series without Charles's approval. Keep near/far leg motion, contacts, and loop ends correct.
3. **High-res still.** Generate each distinct pose as its own PNG. Attach the real [approved Mark v1.6 full-body master](https://drive.google.com/file/d/1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8/view), plus the current white exercise pose image, to every new generation. The older native EX01–EX05 frame IDs are mechanics-only history until regenerated/verified against v1.6. Do not spend Flow/Grok credits with mixed-identity inputs. Small source thumbnails are pose guides, not high-resolution deliveries. Reuse an identical still at two sequence slots when that avoids needless drift.
4. **QA.** Check face and hair, ordinary soft middle-school build, pale skin, right wristband, lace-lock shoes, grounded hands/feet, movement direction, and scene/framing. Keep a short TEST / APPROVED / HOLD reason.
5. **Storyboard handoff.** Put **all selected high-res sequence slots** on the [film storyboard](chart1-storyboard.html) with a direct PNG link, exact exercise/phase, source version, and visible QA label. Do not make Charles open a separate folder for each exercise to see the production order. Update the [high-res image ledger](../sprites/docs/MARK_V1_5G_HIRES_SINGLE_POSE_LEDGER_2026-11-29.md) and Drive traveler at the same time.
6. **Later video gate.** Do not start Grok/Flow generation just because stills exist. Wait for authorization to produce a new workout take; keep finished footage subject to Charles's acceptance. When authorized, use white backgrounds first. Cue title/tip belongs upper left and countdown upper right. The olive/orange/cream scheme belongs on cue cards; the deferred gym has a cream back wall without a permanent logo.

## Current still-image state (November 28, 2026)

| Exercise | High-res storyboard slots | Current gate |
| --- | --- | --- |
| 01 · Toe touch | P01–P04; P03 reuses the P01 image | TEST ONLY; bend and shoes need identity QA |
| 02 · Partial sit-up | P01–P04; P04 reuses P01; P02 shoe-lock ALT A preferred | TEST ONLY; modest shoulder lift, not a full sit-up |
| 03 · Alternate leg raise | P01–P04; original owner-positive card preserved | TEST ONLY; check subtle swap in high-res frames |
| 04 · Knee push-up | P01–P04; P04 face/shoe ALT A preferred | TEST ONLY; check age, shoulder contour, contacts |
| 05A · Run | No promoted high-res opposite-leg set | HOLD; diagnostic attempts archived |
| 05B · Scissor hops | No promoted high-res opposite-leg exchange set | HOLD; corrected B5 is a test, not verified |

The previous gym-first work plan was historical. Do not treat its green-wall descriptions, head-only sit-up, old source images, or gym prompts as current instructions. The [GitHub production guide](../AGENTS.md) and [Drive working traveler](https://docs.google.com/document/d/1sD75o09rmUlNDMB11AbnP9AaPde9OViS/edit) control new work.
