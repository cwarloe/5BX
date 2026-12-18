# Chart 1: pose traveler to film storyboard (v1.x)

This is the current photographic workflow. All new stills are **TEST ONLY** until Charles accepts them. Project v2 remains reserved for an accepted workout video posted to YouTube.

**Before selecting or promoting any Mark v1.6 exercise still, use the [complete Chart 1 motion/pose inventory](MARK_V16_CHART1_MOTION_INVENTORY.md).** It lists all chronological slots, including repeated return-to-start positions, visibly unlocked knees during EX01 forward fold, the missing EX03 opposite-leg raise, EX04 true bottom push-up, and the EX05A↔EX05B run/scissor handoffs. A beautiful collection is not complete until these checks are covered on low-res cards and tested in 480p flipbooks.

## Two review tools, two different jobs

| Tool | Use it for | Images on screen |
| --- | --- | --- |
| [Pose decision traveler](chart1.html) | Compare pose cards and attempts, check 480p movement previews, record SELECTED / TEST / HOLD / REJECT decisions and prompts. | Small, low-resolution thumbnails. |
| [11-minute film storyboard](chart1-storyboard.html) | Review the **intended finished workout** in order: selected individual poses, cards, timer, loop points, transitions, and clear gaps. | The actual chosen high-resolution PNG files displayed as thumbnails. Each frame opens its source PNG. |

**Mandatory handoff:** When a chosen high-resolution pose is created, corrected, or replaced, update its image, position, link, and visible status **in the film storyboard in the same work session**. Updating a folder or text ledger alone is incomplete. **As the final step before the storyboard and traveler are considered current, rebuild the native-source 480p flipbooks and reconcile their exact PNG inputs with every displayed sequence slot.** The storyboard is the single place Charles should need for production review.

## Still-image production steps

```mermaid
flowchart TD
  A["Check latest GitHub and Drive instructions"] --> B["Choose low-res pose sequence"]
  B --> H["Inventory every existing card panel"]
  H --> I["Mix and match selected frames"]
  I --> C["Make 480p still-frame flipbook"]
  C --> D{"All slots usable?"}
  D -->|No| J["Keep winners; generate full low-res card"]
  J --> H
  D -->|Yes| E["Generate individual high-res PNGs"]
  E --> F["Check Mark identity and anatomy"]
  F --> K["Rebuild all changed native flipbooks"]
  K --> L["Verify 29 source links and hashes"]
  L --> G["Update storyboard and Drive traveler"]
```

1. **Preflight.** Check GitHub main HEAD, commits, open PRs, `AGENTS.md`, `CLAUDE.md`, the current Drive traveler, and the locked white-studio Mark v1.6 master. Do not use historical track/outdoor or rejected actor images for generation.
2. **Pose decision and mandatory harvest-and-fill loop.** Retrieve all existing cards and put every panel on one comparison board. **Two five-panel cards mean ten panels to examine first.** Score each panel against each required slot for correct physical limb movement, stable camera, current Mark identity and neighboring motion. Harvest the best matches from **different full cards**, reuse exact return/rest images, and assemble the chronological selected low-res card. Check its 480p still-frame flipbook. **Keep all winners** when a slot is still weak or missing. Alter the prompt for the weak phase, but generate **another complete low-res exercise card at the same camera with every required phase** (five for EX03), add all new panels to the bank, and remix. Repeat as needed; no fixed card count. **No exploratory high-res single poses before the full selected low-res sequence passes.** Do not restart from scratch or change the established camera. Keep near/far leg motion, contacts, and loop ends correct.
3. **High-res still.** Generate each distinct pose as its own PNG. Attach the real [approved Mark v1.6 full-body master](https://drive.google.com/file/d/1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8/view), plus the current white exercise pose image, to every new generation. The older native EX01–EX05 frame IDs are mechanics-only history until regenerated/verified against v1.6. Do not spend Flow/Grok credits with mixed-identity inputs. Small source thumbnails are pose guides, not high-resolution deliveries. Reuse an identical still at two sequence slots when that avoids needless drift.
4. **QA.** Check face and hair, ordinary soft middle-school build, pale skin, right wristband, lace-lock shoes, grounded hands/feet, movement direction, and scene/framing. Keep a short TEST / APPROVED / HOLD reason.
5. **Final native flipbook reconciliation (mandatory last production check).** From the **exact current native PNGs chosen for the full 29 chronological storyboard slots**, regenerate 480p still flipbooks for each of the six movement tracks using `tools/preview_chart1_flipbook.py --sequence-file` or an equivalent source-verified renderer. Repeat **the identical file bytes** for reset/return slots; do not regenerate or borrow an old low-res crop for a native slot. Check face and shoulder size (especially EX01 overhead-arm T01/T03/T05), EX01 soft knees and natural-length T02 arms, EX02 S02 lift, EX03 near/far physical leg, EX04 bottom depth, EX05A R04 direction and EX05B C04 reverse-hop reuse. Write/retain the source-ID + SHA-256 CSV per flipbook. Run `node tools/verify_native_flipbook_handoff.js --csv-dir /path/to/rendered-csv-folder` against [the current 29-slot flipbook manifest](chart1_native_flipbooks_current_TEST.json) and check the actual rendered video. **Do not link an old preview as the active native flipbook** after changing any still. Keep older selection-card MP4s labeled as historical diagnostics.
6. **Storyboard and traveler closeout.** Put **all selected high-res slots** on the [film storyboard](chart1-storyboard.html) with a direct PNG link, exact phase, source version and QA label. Link the newly verified native flipbooks and source manifests in both the [pose traveler](chart1.html) and the Drive open-first traveler, update the README and QA ledger, and verify that every video links back to its exact active source PNGs. The storyboard is not current until these links agree. Do not make Charles open separate folders to see the production order.
7. **Later video gate.** Do not start Grok/Flow generation just because stills exist. Wait for authorization to produce a new workout take; keep finished footage subject to Charles's acceptance. When authorized, use white backgrounds first. Cue title/tip belongs upper left and countdown upper right. The olive/orange/cream scheme belongs on cue cards; the deferred gym has a cream back wall without a permanent logo.

## Video production: one bulk handoff

Browser AI agents (Claude, ChatGPT) can drive Flow and Grok but **cannot open a file picker or move a downloaded file**. Do not hand Charles files one at a time mid-run. Batch every upload into a single handoff, and route every download to Drive.

```mermaid
flowchart TD
  subgraph PREP["Claude: prepare the batch"]
    A["Check GitHub main, AGENTS.md, Drive traveler"] --> B["Verify Mark v1.5G master and pose PNGs by SHA-256"]
    B --> C["Build one movement guide per exercise"]
    C --> D["Name files plainly: 00 Mark master, 01 Toe touch guide, ..."]
    D --> E["Send Charles ONE zip"]
  end
  subgraph HAND["Charles: one handoff"]
    F["Unzip, then Flow: Upload media, Ctrl+A, Open"]
    G["One-time setting: Chrome downloads save to a Drive folder"]
  end
  subgraph PROD["Claude: produce with no further handoffs"]
    H["Run generation preflight"] --> I["Attach 00 master + that exercise's guide"]
    I --> J["Generate clip in Flow"]
    J --> K["Download: MP4 lands in Drive"]
    K --> L["Frame-by-frame QA: identity, form, camera, white background"]
    L --> M{"Pass?"}
    M -->|"No, within credit cap"| N["Adjust prompt or switch to Grok"]
    N --> I
    M -->|"Yes"| O["Pick loop points, fix seam, whiten background, stitch ~11 s loop"]
    O --> P["Save TEST loop + record to Drive; update storyboard and ledger"]
  end
  E --> F
  F --> H
  G -.-> K
  P --> Q{"Charles approves?"}
  Q -->|"Yes"| R["OWNER APPROVED"]
  Q -->|"Changes"| I
  X["Fallback if Flow upload is blocked: grok_video.py with the same files"] -.-> J
```

1. **Prepare the batch.** Gather every input for the whole run before asking Charles for anything: the master plus one movement guide per exercise (selected high-res stills on a single white contact sheet, hash-recorded). Name them so a person can pick them out: `00 Mark master (attach to every video).png`, `01 Toe touch guide.png`, `02 Partial sit-up guide.png`, and so on. Deliver one zip and say exactly what is in it.
2. **One handoff.** Charles unzips, opens Flow → Uploads → Upload media, selects all files with Ctrl+A, and opens them. One-time setup: Chrome Settings → Downloads → Location set to a Drive folder (for example `My Drive\5BX\Flow Downloads`), so every Flow download reaches Drive where Claude can read it.
3. **Produce.** For each exercise: run `tools/generation-preflight.js`, attach `00` plus that exercise's guide, generate, download, and QA frame by frame. Retry within the approved credit cap, or switch to Grok, without asking Charles again.
4. **Loop and record.** Choose loop points, fix the seam, whiten the background, and stitch the ~11-second loop. Save the TEST loop and its record (prompt, model, input hashes) to Drive, and update the storyboard and ledger. Charles's approval is the only gate after the handoff.
5. **Fallback.** If Flow uploads are blocked, the same named files run through `grok_video.py` / `google_video.py` (direct API, outputs saved straight to the Drive folder).

## Current still-image state (November 28, 2026)

| Exercise | High-res storyboard slots | Current gate |
| --- | --- | --- |
| 01 · Toe touch | P01–P04; P03 reuses the P01 image | TEST ONLY; bend and shoes need identity QA |
| 02 · Partial sit-up | P01–P04; P04 reuses P01; P02 shoe-lock ALT A preferred | TEST ONLY; modest shoulder lift, not a full sit-up |
| 03 · Alternate leg raise | P01–P04; original owner-positive card preserved | TEST ONLY; check subtle swap in high-res frames |
| 04 · Knee push-up | P01–P04; P04 face/shoe ALT A preferred | TEST ONLY; check age, shoulder contour, contacts |
| 05A · Run | Six-phase set #29, R1, #31, R2, R3, #34 (contact `1A50_9ZFTiVh8Lnp__sn8ZFIpCSORV1re`) | TEST loop `EX05A_Run_LoopA_f51-181_x2_11s_TEST.mp4` awaiting owner review; arm swing is small |
| 05B · Scissor hops | No promoted high-res opposite-leg exchange set | HOLD; corrected B5 is a test, not verified |

The previous gym-first work plan was historical. Do not treat its green-wall descriptions, head-only sit-up, old source images, or gym prompts as current instructions. The [GitHub production guide](../AGENTS.md) and [Drive working traveler](https://docs.google.com/document/d/1sD75o09rmUlNDMB11AbnP9AaPde9OViS/edit) control new work.
