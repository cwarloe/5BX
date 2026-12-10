# Short media filenames (pilot: Chart 1)

Owner preference, 2026-12-10: **keep Drive folders shallow and filenames meaningful.** Do not bury files in chart/character/version/status folder hierarchies.

## Format

`C<chart>_EX<two-digit exercise>[A|B]_[P<two-digit pose>|LOOP|TRANS|VIDEO]_<Character><identity version>_<status>[_v<revision>].ext`

Examples:
- `C1_EX02_P03_Mark1.6_TEST.png`
- `C1_EX05A_P01_Mark1.6_TEST.png`
- `C1_EX05B_LOOP_Mark1.6_TEST.mp4`
- `C1_EX05A-05B_TRANS_Mark1.6_TEST_v02.mp4`

`Mark1.6` identifies the character's identity/look version. Optional `v02` identifies **this asset's own revision**, not the character version. Avoid inventing a revision number when provenance is unknown.

Status suffixes: `TEST` = not accepted for production; `REJ` = rejected (retain with QA reason); `OK` = reviewed/accepted production asset; `FINAL` = owner-approved delivered finished video only. Do **not** label a selected candidate `OK` or `FINAL` simply because it was placed in a selected folder. Preserve QA status separately in the registry as authoritative metadata.

Asset identifiers are **Drive file IDs**, not filenames. In the machine-readable registry record original filename/alias, current filename, Drive ID, image/video type, chart, exercise, pose/phase, character/version, generation model, exact prompt, settings, parent assets, QA result, and output revision when known. Renaming must preserve IDs and existing linkages. Keep original names before migrations.

Folder structure: retain a shallow Chart 1 working area and an archive for rejected/historical material; avoid new per-pose, per-version, or per-status folders. The Traveler links to Drive assets using their IDs.

## Pilot applied in Drive

Five individual pose stills in `USE THESE — Chart 1` were renamed without changing Drive IDs: `C1_EX05A_P01/P02/P03_Mark1.6_TEST.png` and `C1_EX05B_P01/P02_Mark1.6_TEST.png`. This was **naming only**, not visual QA or production approval. Existing outputs should be inventoried before bulk renaming. No multi-pose cards may be reintroduced as generation references.
