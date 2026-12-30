# Robbie Chart 1: full film (accepted by Charles December 30, 2026; not yet published)

Full process and lessons: [ROBBIE_FILM_WORKFLOW.md](../../../photo-traveler/ROBBIE_FILM_WORKFLOW.md)

Order: 8-to-3 countdown leader, title cards, black-and-white opening under narration, then for each exercise a card,
a black-and-white demonstration under narration, and a cut to colour on "begin!". Ends on the tired finish and an end card.
Times come from `data/5bx-charts.json` (2/1/1/1/6 minutes), rounded to whole loops.

| File | Does |
|---|---|
| `film.py` | 16 mm look (grain, flicker, weave, dust, scratches) and the 60 fps writer |
| `seg.py` | countdown, title, exercise cards, corner-mark patch for the EX01 loop |
| `look2.py` | makes `aud/figs.npy`, the multiple-exposure title figure, plus test stills |
| `chart1.py` | builds the picture. `python chart1.py` = short preview, `python chart1.py full` = full length |

Working folder needs `aud/L1..L4.mp4` (exercise loops), `p_intro.mp4`, `p2_round.mp4`, `p_fin.mp4` (from `../robbie_c1_ex05`)
and, when available, narration as `aud/v0,v1..v5,v9.mp3`. Narration length sets the length of each demonstration; estimates are used when a file is missing.

EX05 change: `../robbie_c1_ex05/round2.py` pins the planted rear foot so it slides only on the first jump landing, and moves the repeat join to mid-air.

## Audio (ElevenLabs flow "Robbie Chart 1 - 5BX film audio")

Status 2026-12-30: downloaded, mixed, first full version built (14:03).
`steps.py` tracks foot heights (first pass only), `steps2.py` turns them into landing times, `mix.py` writes `aud/mix.wav`.
`aud/asr.json` (word times from `faster-whisper`) is used to cut the coach calls apart and to place the look-at-camera shot on "Say hello to Robbie".

Final join (keep the level fixed; `loudnorm` switched to dynamic mode and flattened voice against music):
`ffmpeg -i aud/pic_full.mp4 -i aud/mix.wav -map 0:v -map 1:a -c:v copy -af "volume=9.5dB,alimiter=limit=0.8:attack=4:release=80:level=false,aresample=48000" -c:a aac -b:a 160k -ac 2 -movflags +faststart out.mp4`

Levels: voice -17 dB, opening music -19, exercise music -24, music drops 10 dB under the voice, projector -37 under black-and-white film, gym tone -46, steps about -23, jump landings -18.
Step sounds: 146 run steps per round, 28 of them placed by even spacing where the far foot could not be tracked; the 10 jump landings were read from the foot-height graph.
Cloud sessions need `elevenlabsusercontent.com` allowed under claude.ai Settings > Capabilities to fetch audio. Do not run plotting code from a folder holding a file named `six.py`.

Voice: "Andrew - Fifties Announcer" `p0Gik0TBCfzjohLCb7Mr`, model `eleven_v4`. All wording is original; the 1959 film was used for structure only.

- **Opening (v0):** Eleven minutes a day. That's all it takes! No fancy equipment. No gymnasium membership. Just you, a patch of floor, and a little get-up-and-go. These are the Five Basic Exercises, and this is Chart One, where everybody begins. Say hello to Robbie. Now, Robbie's no champion athlete. He's a beginner, the same as you! So follow along at your own pace. And if you run short of breath, why, just ease up, and carry on when you're ready. All set? Then let's begin!
- **v1:** Exercise number one: toe touching! Two minutes. Feet apart, arms up high. Bend forward and touch the floor, then stretch up tall, and bend gently backward. Don't strain to keep those knees straight. This one warms you up, and loosens the big muscles of the back and legs. And... begin!
- **v2:** Exercise number two: the partial sit-up! One minute. Lie flat on your back, legs straight, arms at your sides. Now lift your head and shoulders, just far enough to see your heels. Then down again. That's your stomach muscles, going to work! And... begin!
- **v3:** Exercise number three: the leg raise! One minute. Roll over, face down. Raise your head and one leg. Keep that knee straight! Lower it down, then raise the other. Left and right, nice and steady. Just the thing for a good, strong back. And... begin!
- **v4:** Exercise number four: the knee push-up! One minute. Hands under your shoulders, knees on the floor. Push up until your arms are straight, then lower your chest to the floor. Keep that back in line! A fine one for the arms and shoulders. And... begin!
- **v5:** And now, the big one! Exercise number five: running in place. Six minutes. Lift your feet about four inches off the floor, and count each time your left foot lands. When you get to seventy-five, make ten little jumps, switching your feet each time. Then it's right back to the run. Good for the heart, and good for the lungs! Here we go!
- **Calls:** Halfway there! Keep it steady. / Ten seconds to go! / And rest. / Ten jumps! Switch those feet! / And back to the run! / Last round! Finish strong!
- **Close (v9):** And there you have it! Five exercises, eleven minutes. Well done, Robbie! And well done, you. Same time tomorrow?

Music prompts (`eleven_music_v2_5`, instrumental):
- **Opening, 60 s:** Cheerful, corny 1950s educational film opening theme. Bright brass fanfare for the first eight seconds, then a bouncy light orchestra march with pizzicato strings, clarinet, glockenspiel and snare, about 120 BPM. Wholesome, optimistic and slightly goofy. After the fanfare it settles to a softer level that sits under a narrator, ending on a neat button. Warm mono recording with gentle optical soundtrack crackle.
- **Exercises 1-4 bed, 130 s:** Light 1950s exercise-film background music, relaxed bouncy tempo about 96 BPM. Walking upright bass, brushed snare, pizzicato strings, vibraphone and playful clarinet and bassoon phrases. Cheerful, steady and unobtrusive, with consistent energy and no big climax or long intro. Warm vintage mono recording.
- **Run, 370 s:** Lively 1950s big-band workout music for running in place, steady driving swing at 110 BPM. Walking upright bass, brushed then sticked drums, muted trumpets, saxophones, xylophone runs. Energy starts light and builds very gradually over six minutes with fresh melodies and short breaks, reaching a triumphant brass finish in the last fifteen seconds with a clean ending. Warm vintage mono recording.

Sound effects (`eleven_text_to_sound_v3`): empty-gym room tone (20 s loop), single sneaker steps (8 s), 16 mm projector (12 s loop). This model returns four takes per request.
