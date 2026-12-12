#!/usr/bin/env python3
"""Reassemble and verify site-hosted TEST MP4 preview parts, with optional EX01 still extraction.

Usage:
 python tools/reassemble_chart1_review_media.py --verify-only
 python tools/reassemble_chart1_review_media.py --out /tmp/5bx-chart1 --extract-ex01-frames

No Drive account or prompts required. Does not change original source assets or publish final videos.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent/"photo-traveler"
MANIFEST=ROOT/"chart1_single_glass_current_TEST.json"

def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path,default=Path("/tmp/5bx-chart1-review-rebuild"))
    p.add_argument("--verify-only",action="store_true")
    p.add_argument("--extract-ex01-frames",action="store_true")
    args=p.parse_args()
    data=json.loads(MANIFEST.read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    count=0
    for ex in data["exercises"]:
        v=ex["video"]
        if not v:
            assert ex["code"]=="EX03"
            continue
        code=ex["code"]
        dest=args.out/(code+"_review_TEST.mp4")
        with dest.open("wb") as target:
            for i in range(v["parts"]):
                part=ROOT/v["chunkPath"]/(f"{i:02d}.part")
                assert part.is_file(),f"Missing site fragment: {part}"
                with part.open("rb") as src:
                    for buf in iter(lambda:src.read(1<<20),b""):target.write(buf)
        assert dest.stat().st_size==v["size"],f"{code}: size mismatch"
        assert digest(dest)==v["sha256"],f"{code}: source SHA-256 mismatch"
        print(f"PASS {code}: verified {v['parts']} fragments, {v['size']} bytes, exact source hash")
        count+=1
        if code=="EX01" and args.extract_ex01_frames:
            phases=sorted({(round(s["frameTime"],2),s["phase"]) for s in ex["slots"]})
            for seconds,phase in phases:
                target=args.out/(f"EX01_{phase}_{seconds:.2f}s.jpg")
                subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",
                    "-ss",str(seconds),"-i",str(dest),"-frames:v","1","-q:v","2",str(target)],check=True)
                print("Extracted",target.name)
        if args.verify_only:dest.unlink()
    assert count==5
    print("PASS: all five exact source MP4 files reconstructed; EX03 correctly has no qualified video.")

if __name__=="__main__":
    main()
