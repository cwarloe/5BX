# EX05B four numbered-choice hop comparisons — 2026-11-28

**TEST ONLY, v1.x.** These are 480p still-frame flipbooks. No generated motion or paid Flow/Grok video credits. Charles has not approved a scissor sequence.

## Watch

- [Combined 22-second comparison with two-second cards](https://drive.google.com/file/d/1ykIbSYIdDUVBUG7YQRF6t9lvk9p7mg0H/view)
- [Four-sequence three-panel contact sheet](https://drive.google.com/file/d/1vgKtzUwLJBsVXPCQboVwUieA6jdcJtKk/view)
- [All 35 numbered candidate poses](https://drive.google.com/file/d/1JuK8L-Mf029su86wehD3Ebe22rQiPDUZ/view)

| Option | Frame order | Owner comparison intent | Video |
| --- | --- | --- | --- |
| A | 12 → 11 → 24 | Longer hop | [A](https://drive.google.com/file/d/1nTVYfbrMms_REBJ5HdVcoT1yFmjLENbt/view) |
| B | 28 → 11 → 26 | Shorter hop | [B](https://drive.google.com/file/d/1P8MjiRTtfnh3ChTnTKmy8XMglYk9A7wJ/view) |
| C | 12 → 05 → 24 | Longer hop, alternate midair still | [C](https://drive.google.com/file/d/1rYTQyrd3veJvMj61EhiwJ0oPOuSj_nh7/view) |
| D | 28 → 05 → 26 | Shorter hop, alternate midair still | [D](https://drive.google.com/file/d/1a83conzDejy-B4C7vBC9qYXDxDA6Bw3h/view) |

## Method

The input is the numbered 5418×6858 PNG review sheet, Drive ID `1JuK8L-Mf029su86wehD3Ebe22rQiPDUZ`. Download it as `ex05_all_review_sheet.png` next to `tools/preview_ex05b_numbered_options.py`. Run `python tools/preview_ex05b_numbered_options.py`. Needs Pillow, numpy and ffmpeg. The script crops selected numbered tiles, equalizes actor size, uses exactly the requested frame order with 8-frame holds at 24 fps, repeats four times, and inserts a two-second break card between options. No AI in-between motion is claimed. Save comparison outputs and proof contact sheet. The source review sheet contains derived review pixels, not each native-resolution original; outputs are only 480p tests.

## Decision gate

Inspect arm rhythm, apparent leg ordering, foot separation, feet meeting the floor and head/actor size. **Far/near leg reversal remains unverified.** A static flipbook can show whether a sequence is promising, but it cannot prove a generated video will interpolate correctly. The user will choose an option or individual image numbers. Do not promote to final without that choice and downstream QA. Keep old track scenes excluded.

Current GitHub source checked before the test: `c42042f03c741aff4f8b24de2978036b988ca32d`; project docs and Drive traveler checked on 2026-11-28.
