# Chart 4 — native Mark v1.6 source / flipbook reconciliation (TEST)

**Result: AGENT-QA PASS for the still-image handoff. NOT owner-approved motion.** Six exercises are represented by **29 distinct separately generated native high-resolution PNGs** (not enlarged low-res crops), composed into **35 chronological positions**, including six exact repeated returns. The production asset and source manifest is [`chart4_native_highres_current_TEST.json`](chart4_native_highres_current_TEST.json).

## One place to review

- **[Hosted single-pane storyboard](https://cwarloe.github.io/5BX/photo-traveler/chart4-storyboard.html)** — six chronological exercise sections, every pose and original PNG hyperlink, source SHA prefix, exact-return labels, test review player. The page is public HTML **without published photo/video binaries**; media stays in Drive subject to Drive permission.
- **[Combined six-exercise native-source 480p still flipbook](https://drive.google.com/file/d/1WW4QY_-zJNhzPfw9v6I30CWMsDJ2G87K/view)** — 854×480, 24 fps, 18.04 seconds, half-second phase holds.
- **[35-position native-source contact sheet](https://drive.google.com/file/d/1M_JvgrKLwKt2m7A1VCi91eDMNHWwUUKE/view)** — six rows; final inspection checks the action order and exact returns.
- **[Chart 4 — Mark v1.6 — USE THESE](https://drive.google.com/drive/folders/1Hj_xAmcB7jALK_xzFlRW-DH0WEiPyk7C)** — one flat handoff folder: `00_MARK_MASTER.png`, 29 `04_EX##_PHASE.png` original native PNGs, 6 individual current 480p reels, combined reel, contact sheet and poster (39 files total). Short names only, no date/pose-specific subfolders.
- **[Earlier 13 complete low-res candidate cards, six selections and selection previews](https://drive.google.com/drive/folders/1ykzSpj_7e3YdJZ08wO4CaSwzZDfl75dE)** — historical selection workroom, **not** active high-res sources.

## QA decision by exercise

| Exercise | Native files | Chronological slots | Visual check | Result |
| --- | ---: | ---: | --- | --- |
| EX01 Circle bend and touch | 6 | 7 | Overhead start/return, left/center/right reaches and modest back circle; no artificial floor contact | Agent TEST PASS; intermediate direction is subtle |
| EX02 Toe-reaching sit-up | 4 | 5 | Straight, supported heels; rise/reach/lower side view; non-elongated arms | Agent TEST PASS |
| EX03 Prone T-arm back extension | 3 | 4 | Right-facing near-90° side orientation preserved; modest lift/return, not a face-away redesign | Agent TEST PASS; T-arm depth remains perspective-sensitive |
| EX04 Wide-hand push-up | 4 | 5 | Low chest/mid/top/mid/low; toe-supported, no kneeling | Agent TEST PASS |
| EX05 High-knee run | 6 | 7 | Right/left physical knee alternation, transitions out/in; same grounded return source | Agent TEST PASS |
| EX06 Foot-switch jumping | 6 | 7 | Right-leading crouch → airborne transfer → left-leading crouch → airborne return; J07 repeats J01 | Agent TEST PASS |

Every generation had a successful independent `tools/generation-preflight.js` receipt using the actual Mark master, approved exercise anchor and SHA-locked selected low-res reference. The selected source cards had already been checked as complete low-res cards, mixed and matched, and inspected in the earlier 480p selection reel. This does **not** convert agent image review into Charles's approval of final video.

## Exact-source checks

The last production step rerendered every 480p frame **from the selected native PNG bytes** using an independent preview-only white-background composition, never a prior low-res crop. Each preview phase preserves its source PNG SHA-256 and Drive file ID. Return aliases are exact: `T07=T01`, `S05=S01`, `B04=B01`, `P05=P01`, `R05=R01`, `J07=J01`; none was independently regenerated.

Verified locally on the same native originals and seven rendered clips:

```sh
node tools/verify_chart4_native_handoff.js \
  --source-map ../chart4_work/native_source_map.json \
  --review-dir ../chart4_work/selected_highres_native
# PASS Chart 4: 29 native bytes, 35 chronological phases,
# six exact returns, verified local PNG bytes, verified seven MP4s;
# video remains on HOLD.
node tests/generation-preflight.test.js
node photo-traveler/test_traveler.cjs
node photo-traveler/test_sw_exemption.cjs
```

The native-source checker also works without transient local-image args; in that mode it verifies manifest integrity, sequence and hashes, return aliasing and preview IDs. Local byte verification requires original PNG availability. These are **still-frame hard-cut previews**, not actual generated full-motion clips.

**Remaining hold:** no paid Flow/Grok video attempts, no YouTube or public photographic media publication before Charles has reviewed and authorized exact final-video inputs and the next motion stage. If any selected PNG is later revised, rebuild its exercise flipbook, combined reel, source hashes and hosted storyboard **in that same work session**.
