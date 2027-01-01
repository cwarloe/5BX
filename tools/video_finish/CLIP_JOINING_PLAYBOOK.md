# Clip-joining playbook (any character, any workout)

Read this before making or joining exercise clips. It applies to 5BX charts, other characters and the 7-minute workout. Every rule here comes from a fault Charles saw or a check found on Robbie Chart 2, Exercise 1 (December 31, 2026).

## Make the clips

1. **Plan the rep as a circle of pinned pictures.** Example: lean-back > floor > lean-back. Each clip starts and ends on one of those pictures, so clips meet only where the picture is identical.
2. **Use Flow with a start and an end picture** when the pose or the face must be exact. Gemini is fine for a movement that starts and ends in one pose, if his face is clear in that picture. A bent-over picture alone gives you a different boy when he stands.
3. **Put the turning point of the movement on a pinned picture** (the lean-back, the floor touch), not on a halfway pose.
4. **Never join two different clips while the person is standing or moving.** Face, head size and arms will change.
5. Describe poses. No words that exaggerate movement. For a flat back: "pushes his hips back, bends his knees early, back flat like a tabletop, head in line with his spine".
6. In Flow, "Save to projects" on a version turns it into its own picture for the start and end pickers.
7. If Flow says "unusual activity", stop. Check the internet connection first: on December 31 the page also said it could not reach the reCAPTCHA service. Do not keep retrying.

## Join them

| Fault | Cause | Fix |
|---|---|---|
| Background flashes, colour shifts at a join | Each clip has slightly different colour and texture | `steady_join.py`: one empty-room picture behind every frame, colours matched to it |
| Small jump at regular points | AI clips skip time (Flow: about frames 12, 36, 60, 84) | `steady_join.py` finds each skip and adds the missing frame |
| Double image on fast hands | Speeding up by blending frames | Hold real frames on a 60 fps timeline |
| Person changes at a join | Clips from different sources or pictures | Remake the clip with pinned pictures. Editing cannot fix this |
| Faint pulse every few seconds in the finished file | The encoder's full-picture refresh | `-g 9000 -sc_threshold 0` |
| Step where two cleaned files meet | Each file got its own empty-room picture | Give files that play back to back one shared picture: the last argument of `steady_long.py` |
| Tiny step at each repeat | The film was glued from copies of one rep | Write all reps as one continuous take (`chart2.py`) |

- New join: copy `robbie_c2_full/ex1v5.py`, then change the clips, the zone and the steps.
- Finished 24 fps loop: `python3 steady.py in.mp4 out.mp4 x0 x1 [empty_room.png]`
- Long 60 fps file: `python3 steady_long.py in.mp4 out.mp4 x0 x1 empty_room.png` (streams, low memory)
- `x0 x1` are the columns the person can ever reach. The camera must not move.

## Check before showing Charles

1. `python3 check_loop.py clip.mp4 x0 x1`. Background flash under 0.6 and no skips.
2. Look at large close-ups in order around every join (`robbie_c2_full/big.py`). A small contact sheet hides faults.
3. Same face, head size, arms, shorts and shoes on both sides of every join.
4. In the full film, run `robbie_c2_full/seams.py`. Every seam under 0.6 (Chart 2 draft 3: all under 0.2).
5. Send the single exercise first. Rebuild the full film after he approves it.
6. Compare leg and arm size with the standing picture before animating a new pose.

Results on Chart 2 (one-step change of the empty room): Exercise 1 about 3 before, 0.01 before saving and under 0.2 in the four-rep file; sit-up 0.87 to 0.02; back extension 0.81 to 0.02; push-up 0.44 to 0.02.

## Showing effort: slowing down, shaking, facial flush (Dec 31, TEST)

Worked on Robbie's Chart 2 push-ups (`robbie_c2_full/ex4v6.py`). Reusable for any character or workout.

- Tired wording that worked: "arms tremble slightly, his hips follow a moment behind his shoulders and sway a little from side to side... slow, small and realistic, like a beginner near the end of his set."
- Pace shows tiredness better than sweat. Push-ups went from 4.5 s each to 7.7 s; the total stays 60 s. The count only needs to fall within the chart's range.
- Facial flush is a colour change in editing, not a new picture: track the cheek, tint only skin, and raise it slowly. Keep the peak for the end of the workout.
- He covers part of the mat in every frame, so the empty-room picture has a ghost there. Mark that whole area "never seen empty" so the ghost is not pasted in.
- Flow refused the tired bottom picture twice with a generic error. It was not needed.

### Planted hands and feet: pin ONE picture at both ends (Charles caught this, Dec 31)

- **Fault:** toes slid back on the way down and forward on the way up, which a planted foot cannot do. Hands slid too.
- **Cause:** the "top" and "bottom" pictures had the toes 20-25 px and the hands 12-18 px apart, so each clip had to slide them.
- **What works:** one 6 s clip for one whole repetition, with the SAME picture as start and end. Describe the low point in words. Sliding fell from over 20 px to 1-4 px with no editing. It also gives real breathing at the top to use for pauses, and every clip joins every other clip.
- **Do not repair it in editing.** Moving the feet frame by frame stopped the slide but made his heels and legs shimmer. Charles rejected it.
- Prompt lines that helped: "the toes of both sneakers stay planted on the mat in exactly the same spots the whole time; only his ankles bend" and "until the front of his T-shirt lightly brushes the mat".
- Make two normal takes and one hard take, and alternate the normal ones so repetitions are not identical. Do not play clips backwards.
- **Checks:** `check_slide.py clip.mp4` measures hand and toe travel (edit the four start points for another character). For shimmer, stack one thin line across the heel over time: smooth is good, jagged is shimmer.

### Natural effort rhythm (Charles, Dec 31)

Do not make the last third uniformly hard. Use: steady, short pause at the top to gather himself, a few good ones, longer pause, a couple slower, pause, then only the last one or two really hard. Flush and pace carry the rest. Use the struggle clip once or twice, never as a loop.

### Never stretch footage to show tiredness (Charles, Dec 31)

- **Fault:** normal-speed push-ups and breaths were stretched 15-35% for the tired middle section. Charles saw it at once: "it literally looks like you are slowing the video down."
- **What works:** generate the slower behaviour and play it at true speed. Use 8 s clips, same picture at both ends: "takes two breaths... then does one full, deep push-up" and "looks down at the mat and takes three breaths to gather himself... then looks forward and does one". Add "Everything happens at normal real-life speed."
- Tiredness comes from the pauses between repetitions, not from slower film.
- "Taking a little longer on the way up" gave two shallow dips instead of one push-up. Not used.
- New clips can bring a flickering shine on the floor. Hold any floor he never touches still (`floor` in `ex4v6.py`).

### Facial flush across a whole workout (Dec 31, TEST)

- `flush.py` tints skin only, around a tracked cheek. Strength 1.0 looked like rouge on the small standing face; 0.75 with a wider, softer patch looked natural.
- Robbie Chart 2 levels, start to end: exercise 1 none; exercise 2 0 to .15; exercise 3 .15 to .30; exercise 4 .15 to .80; run .35 to .75; finish .75 to .60. Strength changes slowly, never in steps.
- Head tracking: `head23.py` for loops where he moves a lot (followed forward and backward, then averaged); `head5.py` for standing exercises (picture matching, no drift).
- `flush.py` has to be in the same folder as `chart2.py` when it runs.

## Checks that run by script, not by opinion (Dec 31)

| When | Command | Catches |
|---|---|---|
| Before paying for a clip | `checks/check_pictures.py start end "near toe:x,y" ...` | Hands or feet in different places in the two pictures (the cause of the sliding feet) |
| After each clip | `check_slide.py clip.mp4` | Sliding hands and toes |
| After each exercise | `checks/check_motion.py exercise.mp4 --edge ... --still ...` | Slowed-down footage, shimmering edges, flickering floor |
| After the film | `robbie_c2_full/seams.py`, `qa2.py` | Visible joins, missing narration |
| For YouTube | `youtube_pack.py` | Wrong chapter times, text over YouTube's limits, overlapping captions |

Tested on Chart 2: the shimmer and floor-flicker checks fail the versions that had those faults and pass the accepted one; the speed check fails the stretched version. It also flags the accepted last push-up (about 20 pictures a second). Charles saw that one and called it natural, so a speed FAIL means "look at this part", not "reject".

Still a person's call: whether he looks like himself, whether the movement looks natural, whether the form is safe, and the final yes.
