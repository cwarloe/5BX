# Exact TEST-media approval for the public 5BX review site

Status: approved workstream; TEST-only publication scope.

## Owner decision (2026-11-30)

Charles explicitly answered **“Yes approved”** to publishing the exact **480p historical TEST reel** on the public 5BX review website, plainly labeled as an unfinished experiment. The exact approved asset is:

- `photo-traveler/assets/mark-v16-review/chart1-six-exercise-review-480p-test.mp4`
- SHA-256: `34567601144903643c11b8bc94763c7e42f39269f4757aba42f11a58ab9cf69c`

This decision does **not** approve any other video, including `chart1-six-native-current-480p-test.mp4`; it does not approve an exercise or a production release, authorize Flow/Grok spending, change Google Drive privacy, authorize YouTube publication, or mark work `READY_FOR_REVIEW` or `DONE`.

The pre-existing animated design reference retains its separately existing hash exception.

## Acceptance criteria

1. A code-owned manifest records the exact approved public path, SHA-256, TEST classification, destination and owner authorization; duplicate, malformed or broad approvals fail validation.
2. The public film storyboard gives visitors an actual playable player for the exact 43.7-second TEST MP4 and an explicit unfinished/historical disclaimer.
3. The newer 26.1-second native-source flipbook stays in source/QA but is absent from the Pages artifact, with its public player replaced by a clear review hold notice. No media is deleted.
4. A final Pages artifact gate rejects unapproved video file paths, altered approved bytes, disguised video formats and symlinks. The game and PWA media admission restrictions remain strict.
5. GitHub Pages verifies the exact SHA-256 of the video bytes fetched from the public deployed URL; HTTP failures, changed bytes, unexpected origins, and failed fetches hold verification.
6. Engineering tests cover approval validation, scan/deny boundaries, and live-byte verification. Passing technical tests never imply owner motion QA or final-video acceptance.

## Reapproval protocol

Every new public video file or replacement requires Charles's independent approval of the **exact file** (path and hash), the **publication destination**, and its **TEST vs finished** label. Add a manifest record only after this decision. Do not treat repository presence, a public GitHub raw link, a Drive link, or technical QA as consent.
