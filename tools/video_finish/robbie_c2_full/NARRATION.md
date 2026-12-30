# Robbie Chart 2: narrator scripts for ElevenLabs

**Written:** 2026-12-30 · **Status:** draft for Charles to read. Nothing generated.
Same voice and settings as Chart 1 so the charts sound like one series: "Andrew - Fifties Announcer" `p0Gik0TBCfzjohLCb7Mr`, model `eleven_v4`.
Wording is original. Movements follow `data/5bx-charts.json` (chart id 2); the 1959 film was used for structure only.
Times are the same on every chart: 2, 1, 1, 1 and 6 minutes.

## Opening (v0), over the black-and-white opening clips
Welcome back to 5BX, the Five Basic Exercises! Eleven minutes a day, and today it's Chart Two. Say hello again to Robbie. He's worked his way all the way up Chart One, and now he's ready for the next step. The exercises look familiar, but each one asks a little more of you. So don't hurry. Move up only when you've earned it. And if you're puffing hard, ease off, and carry on when you're ready. All set? Then let's begin!

Cue: Robbie looks at the camera on "Say hello again to Robbie."

## Exercise 1 (v1): toe touching, 2 minutes
Exercise number one: toe touching! Two minutes. Feet apart, arms up high. Bend forward and touch the floor, press down once more, then come all the way up, stretch tall, and bend gently backward. Don't strain to keep those knees straight. That extra press is what's new on Chart Two. And... begin!

## Exercise 2 (v2): sit-up, 1 minute
Exercise number two: the sit-up! One minute. Lie on your back, feet a few inches apart, arms at your sides. This time, sit all the way up, until you're sitting tall. Keep your feet on the floor. If they want to lift, hook them under a chair. A little bend in the knees is fine. And... begin!

## Exercise 3 (v3): back extension, 1 minute
Exercise number three: the back extension! One minute. Lie face down, and slide your hands under your thighs, palms down. Now lift your head, your shoulders and both legs, all together. Keep those legs straight, and lift until both thighs clear your hands. Then lower, nice and easy. And... begin!

## Exercise 4 (v4): push-up, 1 minute
Exercise number four: the push-up! One minute. No more knees on the floor! Lie face down, hands flat under your shoulders. Push up until your arms are straight, with only your hands and toes touching the floor. Keep that back straight! Then lower until your chest touches the floor. That's one! And... begin!

## Exercise 5 (v5): running in place with jumps, 6 minutes
And now, the big one! Exercise number five: running in place. Six minutes. Feet about four inches off the floor, and count each time your left foot lands. At seventy-five, it's ten jumps. Start with your feet together and arms at your sides. Jump your feet apart and swing your arms straight out, just above your shoulders. Jump back together, and that's one. Then it's right back to the run! Here we go!

## Coach calls during exercise 5
| Call | Audio |
|---|---|
| Halfway there! Keep it steady. | Reuse Chart 1 take |
| Ten seconds to go! | Reuse Chart 1 take |
| And rest. | Reuse Chart 1 take |
| Ten jumps! Feet apart, arms out! | **New** (Chart 1 said "Switch those feet!") |
| Keep those arms straight! | **New**, optional, for the middle of a jump set |
| And back to the run! | Reuse Chart 1 take |
| Last round! Finish strong! | Reuse Chart 1 take |

## Close (v9), over the tired finish
And that's Chart Two! Five exercises, eleven minutes, and every one a little tougher than before. Well done, Robbie! And well done, you. Same time tomorrow?

## Notes for the build
- Narration length sets each demonstration's length, as in Chart 1 (`chart1.py`).
- After generating, transcribe with `faster-whisper` to check every word and get word times.
- Exercise cards say "Chart 2" and the exercise name only. The narrator introduces Robbie.
- Chart 1 noted that exercises 2-4 reused one tune; consider a second tune for Chart 2.
