# Public media approval boundary

`game/public-media-approvals.json` is the only code-owned positive list for public site video paths and hashes. `game/scripts/public-media-approvals.mjs` rejects malformed entries and exports approved records to both pre-upload and post-deploy checks. The default gate is deny.

The Pages build uses `game/pages-media-excludes.txt` to withhold the separately unapproved native-source MP4. The source scanner reads the same exact exclusion list, while **the artifact scanner never honors an exclude**: any unapproved bytes that actually enter `_site` still fail the upload gate. The listed exclusions are not approvals.

`assert-approved-media.mjs --site-root _site` checks video signatures/extensions and exact approved-file hashes before `upload-pages-artifact`. `--app-root` continues to reject all video, and `--site-source` scans tracked inputs minus files Pages demonstrably excludes.

After `actions/deploy-pages@v4`, `verify-served-public-media.mjs` fetches each allowed public video from the fixed `https://cwarloe.github.io/5BX/` origin/path, uses no-store and rejects redirects, then compares the downloaded SHA-256. This verifies the served delivery bytes, independent of the source scan. GitHub Pages propagation may take time, so it retries within a bounded window and fails closed if there is no match.

The UI shows the single authorized historical TEST player inline; the newer native-source reel's public video player is replaced with a conspicuous hold notice, while its existing QA-folder link and underlying archive remain intact. All current exercise production, identity, pose and QA states remain unchanged.
