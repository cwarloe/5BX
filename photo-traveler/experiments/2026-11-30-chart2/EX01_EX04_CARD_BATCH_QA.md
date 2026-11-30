# Chart 2 EX01–EX04 — Mark v1.6 low-res card batch / provenance / test QA

Date 2026-11-30; branch `feat/chart2-mark-v16-test-kickoff`, reviewed preflight HEAD `0bf878d3a19e66401f80deecf3c287407ffd6ec4`.

**Disposition: FOUR NEW COMPLETE LOW-RES TEST CONTACT SHEETS and four 480p silent hard-cut still diagnostics. Not `READY_FOR_REVIEW`, not a set of high-resolution exercise stills, not a movement video, no independent QA certification and not approved for publication.** The existing EX05B card B remains separate and also provisional. All assets are stored in the existing owner-private [Chart 2 experiment Drive folder](https://drive.google.com/drive/folders/1UiXklO2z1b9deSm6AWVTN3i8L-KipSbG); no sharing or privacy changes were made.

## Source and preflight

Identity master: Mark v1.6 (`1yN0G7CvGrnbW_dUBRT9pZR6VDERkRKa8`), SHA-256 `1e07bdbe918164345e126775a1cb813bd764bf423c5a5f8bcad8ca5c6e7c8bbe`. Every card attached actual master PNG bytes and the required per-exercise current white image source, never a historical v1.5/v2 card. All four preflight receipts returned `PASS`, with exact reviewed commit, current committed Chart 1 and Chart 2 manifests, matching source hashes and full motion slots. `PASS` is permission to make a *low-res card only*, never a form/motion QA verdict. Actual provider `OpenAI built-in imagegen`, model `built-in imagegen`; prompt text is preserved verbatim in the four `*_card_A_plan.json` files; corresponding `*_preflight_receipt.json` files retain prompt hashes and source IDs.

| Exercise | Required additional physical image source | Exact source SHA-256 | Preflight prompt SHA-256 |
| --- | --- | --- | --- |
| EX01 toe press | `02_three_quarter_45deg.png` + [current Chart 1 overhead T01](https://drive.google.com/file/d/1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH/view) | `813ce5d9ee2820a176802e975dafb866be6fe083efa54f398089b9365cd7911e` and pinned T01 `69310d6ccdbd2c7d144751789886cb0c79140aecc80b97383fc532222bfbaecc` | `c3d372b34421952a36bade936ca60bcf9f84e14d1cfbe1f0c03ce04a53f72554` |
| EX02 full sit-up | `06_partial_situp_start.png` (identity/floor only; Chart 2 requires *full* sit-up) | `790afb759efed4376e1d6f62eb0cb00620651b56c5b7735a1b53c784bc4d9cfa` | `5d7c7f8ba4a9fee60dcae2a063999a22850669bd64c9939f5511e6bb455c3635` |
| EX03 two-leg back extension | `07_prone_back_extension_start.png` | `215405ea3084cbc6f6a6aa8210f740e6054b0e16487d6a1d846fafcbf070f7c1` | `d3cb037afe9787981680cd4295b49d2933de922a3bb1ab18fd8b35d739e019f2` |
| EX04 standard push-up | `09_modified_knee_pushup_start.png` (identity/floor only; Chart 2 uses *toes*, not knees) | `2d735b9d6fd1d261b1b7c838d99a99fc62ca60d07f9cce7e6f30c642c1dd9b93` | `b9b12497bea6de1d6372fd33b763957fbd9b9ec313afce3cab9ba066dd4d2b73` |

## Created artifacts: exact bytes and private links

| Exercise | Selection contact sheet (PNG, SHA-256) | 480p silent diagnostic (H.264 MP4, SHA-256) |
| --- | --- | --- |
| EX01 | [Card A](https://drive.google.com/file/d/1TyjldITPV5RlFFcEFTt2ULcp_3wLW3gV/view), `4b7cfae0fac2f3e27421e17c3d47f5770786f544827ed8278eabdd2f834cd819` | [4.50-second still-cut](https://drive.google.com/file/d/13G6s_KtMwR5xzVcTlo0OEK7w4MyPIUpM/view), `6cf861a0078c52b13607fc9c39e7770dcf9010c12054c8323bdc4d8a26cc18ae` |
| EX02 | [Card A](https://drive.google.com/file/d/1cxQSqayu4hMqqThmdpRdHoFBKEAK3T3V/view), `3ac776f97ca8a2101206d0084eee87a7f9285024bc3dae0a0cad5138ba2ad0a0` | [3.75-second still-cut](https://drive.google.com/file/d/11YkRrHqoIuC1PnwypRXQeKHM_Ac4gK3R/view), `36e014ee5deca2426aaf20ec4f2b5b739800c6a298166cdce1c8fd3a6f3fe405` |
| EX03 | [Card A](https://drive.google.com/file/d/11SUuzSNx6_188A9VGnyM3Q4uceVPyNaQ/view), `02be7ccf4f7a52184497eb0bea8444d19b6b0a3ba4316b42e6af808ea2b9f3ad` | [3.75-second still-cut](https://drive.google.com/file/d/1Gu4-seA52e5w_-jRRbd7Fyj5wXY9XCDL/view), `5cca147f08739fa2ff041baaa13d7f9c7c08bed221c7738140f52400ac8f0566` |
| EX04 | [Card A](https://drive.google.com/file/d/1QezRaXP0LTLBQkWwJmGYRSHiF4W_b8lt/view), `c19ae0b9c1bdf428bf919d4aa757d77cd0cb3fbd768720756c5414dced23db72` | [3.75-second still-cut](https://drive.google.com/file/d/1-qc4TT5fEpdxVxahtXnBD8dLbg02oE7B/view), `baa1609175f1e4d3809aef9de045230bbf1152a9f8fa4d2b01fb5deaf9ba19f1` |

Every MP4 was rendered locally with `tools/chart2-still-flipbook.js` from the PNG's known rectangular cells, 854x480, 12 fps, `libx264`, no audio stream, fully decodable with `ffmpeg -v error -i ... -f null -`; `ffprobe` verified `h264|video|854|480` and the listed durations. Each final return clip deliberately **repeats the exact opening cell pixels**; the separately generated last still panel is never relied upon to prove a loop. An MP4 file here is **a slideshow**, not exercise motion; do not circulate as final video.

## Manual visual card/still-cut QA (one workflow agent; not independent)

| Check | Observation / material remaining risk | Result |
| --- | --- | --- |
| EX01 T01–T06 | Six complete, separated white cells; planted astride feet; clear deeper center press T03; T04 raised again, T05 modest rear stretch; exact T01 used for T06 seam. Shoulder/deltoid outlines and upper arms appear ordinary in all raised-arm cells, with no obvious growth relative to start. Inward camera angle and arm muscle silhouette should still be independently compared against the approved v1.6 master at native crop resolution. | **Low-res card test selected**, not signed off |
| EX02 S01–S05 | Real full sit-up to vertical S03 (not Chart 1 shoulder curl), head and shoes visible, hands remain off floor when rising; S05 exact S01 reuse. Both heels appear down but rear/far heel and the exact ~6-inch foot spacing cannot be resolved conclusively from the almost lateral pose, particularly near S03. | **Low-res card test selected**, with angle/foot-spacing caveat |
| EX03 B01–B05 | B03 visibly raises head/shoulders and two distinct blue shoes off floor; hips remain plausibly supported, hands retained beneath thighs, no extreme backbend; B05 exact B01 reuse. Legs overlap strongly in side view even though two footwear tips are visible, so independently verify anatomical distinction at high-res source harvest. | **Low-res card test selected**, with leg-separation caveat |
| EX04 U01–U05 | All five cells show palms/toes, both knees clear; elbows bend through bottom/mid/top, full head and shoes, straight high plank; U05 exact U01 reuse. Upper arms are modest without overt bodybuilder deltoid growth, but far elbow/shoulder silhouette must be cross-checked independently. | **Low-res card test selected**, not signed off |

**Identity/body-drift policy from Charles:** Each v1.6 raised-arm pose must preserve the ordinary middle-schooler's soft narrow deltoids, shoulder breadth and upper-arm circumference. Muscularized arms, broader shoulders or adult-athletic torso are reject reasons regardless of the attractiveness of the image. The EX01 prompt explicitly enforces this; EX05B has the same mandatory check. An independent second-person/image QA pass remains to be done before any native high-resolution candidate is authorized.

## Gate conclusion

The four **complete exercise pose-selection card outputs** requested for Chart 2 now exist alongside the prior EX05B preference. Their source hashes, prompts, preflight receipts and private links are reproducible. No owner approval was inferred. Chart 2 native high-resolution still, animation/video, independent motion/form QA, `READY_FOR_REVIEW`, DONE, publishing, access changes or credit spending were **not** authorized by these tests. Next: independent shoulder/identity and exercise-form comparison on crop candidates; then separately decide whether to open the currently disabled native still gate. Do not treat still cuts as two-way real motion.
