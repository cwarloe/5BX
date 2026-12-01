# Proposed photographic workflow: harvest, produce, verify (review draft)

**Status: PROPOSAL ONLY.** This document does not replace `AGENTS.md`, grant generation/publication authority, modify source manifests, or relax current identity, exercise-form, preflight, or final owner-acceptance gates. Review and reconcile it with the current chart-specific traveler before adoption.

## Operating principle

**The low-resolution card is a candidate pool, not an acceptance unit.** A five-pose card may contribute just one excellent pose and still be successful. The production deliverable is a coherent *chronological sequence of selected poses*, followed by independent native high-resolution source frames and verified motion. Do not demand that all panels in any one generated card be perfect.

1. Identify every required chronological slot from the chart's motion inventory, including resets, opposite-limb phases, landings and run/scissor transitions. Select the current white Mark v1.6 identity master and locked exercise camera.
2. Inventory existing full low-resolution cards and **harvest every usable panel** into a slot-by-slot comparison board. Mix poses across cards. Two candidate cards trigger a selection pass before additional generation. Reuse the same physical source image for an exact repeat slot.
3. Assemble the best available low-resolution sequence and play it as a 480p still-frame flipbook. If a slot is weak, **keep all winners** and generate another *complete* inexpensive low-res card emphasizing that weak slot while preserving the entire motion and camera. Add its useful panels to the bank, remix and retest. Avoid exploratory high-res singles and avoid regenerating an already satisfactory complete selection.
4. Once the **composite sequence**, not a single card, is usable, render each distinct selected phase as an actual native high-resolution still with the exact current identity master **and** approved phase reference attached. Do not upscale low-res crops and call them native. Correct only defective phases.
5. Build native-source flipbooks and verify the exact per-slot source IDs, hashes, repeated bytes, camera/scale, limb ownership and chronological contacts. Update the storyboard and traveler together from those exact sources.
6. For an authorized video job, pin the current GitHub/Drive sources, approved attachments, provider, prompt, settings, quoted cost, intended duration/repetitions and loop boundaries in a per-run preflight receipt. If attachment slots, source identity, expense authority or chart authorization are insufficient, HOLD.
7. Generate actual motion, save the unchanged original MP4 and inspect full video: identity, form, near/far anatomy, contacts, camera, pacing, start/end seam and framing. Automated evidence supports human QA; it never substitutes for form approval.
8. Diagnose failures **at the stage that caused them**. Fix edit-level issues in the editor; retry motion with controlled prompt/endpoint changes when motion is defective; reopen approved stills only when they cause a demonstrated defect.
9. After accepted *test inputs*, assemble loops and transitions deterministically, add title/tip upper left and timer upper right, then review a complete white-background workprint. Final video acceptance, deployment and YouTube publication remain Charles's decisions; project v2 remains reserved as currently documented.

## Proposed value stream

```mermaid
flowchart TD
  A["Lock requirements and current sources"] --> B["Harvest panels from existing low-res cards"]
  B --> C["Assemble mixed-source pose sequence"]
  C --> D["480p pose flipbook QA"]
  D --> E{"All required slots usable?"}
  E -->|No| F["Generate another complete low-res card"]
  F --> B
  E -->|Yes| G["Native high-res distinct keyframes"]
  G --> H["Source-verified native flipbooks and storyboard"]
  H --> I["Authorized video preflight"]
  I --> J["Actual motion generation and QA"]
  J --> K{"Defect category?"}
  K -->|Motion| I
  K -->|Editing| L["Repair/assemble video"]
  K -->|Source pose| G
  K -->|Pass| L
  L --> M["Technical and human final review"]
  M --> N{"Charles accepts exact version?"}
  N -->|No| L
  N -->|Yes| O["Separately authorized publication"]
```

The branches show *where* rework belongs; they do not bypass re-preflight, new source-hash checks, or a new human review when an input changes.

## Lean controls to implement

| Control | Proposed standard | Why |
| --- | --- | --- |
| Single production record | One canonical exercise/action manifest containing selected phase mapping, references, outputs, QA and next action; render traveler/storyboard/status views from it | Eliminate duplicate manual status entry and disagreements |
| Stage handoff | A simple READY/HOLD/REJECT plus exact deliverable ID/hash and defect reason | Prevent ambiguous work-in-process |
| Defect routing | Classify as source pose / identity / motion anatomy / camera-framing / pacing-loop / edit-overlay / evidence-admission | Avoid returning a correct stage to production |
| Source QA | Automatically verify bytes, resolution, slot mapping, repeated frames, normalization and link freshness | Make mechanical checks repeatable |
| Video QA | Automatically inspect codec, duration, FPS, decoded frames, edge clipping and temporal discontinuities; have humans validate actual form and identity | Detect predictable faults without claiming automated exercise approval |
| WIP | Keep existing release-job limits unless authorized to change; prepare independent exercises in parallel | Protect constrained releases without idle upstream capacity |
| Asset organization | One flat current handoff plus a plainly labeled archive; short chart/exercise/phase filenames | Reduce searching and microfolder proliferation |

### Metrics (baseline first, then targets)

- **First-pass motion yield:** accepted usable first motion generations / first motion generations reviewed.
- **Credits per accepted motion clip:** generation credits consumed / accepted usable clips, including failed generations in numerator.
- **Rework rate:** cases returning to a completed earlier production stage / total stage handoffs.
- **Cycle time:** elapsed time from accepted high-res frame packet to accepted motion clip; distinguish active work from waiting.
- **Pareto defects:** count the primary reason for each failure, not every superficial symptom.

Do not optimize for cheapest generation if it decreases anatomy or identity quality. Review the dominant observed failure categories periodically; select one process improvement at a time and measure its impact.

## Video-specific production improvements

1. **Design a loop contract first:** starting/ending physical contacts, left/right limb identity, intended number of complete repetitions, native clip duration and destination player slot. Resolve duration compatibility *before* credit spend. The existing player gate's six-second scissor versus five-second slot mismatch illustrates why.
2. **Lock spatial composition:** fixed camera, whole body/head/shoes within safe margins, floor contact baseline and approximate subject size. Compare landmark positions across every phase and inspect size drift in rendered video.
3. **Use motion-specific conditioning:** stable hands/knees for push-ups; physical near/far leg tracking for alternating raises and scissors; restrained foot-lift and opposite arm swing for running. A single general-purpose motion prompt is unlikely to control all failure modes equally well.
4. **Separate content from overlays:** generate clean white-studio motion, then place titles, cues, timer and joins in repeatable post-production. Retain untouched generated originals.
5. **Check loop joins visually at normal speed:** seam metrics, reverse/optical-flow edits and pixel similarity are diagnostic, not proof of physically correct repetitive movement.

## Known reconciliation items before adoption

- The older current-state table in `photo-traveler/CHART1_WORKFLOW.md` predates newer Mark v1.6 29-slot and Chart 4 handoffs. Label historical snapshots as such or generate current state from manifests.
- Charles confirmed on December 1 that Mark **keeps his wristband**. It is part of the current identity and helps track physical limb ownership in motion QA. Preserve it consistently in references, stills and clips; do not remove it based on older notes.
- `photo_motion/PLAYER_MEDIA_ADMISSION.md` documents a QA-record identity collision for the separate EX05A run and EX05B scissor actions. Any authoritative-record refactor must support chart + exercise + action without manufacturing a duplicate acceptance ledger.
- The current admission gate explicitly does not authenticate final human approval or delivered URL bytes. Do not interpret a technical PASS as a release.
- The prior instruction to attempt three different methods for defective stills should be applied to *actual unresolved gaps*, not to an already complete mixed-source pose sequence.

## Adoption path (not executed by this PR)

1. Charles reviews the process and approves any changes to current gates.
2. Audit contradictory canonical instructions and agree on one authoritative chart/action record schema.
3. Pilot on one exercise, reusing current assets, without new paid generations.
4. Generate storyboard/traveler views and automated source QA from that record; compare exact links/hashes against the existing workflow.
5. Adopt incrementally only after demonstrating no lost provenance, no weaker form gate and less manual re-entry.
