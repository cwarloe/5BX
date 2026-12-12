# Chart 1 — Mark v1.6 identity and high-resolution pose audit (2026-12-11)

**Scope:** Source/identity evaluation of **Chart 1 only**, using the full-resolution actual Google Drive PNGs (17 in the current flat folder), the original Mark v1.6 nine-pose and four-panel face/shoe references, six motion tracks, and selected existing TEST MP4 frames. This is *not* a new approval for generation or publication and does not claim to audit Charts 2–6. **No new image or video generated.** Preserve original source images; no bulk regeneration authorized or necessary on this evidence.

**Decision:** **Do not hold all video work for a new high-res pose batch.** The core current stills mostly preserve Mark's identity. The *worst apparent identity drift* is in EX05A and especially EX05B moving videos: the output tends to become leaner/older/more side-profile than the source 3/4 stills. EX03 alternation remains the dominant *motion* hold even though later v4 stills try to distinguish the physical legs. Resolve **current-pose/manifest provenance mismatches** before any paid generation.

## Authoritative identity materials (actual references, not text alone)

- [Master front full-body image](https://drive.google.com/file/d/1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8/view) — `00 Mark Master.png`; SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`.
- [Four-panel detail sheet](https://drive.google.com/file/d/1v0QctLge1fa5_PZ13A3_CpHIVC8Jyqog/view) — face, 3/4, right profile, shoe.
- [Nine-pose reference sheet](https://drive.google.com/file/d/18oJt5XP-b485a-ds-nh-xZb4G5cgVRAL/view) — overview, not automatically an appropriate **start frame** for video.
- [Dedicated 3/4 45-degree reference](https://drive.google.com/file/d/1dUkIzM0pKUDhCv0B3PoQuZZKZ77dL0K3/view), [90-degree side reference](https://drive.google.com/file/d/1zxubVFtw9UhWfUKVJn8e3Gkt3SlCG5mz/view), [face close-up](https://drive.google.com/file/d/15l1dKUJrBRACdrW4_PRL_mhTGH2pBS41/view).
- [Current Chart 1 flat source folder](https://drive.google.com/drive/folders/1fNCtQju14F_ZS-azr4dRkr0MC4sRTIfx) — at this check, **17 EX01–EX05B high-res PNGs** and master, plus MP4s/text.
- [Active input manifest](chart1_v1x_native_video_inputs_TEST.json); [original source package handoff](reference/mark-v1.6/README.md); [production workflow](PRODUCTION_WORKFLOW.md).

**Identity criteria:** ordinary 12–13-year-old, soft youthful features (not a muscular adult), recognizable same face/hair, blue tank, neutral-grey notched shorts, wearer-left CFC, right-wrist black band, matching blue shoes with yellow lace locks, fixed scale. Judge the *delivered video at normal speed* before rejecting a mild still variation.

## Exercise-by-exercise still and motion verdict

| Track | High-res still verdict based on direct review | Video observation / priority | Regenerate still now? |
| --- | --- | --- | --- |
| **EX01 toe touch** | **KEEP** T01, T02, T04. Same blue/grey identity; T02 has a different side/diagonal crop and comfortable forward fold. All native high-res. | Movement may need selected beat or framing correction but this isn't missing still art. | **No.** |
| **EX02 partial sit-up** | **KEEP** S01, S02, S03. Hair, shoes, uniform and supported legs are consistent. | Verify the moving shoulder blades/upper trunk lift together, not only the neck. This is a *motion* concern. | **No.** |
| **EX03 alternating prone leg raise** | **HOLD for physical near/far clarity, not identity.** The current folder has v4 rest, near-lift and far-lift composites all 2172×724. Their heads, arms and clothes match closely. The raised-leg silhouettes look strikingly similar at normal size; the v4 working notes distinguish which leg moves by the **shorts thigh-opening overlap**, which merits explicit examination. | Existing 32s test clip shows the same rear/far lift repeated, and visible upper-body/neck changes. Pinning/conditioning must specify true near lift → full rest → far lift, not a duplicate re-labeled leg. | **Conditional one targeted replacement only if the v4 near-leg still fails the hip/overlap test or still cannot direct video.** Do not redo the whole set. |
| **EX04 kneeling push-up** | **KEEP** K01/K02/K03. Three distinct usable native high-res poses and recognizable same boy. | The edited loop has reasonable movement and framing. Prefer reuse. | **No.** |
| **EX05A running in place** | **KEEP provisionally** R01/R02/R03 (1024×1536). Faces/hair, blue shirt, shoes and shorts remain recognizable, though the visible arms/shoulders sometimes look slightly stronger/older than the 3/4 master. | In the existing 15.75s clip, actor becomes a little leaner/older and feet barely lift in some phases; video has also shifted camera interpretation. **Test better identity conditioning / prompt semantics before regenerating stills.** | **No blanket regeneration.** Consider one identity-corrected still only if a controlled run exposes a specific bad anchor. |
| **EX05B scissor hops** | **KEEP as test candidates** current P01 and P02 (1024×1536) plus separately stored airborne reference; somewhat stronger arms/legs than master, but not an entirely different actor. The currently *pinned* manifest C01/C02/C03 set differs from the current folder's later Grok keyframes; neither set should be silently substituted. | Existing 15s video uses a more side-on/leaner-looking boy and visually can resemble walking/stepping rather than compact airborne foot exchanges. **Top candidate for identity-conditioned motion retest, not six new stills.** | **No blanket regeneration.** Maybe replace just one visibly inconsistent phase after reference/control comparison. |

**Visual note:** Apparent age/athletic build is a qualitative comparison, not a calibrated biometric score. Body size differences partly come from 90° vs 3/4 camera and crop changes. Don't conflate those with an actual different character until equal-scale crops are compared.

## Source-integrity issue: current Drive folder ≠ active GitHub manifest

The [manifest](chart1_v1x_native_video_inputs_TEST.json) describes **18 distinct** exercise stills (3 × six tracks); the current flat Drive source folder at this check contains **17** high-res exercise PNGs: EX01 3, EX02 3, EX03 3, EX04 3, EX05A 3, EX05B 2. The EX05B airborne C02 image exists **elsewhere in Drive**, not in the current folder.

### Exact source groups checked

- **EX01** current IDs `1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH`, `1LYQzfEohWip47CFuTWfYwY1INHoTNbwj`, `1DqPkZbTRQh_58bfjkmKcolVvV0PN3S23` — downloaded SHA-256 values match active manifest.
- **EX02** current IDs `1a532qniijP8dO4wAXRrtbwp5z7rCrmqO`, `1QHsRddcH8x6r12WJjuWPRJYXp6EmlugW`, `1efN4hs6ASEPzoR9Au9TwcN4i9v8IEJ4o` — match active manifest.
- **EX03** current v4 IDs `1HvKUIXMcSJK38UWAYiIwNuutc7iCDRE_` (rest), `1S69kpZEspylULX8A5-eN91apcdLZUVPi` (v4 **near**), `1MKYJhkHlNz3ZqjliMcbqpEeTv5FOuznd` (v4 **far**). Downloaded SHA-256 respectively:
  - rest `4ecd6d4642af9e14d867a5e1394bc0cc04785f51e1fce3d87bf087079622ddfa`
  - near `1bca14714377b0f3637b53f772a69813f6a57757535ec07d06dfb1c5b106361f`
  - far `17319b58aebfa88c99e2d3080874023efef7c3f15170cec9442c6d08a3ba7c87`
  - These are **not** the older L01/L02/L04 IDs or hashes pinned in the active manifest. They are byte-identical to the later v4 files named `03_L01_v4_rest.png`, `03_L04_v4_near_leg_up.png`, `03_L02_v4_far_leg_up.png` in [Chart 1 - Mark 1.6 Drafts](https://drive.google.com/drive/folders/1rXDhBkmzGWw3CHlHvhQSRpQMSlQ77k1L). The v4 near-leg side can be verified by the altered near shorts opening, but visual separation is subtle.
- **EX04** current IDs `1sWokg4077tpDPnPBXcyKCEcSbmjsUAlt`, `17pn5Vym4T5QzoDyDxRykW205S3LyFwDB`, `1678yxZ2UGLAq4U8kfXUNXlUM3_AwpNOu` — match manifest.
- **EX05A** current IDs `11T7KKdY7ekxbnB6normV58MWd_0OQ9ze`, `1KxIn16n1uaQy-qtmKRus428-xZ-T2HSD`, `1-CD5FkaxYIjLDExKfPi18H87GywQxODl` — match manifest.
- **EX05B** currently filed P01 `1x5XSs0QvgQdmlWOay2UNFvBJmZhD8-01`, SHA `1d3eaf771c41611900e88dbe5e72da7df522dc3bf205030a861852d968ca8465`; P02 `197YP3ln7qi5UQDJ-b5Y0u-IufSQMvscU`, SHA `9b8877dc32909bea2cac13330910f5a18ac63654c8044a1a9312330cbad1f9a8`. Both **differ** from pinned C01/C03 stills. A third `05B_C04_Reverse_Hop_TEST.png` is separately available at Drive `1zQkBgDD2ifSVqw4H1Rbe6JmFYGgGSuAp`, SHA `e0f3b0d5780e7a07fc04be67a1f8e58bf05fe420254e56cd22b87c822163cbb9`; it is the documented Grok 05B AIR keyframe, and differs from manifest C02. Manifest's older `05B_C02.png` does exist in Drive `1DBAXygCclxxyxukoj7DkgUgMLVydX70b`, SHA `df25b72000f0c982ec71ffff269198e81de092b5a9c72d112f20edcc7ee3269c`.

**Action before any next generation:** decide which **specific accepted set** belongs to the run and scissor experiments. The current source manifest is stale for EX03 and newer EX05B Grok keyframes. DO NOT silently replace or overwrite the pinned manifest; first compare chosen files and record what output used them. Use the corrected current v4 still IDs for any future EX03 trial *only after checking near/far mechanics*. Mark original obsolete sets as history, not deleted.

## What happens if we add the close-up/3/4 identity reference to known working video prompts?

**Expected upside, not a demonstrated result:** A genuine reference to current Mark's full face, 3/4/side shape and shoes may reduce age/jaw/hair/wardrobe drift and make the body scale more stable. It will **not reliably fix** mistaken limb alternation, loop closure, subtle foot movement or stepping vs jumping by itself. Some generators may ignore extra images, conflate multiple reference panels with multiple actors, animate the collage, or overweight the last pose.

**Recommended order for a *future separately authorized* controlled test:**
1. **Zero-generation preparation:** choose exact current v1.6 master, one accepted 3/4 or side identity image, one action start image, and the **same proven motion keyframes/prompt**. Use a consistent wide 16:9 final canvas; 30°–45° is a *preference only when comparably usable*, not a requirement; keep 90° if proven more reliable.
2. **First choice when supported by provider:** use dedicated **identity/reference** slot(s) for front/3/4/face and the single **exercise image as start frame**. Clearly label the identity images as unanimated appearance references, not timeline frames. The nine-pose card is an identity overview, **not** the video start frame and should not be fed into a start-frame-only slot as if one photo.
3. **Grok known working 05A/05B three-keyframe workflow:** the successful motions used three purpose-built, size-aligned single-pose images. Adding a *fourth* reference is a **new experiment** and may not be supported or may change motion. If multi-image identity conditioning cannot be cleanly separated, **first make all three action keyframes consistent with the same master using a Nano Banana *still-image edit***, maintaining pose, exact frame and subject size, then run the **unchanged proven motion prompt**. One still edit and one new motion video at a time; save old versions.
4. **Flow / Nano Banana still stage:** a targeted identity correction of an existing running or scissor pose is more controlled than recreating motion from a nine-pose collage. Attach the current master and one target pose; instruct “edit only the target pose's face/body proportions to match the master, preserving body position, clothing and camera.” If the model accepts an additional 3/4 or close-up *appearance* reference, it can be tested separately. Do not claim Flow supports any particular reference-slot combination without checking the actual UI.
5. **Controlled comparison:** A = known keyframes + known successful exact prompt, B = same model/duration/prompt with only identity-reference method changed (or same text but identity-corrected versions of those keyframes). Examine face at beginning/middle/end, relative head-to-body size, upper-arm/thigh build, wristband/CFC, feet/ground shadow, framing, leg identity and whether the movement is still recognizable. Compare both at normal speed. Use the fewest generations necessary and stop when a good usable clip exists.

**No default new video runs or paid generations are implied by this plan.**

## Prioritize next steps

1. **Document/fix source selection and manifest mismatch** for EX03 v4 and 05B Grok vs older manifest. No media generation.
2. **Keep EX01/02/04** high-res stills; don't spend time rebuilding successful poses. Source EX02 stills show the needed head+shoulder lift; verify live video separately.
3. **EX03: scrutinize v4 near/far hip overlap**; if one pose is ambiguous to a video generator after a controlled source comparison, regenerate **only the single near-leg-up pose** (identity master + actual rest/near reference), not all positions.
4. **EX05A/B: identity-anchor trial before regeneration.** Existing stills are usable enough to test conditioning. Avoid a full character repaint; if one pose remains visibly different, make a surgical still edit preserving its motion pose. Prefer the documented Grok working prompt rather than inventing new timing demands.
5. Use the existing seamless-loop post process and default exercise cards for cross-exercise transitions. Don't regenerate end-to-end 11-minute footage.

**Production principle:** Reuse winning footage, select a credible single actor, and translate goals into positive visible movement instructions. The worst current problem is not the absence of hundreds of high-res poses; it is source lineage/conditioning plus video motion mechanics.
