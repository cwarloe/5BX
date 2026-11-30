# 5BX photographic workout production — project version policy

**Owner decision (2026-11-28): all current photographic production, character, pose, cue-card, still, renderer, and video-preview work belongs to the `v1.x` testing series. There is NO `v2` photographic workout release yet.**

**Latest Mark appearance (2026-11-29):** Charles officially designated the new blue-tank/light-grey-coaches'-shorts/blue-shoe visual reference **Mark v1.6**. The high-resolution current reference package is committed under [photo-traveler/reference/mark-v1.6/](photo-traveler/reference/mark-v1.6/README.md). The older v1.5G input remains pinned in the current production manifest and preflight until coordinated migration. A Mark appearance version does **not** create project v2.

The trigger for **v2** is a **new successful workout video accepted by Charles and posted to his YouTube channel** (unlisted is acceptable). A good reference sheet, polished card, internal MP4 render, or engineering merge **does not** independently create v2.

## Version sequence

| Project label | Stage | What it encompasses | Release status |
| --- | --- | --- | --- |
| **v1.0** | Working prototype baseline | White-studio Chart 1 video/workprint and previous approved Mark 1.0 master | Experimental project; retained identity history |
| **v1.1** | First Mark appearance adjustment | Trial master with softer 12–13-year-old build, plus supporting prompt and QA | Experimental / not approved as new identity |
| **v1.2** | Second Mark appearance adjustment | Trial with straight-hanging shirt and flatter abdomen; informed later variants | TEST / not current identity |
| **v1.3–v1.5F** | Further identity experiments | Sequential refinements in build, shoes, face and haircut | TEST / not approved |
| **v1.5G** | Prior production master; currently pinned by legacy preflight | Natural scissor-cut taper, charcoal shorts, grey/yellow shoes, white studio; [approved Drive source](https://drive.google.com/file/d/1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu/view) | PREVIOUS IDENTITY; technical input until migration |\n| **v1.6** | **Owner-selected current visual appearance** | [Full high-res PNGs and nine-pose/four-panel cards](photo-traveler/reference/mark-v1.6/README.md): medium-blue tank, light-grey coaches' shorts, blue matching trainers, corrected straight-leg partial sit-up | **CURRENT VISUAL REFERENCE; paid-video pipeline migration pending** |
| **v2.0** | **Future successful video milestone** | A complete new 5BX video accepted by Charles and posted on his YouTube channel | **RESERVED — NOT ACHIEVED** |

The overall project is **v1.x**. Each image/card has its own role and approval state inside that stage. For example, a v1.0 Mark reference can be **approved as the mandatory generation input** even while the overall video program is still experimental. Do not call an image, source revision, or test result a project-wide `v2` release.

## Historical filenames and live labels

Older files were created before this rule and may contain `v2`, `v3`, `V2`, or `V3` as **historical asset/take revision names**. Preserve their bytes, IDs, SHA-256 hashes, exact prompt text and any application paths that use them.

- Previous approved four-view white master still pinned by legacy preflight: **Mark v1.5G**, [Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`](https://drive.google.com/file/d/1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu/view), SHA-256 `e1bd9294b87812031d5a5d225245082d650b61c63f80474b40689872868a07fa`. Charles promoted it 2026-11-28; original experiment file `1KWWcXOQpo1ZKXvBy1fhXKYuaNkiljjBC` retained separately. **Mandatory identity attachment** for new production.
- Previous approved baseline (historical fallback): **Mark v1.0**, [Drive `1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c`](https://drive.google.com/file/d/1vXGKbPXsN3nmsJ5GHP4J802ql9Wg4R0c/view), SHA-256 `d625c948f4f78fd35f75421fc62b059bb0c2adb2922b4cd20cf2a8334cd7493d`; originally named `Mark_V2_WHITE_STUDIO_APPROVED`.
- First age/build experiment: **v1.1 TEST**, [image](https://drive.google.com/file/d/12GuDMoqt0uA9CYBR4OXRg7dllPn1QrPv/view); originally called a `V3 candidate`.
- Flat-torso experiment: **v1.2 TEST**, [image](https://drive.google.com/file/d/1X0NqlNHJzR5wg5H8zU9HT0TrBW-Na_kQ/view); originally called `V3 Candidate 02`.
- Old cue-card `_v2`/`_v3` suffixes and historical photo-batch numbers are local source revisions, **not v2 project releases**. Current Drive folders/index labels should display the **v1.x** stage plus `APPROVED INPUT`, `IN STORYBOARD / QA PENDING`, `NEW CANDIDATE`, or `HISTORICAL / NOT SELECTED` status.

See the [specific Mark identity-version ledger](sprites/docs/MARK_IDENTITY_VERSION_LEDGER.md) and [Chart 1 photo review pack](https://drive.google.com/drive/folders/1jBsNenSx5MrMLxEuYxcu_KyI9sEDf6A1).

## Operating rules until v2

1. Before every image/video generation, follow [AGENTS.md](AGENTS.md) and the current Chart 1 Drive traveler: check GitHub main HEAD, recent commits, open PRs, and active Drive instructions; attach the actual **approved v1.5G white identity master** (Drive `1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu`) plus approved white exercise-specific pose reference. Do not use superseded v1.0 or any v1.1–v1.5F trial as primary attachment. The owner has now selected Mark v1.6 visually. Synchronize the traveler/manifest/preflight before using it for paid generation; do not let the older pinned v1.5G attachment silently overwrite the latest visual preference.
2. Every new trial gets the next `v1.n` label with a concrete description, source IDs/hashes, exact prompt, QA, and explicit candidate versus approved status. Version numbers do not imply promotion.
3. Pure white background now; old outdoor track/grass/tree imagery is **banned as generation input**. Gym integration is deferred. Keep title/tip upper left and countdown upper right when revising cards.
4. Engineering tests/PRs, cards, stills and internal workprints stay `v1.x`, even if technically complete. A new video is **not** to be generated under the current version-renaming task.
5. Change the **human-facing labels** of current Drive assets and open PRs to v1.x without breaking pinned Drive IDs, code import paths or historical exact prompt records. Note legacy names as aliases where needed.
6. Promote to **v2** only after Charles accepts the exact finished video and the new video is posted to his YouTube channel. Record the exact video URL, acceptance, and release commit in the production traveler; then update this policy and relevant release docs.
