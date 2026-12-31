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

Worked on Robbie's Chart 2 push-ups (`robbie_c2_full/ex4v3.py`). Reusable for any character or workout.

- Make two pairs of clips: a clean pair and a tired pair. Pin all of them to the same bottom picture, so clean can change to tired there without a visible join.
- Tired wording that worked: "arms tremble slightly, his hips follow a moment behind his shoulders and sway a little from side to side... slow, small and realistic, like a beginner near the end of his set."
- Pace shows tiredness better than sweat. Push-ups went from 4.5 s each to 7.7 s; the total stays 60 s. The count only needs to fall within the chart's range.
- For a slow, controlled movement, the clean "down" clip played backwards is a good "up". The separate Flow "up" clip lifted a hand and was not used.
- Facial flush is a colour change in editing, not a new picture: track the cheek, tint only skin, and raise it slowly. Keep the peak for the end of the workout.
- He covers part of the mat in every frame, so the empty-room picture has a ghost there. Mark that whole area "never seen empty" so the ghost is not pasted in.
- Flow refused the tired bottom picture twice with a generic error. It was not needed.

### Planted hands and feet (Charles caught this, Dec 31)

- **Fault:** toes slid back on the way down and forward on the way up. A planted foot cannot slide forward in a push-up. Hands slid too.
- **Cause:** the pinned "top" and "bottom" pictures had the toes 20-25 px and the hands 12-18 px apart, so every clip had to slide them.
- **Prevent it:** before making any clip, lay the start and end pictures over each other. Every hand, foot or knee that stays on the floor must be in the same spot in both. Fix the picture first.
- **Repair it:** `feet1.py` (cut-out and toe tracks), `hands1.py`, then `plant.py`. It moves only the person, spreads the shift up the limb, and fills the gap with real floor from other frames. Sliding went from about 22 px to about 2 px.
- Playing a clip backwards is only believable when the hands and feet are planted.

### Natural effort rhythm (Charles, Dec 31)

Do not make the last third uniformly hard. Use: steady, short pause at the top to gather himself, a few good ones, longer pause, a couple slower, pause, then only the last one or two really hard. Flush and pace carry the rest. Use the struggle clip once or twice, never as a loop.
