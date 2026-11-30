# Chart 1: preview any selected pose sequence in 480p

`preview_chart1_flipbook.py` makes a **TEST-only still-frame flipbook** from an explicitly ordered sequence of individual PNGs. It uses Pillow and FFmpeg locally. **It does not generate AI motion, interpolate limbs, or establish video-form approval.** The purpose is to catch mistaken pose order, identity/scale drift, missing reverse phases and wrong physical legs *before* native high-resolution promotion or Flow/Grok video spend.

The new mode supports mixed-source selection across several cards. Repeat the **exact same image file** for a genuinely identical rest/return pose, such as C01/C05. **Do not automatically repeat directional motion phases:** a scissor's C02 far-to-near hop and C04 near-to-far hop need their own selected transition when their leg/arm motion differs. The earlier E TEST sequence reused one center-hop still; that remains a historical review option, not a rule. Keep the original source images and each source's SHA-256 in the CSV output. See the [two-card opposite-first limb harvest](../AGENTS.md#two-card-opposite-first-limb-harvest-charles-2026-11-29) for anatomy and high-resolution gates.

## 1. Plain command-line image list

```bash
python3 tools/preview_chart1_flipbook.py \
  --frame /path/to/C01_far_lead.png \
  --frame /path/to/C02_hop_far_to_near.png \
  --frame /path/to/C03_near_lead.png \
  --frame /path/to/C04_hop_near_to_far.png \
  --frame /path/to/C01_far_lead.png \
  --label 'EX05B / SCISSOR HOPS / TEST' \
  --hold-seconds 0.3 --cycles 3 --height 480 \
  --output /path/to/EX05B_selected_480p_TEST.mp4
```

The order is exactly the order of `--frame` options. Use the same path again where the same pose should recur. No duplicate generation is required.

## 2. JSON recipe with per-pose timing (recommended)

Save a recipe such as `selection.json` beside the **actual** candidate stills. Paths in the JSON are relative to that recipe, so the group can be transferred as a unit.

```json
{
  "title": "EX05B / SCISSOR HOPS / TEST",
  "cycles": 3,
  "hold_seconds": 0.30,
  "poses": [
    {"id": "C01", "image": "far_lead.png", "note": "Start: far foot leads", "hold_seconds": 0.45},
    {"id": "C02", "image": "hop_far_to_near.png", "note": "Low directional hop: far lead to near lead", "hold_seconds": 0.22},
    {"id": "C03", "image": "near_lead.png", "note": "Opposite physical lead", "hold_seconds": 0.45},
    {"id": "C04", "image": "hop_near_to_far.png", "note": "Low directional hop: near lead back to far lead", "hold_seconds": 0.22},
    {"id": "C05", "image": "far_lead.png", "note": "Return to start", "hold_seconds": 0.45}
  ]
}
```

```bash
python3 tools/preview_chart1_flipbook.py \
  --sequence-file /path/to/selection.json \
  --height 480 \
  --output /path/to/EX05B_selected_480p_TEST.mp4
```

`--cycles`, `--hold-seconds`, or `--height` can override recipe defaults. Each source path is validated as an existing PNG. The script writes an MP4 plus a neighboring `.csv` containing chronological slot number, elapsed time, pose ID, resolved source path and **SHA-256 of that exact PNG**. Genuinely repeated poses have the same source hash; distinct directional transitions normally do not. The printed duration is the selected still hold time, not an exercise pacing recommendation. For the actual video, the model must render the movement *between* keyframes.

**Before accepting the preview:** check the exact sequence slots against [`MARK_V16_CHART1_MOTION_INVENTORY.md`](../photo-traveler/MARK_V16_CHART1_MOTION_INVENTORY.md), the current Mark v1.6 identity and the source QA ledger. Mark the flipbook TEST, keep it separate from generated exercise video, and update the traveler/storyboard only with its proper source/status.

For **EX03 prone alternating-leg raise**, the reference still may use a deliberately **exaggerated, clearly visible leg lift** so the motion generator sees the raised shoe. This is a conditioning cue, **not** the safe final exercise height; the final video must return to a natural controlled lift without hip/lumbar hyperextension. Verify the actual near/far leg anatomically even when the raised shoe is obvious. See the [production rule](../AGENTS.md#two-card-opposite-first-limb-harvest-charles-2026-11-29).

## Legacy card layout compatibility

The previous command paths still work: `--exercise EX01 --card four_panel.png --output test.mp4`, as well as `--exercise EX05B --scissor six_panel.png --intermediate three_panel.png --output test.mp4` and `--exercise EX05_ALL` with its other legacy source flags. The legacy parser assumes fixed grid layouts; use the new JSON/`--frame` mode for **five-slot cards or individual mixed-source PNGs**.

## Test

```bash
python3 -m unittest discover -s tools/tests -p 'test_preview_chart1_flipbook.py'
```
