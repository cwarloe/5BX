# Keyframe loop recipe for Mark v1.6, Chart 1

This file is the repeatable method for turning approved Chart 1 stills into loop videos with Grok Imagine. Repeatability matters more than finishing any one clip. The approved EX05B recipe is first so it can be reused immediately. The failure section still comes next so you do not spend a run on a path that already failed.

Last updated 3 December 2026 (America/Boise). Charles approved an EX05B Grok Imagine clip as a win on that date, and later the same day approved a usable EX05A run-in-place Grok Imagine clip. The working 05B and 05A recipes are in the sections immediately below. A DRAFT, untested subsection for the T1 run-to-scissor and T2 scissor-to-run transitions follows the EX05A extend-trick notes. The prompts and pin schedules for EX01 (toe touch), EX02 v2 (partial sit-up, higher lift), EX03 v9b (alternating prone leg raise), EX04 (knee push-up) and the earlier EX05A GenerateVideo run are the versions that earlier worked in GenerateVideo. Prefer the Grok Imagine UI pattern from the 05B and 05A wins when re-running those exercises.

All Chart 1 video remains v1.x TEST until Charles accepts it. Do not merge this file to `main` without his OK. Do not edit `video/design/NOTES.md`.

Ground truth in this repo:

- Phase orders and review notes: [MARK_V16_CHART1_MOTION_INVENTORY.md](MARK_V16_CHART1_MOTION_INVENTORY.md)
- Drive file IDs and SHA-256 hashes: [chart1_v1x_native_video_inputs_TEST.json](chart1_v1x_native_video_inputs_TEST.json)
- Current still names: [USE_THESE.md](USE_THESE.md)
- Identity stills: [reference/mark-v1.6/](reference/mark-v1.6/)
- Motion specs: `photo_motion/specs/chart1-*.json` and `photo_motion/CHART1_MOTION_CONTRACTS.md` (paths relative to the repo root)

The current stills live in the Drive folder [00 USE THESE - Chart 1](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx) (`1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx`). The short names in USE_THESE (`01_T01.png` and so on) are the files to use. The manifest sometimes stores an older long filename for the same bytes. Verify SHA-256 against the manifest before generating.

Mark v1.6 look: bright blue tank, light gray coaches' shorts with a thin blue front pocket stripe, black wristband, light gray socks, matching blue shoes with small yellow lace locks, short slightly messy straight hair, a 12-to-13-year-old face. The identity master is `photo-traveler/reference/mark-v1.6/01_front_a_pose.png` (Drive `1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`, also stored in Drive as `00_MARK_MASTER.png`).

Do not use the old cartoon poses in `video/poses/chart1/`. Do not use pre-v1.6 identity stills as generation inputs.

---

## EX05B scissor hops: WORKING Grok Imagine recipe (approved by Charles Dec 3, 2026)

Charles ran this in Grok Imagine, called the result "pretty damn close," and asked for it to be saved here. Use this pattern for 05B, and reuse it for the other Chart 1 exercises.

### Grok Imagine constraints

- The minimum clip length is 6 seconds. Do not ask for a 2-second clip.
- Sub-second keyframe timing is impossible. You cannot pin a mid pose at 0.5 s. Do not write a kit that depends on half-second pins. (A related GenerateVideo limit: pins closer than one third of a second are rejected as colliding with the 1/3-second keyframe grid.)
- Put the rhythm in the prompt, and tag each still inline where its pose is described, instead of timing mid-clip keyframes.

### Setup

Kit folder: [05B v4 Grok Imagine kit](https://drive.google.com/drive/folders/1RRX0cuYbu6pyuUVxmiVl_luNjWNziugR) (`1RRX0cuYbu6pyuUVxmiVl_luNjWNziugR`). Upload the small-on-white keyframes, not the full-size stills.

1. First image: [KF1, Foreground_Lead, landed, small on white](https://drive.google.com/file/d/1pfLQRBnGHZsnkcvrXM7rq9hvqHodM2ml/view?usp=drivesdk) (Drive `1pfLQRBnGHZsnkcvrXM7rq9hvqHodM2ml`). File name: `05B_v4_KF1_Foreground_Lead_small_on_white.png`. Source still: `05B_Foreground_Lead.png` (Drive `1x5XSs0QvgQdmlWOay2UNFvBJmZhD8-01`).
2. Also upload [KF2 AIR, small on white](https://drive.google.com/file/d/1lroqKD7mbL3F27q9cKs6zlkA6x46O6v5/view?usp=drivesdk) (Drive `1lroqKD7mbL3F27q9cKs6zlkA6x46O6v5`). File name: `05B_v4_KF2_AIR_C04_small_on_white.png`. This is Charles's existing `05B_C04_Reverse_Hop_TEST.png` (Drive `1zQkBgDD2ifSVqw4H1Rbe6JmFYGgGSuAp`), matched to the landed stills. Do not hold this pose.
3. Also upload [KF3, Background_Lead, landed, small on white](https://drive.google.com/file/d/1wTMby2EqmCLISF91XuQqkA0vLyV6Ts6S/view?usp=drivesdk) (Drive `1wTMby2EqmCLISF91XuQqkA0vLyV6Ts6S`). File name: `05B_v4_KF3_Background_Lead_small_on_white.png`. Source still: `05B_Background_Lead.png` (Drive `197YP3ln7qi5UQDJ-b5Y0u-IufSQMvscU`).
4. Tag each image inline in the prompt at the sentence that describes that pose.
5. Set the loop to return to the first image.
6. Length: 6 seconds.

The `@` tags are the image IDs Grok assigns when you upload. In the prompt box they look like `@image1`, `@image2`, `@image3` as you type. Map them as follows:

- `@image1` = KF1 (first image, foreground foot leads, landed)
- `@image2` = KF2 AIR (both shoes off the floor, a quick pass)
- `@image3` = KF3 (background foot leads, landed)

Alignment used to build these keyframes: scale the landed stills so head top to feet is 769 px (same as EX05A R01), feet at y=1000, head x about 948, on a pure white 1920x1080 canvas. AIR was scaled by a head-to-tank-bottom match (470 px, scale 0.544) and placed so its floor shadow sits where the landed shadow is, which gives about 33 px (about 2.5 inches) of shoe clearance.

### Prompt (copy this)

Use the generic `@image1` / `@image2` / `@image3` tags below. After you upload, Grok may show a unique ID instead; that is the same tag, just renamed for that run.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy does small continuous scissor hops in place with no pauses: he starts in the @image1 position, he springs lightly off the floor so both shoes leave the ground a few inches as in @image2 , his legs pass each other front to back in the air, and he lands with the other foot forward as in @image3 , then immediately springs again and switches back. The airborne moment is a quick pass, never a hover or freeze. Feet move only forward and backward, never sideways, never a wide split, never walking. Arms stay bent at his sides in a compact running carry, swinging slightly in opposition, no flailing. Slight natural knee bend on each landing. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs.

He does about 12 quick scissor hops in the 6 seconds, roughly two per second, at an even rhythm, starting and ending in the same pose as the first image @image1
```

From a 6-second clip at about two hops per second, cut exactly 10 switches (5 each way) for the in-between inside the run-in-place segment, with no retiming of the hop itself.

Approved result (Charles, 3 December 2026): [EX05B_scissor_hops_Grok_Imagine_WIN_6s.mp4](https://drive.google.com/file/d/1V-ntbmVaVNCS1oZzT_OpXpnHoxSZhEi7/view?usp=drivesdk) (Drive `1V-ntbmVaVNCS1oZzT_OpXpnHoxSZhEi7`), in the same kit folder. It is a 6.04 s, 1280x720, 24 fps clip.

<details>
<summary>Charles's raw prompt, with the image IDs Grok assigned on that run</summary>

Charles's mapping on that run: `@9e600ced-c4ba-4713-9755-6e6f77f686a4` = first image KF1, `@d4bd9d0b-a34f-4be8-856b-724116759f42` = AIR, `@5e376dba-dfbd-48e6-83dd-a65eda78c3eb` = other-foot-forward KF3. He used KF1 as the first image, tagged all three in the prompt where those poses are described, and set it to loop on the first image.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy does small continuous scissor hops in place with no pauses: he starts in the @9e600ced-c4ba-4713-9755-6e6f77f686a4 position, he springs lightly off the floor so both shoes leave the ground a few inches as in @d4bd9d0b-a34f-4be8-856b-724116759f42 , his legs pass each other front to back in the air, and he lands with the other foot forward as in @5e376dba-dfbd-48e6-83dd-a65eda78c3eb , then immediately springs again and switches back. The airborne moment is a quick pass, never a hover or freeze. Feet move only forward and backward, never sideways, never a wide split, never walking. Arms stay bent at his sides in a compact running carry, swinging slightly in opposition, no flailing. Slight natural knee bend on each landing. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs.

He does about 12 quick scissor hops in the 6 seconds, roughly two per second, at an even rhythm, starting and ending in the same pose as the first image @9e600ced-c4ba-4713-9755-6e6f77f686a4
```

</details>

---

## WORKING EX05A run-in-place Grok Imagine recipe (approved by Charles Dec 3, 2026)

Charles ran this in Grok Imagine, tried a few prompt variants, and sent back a 6-second clip he called usable. The setup is the same pattern as the 05B win: the first image is the start pose, the other stills are tagged inline where their poses are described, and the clip loops back to the first image. Use this prompt, not the earlier draft that asked for a step count.

### Setup

Upload the small-on-white keyframes, not the full-size stills. Direct file links:

1. First image, also the loop-back image: [KF1 R01, small on white](https://drive.google.com/file/d/1p0Jl52RAvNlRJPM-muh-I3tpvKQ-nV7f/view?usp=drivesdk) (Drive `1p0Jl52RAvNlRJPM-muh-I3tpvKQ-nV7f`). File name: `05A_KF1_R01_small_on_white.png`. Source still: `05A_R01.png` (Drive `11T7KKdY7ekxbnB6normV58MWd_0OQ9ze`). Far foot planted, near foot lifted a few inches behind.
2. Also upload [KF2 R02, small on white](https://drive.google.com/file/d/10fH_B9qZCDOSjb1sQzZ5trW-JrwdnHN9/view?usp=drivesdk) (Drive `10fH_B9qZCDOSjb1sQzZ5trW-JrwdnHN9`). File name: `05A_KF2_R02_small_on_white.png`. Source still: `05A_R02.png` (Drive `1KxIn16n1uaQy-qtmKRus428-xZ-T2HSD`). Mid-stride, feet passing close.
3. Also upload [KF3 R03, small on white](https://drive.google.com/file/d/1uLOwhDPboU8w3l35IrpdqMAaStQn6WPv/view?usp=drivesdk) (Drive `1uLOwhDPboU8w3l35IrpdqMAaStQn6WPv`). File name: `05A_KF3_R03_small_on_white.png`. Source still: `05A_R03.png` (Drive `1-CD5FkaxYIjLDExKfPi18H87GywQxODl`). Near foot planted, far knee lifting moderately in front.
4. Tag each image inline in the prompt at the sentence that describes that pose.
5. Set the loop to return to the first image.
6. Length: 6 seconds (the Grok Imagine minimum).

The kit zip is [05A_Grok_Imagine_kit.zip](https://drive.google.com/file/d/1Di2jpFFs6aESEePJGyIIVyMxlKMQjYEv/view?usp=drivesdk) (Drive `1Di2jpFFs6aESEePJGyIIVyMxlKMQjYEv`). The prompt file in that kit ([05A_Grok_Imagine_prompt.txt](https://drive.google.com/file/d/10-E0zlUV9sq4pUB4EfO6hjsWzZHsdDmi/view?usp=drivesdk), Drive `10-E0zlUV9sq4pUB4EfO6hjsWzZHsdDmi`) is the earlier draft. Use the working prompt in this section instead.

The `@` tags are the image IDs Grok assigns when you upload. In the prompt box they look like `@image1`, `@image2`, `@image3` as you type. Map them as follows:

- `@image1` = R01 (start pose, also the loop-back image)
- `@image2` = R02 (mid-stride)
- `@image3` = R03 (near foot planted, far knee up)

Alignment used to build these keyframes: scale each still so head top to feet is 769 px, feet at y=1000, head x about 948, on a pure white 1920x1080 canvas, with near-white soft-clipped to 255. After alignment, the head tops all sit at y=232. R02 needed a 2 px downward nudge so its floor matched R01 and R03. Body width is about 14% of the frame.

### What changed from the draft, and why it worked

The draft asked for "about 18 steps in the 6 seconds, roughly three steps per second, at an even rhythm, starting and ending in the same pose as the first image @image1." Charles removed that step count. He added "(and the ground does not move under him, the shadow is constant)" after "no travel forward," and he closed with "He keeps an even rhythm, starting and ending in the same pose as the first image." He also wrote "jogging in place in that same cycle," rather than only "jogging in that same cycle." Those changes, with a 6-second clip that loops on the first image, produced a usable run. The ground and shadow line helped: in the approved clip the camera is locked and the floor does not slide.

### Prompt (copy this)

Use the generic `@image1` / `@image2` / `@image3` tags below. After you upload, Grok may show a unique ID instead; that is the same tag, just renamed for that run. The wording is Charles's exact working prompt, with only those run-specific IDs replaced. The typo "joggging" and the spaces before some commas are left as he wrote them.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy joggging in place in a relaxed, natural way, with no pauses and no travel forward (and the ground does not move under him, the shadow is constant): he starts in the @image1 position, with his far foot planted and his near foot lifted a few inches behind him. He steps through the mid-stride of @image2 feet passing close together and landing under his hips, then the far knee lifts moderately in front as in @image3 , with the near foot planted. He returns through @image2 and back to the starting pose of @image1 , then keeps jogging in place in that same cycle. Knees lift only moderately. Feet land under the hips, never stepping forward and never moving sideways. Arms stay bent and swing naturally in opposition to the legs, with no flailing. Slight natural body bounce, no extreme sway, no big back bend. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs. He keeps an even rhythm, starting and ending in the same pose as the first image @image1
```

### Result notes

The 6-second clip stays in place, the camera is locked, the floor does not slide, and the knees and arms look natural, at about 12 to 14 steps. There is a slight stutter in the rhythm, and his face and the shorts logo shift a little from frame to frame. The clip ends on the opposite foot from the start pose, so it does not loop cleanly as is.

### Post fix (repeatable 3-second loop)

Do not regenerate to fix the loop. Find the frame most similar to frame 0 after about 2 seconds, using a grayscale 320x180 mean absolute difference via ffmpeg `rawvideo` and numpy. On this clip, frame 72 at 24 fps (3.0 s, diff 3.76) was the match, so keep frames 0 through 71 for a clean 3-second loop:

```
ffmpeg -i in.mp4 -vf "select='lt(n,72)',setpts=N/24/TB" -an -c:v libx264 -crf 16 -pix_fmt yuv420p out.mp4
```

<details>
<summary>Charles's raw prompt, with the image IDs Grok assigned on that run</summary>

Charles's mapping on that run: `@30feb5b1-3e33-463e-ade8-b7d710badd27` = `@image1` / R01 (first image and loop-back image), `@48362440-7ca5-47f6-95e4-f623bbf372b9` = `@image2` / R02, `@51700de6-e565-43bf-9b4c-e20efd289f1e` = `@image3` / R03. He used R01 as the first image, tagged all three in the prompt where those poses are described, and set it to loop on the first image.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy joggging in place in a relaxed, natural way, with no pauses and no travel forward (and the ground does not move under him, the shadow is constant): he starts in the @30feb5b1-3e33-463e-ade8-b7d710badd27 position, with his far foot planted and his near foot lifted a few inches behind him. He steps through the mid-stride of @48362440-7ca5-47f6-95e4-f623bbf372b9 feet passing close together and landing under his hips, then the far knee lifts moderately in front as in @51700de6-e565-43bf-9b4c-e20efd289f1e , with the near foot planted. He returns through @48362440-7ca5-47f6-95e4-f623bbf372b9 and back to the starting pose of @30feb5b1-3e33-463e-ade8-b7d710badd27 , then keeps jogging in place in that same cycle. Knees lift only moderately. Feet land under the hips, never stepping forward and never moving sideways. Arms stay bent and swing naturally in opposition to the legs, with no flailing. Slight natural body bounce, no extreme sway, no big back bend. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs. He keeps an even rhythm, starting and ending in the same pose as the first image @30feb5b1-3e33-463e-ade8-b7d710badd27
```

</details>

### Extend trick (Dec 3)

After the first 6-second generation, use Grok Imagine Extend for another 6 seconds with a short prompt saying he keeps running in place. The good running-in-place motion starts about 4 seconds into the 12-second clip, and the extension keeps it going. The second 6 seconds were much better, with a settled rhythm. Grok Imagine wipes the prompt when you leave the screen, so copy the prompt out before leaving. Charles's exact extend wording on this run was lost for that reason.

The extend join can jerk, so trim past it. On this 12.04-second, 24 fps, 1280x720 clip (289 frames), a 16 px bounding-box jump and a high frame-to-frame difference at 6.125 s (frames 147 to 148), plus a 1-second lag residual peak at 6.208 to 6.250 s, mark the seam. Do not let a loop span cross about 5.0 s to 6.2 s. The most stable stretch is about 7 s to 11 s.

On this clip the loop kept is frames 168 through 286, starting at 7.000 s. The matching end frame is 287 at 11.958 s. That is 119 frames, 4.958 s, with a grayscale 320x180 mean absolute difference of 1.37 (full-resolution difference 1.52). Command:

```
ffmpeg -i in.mp4 -vf "select='gte(n,168)*lt(n,287)',setpts=N/24/TB" -r 24 -an -c:v libx264 -crf 16 -pix_fmt yuv420p out.mp4
```

Across those 119 frames the body stays in place. The non-white bounding-box centre x has a range of 46 px (std 10.0 px, 3.6% of the frame width) and the height has a range of 64 px (std 19.1 px), which is the stride bounce rather than a zoom. The mass centroid x is steadier still (range 25 px, std 5.6 px). Mean body width is about 15.5% of the frame.

A tighter 3.042-second match exists at frames 154 to 226 (6.417 s to 9.458 s, 320x180 diff 0.95). The longer loop was preferred because the difference is still low and it covers more stride cycles inside the stable 7 s to 11 s stretch. A 4-to-5-second loop that starts around 4 s would cross the extend seam, so it was not used.


### Transitions run <-> scissor (DRAFT, untested)

These two 6-second Grok Imagine clips are meant to join the approved run-in-place loop to the approved scissor-hop loop and back again. This section is a DRAFT. **First generated December 9, 2026:** T1 take A and T2 take A are draft keepers; the other takes and their failure reasons are in [GROK_IMAGINE_PLAYBOOK.md](GROK_IMAGINE_PLAYBOOK.md#chart-1-t1-run--scissor-and-t2-scissor--run-dec-9--draft-test). Claude runs the generations in Charles's Grok account (Dec 9 onward). Use only the small-on-white keyframes, never the full-size video frames.

Kit folder: [EX05 transitions Grok Imagine kit](https://drive.google.com/drive/folders/1LlF4eCamDOHVRTNFAlxYvSxY_4GFO0pL) (`1LlF4eCamDOHVRTNFAlxYvSxY_4GFO0pL`), next to the 05B kit in [00 USE THESE - Chart 1](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx). The zip is [EX05_transitions_Grok_Imagine_kit.zip](https://drive.google.com/file/d/1kXc_s9G4M-wJs_luIGL6sMLQ6l_ioW0s/view?usp=drivesdk) (Drive `1kXc_s9G4M-wJs_luIGL6sMLQ6l_ioW0s`). The prompt file is [EX05_transitions_Grok_Imagine_prompts.txt](https://drive.google.com/file/d/15QLVOeMrW9xfGb9GxrCJRchmG75OWmCg/view?usp=drivesdk) (Drive `15QLVOeMrW9xfGb9GxrCJRchmG75OWmCg`).

Stills, all 1920x1080 small on white:

1. [T_RUN_LOOP_START_small_on_white.png](https://drive.google.com/file/d/1X2ruwtBc_KRd83VP2nNoVvj-QB35S829/view?usp=drivesdk) (Drive `1X2ruwtBc_KRd83VP2nNoVvj-QB35S829`). First frame of the approved EX05A run loop (frames 168 to 286 of the 12 s extend clip).
2. [T_SCISSOR_START_small_on_white.png](https://drive.google.com/file/d/1wQR9XM_hzDDaRgj3JljynUfSNjM5SG3n/view?usp=drivesdk) (Drive `1wQR9XM_hzDDaRgj3JljynUfSNjM5SG3n`). First frame of the approved EX05B scissor win clip. Use this as T1 `@image2` and as T2 `@image1`.
3. [05B_KF1_Foreground_Lead_small_on_white.png](https://drive.google.com/file/d/1L_s9LEOc7Dncte0fGYPGnNrBXDng_K8q/view?usp=drivesdk) (Drive `1L_s9LEOc7Dncte0fGYPGnNrBXDng_K8q`). Existing 05B landed still, foreground foot leads. Kept in the kit as a reference. For T1 `@image2`, use SCISSOR_START instead, because it is the exact first frame of the scissor win.
4. [05B_KF2_AIR_C04_small_on_white.png](https://drive.google.com/file/d/1Dkt89wvFz1nDsCGi_gKZjmuFTR1MYbmR/view?usp=drivesdk) (Drive `1Dkt89wvFz1nDsCGi_gKZjmuFTR1MYbmR`). Existing 05B airborne still. A quick pass only, never held.

A labeled contact of those four stills is [T_stills_side_by_side.png](https://drive.google.com/file/d/1mJ6yeMVk7YJrxeQ5vJUFi9Kkjwi5xZOG/view?usp=drivesdk) (Drive `1mJ6yeMVk7YJrxeQ5vJUFi9Kkjwi5xZOG`).

On the raw 1280x720 frames, the scissor start was smaller and slightly offset from the run loop start: head to feet 513 px versus 563 px (8.9% shorter), feet 8 px higher (y=666 versus 674), head top 42 px lower (y=154 versus 112), and head x 16 px to the left (616 versus 632). Both were placed on white at about 769 px head to feet, floor y=1000, head x about 948, with near-white soft-clipped to 255. After placement they match each other to 1 px in height and floor, and 0.5 px in head x. They also sit within 1 px of floor and 3 px of head x of the existing 05B KF1 still.

The `@` tags are the image IDs Grok assigns on upload. If the first 4 seconds look weak, use the Extend trick (another 6 seconds, a short "he keeps ..." prompt, copy the prompt out before leaving the screen, then trim past the extend seam).

#### T1, run to scissor

First image `@image1` = RUN_LOOP_START. Also upload `@image2` = SCISSOR_START and `@image3` = 05B KF2 AIR. Length: 6 seconds.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy starts in the @image1 position, jogging in place in a relaxed, natural way, with no pauses and no travel forward (and the ground does not move under him, the shadow is constant). He keeps jogging in place for about two seconds. Then, on the beat, he hops into small front-to-back scissor switches: he lands with one foot forward and one back as in @image2 , and between landings both shoes leave the floor for a quick pass as in @image3 , never a hover or freeze. Feet move only forward and backward, never sideways, never a wide split, never walking. Knees lift only moderately. Arms stay bent and swing naturally in opposition to the legs, with no flailing. Slight natural body bounce, no extreme sway, no big back bend. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs. He ends exactly in the landed @image2 pose, the start of the scissor loop. He keeps an even rhythm, starting in the first image @image1 and ending in the @image2 pose.
```

#### T2, scissor to run

First image `@image1` = SCISSOR_START. Also upload `@image2` = RUN_LOOP_START. Length: 6 seconds.

```
Static locked-off camera, no zoom, no pan, no reframing, no camera shake. Whole body always fully visible with wide pure white margins. Pure white studio background. The same middle school boy starts in the @image1 position, a landed front-to-back scissor stance with one foot forward and one back, with no pauses and no travel forward (and the ground does not move under him, the shadow is constant). He does one or two small front-to-back scissor switches in place, with both shoes leaving the floor briefly on each switch, never sideways and never a wide split. Then he lands with his feet coming together and settles into jogging in place in a relaxed, natural way. He finishes exactly in the @image2 position, one foot planted and the other foot lifted, the start of the run loop. Knees lift only moderately. Arms stay bent and swing naturally in opposition to the legs, with no flailing. Slight natural body bounce, no extreme sway, no big back bend. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs. He keeps an even rhythm, starting in the first image @image1 and ending in the same pose as @image2.
```

---

## What doesn't work (do not retry)

Charles's rule: failed paths must be written down so we stop repeating them. For each item: the symptom, the cause, and the fix.

### 1. Text-only prompts

- Symptom: the model invents the motion, lifts the wrong limb, repeats the same leg twice, or ignores the exercise. On EX03, a careful Flow prompt with only the prone start frame as first and last still lifted the same leg twice, or lifted both legs together once the prompt tried to name near versus far.
- Cause: words cannot reliably tell the model which of two overlapping limbs to move, or the exact shape of a mid-rep pose.
- Fix: pin approved stills as timed keyframes (start, mid poses, end). Describe the motion in the prompt, but do not rely on the prompt alone.

### 2. Uploading all the stills to Grok Imagine at once as plain references

- Symptom: the model treats them as a pile of look-alikes, mixes poses, zooms, or never hits the intended order.
- Cause: untimed reference images are not the same thing as a start frame, an end frame, and mid-clip keyframes.
- Fix: in the Grok Imagine UI, set the first image to the start pose, tag each other still inline in the prompt at the sentence that describes that pose, loop back to the first image, and use a 6-second clip. That is the pattern that won for EX05B, and it should be reused for the other exercises. Do not dump all stills in as untagged references. The older GenerateVideo path (start and end on the rest pose, with mid keyframes only at times the engine accepts, never closer than 1/3 s) still describes the EX01 through EX05A runs below.

### 3. Full-size stills as keyframes (model zooms or crops)

- Symptom: the camera appears to zoom in, the head, hands or feet leave the frame, or the figure fills most of the width.
- Cause: a large subject in the source image invites the model to reframe and crop.
- Fix: pre-scale every still (about 0.46 to 0.72, chosen so the body is at most about 50% of the frame width) onto a pure white 1920x1080 canvas, then upload those small-on-white keyframes, never the full-size stills.

### 4. Padding onto white without clipping near-white, or mismatched scale and floor (zoom wobble)

- Symptom: a faint paste rectangle around the figure; the floor or the "canvas underneath him" appears to slide or pulse in scale. Charles described EX04 this way: "It's not a shuffle, it's a weird zoom thing, like the canvas underneath him is moving." On EX04, unmatched K03 was slightly bigger and shifted, so the feet jumped.
- Cause: stills that do not share the same scale, floor line and torso center, or a near-white fringe (below 255) around a pasted figure, give the model a shrinking or growing box to follow. An earlier EX03 attempt that padded without a hard white clip showed the same box and zoom.
- Fix: align scale and floor across the stills with PIL before generating. Soft-clip near-white (about 238 and up) to 255 on every keyframe so there is no visible box. For EX04, use the matched stills `04_K02_v2_matched.png` and `04_K03_v2_matched.png` (K02 scaled 1.006 and K03 scaled 0.969, then shifted so shoes, knees, far hand and floor coincide with K01), not the unmatched originals. After generation, normalize each frame's near-white background to 255 again. Residual floor-scale wobble can be cleaned later by the repo loop script; do not try to "fix" it by regenerating from unmatched stills.

### 5. Asking an image model to regenerate a pose that only needs a small change (EX02 S03)

- Symptom: a "higher sit-up" or similar request comes back with the whole body reposed: legs moved, hips shifted, clothes changed, or a new identity.
- Cause: image models treat a new pose request as a new picture, not as a small edit of one joint.
- Fix: keep the approved still and warp only the part that must change (for EX02 v2, a PIL warp of `02_S03.png` that bent the upper body about 8 degrees more about the waist, taking the head lift from about 60 px to about 107 px). Do not regenerate S03 from scratch.

### 6. Long unpinned stretches (EX05B first try, and any overlapping-limb move)

- Symptom: the body falls apart mid-clip: extra limbs, melted shoes, a posture collapse, or a limb that switches identity halfway through a motion.
- Cause: once the last keyframe is behind it, the model improvises. Overlapping legs and switching feet are especially fragile.
- Fix: pin one limb state per keyframe, use dense alternating pins, and never leave a long unpinned stretch in a switch or a lift. If a long clip goes unstable, chain short single-switch clips that each start and end on a landed pose. (EX05A was a partial exception: after a dense 3-second pin pattern the jog cadence held on its own. Do not assume that of a scissor or a leg raise.)

### 7. Wide lunges or side-to-side scissors for EX05B

- Symptom: the feet spread left and right, he hops sideways, or he does a big astride split. Charles: "The side movement is wrong. He doesn't have a big switch and side to side." The move is "back and forth (feet to front and back)."
- Cause: the official packet stills `05B_C01.png` / `C02` / `C03`, older local work in `scissor-v3`, `scissor-v4` and `scissor-fix*`, and the 1 December Drive clip `EX05B_scissor_hops_TEST_loop.mp4` all read as side-to-side or a wide lunge. Using those as keyframes reproduces the wrong exercise.
- Fix: use front-to-back stagger stills (one foot forward, one back, then they switch), small and in place. Current source: Charles's ChatGPT stills `05B_Foreground_Lead.png` (Drive `1x5XSs0QvgQdmlWOay2UNFvBJmZhD8-01`) and `05B_Background_Lead.png` (Drive `197YP3ln7qi5UQDJ-b5Y0u-IufSQMvscU`). Ten switches, five each way, as a short in-between inside the run-in-place segment, then straight back to running. Do not reuse the C01-C03 packet or the older scissor folders as the motion source for this move.

### 8. A two-pose-only scissor loop (EX05B v3)

- Symptom: he shuffles his feet on the floor. There is no hop. Charles: "The first one he is shuffling his feet so maybe we do need that intermediate one where his feet actually leave the floor."
- Cause: both pinned stills are landed. The model interpolates along the floor and never takes the feet off the ground. In v3 the background-lead still also had the feet nearly together, so mid-switch he passed through a feet-together jog.
- Fix: include an airborne mid-switch pose between every landed pose, as a brief passing peak, not a hold.

### 9. Held airborne pins

- Symptom: he pauses in mid-air at the peak of each switch. An earlier airborne still already caused this.
- Cause: pinning the mid-air pose for too long (a held keyframe, or a dwell around that time) makes the model treat it as a pose to hit and stay in.
- Fix: use the existing airborne still and only pass through it. Two to four frames, eased, never a hold. Do not build a new airborne body if the approved still already exists in Drive.

### 10. Splice arm mismatches (reads as a dance move)

- Symptom: when a scissor clip is joined to the run-in-place loops, the join looks like a dance step, not a continuation of the jog. Charles on EX05B v3: "he's not doing the scissor jumps but some dance move."
- Cause: the arm carry (and sometimes the torso yaw) does not match at the cut. A faint ghost can also appear for a few frames at a hard splice.
- Fix: cut on frames where the arm swing, torso angle and planted foot match the adjoining run frame. Do not join a scissor stance to a run frame with the opposite arm up.

### 11. Light gray background pulse

- Symptom: a clean white studio clip flickers or pulses to light gray mid-motion, especially through a switch or a lift. Older Flow TEST loops were also authored on light gray, which is not the Chart 1 white studio look.
- Cause: the video model does not keep a hard 255 background even when the keyframes are pure white.
- Fix: after generation, force near-white to 255 on every frame (soft-clip above about 238), but only on low-saturation background pixels. Do not apply a global per-frame gain; that washes out skin and the tank (see failure 21). Do not accept a light-gray studio as finished. Do not "fix" it by re-prompting the background alone if a per-frame clip will do.

### 12. The model's lying or sitting bias on EX03

- Symptom: a prone boy sits up, goes into cobra, Superman, a two-leg back extension, or a curl that lifts the chest and hips.
- Cause: training data prefers sit-ups, cobras and bilateral "superman" holds over a small single-leg prone raise.
- Fix: name the start as a yoga locust pose (Salabhasana) resting position: face down, forehead toward the floor, arms straight along the sides, hips and chest on the floor. State that this is not Superman, cobra, a backbend, or a two-leg locust, and that only one straight leg lifts from the hip. Keep both hips and the chest down. Pin the rest still at start, mid and end.

### 13. Old cartoon poses in `video/poses/chart1/`

- Symptom: a different character, a drawn look, or the wrong era of the project shows up in a new clip.
- Cause: those files are leftover cartoon-era poses, not Mark v1.6.
- Fix: ignore that folder. Use only the Mark v1.6 native stills listed in USE_THESE and the manifest, or a Charles-approved replacement still (for example the ChatGPT 05B pair, or the EX03 v9b A/B/C stills).

### 14. Naming limbs "left" and "right"

- Symptom: the model lifts the far leg when you asked for the right leg, or repeats one leg under two names.
- Cause: left and right flip with facing, and the models do not track them.
- Fix: name limbs by camera depth: "the near leg (closest to the camera, the raised thigh in front of the shorts)" and "the far leg (farther from the camera, the raised thigh partly hidden behind the shorts)." For EX03, also say what the thigh does to the shorts opening.

### 15. One pass that asks for both legs, or a missing opposite-leg still

- Symptom: both lifts are the same far-leg picture, or a "near" lift is really the far leg relabeled. Early EX03 cards and text-only Flow runs did this.
- Cause: without a distinct near-leg-up still, the model has nothing to aim at for the second lift.
- Fix: one limb state per still. Feed a known-correct near-leg image of the same character as a pose reference. Pin both lifts.

### 16. Cutout compositing and waist overlays for new stills

- Symptom: doubled shoe outlines, a stiff pasted limb, a white wedge, or a shorts rim that does not meet the tank hem.
- Cause: rotating a flat-leg cutout, or pasting a new lower body onto an unchanged torso, leaves seams.
- Fix: do not ship composited cutouts as keyframes. For a small angle change, a careful PIL warp of the existing still (as with EX02 S03 v2) can work. For a new limb pose, generate or edit a complete natural photo, then check the waist and shoes.

### 17. Ankle rings, angle targets, and over-described bodies

- Symptom: the model moves the colored rings instead of the leg; a requested "30 degrees" comes back anywhere from about 22 to 45; or the image request is blocked by a content filter.
- Cause: rings are a human labeling aid, not a control signal. Exact angles are unreliable, and Charles does not care about them. A prompt that describes the boy's body in too much anatomical detail can be filtered.
- Fix: skip rings and degree targets. Describe clothing, pose and what the limb does. If a filter trips, reword as a young athlete with clothing and pose only.

### 18. Rigid "athlete" motion, or the opposite extreme

- Symptom: a stiff, automated cadence; or a big side sway and a collapsing back. Charles wants "some natural movement for the shoes and the body, just not extreme sway or big bending of the back." He is "a middle school boy, not a conditional professional athlete," and it should look "realistic and not some rigid automated thing."
- Cause: prompts that say "perfect form, no movement except the working limb" freeze him; prompts that do not cap sway let the torso roll.
- Fix: allow a slight natural bounce in the body and shoes, and say no big sway and no big back bend. Keep the torso mostly upright on standing moves. Do not "correct" ordinary foot motion in post unless it is a slide or a zoom artifact.

### 19. Using a pre-v1.6 pose frame as the main identity input

- Symptom: charcoal shorts, black socks, gray and yellow shoes, curly hair, or an older face replace Mark v1.6, even if you also attached the v1.6 master.
- Cause: a strong pose still of the old Mark can dominate the identity.
- Fix: attach Mark v1.6 identity stills from `photo-traveler/reference/mark-v1.6/`, and say in the prompt to copy only pose, camera, framing and subject size from any older form reference, not appearance or clothes.

### 20. Sub-second keyframe pins in Grok Imagine, or pins closer than 1/3 s

- Symptom: Grok Imagine will not accept a 2-second clip or a pin at 0.5 s. GenerateVideo may reject tight pins with an error that they collide with the 1/3-second keyframe grid. A 1-second clip cannot hold four pins.
- Cause: the Grok Imagine UI has a 6-second minimum and no sub-second keyframe timing. GenerateVideo snaps pins to a 1/3-second grid.
- Fix: use a 6-second clip, loop to the first image, tag the mid poses inline in the prompt, and state the rhythm in words (for 05B, about 12 hops in 6 seconds, two per second). Do not ship a kit that depends on 0.5 s pins.

### 21. Global per-frame gain to whiten a gray background pulse

- Symptom: skin, the blue tank, or the shorts look washed out on some frames after a "fix" pass.
- Cause: a global gain or a lift of every bright pixel also bleaches the figure.
- Fix: whiten only near-white, low-saturation pixels (soft-clip above about 238, and only where saturation is low). Leave the body alone.

### 22. Building an airborne still by lifting a landed pose in PIL

- Symptom: the floor contact shadow rises with the shoes, or a smeared sole is left hanging under a mid-air foot.
- Cause: a simple vertical lift of a landed crop carries the shadow and the floor band with it unless that band is masked per shoe.
- Fix: use the existing Drive still `05B_C04_Reverse_Hop_TEST.png` (Drive `1zQkBgDD2ifSVqw4H1Rbe6JmFYGgGSuAp`), matched to the landed pair. Do not invent a new airborne body if that still is available.

### 23. Cutting "good" switches out of old side-to-side clips

- Symptom: the trimmed hops still travel left and right, or the join looks like a dance step.
- Cause: clips such as `EX05B_scissor_hops_TEST_loop.mp4`, the raw `Boy_doing_scissor_hops_*` Flow takes, and earlier `ex05b_run1` attempts were the wrong exercise. Cutting a few frames out does not change the direction of travel.
- Fix: start from the front-to-back ChatGPT stills plus the C04 airborne still, and use the approved Grok Imagine recipe above.

### 24. A requested step count in the EX05A Grok Imagine prompt

- Symptom: a draft that asked for about 18 steps in 6 seconds, roughly three per second, was not the prompt that worked. Charles removed that count after trying a few things. The usable clip has a slight stutter and lands at about 12 to 14 steps, not 18.
- Cause: a requested step count made the rhythm worse.
- Fix: do not state a step count. Close with "He keeps an even rhythm, starting and ending in the same pose as the first image," and keep the ground and shadow line from the working prompt.

---

## Open issues (Needs work)

These are current clips with known faults to fix in post. Do not regenerate them just for these faults, and do not treat them as finished.

### EX01 toe touch: the feet slide

- Symptom: the feet slide during the fold and return. Charles (3 December 2026): "His feet slide and I think it's actually the camera moving slightly but the back bend is fine he just does it twice. I'm certain we can clean that up after when we loop it with the script in the GitHub repo."
- Planned fix: stabilize the feet (and any slight camera drift) with the repo loop script. Keep the current 8 s loop until that pass is done.

### EX02 partial sit-up v2: the shadow moves during the rep

- Symptom: as he sits up and lowers, the contact shadow travels or changes shape instead of staying put under him.
- Planned fix: lock or composite a constant shadow in post. Keep the v2 higher-lift still and loop until that pass is done.

### EX04 knee push-up: zoom or scale wobble

- Symptom: the floor appears to move or breathe under him, as if the canvas is zooming. Charles (3 December 2026): "It's zoom in some weird way but I am sure we can fix that post production when we loop it... like the canvas underneath him is moving." He confirmed this still needs work on 4 December 2026.
- Cause: residual scale mismatch between the pinned stills, even after K02 and K03 were matched to K01, so the model interpolates a slight size pulse.
- Planned fix: a scale lock in post with the repo loop script. Do not try to "fix" it by regenerating from unmatched stills (see also item 4 above).

---

## The method that works

1. Start from the approved stills for that exercise (USE_THESE names and manifest hashes), or from a Charles-approved replacement still. Confirm SHA-256 when the file came from Drive.
2. If two stills disagree on scale, floor line or torso center, align them with PIL first. If a pose only needs a small joint change, warp the approved still. Do not regenerate the whole body.
3. Pre-scale every still onto a pure white 1920x1080 canvas so the body is at most about 50% of the frame width (typical scales: 0.46 to 0.72). Keep a shared floor line and a shared horizontal anchor. Soft-clip near-white to 255. Save these as `keyframe_*_small_on_white.png`. These are the files you upload, not the full-size stills.
4. For Grok Imagine (the path Charles runs, and the one to reuse): upload the small-on-white stills. Set the first image to the start or rest pose. Tag each other still inline in the prompt at the sentence that describes that pose (`@image1`, `@image2`, `@image3` as you type; Grok may rewrite those as unique IDs after upload). Set the loop to return to the first image. Use a 6-second clip, which is the minimum. State the rhythm in the prompt (for example, how many reps in 6 seconds). Do not use sub-second keyframe timings; they are impossible in this UI. This is the pattern that won for EX05B, and it should be reused for the other exercises.
5. The older GenerateVideo path that produced EX01, EX02 v2, EX03 v9b, EX04 and EX05A was: 8 seconds, 720p, 16:9 (1280x720), `image_path` and `last_frame_path` set to the rest or start pose, mid poses pinned at the times in the per-exercise section below, then upscaled 1.5x to 1920x1080 (lanczos). Pins must not be closer than 1/3 s. Prefer the Grok Imagine UI pattern in step 4 when re-running those exercises. Our own GenerateVideo runs are slow and use limited credits; Charles runs Grok Imagine himself. Box work is prep of keyframes, the prompt, the timing or rhythm text, and QA of what comes back.
6. Use a static locked-off camera prompt: no zoom, no pan, no reframing, whole body always visible, wide white margins, head and feet never near the edge.
7. After generation, soft-clip near-white, low-saturation background pixels to 255. Do not apply a global gain.
8. Before calling it done, check every frame: body bounding box (max width about 50%, head and feet never at the edge), drift of a stable landmark (head or hips), and the seam from the last frame to the first. Make a 4 fps full-frame contact sheet so a person can see the whole motion and the margins without scrubbing.
9. Foot slide, small camera drift, and leftover floor-scale wobble can be cleaned later when looping with the repo script. Do not burn a new generation only to chase those if the motion itself is right.
10. Keep the exact prompt, the image-tag map, the scale and the floor line in this file when a new version is approved.

---

## Per-exercise pin schedules and prompts

Phase orders from the inventory, for reference:

| Exercise | Phase order |
| --- | --- |
| 01 Toe touch | T01, T02, T01, T04, T01 |
| 02 Partial sit-up | S01, S02, S03, S02, S01 |
| 03 Alternate leg raise | L01, L02, L01, L04, L01 |
| 04 Knee push-up | K01, K02, K03, K02, K01 |
| 05A Run in place | R01, R02, R03, R02, R01 |
| 05B Foot switches | Packet order is C01, C02, C03, C02, C01, but those stills are the wrong (side-to-side) move. The approved recipe uses the ChatGPT front-and-back pair plus C04 AIR. |

Midpoint stills (S02, K02, R02) were not pinned in the clips that worked. The model interpolated the in-between. Pin a midpoint only if the posture breaks (for example if a push-up pike or sag appears).

### EX01 toe touch

Stills (Drive [00 USE THESE - Chart 1](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx)):

- `01_T01.png`, Drive `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH`, SHA-256 `69310d6ccdbd2c7d144751789886cb0c79140aecc80b97383fc532222bfbaecc`
- `01_T02.png`, Drive `1LYQzfEohWip47CFuTWfYwY1INHoTNbwj`, SHA-256 `66e0f69590e2992a0920a759fa7f80fb7afb685f7c06a8cab4a41f6b1daae210`
- `01_T04.png`, Drive `1DqPkZbTRQh_58bfjkmKcolVvV0PN3S23`, SHA-256 `49ae7b57d04f7022c05035447fe59854f1b7e6cf83ff3759943dec54ce4f7721`

Keyframes: native stills scaled 0.46, feet-anchored at x=960, y=1000 on pure white 1920x1080, near-white soft-clipped to 255.

Pin schedule, 8 s, 720p, then upscaled to 1920x1080:

- `image_path` = `last_frame_path` = `keyframe_T01_small_on_white.png`
- T02 at 2 s, T01 at 4 s, T04 at 6 s

GenerateVideo prompt (worked first try as one 8 s clip):

> Static locked-off camera, no zoom, no pan, no reframing. The whole body is always fully visible with a very wide pure white margin on all sides; head, raised hands and shoes never near the frame edge. Pure white studio background. The same boy stands upright with feet comfortably apart, soles planted, both arms straight overhead, knees relaxed. Smooth controlled toe touch: he folds forward from the hips with softly bent knees and a flat back, reaching his fingertips down toward the floor between his shoes, feet staying planted; then he rises back upright with arms overhead; then a mild backward stretch, leaning back slightly with arms reaching up and back without overextending; then returns to the upright arms-overhead start pose and holds. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs, no costume change, feet never slide.

Grok Imagine backup: upload only the three `keyframe_*_small_on_white.png` files. Best option, if the UI lets you set a start, an end and middle images: start and end on T01, middle images T02 at about 2 s, T01 at about 4 s, T04 at about 6 s, 8 s, 16:9, 720p, same prompt. If it only accepts a start image (or one or two images), split into two 4 s clips and join them. Clip A, forward fold: start T01, end T01, with T02 as the mid pose. Prompt: "Static locked-off camera, no zoom. Pure white background, whole body always in frame with wide margins. The same boy stands feet apart with both arms straight overhead. He folds forward from the hips with softly bent knees, fingertips reaching toward the floor between his shoes, then rises back to the exact upright arms-overhead start pose. Feet stay planted. Same blue tank, gray shorts, black wristband." Clip B, backward stretch: start T01, end T01, with T04 as the mid pose. Prompt: "Static locked-off camera, no zoom. Pure white background, whole body always in frame with wide margins. The same boy stands feet apart with both arms straight overhead. He leans back in a mild stretch with arms reaching up and back, not overextending, then returns to the exact upright arms-overhead start pose. Feet stay planted. Same blue tank, gray shorts, black wristband." Final loop order: Clip A, then Clip B (both start and end on T01).

### EX02 v2 partial sit-up (higher lift)

Stills:

- `02_S01.png`, Drive `1a532qniijP8dO4wAXRrtbwp5z7rCrmqO`, SHA-256 `790afb759efed4376e1d6f62eb0cb00620651b56c5b7735a1b53c784bc4d9cfa`. Same bytes as `photo-traveler/reference/mark-v1.6/06_partial_situp_start.png` (Drive `13Broo4HlT5DpWFxy6ryamlUxkc_KXGWH`).
- `02_S02.png`, Drive `1QHsRddcH8x6r12WJjuWPRJYXp6EmlugW`, SHA-256 `af67bf0c11ad65f4f61f79bcc7aa384d7b31199a06cd81bf5d84f44b58871e56` (not pinned in the working clip).
- `02_S03.png`, Drive `1efN4hs6ASEPzoR9Au9TwcN4i9v8IEJ4o`, SHA-256 `58f935768f86b0b972c16e91e91706d892a27c15c4e184cd75e8f95f0aa65be2`. Same bytes as `photo-traveler/reference/mark-v1.6/06_partial_situp_small_lift_companion.png` (Drive `1btIFybqZdm1L8OuE8ua4B8H8SDg6CLb0`).
- `02_S03_v2_higher_lift.png` is a PIL warp of `02_S03.png` (upper body bent about 8 degrees more about the waist). It is not in the Drive packet or this repo. Use that warped still, not a regenerated S03.

Keyframes: stills scaled 0.53, same offset, floor line y=700, on pure white 1920x1080, near-white soft-clipped to 255. Two reps, one per 4 s.

Pin schedule:

- `image_path` = `last_frame_path` = `keyframe_S01_small_on_white.png`
- S03_v2 at 2 s, S01 at 4 s, S03_v2 at 6 s
- S02 is not pinned

GenerateVideo prompt:

> Static locked-off tripod camera, side view, no zoom, no pan, no reframing, no camera shake. The whole body is always fully visible with a wide pure white margin on all sides; head and shoes never near the frame edge. Pure white studio background. The same boy lies flat on his back, legs straight and about six inches apart, heels and shoes resting on the floor, arms straight along his sides, hips planted. Slow controlled partial sit-up, two repetitions: he curls his head, shoulders and upper torso clearly off the floor, shoulder blades lifted, chin slightly tucked, eyes toward his heels, arms reaching toward his knees, his lower back, hips and legs stay completely still and planted on the floor; he lowers back down flat to the exact starting position and rests; then he does a second identical lift and lowers flat, ending at rest. Feet and hips never move or slide. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs, no costume change.

Grok Imagine backup: upload `keyframe_S01_small_on_white.png` and `keyframe_S03_v2_small_on_white.png` only. Single clip (best): 8 s, 16:9, 720p, start and end on S01, middle images S03_v2 at about 2 s, S01 at about 4 s, S03_v2 at about 6 s, same prompt. If the UI only takes a start and an end: one rep per 4 s clip, start S01, end S01, middle image S03_v2 at about 2 s. Prompt: "Static locked-off tripod camera, side view, no zoom, no pan. Pure white background, whole body always in frame with wide margins. The same boy lies flat on his back, legs straight about six inches apart, heels on the floor, arms straight along his sides. He slowly curls his head, shoulders and upper torso clearly off the floor, shoulder blades lifted, chin slightly tucked, eyes toward his heels, arms reaching toward his knees, then lowers back down flat to the exact starting position. Hips, legs and feet stay completely still and planted. Same blue tank, gray shorts, black wristband, blue shoes." Play that clip twice.

### EX03 v9b alternating prone leg raise

The working v9b clip used three stills Charles supplied for that run, named `B_rest.png`, `A_front_leg_up.png` and `C_back_leg_up.png` (front = near / closest to camera, back = far). Those filenames are not in the USE_THESE packet. The packet stills, for reference, are:

- `03_L01.png` (rest), Drive `15ya4bwWV0a1lHQWli1MXKA5ZpAiVuVo5`, SHA-256 `215405ea3084cbc6f6a6aa8210f740e6054b0e16487d6a1d846fafcbf070f7c1`. Same bytes as `photo-traveler/reference/mark-v1.6/07_prone_back_extension_start.png` (Drive `109IDtjt8fcqfAesEUsDB-F5PjXYlZklI`). As of 3 December 2026, `03_L01.png` was in the Drive Trash. Do not invent a replacement. Ask Charles before restoring it.
- `03_L02.png`, Drive `1saCXXHS9wXtct2_mFhNKWrPvnFH1aPKR`, SHA-256 `1500bbc6a5a7b541c551fa1283461397a0eb8f68ae250c288fd6d9c139796a45`
- `03_L04.png`, Drive `1nv7eDK5EM2WEpYpytJdUHbAyLCjvViOq`, SHA-256 `3500d378f5f7ac730b364304623415fdbba25e4056da6fe61e393ac2ccb65ac5`

If you re-run EX03, prefer the v9b A/B/C stills that already produced a good loop, or confirm with Charles if the packet L01/L02/L04 set should be used instead.

Keyframes for v9b: the three stills scaled to 0.48 and placed lower-middle on a pure white 1920x1080 canvas, figure about 47 to 48% of width, near-white soft-clipped to 255.

Pin schedule:

- `image_path` = `last_frame_path` = `B_rest.png` (the small-on-white keyframe)
- A_front_leg_up at 2 s, B_rest at 4 s, C_back_leg_up at 6 s

GenerateVideo prompt (v9b, the version that worked):

> Static locked-off camera, no zoom, no pan, no reframing. The whole body is always fully visible, small in the frame with a very wide white margin on all sides, head and feet never near the frame edge. Pure white studio background. The same boy lies face down, forehead toward the floor, arms straight along his sides, hips and chest on the floor. Smooth controlled alternating prone single-leg raise: first he lifts only the leg closest to the camera (front leg, raised thigh in front of the shorts) up and back from the hip and lowers it flat; he rests flat; then he lifts only the leg farther from the camera (back leg, raised thigh partly hidden behind the shorts) and lowers it flat; he ends flat at rest. Head and arms stay still, wristband stays on, only slight natural movement of the hips and back. Same boy, same clothes, no extra limbs.

If a new run starts sitting up or doing a two-leg extension, add the locust-pose wording from failure 12, but keep the pinned A/B/C stills. Do not go back to a text-only Flow prompt to "fix" alternation.

### EX04 knee push-up

Stills:

- `04_K01.png`, Drive `1sWokg4077tpDPnPBXcyKCEcSbmjsUAlt`, SHA-256 `2d735b9d6fd1d261b1b7c838d99a99fc62ca60d07f9cce7e6f30c642c1dd9b93`. Same bytes as `photo-traveler/reference/mark-v1.6/09_modified_knee_pushup_start.png` (Drive `1WOuYB3U-_P1k_ckCo3Sa3wWWK4LPURof`).
- `04_K02.png`, Drive `17pn5Vym4T5QzoDyDxRykW205S3LyFwDB`, SHA-256 `7a8c50d6312e9bbad8d5e91f1a6cc4d4e2ddf8b235d2a7235d4b1780748f9183`
- `04_K03.png`, Drive `1678yxZ2UGLAq4U8kfXUNXlUM3_AwpNOu`, SHA-256 `04c8a69cfa89415dc3e812144b05c26361bb3db5ee28c6149c0d2e45421c4fa8`

Working keyframes used K01 as-is, plus PIL-matched `04_K02_v2_matched.png` and `04_K03_v2_matched.png` (K02 scaled 1.006, K03 scaled 0.969, then shifted so shoes, knees, far hand and floor line coincide with K01). Then all three were scaled 0.72 with the same offset, floor line y=780, on pure white 1920x1080, near-white soft-clipped to 255. Body width about 48.5% of the frame. Do not pin the unmatched originals.

Pin schedule, two reps, one per 4 s:

- `image_path` = `last_frame_path` = `keyframe_K01_small_on_white.png`
- K03 at 2 s, K01 at 4 s, K03 at 6 s
- K02 is not pinned (add it at the midpoints of each rep only if the body pikes or sags)

GenerateVideo prompt:

> Static locked-off tripod camera, side-front view, no zoom, no pan, no reframing, no camera shake. The whole body is always fully visible with wide pure white margins on all sides. Pure white studio background. The same boy does a kneeling push-up on the floor: knees planted together on the floor, lower legs bent up behind him with shoes raised, hands planted flat on the floor under his shoulders, body in one straight line from knees to head. Slow controlled knee push-ups, two repetitions: starting at the top with arms fully extended, he bends both elbows together and lowers his whole body as one straight line until his chest is just above the floor without pressing into it, then pushes back up until his arms are fully straight again; then a second identical repetition, ending at the top. Hands, knees and shoes stay exactly where they are on the floor, they never slide. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs, no costume change.

Grok Imagine backup: upload the matched small-on-white K01 and K03 keyframes (optionally K02). Single clip (best): 8 s, 16:9, 720p, start and end on K01, middle images K03 at about 2 s, K01 at about 4 s, K03 at about 6 s, same prompt. If the UI only takes a start and an end: one rep per 4 s clip, start K01, end K01, middle image K03 at about 2 s. Prompt: "Static locked-off tripod camera, side-front view, no zoom, no pan. Pure white background, whole body always in frame with wide margins. The same boy is in a kneeling push-up: knees on the floor, shoes raised behind him, hands flat on the floor under his shoulders, body in one straight line from knees to head. He slowly bends both elbows and lowers his whole body in a straight line until his chest is just above the floor without pressing into it, then pushes back up until his arms are fully straight. Hands, knees and shoes stay planted and never slide. Same blue tank, gray shorts, black wristband, blue shoes." Then play it twice.

### EX05A run in place

The approved, repeatable Grok Imagine recipe is at the top of this file: [WORKING EX05A run-in-place Grok Imagine recipe (approved by Charles Dec 3, 2026)](#working-ex05a-run-in-place-grok-imagine-recipe-approved-by-charles-dec-3-2026). This section keeps the earlier GenerateVideo pin schedule and the outdated Grok Imagine backup that assumed mid-clip pins.

Stills:

- `05A_R01.png`, Drive `11T7KKdY7ekxbnB6normV58MWd_0OQ9ze`, SHA-256 `c140dd73408ee57231bf1b1c0685ca5ad9906213117797c0a79600db6bbe9392`
- `05A_R02.png`, Drive `1KxIn16n1uaQy-qtmKRus428-xZ-T2HSD`, SHA-256 `6bbf90562367694bf82b282aa6f937e3134ff9a1a33b64fcb81a7f7a0b2f2fb8` (not pinned)
- `05A_R03.png`, Drive `1-CD5FkaxYIjLDExKfPi18H87GywQxODl`, SHA-256 `fd4f4be88c966ce86c6d70d4921da6d49736a5ff549f30da42bb2f93cfa0f98c`

Working keyframes used the `*_v2_matched` stills (shifted to a common floor line and torso center), scale 0.52, same offset, floor y=1000, pure white 1920x1080, near-white clipped to 255.

Pin schedule:

- `image_path` = `last_frame_path` = `keyframe_R01_small_on_white.png`
- R03 at 0.75 s, R01 at 1.5 s, R03 at 2.25 s, R01 at 3.0 s
- Nothing pinned after 3 s; the model kept the cadence by itself
- R02 is not pinned

GenerateVideo prompt:

> Static locked-off camera, no zoom, no pan, no reframing, no camera shake. The whole body is always fully visible, with wide pure white margins on all sides; head and shoes never near the frame edge. Pure white studio background. The same middle school boy runs in place at a light, easy jogging pace, staying in the same spot on the floor, facing slightly toward camera-right in three-quarter view. His feet alternate clearly: left foot plants while the right knee lifts only a few inches and the right foot comes off the floor, then right foot plants while the left foot lifts, again and again, continuous steady steps, about two steps per second, feet lifting only about four inches. Arms bent at the elbows with compact reciprocal swing, opposite arm to opposite leg. Natural loose movement like a real kid, slight natural bounce in the body and shoes, not a rigid athlete, but no big sway and no big back bend, torso mostly upright. He keeps jogging through the whole clip and ends in the same left-foot-planted pose he started in. Same boy, same blue tank top, gray shorts, black wristband, blue shoes; no extra limbs, no costume change.

Grok Imagine backup: upload the small-on-white 05A keyframes, not the full-size stills. One clip (what worked): 8 s, 16:9, 720p, start and end on R01, middle images R03 at 0.75 s, R01 at 1.5 s, R03 at 2.25 s, R01 at 3 s, same prompt. If the UI only takes start and end images, make 1.5 s single-step clips and loop them: start R01, middle R03 at 0.75 s, end R01. Prompt: "Static locked-off camera, no zoom, no pan. Pure white background, whole body in frame with wide margins. The same boy jogs in place in three-quarter view. His left foot is planted and his right foot is lifted a few inches behind him, then his right foot plants and his left foot lifts, then back to the first pose. Arms bent with compact opposite-arm swing, loose natural movement, no big sway. Same blue tank, gray shorts, black wristband, blue shoes." It starts and ends on R01, so the loop is seamless.

---

## EX05B notes (front-to-back foot switches)

The approved, repeatable recipe is at the top of this file: [EX05B scissor hops: WORKING Grok Imagine recipe (approved by Charles Dec 3, 2026)](#ex05b-scissor-hops-working-grok-imagine-recipe-approved-by-charles-dec-3-2026). This section keeps the background and the dead ends so they are not retried.

The move is a short in-between inside the run-in-place segment. Charles: it is "literally ten feet switches. Five each direction," then straight back to running. It is front to back (one foot forward, one back, then they switch), small and in place. It is not a side-to-side hop and not a wide split. Feet must leave the floor briefly on every switch.

Source stills, all in Drive:

- `05B_Foreground_Lead.png`, Drive `1x5XSs0QvgQdmlWOay2UNFvBJmZhD8-01` (ChatGPT, landed)
- `05B_Background_Lead.png`, Drive `197YP3ln7qi5UQDJ-b5Y0u-IufSQMvscU` (ChatGPT, landed)
- `05B_C04_Reverse_Hop_TEST.png`, Drive `1zQkBgDD2ifSVqw4H1Rbe6JmFYGgGSuAp` (existing airborne still; better than lifting a landed pose in PIL)

Matched small-on-white keyframes and the approved 6 s result live in [05B v4 Grok Imagine kit](https://drive.google.com/drive/folders/1RRX0cuYbu6pyuUVxmiVl_luNjWNziugR).

What already failed, and should not be retried (see also failures 7, 8, 9, 10, 20, 21, 22 and 23):

- Official packet `05B_C01.png` / `C02` / `C03` (Drive `1V1SNdwPuh13QkiBMD4IH1_98JCrbptDv`, `1DBAXygCclxxyxukoj7DkgUgMLVydX70b`, `1ylBwkhSOenVpKgZyqb9a5S2AL8tzXo5f`) and the older local folders `scissor-v3`, `scissor-v4`, `scissor-fix` and `scissor-fix-v2` encode a side-to-side or wide-lunge scissor. That is the wrong exercise.
- The 1 December Drive clip `EX05B_scissor_hops_TEST_loop.mp4` (Edited TEST loops 2026-12-01), cut from a raw 9 s Flow clip, is Mark v1.6 and looks more in-place than the wide lunges, but the feet still travel side to side, the background is light gray, and Charles rejected it: "he is going side to side and it's not that way." Do not cut switches out of that clip or the raw `Boy_doing_scissor_hops_*` takes.
- An early 8 s attempt with sparse pins fell apart mid-clip (see failure 6).
- v3 (two landed poses only, pins every 0.5 s in a 2 s clip, looped 2.5 times) read as a foot shuffle, and the run-scissor-run splice read as a dance move (see failures 8 and 10). Playing a short clip 2.5 times can also make the repeat visible.
- A held airborne pin pauses him in mid-air (see failure 9). The C04 still must be a brief passing peak, never a hold.
- A 2 s GenerateVideo kit with pins at 0.5 s is not something Charles can run in Grok Imagine (see failure 20). The approved path is the 6 s tagged-reference recipe at the top.

---

## QA checklist (every clip)

- Whole body in frame on every frame, body width at most about 50%, head and feet not near the edge.
- Landmark drift recorded (head or hips). A few pixels of natural bounce is acceptable. A growing or shrinking floor, or a sliding paste box, is not.
- Seam: last frame versus first frame. A nearly invisible join is the goal.
- 4 fps full-frame contact sheet reviewed by a person, not only a cropped detail strip.
- Background is hard white (255), not a mid-clip gray pulse.
- Identity held: blue tank, light gray shorts, black wristband, blue shoes, same face and hair.
- No extra limbs, no costume change, no cartoon-era or pre-v1.6 character.
- Motion matches the exercise notes above, including natural (not rigid, not wild) body and shoe movement.

---

## How to update this file

When a new clip is approved, add its exact GenerateVideo prompt, Grok Imagine backup, pin times, scale, floor line, and still names (repo path or Drive file ID) under that exercise. When a new path fails, add a failure entry at the top with symptom, cause and fix. Do not remove a failure because a later fix worked; the point is to stop other people from retrying it. Do not commit the full-size stills or the small-on-white keyframes in a recipe pull request. Web-sized 480p preview loops and posters live in `photo-traveler/assets/mark-v16-latest/` for the storyboard; full-quality clips stay in Drive or on the box.


---

## Dec 12, 2026: sharper run + foot switches (Flow run, Grok switches) - CURRENT BEST PATH

Why: the Dec 3 Grok run/switch clips are 1280x720 at ~1.1 Mbps; the face is blotchy/grainy (source compression, not our edits). AI upscale (Real-ESRGAN) cleans edges but makes the face plastic; Flow's own "1080p Upscaled" download adds almost nothing. Fix = regenerate from sharp native stills.

### Run in place (DONE, owner: "fantastic") - A0050
1. Native still `C1_EX05A_P02_Mark1.6_TEST.png` (owner-supplied, 1024x1536) -> Flow Nano Banana 3, Image, 16:9, 2K, x1, prompt: "Recreate this exact photograph as a wide 16:9 landscape image. Same boy, same pose, same camera angle, same lighting, same outfit, nothing changed about him. Show his whole body ... he fills about 85% of the image height. Extend the plain white studio background ... Sharp, crisp ... One person, one image, no text." (0 credits; Flow named it "Boy standing in studio").
2. Flow Video, Frames, Start = End = that still, 16:9, 720p, 8 s (24 credits), MOVEMENT-ONLY prompt (camera locked, jogs in place, quick light steps ~2/s, knees low, feet a few inches, never floats, "Everything else stays exactly as in the image"). Result: Drive `1Zno-frPrpUGcZv3nSfaEFoXQXdQxPPMz`. Loop 36-104 (68 frames, joint 1.08) or 32-63 (31 frames, 0.91). ~31 frames per stride.
- NEVER describe his arms, shoulders or clothing in a Flow prompt: two refusals under Flow's minor-safety policy (A0049). A portrait still in a 16:9 Flow video is center-CROPPED (head/feet cut, A0048): make a 16:9 still first.

### Foot switches (Grok, IN PROGRESS, owner: "finally working") - A0053-A0056
- Flow cannot do them: Start/End in opposite split stances gives 3 big leaps, head out of frame (A0051-A0052, 18 credits). Stop using Flow for switches.
- Grok bulks Mark up and drifts the angle. Recipe that works (A0056):
  1. Grok Imagine, Image mode, upload native `C1_EX05B_P01_Mark1.6_TEST.png`, edit: "Edit this photo. Two changes only. First, tone his build down a little: arms and shoulders a bit less muscular and less defined, like an ordinary active 12-year-old boy, but not skinny, still healthy and normal. Second, zoom the camera out slightly so there is clear white space above the top of his hair and below his shoes. Keep everything else exactly the same ..." (A full 'slim, slight' edit was too skinny - fine for later charts as he gets fitter.)
  2. Zoom out more for hop headroom: Image-mode edit "Zoom the camera out ... about two thirds of the image height ..." (post 1996cf03). CHECK the composer is in Image mode (it defaults to Video on a post; Return then makes a video).
  3. On the still's post: side panel > Make Video > Add Prompt (720p, 6 s, aspect follows the 2:3 still -> 768x1152, ~3 Mbps). Prompt: "Static locked-off camera ... The boy keeps exactly the camera angle and body direction of this image for the whole clip: a three-quarter view, his face and chest turned partly toward the camera. He never turns sideways into profile, never turns his back, and never walks or moves away. He stays on the same spot ... Starting from this pose, with one foot in front and one behind, he does small, quick hops in place with no pauses. On each hop his feet trade places front to back and he lands with the other foot in front, then hops again and trades back. The hops are low and quick ... never a hover or freeze. Feet move only forward and backward, never sideways, never a wide split. Slight natural knee bend ... Same boy, same build and outfit as the image, no extra limbs. About 12 quick hops in the 6 seconds, roughly two per second, at an even rhythm."
  - Do NOT add the front-facing master as a second reference: it swung him to a full side profile (A0054). Do not say "scissor".
- DONE 2026-12-13 (A0057): film r07 built with the Flow run + Grok A0056 switches (config grok_pair r07; portrait Grok clip padded to 16:9 first; per-clip background grade). Still open: the headroom re-run below.
- NEXT: run step 3 from post 1996cf03 (more headroom), cut 10 foot positions, size/colour-match to the Flow run, rebuild the film (chart_film.py grok_pair -> point run at the Flow jog, switches at the new Grok clip; frames_per_count from the Flow stride, 31).

### Tooling notes
- Unattended runs need the Chrome side panel connected; the desktop app's built-in browser is NOT signed in to Grok (401) or Flow.
- Downloads land in the owner's Windows Downloads; read-only device access works; hard-linked files (nlink 2) won't stage, so pull them from Drive (they sync there) with the Drive connector.
- Chrome side-panel uploads only accept files the owner attached in chat; Flow/Grok-generated images can't be moved across by Claude. Do edits inside the tool that will make the video.
- Gravity check (A0046): switches already fall at ~9.8 m/s^2; Grok run floated ~1 frame. Frame drops overcorrect; optical-flow retime ghosts. Fix by regeneration, not retiming.


### Dec 14: match run and switches by using ONE start still (r08) - CURRENT
- Owner: the r07 run (Flow) and switches (Grok) read as two different boys at two angles, and the cuts looked odd. Fix: make BOTH clips in Grok from the same start still (post 1996cf03: toned-down build, zoomed out, 3/4 angle).
  - Run: Make Video > Add Prompt, angle-holding jog prompt (post 60a16992).
  - Switches: same still, the A0056 prompt (post 95b5fd6b).
  - Result: same body, angle and background; cuts at matched poses (IoU ~0.83) look continuous.
- Grok Extend does NOT change the movement: extending the jog with switch wording either kept jogging (gentle wording) or produced lunge-jumps (emphatic wording, capitals, "bounce/land", "BOTH feet"). A0058-A0060.
- Owner rule (Dec 13, firm): never describe the exercise itself and never use strong or emphatic words ("scissor", "jump", "STOP", capitals). Describe calm body positions; let the start still carry the pose.
