#!/usr/bin/env python3
"""Match the native studio grey across loops with a per-clip colour gain (no cut-out, no masks).
Owner decision 2026-12-10: keep each clip's own generated studio; only subtle grading so all clips share one grey.
Target BGR (221,223,224). Background measured as the median of the top 180 rows over ~12 frames.
Paths are the Dec 11 run; edit the list for other charts. EX04 used its re-looped frames 170-356."""
import cv2,numpy as np,subprocess,sys
target=np.array([221,223,224],np.float32)
for k in ['EX01','EX02','EX03','EX04','EX05A','EX05B']:
    cap=cv2.VideoCapture(f'/home/claude/el/{k}.mp4'); fps=cap.get(5); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    bg=np.median(np.concatenate([f[:180].reshape(-1,3) for f in fr[::max(1,len(fr)//12)]]),0).astype(np.float32)
    gain=target/bg
    lut=[np.clip(np.arange(256)*g,0,255).astype(np.uint8) for g in gain]
    seq=fr[170:357]*2 if k=='EX04' else fr
    h,w=fr[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'/home/claude/el/graded/{k}.mp4'],stdin=subprocess.PIPE)
    for f in seq:
        o=cv2.merge([cv2.LUT(c,l) for c,l in zip(cv2.split(f),lut)])
        p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait()
    print(k,len(seq),'frames',round(len(seq)/fps,1),'s','gain',np.round(gain,3),flush=True)
