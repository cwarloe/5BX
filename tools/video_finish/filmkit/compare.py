#!/usr/bin/env python3
"""Compare two finished videos picture by picture and sample by sample. python3 compare.py a.mp4 b.mp4"""
import subprocess, sys


def hashes(f, kind):
    """One checksum per decoded picture, or one per block of sound (the sound is compared as 16-bit)."""
    a = ['-map', '0:v', '-f', 'framemd5', '-'] if kind == 'picture' else ['-map', '0:a', '-c:a', 'pcm_s16le', '-f', 'framemd5', '-']
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f] + a, stdout=subprocess.PIPE, text=True)
    o = [l.split(',')[-1].strip() for l in p.stdout if l[0] != '#']
    if p.wait(): raise SystemExit(f'STOPPED: cannot read {f}')
    return o


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    bad = 0
    for kind in ('picture', 'sound'):
        a, b = hashes(sys.argv[1], kind), hashes(sys.argv[2], kind); d = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
        print(f'{kind}: {len(a)} and {len(b)} blocks, {len(d)} different' + (f', first at {d[0]}, last at {d[-1]}' if d else '')); bad += len(d) + abs(len(a) - len(b))
    sys.exit(1 if bad else 0)
