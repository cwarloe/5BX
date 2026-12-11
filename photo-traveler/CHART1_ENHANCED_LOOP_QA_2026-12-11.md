# Chart 1 – December 11, 2026 loop enhancement and leg-raise QA

**Owner direction:** improve lighting and clarity of existing edited loops first; preserve good motion, avoid unnecessary paid generation, do not publish without acceptance. All media remains `v1.x TEST`.

## Actual processed input and output (byte checksums)

Six current edited-loop MP4s were fetched by their canonical Google Drive file IDs, inspected in a local editing environment, and rendered into new **separate**, unuploaded 1080p **review candidates**. The original Drive objects were **not overwritten**. The generated candidates and complete QA JSON were delivered as a downloadable ZIP in the Dec 11 production chat. **These 1080p outputs are not in Google Drive yet**; the Drive connector did not accept the local-generated-file reference for upload. Do not put fictional Drive links into the Traveler.

| Exercise | Input Drive ID | Original SHA256 | New enhanced candidate SHA256 | Duration / QA |
|---|---|---|---|---|
| EX01 | `1rPxOj7pLFvDJVG6MGswWu1s04Iutetp-` | `534b58ff2ce31a5e957904d0cb8ba54fdee81e340eb06d6b37034a18acfdc849` | `ce9de5796622898378c4c21433b130870fc6025dfd580aa7190dd3138b5dd253` | 16.50s · TEST |
| EX02 | `1qyQGF-dhjmC8HSiJvF1INuYUCbHtlbCj` | `da04abdf909355b85ee9407eb801c8ebe1441a4d084262dcc6851b91971d555a` | `23279d4ed81cc80b49ecf00fe4a0e8a3783390d0ffceddf1265090481dc90b94` | 16.50s · TEST |
| EX03 | `1pnmzpdF76ne7PaF7pejM2BTfBXGR292k` | `b7b488474a237022f555b5c6d4a17e28390f557b7013401d0f9d3dc929047235` | `6060e8a1df134e93c9c036384a8512c60f269999ce20187f056a52ac0a005b26` | 32.00s · **HOLD** |
| EX04 | `1CEwpp42APSzbH0f5sUvkzwBJFn6HO8gB` | `235599e3e70decc40140488689ff442dce4e2c5f29fef52f87789adaf45c4153` | `0b0eb9da19d934104d3c7adcd9d0a04156589051e9ec1f37ab672fcedeeee226` | 15.50s · TEST |
| EX05A | `1YsdCulYEC6E9UWfdDii3xc6AXjRbuMu0` | `9e4ed2fb911262124ac57a1c4a1f44341d22a0e61da29dee5fc17eae73cb5dc6` | `bcdb7f319ffa3e960a736d6246ec7f85907879ef76d18aaa0500faaf1ae296b3` | 15.75s · TEST |
| EX05B | `16z1or13D6EFBC4HkoPRoOfiiG48X0biK` | `0aab3de417f7fc84d56d6d5feddd40143d0bd4636e5e73d192aae1723df3cfcc` | `2615c9b95ba84b40ea5c06d566f72f3b16ebecce0846fae34a7a2992679611ab` | 15.00s · TEST |

Original 1280×720, 24 fps; enhanced 1920×1080, 24 fps; same duration and original-frame timing. This is **upscaling, not native detail recovery**. No audio was introduced.

## Additional Exercise 5A/5B transition enhancement candidates

The two existing 6.0417-second transition MP4s were also fetched, sampled at eight timestamps each, and processed with the **same 1080p brightness/clarity filters**. Both are preserved as **TEST**. Contact-sheet samples do not establish that the precise support foot, arm phase, scissor-lead reversal, and loop endpoint are seamless at every join; no finished six-minute edit was assembled or approved.

| Transition | Original Drive ID | Original SHA256 | Enhanced output SHA256 |
|---|---|---|---|
| 5A running → 5B scissor | `1DrjFyqbRaaoTtpIjOqDgITJQzPTlM0Sv` | `8596427b60cb1214a291dacb019169ceadcfd34b416b21f1a3a68378226c6d57` | `fd19483d74f3942f9009341e68b536e58c431faaa1d90ca6ee7ca76eb730c43b` |
| 5B scissor → 5A running | `1SaIcRTRk7n56WDMXKdItbmNH8Q8Wrbtq` | `6b3953f2ad462071130bb862633b72a3f1c85ab3d5de3a1b11f2bd05bf2e592c` | `58e92c7782080e7a6909f0da049e73ac7a04b3e8a4f3a2d0958bf27cc8621e86` |

An **eight-MP4 review package** (six loops plus both transitions and a revised JSON QA manifest) supersedes the earlier six-loop-only ZIP in the December 11 project chat. All outputs are local review candidates, not yet uploaded to Drive; do not invent permanent URLs. The original Drive objects remain unchanged.

## Processing recipe

Non-destructive ffmpeg filtering:

```
-vf "hqdn3d=1.3:1.3:4:4,eq=brightness=0.018:contrast=1.045:gamma=1.035:saturation=1.035,scale=1920:1080:flags=lanczos,unsharp=5:5:0.30:3:3:0.12"
```

Encoded H.264 / yuv420p / crf18, with `+faststart`. Final EX04/5A/5B used ultrafast encode preset to complete production efficiently; EX01/2/3 used veryfast. This affects compression efficiency, not intended motion. Check source/result hashes after transfer. One paused partial EX04 encode was replaced by a complete 15.50-second output.

## EX03 motion issue — verified visual inspection, not corrected

The current EX03 file visibly repeats the background/far leg raised through the observed cycles rather than alternating physical legs. There is also a reported wristband disappearance during a changeover. An earlier recorded Flow source, `REVIEW__Mark_Alternate_Leg_Raise_Flow_8sec.mp4` (Drive `1qsoEJseKk2mBahA_vHEKKGNfc8-HLjBd`), was fetched and sampled every half second: its leg raises also use the same far/background leg, so it is **not** a valid opposite-leg replacement. The older review derivative `1FA0bYUeQvd37W9o1Q3zDoZpPgAhP4DE7` was recovered but not promoted. The EX03 enhanced render retains these source motion issues; retain HOLD.

A genuine EX03 correction requires footage showing the anatomical *near* leg raise and a coherent far-to-near changeover, with continuous right-wrist wristband and matching Mark identity. Do not flip the entire video horizontally (that reverses character orientation) or morph a fake second limb. Only salvage a valid independently filmed opposite-leg segment if the anatomical side, face, shoes, shadow, framing, and wristband match. Otherwise use the verified single-pose images as input for a **new, sequentially preflighted test**, subject to owner credit/cost permissions and the current generation gate.

## Next step / integration

1. Transfer the six enhanced local review files to the existing private Drive 5BX folder without overwriting current source media. Re-read their bytes/checksums to confirm transfer.
2. After transfer, add the six new Drive IDs and exact SHA256 values to the GitHub asset registry and the Chart 1 Traveler. Do not label as OK/FINAL without review.
3. Inspect loop joints at normal speed and frame-step, plus the EX05A/B transition handoffs; compare original against enhanced visuals for compression or halo defects.
4. Correct and verify EX03 physically alternating motion, then regenerate EX03 lighting/resolution output from the accepted motion rather than patching the rejected 32-second video.

**Current verdict:** six light/clarity enhancement review candidates created, original files retained; EX03 remains HOLD; no finished published video and no claimed Drive upload.
