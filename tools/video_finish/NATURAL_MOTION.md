# Edit exercise videos for natural motion

Charles endorsed this approach after reviewing the Chart 2 astride-jump cut on December 9, 2026. Prioritize believable motion through the entire clip. Keep small weight shifts, a soft landing, and the time it takes to settle. Preserve the exercise's recognizable movement, required contacts, and rep count.

## How to choose and edit a take

1. Start with the original full-motion footage. Watch it at normal speed and mark the complete repetitions that already look natural. If two consecutive reps work, keep them together. Repeating a good pair can preserve more natural variation than repeating a single rep.
2. Choose a short window on each side of the join. Match the support foot or hand contact, body position and scale, where the limbs are going next, the camera angle, and the floor shadow. Compare several consecutive frames so that the motion agrees on both sides of the join.
3. Preview a clean cut at the best match. If you still see a snap, try sliding the cut a frame or two, trimming an idle or awkward frame, or keeping a little more of the original settling motion. When the two windows are already close and moving slowly, try a brief motion-matched blend. Align the two poses before mixing their pixels, then ease in and out of the mix.
4. Keep the original takeoff, landing, direction changes, and complete rep. Leave the actual exercise frames at their source speed unless the edit specifically calls for a timing change. Add or remove time during a planted recovery when it helps the rhythm. Keep a natural opening and a settled exit so the next exercise can start on a clear beat.
5. Watch the whole cut at normal speed, then step through each join. Look for a displaced shoe or hand, double outlines, a warped face or wrist, a jumping shadow, and repeated pauses that pull attention to the edit. A small, visible balance adjustment can be worth keeping. If a blend bends a limb or produces an extra outline, try a closer pair of poses or a clean cut.
6. Count the reps in the finished edit and confirm that both sides are present where required. Record the original and output hashes, the selected frames, the join points, any remaining issues, and the viewer's decision in the existing exercise QA note. The clip stays in the private review workflow until its release is approved.

| Movement | Look for a join here |
| --- | --- |
| Toe touch | Upright with the same planted stance and arms in the same phase of the reach |
| Sit-up or back extension | At the return to the floor, with the head, shoulders, and hips settled as the exercise calls for |
| Push-up | At the same supported top or bottom, with hands and knees or toes aligned and moving in the same direction after the join |
| Alternating leg raise | At the grounded return after both sides have completed a cycle |
| Running in place | At the same physical support foot and opposite arm phase, with the next step going in the same direction |
| Jumps | After a grounded landing and recovery, with the feet and the next takeoff lined up |

The [existing loop finder](README.md#the-sequence) ranks candidate endpoints. Frame-to-frame pixel change around an edit can help spot a snap or compare two candidates. Use the same size and crop for both candidates and judge the result by playback.

## Reproduce the Chart 2 astride-jump review cut

The source `Chart 2 Exercise 5b - Jumps.mp4` is a 1280×720, 24 fps original with 385 video frames. One counted rep is the jump out and the return jump to feet together. The edit keeps **two consecutive reps** in their original order and repeats the pair five times. This retains the two slightly different landings and the natural pause between them.

- All source frame numbers here are **zero-based and inclusive**. The opening plays frames **91–219**.
- Each of the four joins pairs late standing frames **220–226** with early standing frames **86–92**. Each output frame eases between two locally aligned source frames. Only the vertical strip containing the figure and contact shadow uses the local warp.
- After each join, resume the original at frame **93**. End the final block at **225**, with both feet planted before the cut to running.
- The result is **671 frames, 27.958 seconds, 10 full reps**. The review MP4 is silent so it can be cut into the workout.
- At the joins, measured adjacent-frame change on the same 640×360 subject crop peaked at **5.19** mean absolute RGB levels on the 0–255 scale, versus **26.06** in the previous cut. Frame inspection and normal-speed viewing remain the approval criteria.

Install NumPy, SciPy, and Pillow and put FFmpeg and FFprobe on your PATH. Run from the repo root with a local copy of the private original. The tool uses a constant-frame-rate SDR source and writes a new review MP4. The right blend-column coordinate is exclusive.

```sh
python3 -m tools.video_finish.blend_loop \
  "Chart 2 Exercise 5b - Jumps.mp4" "Chart-2-Astride-Jumps-Smooth-Cut.mp4" \
  --section 86 226 --overlap 7 --repeat 5 \
  --opening-frame 91 --closing-frame 225 --columns 443 835 \
  --source-sha256 46b59620869da4a31427221b1e4dea359b393c776e3627fa558b8265da421565
```

The reviewed output SHA-256 is `14ee650422a6ed609461436bd5f856f709bf7d37bbcf7873d4f48fcdd2518358`. Encoder and dependency versions can affect the output hash. Check the decoded frame count, rep count, join behavior, and exit pose before using a new render.

For another exercise, choose its own source frame ranges, repeats, and overlap from the original movement. Seven frames worked for this standing recovery at 24 fps. Use the amount its motion needs. A hard cut or an unedited sequence can be the best choice when it plays naturally.
