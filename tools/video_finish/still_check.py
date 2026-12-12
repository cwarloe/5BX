#!/usr/bin/env python3
"""Check that an upscaled or cleaned-up still did not change the pose, body or framing.

Use when a frame pulled from a clip has been sharpened or upscaled (e.g. an image model
"same photo, sharper detail, change nothing" pass at 2K) before it is used as a bridge
endpoint or a hub frame. The derived still is resized to the original's size and compared.

Checks
  outline IoU      person silhouette overlap      PASS >= 0.95
  height / floor   head-to-floor height, floor y  PASS within 1.5 % / 1.5 % of frame height
  centre x         horizontal position            PASS within 1.5 % of frame width
  shoes / tank     blue-shoe and tank pixel boxes PASS centre within 2 % of frame height
  build            limb widths at thigh/calf rows PASS within 8 %
Side-specific details (wristband on the right wrist, CFC on the wearer's left leg) and body hair
cannot be measured reliably here: look at them at 100 % before accepting.

Example
  still_check.py frame_0052.png frame_0052_2k.png --sheet check.png
Exit code 0 = PASS, 1 = FAIL.
"""
import argparse
import sys
import cv2
import numpy as np


def person_mask(img, thresh=30):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bg = np.median(np.concatenate([g[:30, :30].ravel(), g[:30, -30:].ravel()]))
    m = (g < bg - thresh).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))


def box(mask):
    ys, xs = np.where(mask > 0)
    if len(ys) == 0:
        return None
    return xs.min(), ys.min(), xs.max(), ys.max()


def colour_centre(img, lo, hi):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, lo, hi)
    ys, xs = np.where(m > 0)
    if len(ys) < 50:
        return None
    return xs.mean(), ys.mean()


def limb_widths(img, mask, top, bot):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    skin = (hsv[..., 0] < 25) & (hsv[..., 1] > 40) & (hsv[..., 2] > 90) & (mask > 0)
    H = bot - top
    out = []
    for fr in (0.64, 0.70, 0.83):
        r = np.where(skin[int(top + fr * H)])[0]
        runs = [len(x) for x in np.split(r, np.where(np.diff(r) > 3)[0] + 1) if len(x) > 6] if len(r) else []
        out.append(np.median(runs) / H if runs else np.nan)
    return np.array(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("original")
    p.add_argument("derived")
    p.add_argument("--sheet", help="write original | derived | difference to this PNG")
    a = p.parse_args()

    o = cv2.imread(a.original)
    d0 = cv2.imread(a.derived)
    if o is None or d0 is None:
        sys.exit("could not read one of the images")
    d = cv2.resize(d0, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_AREA)
    h, w = o.shape[:2]
    mo, md = person_mask(o), person_mask(d)
    iou = (mo & md).sum() / max((mo | md).sum(), 1)
    bo, bd = box(mo), box(md)
    if bo is None or bd is None:
        sys.exit("no person found")
    ho, hd = bo[3] - bo[1], bd[3] - bd[1]
    checks = []
    checks.append(("outline IoU", iou, iou >= 0.95))
    checks.append(("height change % of frame", 100 * abs(ho - hd) / h, abs(ho - hd) / h <= 0.015))
    checks.append(("floor change % of frame", 100 * abs(bo[3] - bd[3]) / h, abs(bo[3] - bd[3]) / h <= 0.015))
    cxo, cxd = (bo[0] + bo[2]) / 2, (bd[0] + bd[2]) / 2
    checks.append(("centre x change % of width", 100 * abs(cxo - cxd) / w, abs(cxo - cxd) / w <= 0.015))
    for name, lo, hi in (("shoes", (95, 90, 40), (130, 255, 230)), ("tank", (95, 120, 120), (115, 255, 255))):
        co, cd = colour_centre(o, lo, hi), colour_centre(d, lo, hi)
        if co and cd:
            dist = np.hypot(co[0] - cd[0], co[1] - cd[1]) / h
            checks.append((f"{name} centre shift % of height", 100 * dist, dist <= 0.02))
    wo, wd = limb_widths(o, mo, bo[1], bo[3]), limb_widths(d, md, bd[1], bd[3])
    ok = ~np.isnan(wo) & ~np.isnan(wd)
    if ok.any():
        rel = np.abs(wd[ok] - wo[ok]) / wo[ok]
        checks.append(("build change (max limb width) %", 100 * rel.max(), rel.max() <= 0.08))

    passed = all(c[2] for c in checks)
    for name, val, good in checks:
        print(f"{'PASS' if good else 'FAIL'}  {name}: {val:.3f}")
    print(f"derived size {d0.shape[1]}x{d0.shape[0]} vs original {w}x{h}")
    print("RESULT:", "PASS" if passed else "FAIL", "(also check wristband side, CFC side and body hair at 100 %)")
    if a.sheet:
        diff = cv2.applyColorMap(cv2.absdiff(cv2.cvtColor(o, cv2.COLOR_BGR2GRAY), cv2.cvtColor(d, cv2.COLOR_BGR2GRAY)), cv2.COLORMAP_INFERNO)
        cv2.imwrite(a.sheet, np.hstack([o, d, diff]))
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
