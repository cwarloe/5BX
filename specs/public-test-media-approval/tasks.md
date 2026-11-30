# Implementation checklist

- [x] Confirm the exact owner-authorized MP4 identity and SHA-256.
- [x] Add strict TEST-only, hash-pinned public media approval manifest.
- [x] Preserve the unapproved native-source video in the repository/QA and exclude it from Pages.
- [x] Display the approved historical TEST reel and the current reel's review hold on the storyboard.
- [x] Add final-artifact deny-by-default gate and post-deployment served-byte verifier.
- [x] Add tests for malformed approvals, wrong/different media, exclusions and altered remote bytes.
- [ ] Verify local build and regression tests.
- [ ] Publish engineering PR, check CI, merge if green and compatible, and verify live URL.

Publication consent is not a `READY_FOR_REVIEW`, `DONE`, YouTube, or paid-generation approval.
