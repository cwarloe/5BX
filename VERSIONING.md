# 5BX photographic workout production — project version policy

**Owner decision (2026-11-28): all current photographic production, character, pose, cue-card, still, renderer, and video-preview work belongs to the `v1.x` testing series. There is NO `v2` photographic workout release yet.**

**Latest Mark direction (2026-11-30): Mark v1.6 is the sole photographic identity for Charts 1–6, with no earlier-version fallback.** The high-resolution source pack is in [GitHub](photo-traveler/reference/mark-v1.6/README.md) and [Drive](https://drive.google.com/drive/folders/1xzHuwdO87S4oAdRJXaAGaqjtevJset31). Chart 1 already has current owner-reviewed v1.6 native TEST frame IDs/hashes in its [manifest](photo-traveler/chart1_v1x_native_video_inputs_TEST.json). Charts 2–6 need their own new v1.6 pose sets; historical older images can inform form **in text only**. The [pre-v1.6 archive](photo-traveler/archive/PRE_MARK_V16_ARCHIVE.md) retains earlier appearance variants and provenance. A Mark appearance version does **not** create project v2.

The trigger for **v2** is a **new successful workout video accepted by Charles and posted to his YouTube channel** (unlisted is acceptable). A good reference sheet, polished card, internal MP4 render, or engineering merge **does not** independently create v2.

## Version sequence

| Project label | Stage | What it encompasses | Release status |
| --- | --- | --- | --- |
| **v1.0** | Working prototype baseline | White-studio Chart 1 video/workprint and previous approved Mark 1.0 master | Experimental project; retained identity history |
| **v1.1** | First Mark appearance adjustment | Trial master with softer 12–13-year-old build, plus supporting prompt and QA | Experimental / not approved as new identity |
| **v1.2** | Second Mark appearance adjustment | Trial with straight-hanging shirt and flatter abdomen; informed later variants | TEST / not current identity |
| **v1.3–v1.5F** | Further identity experiments | Sequential refinements in build, shoes, face and haircut | TEST / not approved |
| **v1.5G** | Superseded historical master and motion keyframes | Natural scissor-cut taper, charcoal shorts, grey/yellow shoes; [archived source index](photo-traveler/archive/PRE_MARK_V16_ARCHIVE.md) | **ARCHIVE ONLY / no production fallback** |
| **v1.6** | **Only current Mark appearance for all six charts** | [Full high-res PNGs and identity cards](photo-traveler/reference/mark-v1.6/README.md): blue tank, light-grey coaches' shorts, matching blue shoes | **ACTIVE IDENTITY**; Chart 1 native source frames TEST, Charts 2–6 pending v1.6 builds |
| **v2.0** | **Future successful video milestone** | A complete new 5BX video accepted by Charles and posted on his YouTube channel | **RESERVED — NOT ACHIEVED** |

The overall project is **v1.x**. Each image/card has its own role and approval state inside that stage. A historical v1.0 approval does **not** make that Mark identity a current mandatory input or fallback. Only v1.6 is permitted. Do not call an image, source revision, or test result a project-wide `v2` release.

## Historical filenames and live labels

Older files were created before this rule and may contain `v2`, `v3`, `V2`, or `V3` as **historical asset/take revision names**. Preserve their bytes, IDs, SHA-256 hashes, exact prompt text and any application paths that use them.

- **Current required Mark v1.6 master:** [Drive `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`](https://drive.google.com/file/d/1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8/view), SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`. Four-panel/portrait/floor supplements are in [Drive](https://drive.google.com/drive/folders/1xzHuwdO87S4oAdRJXaAGaqjtevJset31) and [GitHub](photo-traveler/reference/mark-v1.6/README.md).
- Historical prior approved four-view white master: **Mark v1.5G**, [Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`](https://drive.google.com/file/d/1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu/view), SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`. It was promoted 2026-11-28 but superseded in appearance 2026-11-29; original experiment `1KWWcXOQpo1ZKXvBy1fhXKYuaNkiljjBC` remains preserved. **Do not attach this as any current generation image, even as a supplement or fallback.**
- Previous approved baseline (historical **not** fallback): **Mark v1.0**, [Drive `1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c`](https://drive.google.com/file/d/1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c/view), SHA-256 `d625c948f4f78fd35f75421fc62b059bb0c2adb2922b4cd20cf2a8334cd7493d`; originally named `Mark_V2_WHITE_STUDIO_APPROVED`.
- First age/build experiment: **v1.1 TEST**, [image](https://drive.google.com/file/d/12GuDMoqt0uA9CYBR4OXRg7dllPn1QrPv/view); originally called a `V3 candidate`.
- Flat-torso experiment: **v1.2 TEST**, [image](https://drive.google.com/file/d/1X0NqlNHJzR5wg5H8zU9HT0TrBW-Na_kQ/view); originally called `V3 Candidate 02`.
- Old cue-card `_v2`/`_v3` suffixes and historical photo-batch numbers are local source revisions, **not v2 project releases**. Current Drive folders/index labels should display the **v1.x** stage plus `APPROVED INPUT`, `IN STORYBOARD / QA PENDING`, `NEW CANDIDATE`, or `HISTORICAL / NOT SELECTED` status.

See the [specific Mark identity-version ledger](sprites/docs/MARK_IDENTITY_VERSION_LEDGER.md) and [Chart 1 photo review pack](https://drive.google.com/drive/folders/1jBsNenSx5MrMLxEuYxcu_KyI9sEDf6A1).

## Operating rules until v2

1. Before every image/video generation for **any** chart, follow [AGENTS.md](AGENTS.md) and the current chart traveler: refresh GitHub/Drive sources, attach actual **approved Mark v1.6 white identity master** (Drive `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`) plus the correct white exercise-specific pose input. Older character images and archive-only experimental frames are not current sources. Chart 1 has its own owner-authorized TEST video gate; Charts 2–6 have no video authorization until their v1.6 stills, storyboard and QA are accepted.
2. Every new trial records chart/exercise, exact identity and pose IDs/hashes, prompt, model, QA, and candidate versus approved status. Keep project releases at `v1.x`; do not rename the character or treat a trial count as an owner-selected Mark identity change.
3. Pure white background now; old outdoor track/grass/tree imagery is **banned as generation input**. Gym integration is deferred. Keep title/tip upper left and countdown upper right when revising cards.
4. Engineering tests/PRs, cards, stills and internal workprints stay `v1.x`, even if technically complete. A new video is **not** to be generated under the current version-renaming task.
5. Change the **human-facing labels** of current Drive assets and open PRs to v1.x without breaking pinned Drive IDs, code import paths or historical exact prompt records. Note legacy names as aliases where needed.
6. Promote to **v2** only after Charles accepts the exact finished video and the new video is posted to his YouTube channel. Record the exact video URL, acceptance, and release commit in the production traveler; then update this policy and relevant release docs.
