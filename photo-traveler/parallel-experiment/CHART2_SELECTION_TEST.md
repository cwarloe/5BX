# Chart 2 independent experiment — selection review (2026-12-02)

Status: **v1.x TEST / selection review only / native generation pending selection/form QA.**
No original production asset, PR #148, or original master was changed.

## Results
- 31 chronological slots across six exercise tracks, 27 populated, four missing.
- 18 distinct candidate crops; zero verified native high-resolution PNGs in this experiment.
- Six individual selection flipbooks and a 31-slot combined H.264 854×480/24 fps still-cut; all decoded successfully. Combined SHA-256: `c4915c8e42a441535382de928d717241d0e7dac9af64ed0cee1b55f3751e7f6d`. These are not actual exercise motion.
- Original cards retained; exact crop bounds/source hashes and repeat mapping in delivered manifest. Only derivative preview images are scale-aligned, and the two back-extension preview caption areas are masked without changing the actor.
- Separate local Chart 2 storyboard and synchronized six-chart experimental master delivered; hosted authenticated deployment remains unverified. Private image/video bytes not committed.

| Exercise | Slots | Distinct candidate crops | Material unresolved issues |
|---|---:|---:|---|
| EX01 toe press | 6/6 | 4 | Front view hides backbend angle; soft knees and visible single press need QA |
| EX02 full sit-up | 5/5 | 3 | Hands extended/on thighs; verify slightly bent legs and six-inch spacing |
| EX03 back extension | 5/5 | 3 | Both thighs clearing palms ambiguous; possible knee flexion |
| EX04 standard push-up | 3/5 | 2 | Overview crops only; bent-elbow midpoint and return missing |
| EX05A low stationary run | 5/5 | 4 | True opposing leg poses, but lift excessive; identity and run/jump transition unresolved |
| EX05B astride jumps | 3/5 | 2 | Outward and inward airborne phases missing; arms should be slightly above shoulders |

## Historical production preflight investigation (superseded for alternate track)
Main AGENTS.md blob `269f4a2d153a18dca494bfd83886e54a060017bf`, CLAUDE.md blob `0e17d451cc74501848c0664bd69be0ceb2c9da39` refreshed, recent commits and open PRs checked, booklet mechanics and current Drive Chart 2 QA read. Chart 2-specific manifest and validator are in draft #148 head `192b0dd64b27c8f72d9211e206fcd009d53e042c`, not on main when checked. Network-disabled container cannot check out GitHub; raw download also failed. No executable Chart 2 preflight PASS was produced; do not submit a new generation or fabricate a receipt.

Actual approved Mark v1.6 master Drive `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8` locally downloaded, visually checked, SHA-256 verified `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`. Actual push-up identity/floor anchor Drive `1WOuYB3U-_P1k_ckCo3Sa3wWWK4LPURof` locally downloaded, visually checked, SHA-256 verified `2d735b9d6fd1d261b1b7c838d99a99fc62ca60d07f9cce7e6f30c642c1dd9b93`. These are actual identity anchors, not generated experimental results.

## Owner clarification — 2026-12-02

Do not use Mark v1.6 for this alternate workflow. The original production preflight blocker is not applicable here. Select and maintain the alternate character from the experimental cards, preserve the exact references and validate actual form/identity. No production changes or video approval.

## Next work
1. Use the alternate character reference from the existing candidate cards; record the actual source and prompt. No Mark v1.6 attachment or production-preflight receipt is required in this alternate track.
2. Generate the full EX04 low–middle–top–middle–low card and EX05B together–airborne out–land astride–airborne in–together card. Fix low run and material identity/form drift with full-card retries; harvest candidates and rebuild selection previews.
3. Only after full sequence and identity QA, generate each distinct native high-res still using the alternate-character identity anchor and traceable selected pose. Reuse exact return sources; inspect anatomy and movement, rebuild native-source flipbooks, update the isolated master and chart storyboard.
4. Keep motion video HOLD pending separate review/permission.

No new spending, motion generation, release, or publication. Keep comparison based on verified native still yield and actual rework, not the candidate-slot count.

## Alternate native-still progress — Dec 2

Owner direction: use existing exercise cards, generate **one distinct full-resolution pose at a time**, no batch jobs, no interim approval requests, and present the completed storyboard for review. No Mark v1.6 attachment in this experiment.

Current review contains 9 native original PNGs across EX01 and EX04; 8 distinct selected native sources cover 11 chronological slots. EX01 T01/T02/T03 frontal, T05 side-view: camera continuity HOLD; exact T01 reused for T04/T06. EX04 retains five originals and uses four selected originals plus exact U01 return. Remaining four exercises require native singles. 29/31 total mixed-source slots populated; two missing airborne astride-jump slots. Several sequential sit-up requests returned toe-touch images or composite boards; reject, do not promote. Rebuilt combined 480p still-cut decoded successfully; SHA-256 `3a4e8c3ba42a1103d2f9081c40b48e99cc7162069ef3fff120e79a3f036524d9`. Updated standalone Chart 2 and six-chart experimental master and source archive; hosted deployment not verified. No production files, motion approval or sharing changes.
