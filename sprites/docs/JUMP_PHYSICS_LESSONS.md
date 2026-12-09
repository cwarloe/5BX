# Jump physics in generated exercise video: lessons (2026-11-28, v1.x testing)

**Status:** v1.x test findings. Nothing here approves a clip, a still or a method for a final
video; Charles accepts final videos. Tools: `tools/gravity_check/` (measure and retime) and
`tools/hop_from_stills/` (animate hops from stills). Both are TEST ONLY.

## The physics in one line

A body in the air is a projectile. Its time in the air depends only on how high its centre of mass rises:

```
airtime  T = 2·√(2h / 9.81)          frames = T × fps
```

| Rise | Airtime | Frames at 24 fps |
|---|---|---|
| 5 cm | 0.20 s | ~5 |
| 8 cm (3 in) | 0.26 s | ~6 |
| 10 cm (4 in) | 0.29 s | ~7 |
| 15 cm | 0.35 s | ~8 |
| 20 cm | 0.40 s | ~10 |

Playing footage `s` times faster multiplies every acceleration by `s²`. To fix a floaty flight,
speed up only the airborne frames by `s = √(9.81 / g_measured)`.

**Mark's target hop (3–4 in) is 6–7 frames in the air at 24 fps.**

## What we measured

| Clip | What it is | Feet both off the floor? | Apparent g | Verdict |
|---|---|---|---|---|
| `generated_video_19.mp4` | **Legacy outdoor track** (banned as generation input; diagnosis only) | Yes, 1.0–1.4 s per leap | **0.94 m/s²** | Lighter than the Moon. Needs 3.2x on airborne frames; 16 s becomes 8.5 s. The split-leg "flight" with a 7–23 cm pelvis rise is impossible for any body |
| `05A_RUN_SOURCE_USER_VIDEO17_WHITE.mp4` | Run in place, white | No | n/a | Physically fine; no flight, so gravity can't look wrong |
| `REVIEW__Mark_Gentle_Scissor_Flow_6sec.mp4` | Gentle scissor, white | No (feet ≤ 4 cm up) | n/a | A knee bounce, not a hop |
| `REVIEW__Ten_Hops_12p5sec_Workprint.mp4` | Tuck hops, white | Yes, 10 flights | **5.1 m/s²** | About half gravity. 1.4x on airborne frames re-measures at 9.2 m/s² |
| `hop_from_stills` physics render | Code-animated from six stills | Yes, 10 hops | **9.3 m/s²** (r² ≥ 0.99) | Correct by construction |
| Same stills, equal hold (`video/chart.py` style) | Each pose held a third of the beat | Pose "in the air" but on the floor | ~0 | No arc at all; reads as posing, not jumping |

**Pattern:** when an AI video tool makes a real hop, it runs roughly 1.4x slow. When it is asked
for a big leap, it can run 3x slow or more. When it is asked for a gentle hop, it often never
leaves the floor.

## Implications for making video from stills

1. **Code-animated stills get gravity for free.** We own every frame, so flight follows
   `y = v0·t − ½·g·t²` exactly. The hang at the top and the fast take-off and landing are what make
   a hop read as real.
2. **AI image-to-video picks its own timing.** Ask for many hops per clip and state the airtime
   ("about a quarter second in the air, quick return to the floor"). Tools with a minimum clip
   length stretch a single hop into slow motion. Run `gravity_check` on every jump clip.
3. **Suggested split for Chart 1:** use AI video for movements with no flight (toe touch, sit-up,
   leg raise, knee push-up, run in place) and animate the scissor jump in code. Chart 2's astride
   jumps likewise.

## Rules learned building `hop_from_stills`

1. **On the ground, pin the shoes to the floor. In the air, put the pelvis on the arc.** Anchoring
   every still by the pelvis made stance and landing stills float or sink by a few pixels.
2. **Never slide the whole picture to fake a knee bend.** It pushes the shoes through the floor.
   Knee bend comes from a still (the landing pose).
3. **One pose per frame.** Motion blur by sub-frame averaging is good for position, but averaging
   across a pose switch makes a double exposure.
4. **Remove baked lift and baked shadows from generated airborne stills.** Cut out, rescale by
   head-to-pelvis length (stable across leg poses; generated stills differed by up to 8%), and let
   code set the height and draw the floor shadow.
5. **A pure side view hides the scissor switch.** The forward arm and forward leg are on
   screen-right in both stances. The hop reads; the exchange barely does. Use the front
   three-quarter camera and the near-ankle review band from the scissor reference.
6. **Two airborne stills are the minimum, not enough.** Add a **legs-passing** airborne still and a
   **toe push-off** still, so the legs don't jump from split to split at the apex and the feet don't
   pop up at take-off.

## Still set to request for a code-animated jump

Same camera, same distance, white background, no shadow on airborne stills:

1. Stance A and stance B (front three-quarter camera).
2. Push-off: both feet down, heels up.
3. Airborne, legs passing (feet together under the hips).
4. Airborne A-split and B-split (optional).
5. Landing A and landing B: knees softly bent.

## Measuring caveats
- The scale comes from Mark's pixel height and an assumed 1.55 m. A 10% height error shifts `g` by
  10% and the speed-up by about 5%.
- The pelvis (dark shorts) stands in for the centre of mass, so fits are approximate when the legs
  swing hard. r² is reported per flight.
- `gravity_check` counts only frames with both feet clearly off the floor, so it under-counts
  airtime by about a frame at each end. Trust the curvature (g), not the frame count.
