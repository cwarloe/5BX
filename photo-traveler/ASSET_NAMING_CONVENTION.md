# Short media filenames (pilot: Chart 1)

Owner preference, 2026-12-10: **keep Drive folders shallow and filenames meaningful.** Do not bury files in chart/character/version/status folder hierarchies.

## Format

`C<chart>_EX<two-digit exercise>[A|B]_[P<two-digit pose>|LOOP<nn>|CLIP<nn>|TRANS<nn>|FULL<duration>s]_<Character><identity version>_<status>[_v<revision>].ext`

Examples:
- `C1_EX02_P03_Mark1.6_TEST.png`
- `C1_EX05A_P01_Mark1.6_TEST.png`
- `C1_EX05A_LOOP01_Mark1.6_TEST.mp4` — repeatable 5A loop
- `C1_EX05B_LOOP02_Mark1.6_OK.mp4` — second accepted 5B loop
- `C1_EX05_CLIP01_Mark1.6_TEST.mp4` — ordered video segment, not necessarily seamless
- `C1_EX05A-05B_TRANS01_Mark1.6_TEST_v02.mp4` — first A-to-B transition, second asset revision
- `C1_EX02_FULL60s_Mark1.6_TEST.mp4` — assembled one-minute video awaiting approval
- `C1_EX01_FULL120s_Mark1.6_FINAL.mp4` — approved two-minute video (example only)
- `C1_EX05_FULL360s_Mark1.6_FINAL.mp4` — approved six-minute combined 5A/5B video (example only)

### Video segment types

- `LOOP01`, `LOOP02`, etc.: short **seamless repeatable** sections; number identifies a distinct candidate/segment, not the number of repetitions.
- `CLIP01`, `CLIP02`, etc.: discrete ordered sections that are not necessarily seamless loops.
- `TRANS01`, `TRANS02`, etc.: transitions or bridges between phases; include a source-to-destination exercise suffix where relevant, such as `EX05A-05B`.
- `FULL60s`, `FULL120s`, `FULL360s`: **assembled complete exercise video** of planned duration in seconds. `FULL` does not itself imply approval; `TEST` or `FINAL` conveys that. The stated duration should match the actual final edit, not an arbitrary label.
- Use zero-padded two-digit segment numbers; never rename a clip from `LOOP` to `FULL` just because it was stretched through repetition. `FULL` means the complete assembled exercise, including required sections/transitions.
- For an assembly containing both 5A and 5B, use `EX05` rather than `EX05A` or `EX05B`. Do not pack internal sequencing, exact cuts, source links, repetitions, or timestamps into the filename: keep these in the registry/traveler.

`Mark1.6` identifies the character's identity/look version. Optional `v02` identifies **this asset's own revision**, not the character version. Avoid inventing a revision number when provenance is unknown.

Status suffixes: `TEST` = not accepted for production; `REJ` = rejected (retain with QA reason); `OK` = reviewed/accepted production asset; `FINAL` = owner-approved delivered finished video only. Do **not** label a selected candidate `OK` or `FINAL` simply because it was placed in a selected folder. Preserve QA status separately in the registry as authoritative metadata.

Asset identifiers are **Drive file IDs**, not filenames. In the machine-readable registry record original filename/alias, current filename, Drive ID, image/video type, chart, exercise, pose/phase, character/version, generation model, exact prompt, settings, parent assets, QA result, and output revision when known. Renaming must preserve IDs and existing linkages. Keep original names before migrations.

Folder structure: retain a shallow Chart 1 working area and an archive for rejected/historical material; avoid new per-pose, per-version, or per-status folders. The Traveler links to Drive assets using their IDs.

## Pilot applied in Drive

Five individual pose stills in `USE THESE — Chart 1` were renamed without changing Drive IDs: `C1_EX05A_P01/P02/P03_Mark1.6_TEST.png` and `C1_EX05B_P01/P02_Mark1.6_TEST.png`. This was **naming only**, not visual QA or production approval. Existing outputs should be inventoried before bulk renaming. No multi-pose cards may be reintroduced as generation references.
