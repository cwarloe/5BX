# Chart 1 low-resolution pose flipbook QA — 2026-11-28

**Status: TEST ONLY.** These are 480p videos made by joining still images. There is no AI-generated motion, no Grok or Google Flow use, no paid credits, and no owner-approved exercise video. Project version remains **v1.x TESTING**.

## Review links

Start with the [32-second full Chart 1 review](https://drive.google.com/file/d/1E03ko7F14cOIYca0YWWC6h1bm00qAPxA/view). All separate videos are in the [480p flipbook folder](https://drive.google.com/drive/folders/1OfOvFMofEshOON4u8bDekJJahV1irS8Q).

| Exercise | Flipbook | Source still family | Initial QA |
| --- | --- | --- | --- |
| 01 Toe touch | [EX01](https://drive.google.com/file/d/1RjDFNfTQHDyuf4Ek7yEoQrOB2IM7-Wyn/view) | [v1.5G 4-phase candidate](https://drive.google.com/file/d/1bFgxwygXDjXuzSY6jB4x_cxtZ9pVw0Xb/view) | Good large poses. Check transition from backward bend to arms-up start. |
| 02 Partial sit-up | [EX02](https://drive.google.com/file/d/1W4IydEI--hzrZXwSyk58yxheGzdjQeTx/view) | [v1.5G owner-positive card](https://drive.google.com/file/d/1Kmg2vULnbINByGuQZ1OH0pYHGe-KjuSE/view) | Small shoulder lift is visible. Confirm face/age in floor poses before individual PNGs. |
| 03 Alternate leg raise | [EX03](https://drive.google.com/file/d/1Rd6aMowGMZw_EffN5hGUGTRWTGTHxSmN/view) | [v1.5G owner-positive card](https://drive.google.com/file/d/1tMymknCFy9IdA0zA3dR8VvusrSew0kgG/view) | **Owner confirmed leg alternation is correct** (Nov 29). Pose order is ready for individual high-resolution stills; face/age and single-frame QA remain open. |
| 04 Knee push-up | [EX04](https://drive.google.com/file/d/1QjMua-m2ycj3z1g42V1PR_zLScfjAFFP/view) | [v1.5G 4-phase candidate](https://drive.google.com/file/d/12XiagqMlNHubUTsBW2KV_P5AFx62-uV8/view) | Low-to-high movement looks understandable. Check floor contact and age consistency. |
| 05A Run in place | [EX05A](https://drive.google.com/file/d/1KP0cYu0q5OY3rSVBWkJWwc4d-Aas74u1/view) | [new master + older white pose transfer, TEST](https://drive.google.com/file/d/1l6lM8hudZrUhcNrEChPOA0dR0VCv90J8/view) | Natural jog shape. Verify actual leg alternation and arm softness; old pose geometry may carry old muscle detail. |
| 05B Scissor hops | [EX05B](https://drive.google.com/file/d/1DuWPePpFldv6AXAV0-FE2pTG4phYWomh/view) | [new six-phase anchors, TEST](https://drive.google.com/file/d/1Z-32MjU5NkybtqRb0EPAwdLGHYg5eqbT/view) + [new intermediate strip](https://drive.google.com/file/d/1s5QcZ3eBV8HLXr1jt-62AjYic3Y3DgQ9/view) | Natural 45-degree arms and modest hop. Frame sequence still does not clearly prove a change of lead foot. Do not demand perfect athletic form for a simple 10-hop cue. |
| 05 Run → scissors → run | [Handoff](https://drive.google.com/file/d/1Mk9076Cne0v1SAWCZdcvCKzImF3kpJck/view) | [transition traveler](https://drive.google.com/file/d/1Rylbrgh-qhROeAnvDHbKU9zJbYXQrIFQ/view) | Four-pose handoffs show how arms/feet change. Source camera/scale can jump at the join; use a brief cue card in the current version. |

**New EX02 per-pose high-res preview (Nov 29):** [4-second 480p still-frame flipbook](https://drive.google.com/file/d/1ozHXvPThhLfnViW-8oKSOOEgiBzbjmD_/view) from [high-res TEST_ONLY singles](https://drive.google.com/drive/folders/1Z1t1P3vGNJ6syab4gb09fP_6ZFvGnQ6F). P01 start, P02 improved lace-lock ALT A, P03 hold, then P01 reused as P04. This is a static photo preview, not generated video. **Identity and movement QA PENDING; no production approval.**

**New EX03 per-pose high-res preview (Nov 29):** [deterministic 480p still-frame flipbook](https://drive.google.com/file/d/13fvLf83tKRWMsIO6TahRqb-IZJ0wRhmq/view) and [exact prompt/provenance log](https://drive.google.com/file/d/1qf6E4KT4oCT_osi8HmUlO89kKzsVJevQ/view) from four 1672×941 TEST_ONLY singles. The source card's subtle leg alternation received owner-positive feedback. **New P02/P04 high-res alternation QA is still pending**, because they look similar. No animation or generated-video production.

**New EX04 per-pose high-res preview (Nov 29):** [updated contact sheet with P04 ALT A](https://drive.google.com/file/d/1FwaslKQqKObYuzNHmXTaZHjc0xK-Osas/view), [P04 ALT A candidate](https://drive.google.com/file/d/1wc68TIvIauwVjF8RIImv_mHvKgZ51UhK/view) and [12-second 480p still-frame flipbook](https://drive.google.com/file/d/1b5vJTFQsm2Jfy6CONMK6QcMmAdLoFgSt/view) from [four high-res TEST_ONLY singles](https://drive.google.com/drive/folders/1_esEsTpivfjlpu76luMLwcmzzVLwknNq). This is a fresh preview of the individual 1672×941 tests, separate from the earlier four-panel card preview in the table. **QA HOLD:** P04 ALT A is an unapproved shoe/face improvement test; keep original P04 for A/B. Check age, hair, shoulders, lace-lock tabs, and shoe floor contact. No generated motion and no video production approval.

## Repeatable preflight

Use [`tools/preview_chart1_flipbook.py`](../../tools/preview_chart1_flipbook.py). Requirements: Python 3, Pillow, ffmpeg.

For Exercises 1–4:

```bash
python tools/preview_chart1_flipbook.py --exercise EX03 --card path/to/approved_white_EX03_card.png --height 480 --output EX03_test.mp4
```

For Exercise 5A, 5B, or the combined run/scissors handoff, use `--exercise EX05A`, `EX05B`, or `EX05_ALL` and provide the corresponding `--run`, `--scissor`, `--intermediate`, `--enter`, and `--leave` cards. The script splits the contact sheets in reading order, repeats the poses, and writes a matching CSV of frame source/order. It does **not** invent in-between movement.

### Gate before image/video production

1. Read the latest GitHub main, open PRs and Drive traveler. Select only current **white** images. Never use archived track images.
2. For each exercise, generate a low-resolution 480p pose flipbook from the selected card.
3. Check pose order, alternating limbs, impossible joints, camera/scale jumps, full head/shoes, face/hair/age, wristband, and readable movement. Record test status in the traveler.
4. Fix material mistakes at the **still-card** stage. Re-run the quick flipbook.
5. When motion order is plausible, select individual poses for high-resolution PNG generation. Attach the approved white Mark v1.5G master to **every** individual image-generation call and compare identity directly.
6. Only after this may a separate authorized Flow/Grok job use the selected references. Final video approval remains Charles's decision.

This is an inexpensive, repeatable QA gate, not a request for biomechanical perfection. Keep the short cue-card transition for the current cut. A future production version may use the accepted loop's exact final frame plus the next exercise start frame to test image-guided video extension.

## Rolling workflow: work on steps 1, 2 and 3 together

**Owner direction, 2026-11-28:** Treat card drafting, flipbook creation, and visual QA as a short overlapping loop.

- **1 — Card:** Draft the main poses. Once the sequence is plausible, keep refining individual stills.
- **2 — Flipbook:** At that point, build the 480p preview **immediately, while step 1 is still active**. Do not wait for a perfect card. Link the still card and MP4 side by side.
- **3 — Review and correction:** Charles reviews the card and animation together. Evaluate pose accuracy, identity, and motion at the same time. Apply feedback in either direction and rerender the cheap preview when useful.
- Begin the next exercise's card and preview in parallel when its references are ready. Do not make two competing approved masters or mix historical track assets into the work.
- Lock the selected poses for high-resolution PNGs only after the combined card + flipbook QA. Video generation still needs its own preflight and owner review gate.

This reduces turnaround time and makes early feedback useful before high-resolution or video credits are spent.
