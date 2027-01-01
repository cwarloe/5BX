#!/usr/bin/env python3
"""Check any finished exercise loop for the faults Charles has caught by eye. python3 check_loop.py clip.mp4 x0 x1  (x0-x1 = columns the person can reach)
background_flash: biggest one-step change of the empty room (good: under 0.6). skips: source frames where he moves about twice as far as in the frames either side.
Handles 60 fps files where each source frame is held for 2 or 3 frames."""
import cv2,sys,numpy as np
def check(f,x0,x1):
    c=cv2.VideoCapture(f);fps=c.get(5);p=None;E=[]
    while 1:
        k,x=c.read()
        if not k:break
        x=cv2.resize(x,(640,360),interpolation=3).astype(np.float32)
        if p is not None:
            e=np.abs(x-p).mean(2);E.append((float(np.concatenate([e[:,:x0//2],e[:,x1//2:]],1).mean()),float(e[:,x0//2:x1//2].mean())))
        p=x
    bg,bd=np.array(E).T
    if fps>40:                                   # a held frame moves far less than its neighbours
        lm=np.array([bd[max(0,i-2):i+3].max() for i in range(len(bd))]);keep=np.where(bd>.45*lm)[0]
    else:keep=np.arange(len(bd))
    m=bd[keep];sk=[int(keep[j])+1 for j in range(1,len(m)-1) if m[j]>1.2 and m[j]>1.45*(m[j-1]+m[j+1])/2]
    return dict(clip=f,background_flash=round(float(bg.max()),2),typical=round(float(np.median(bg)),2),flash_at_s=round((int(bg.argmax())+1)/fps,2),skips=sk[:12],n_skips=len(sk))
if __name__=='__main__':print(check(sys.argv[1],int(sys.argv[2]),int(sys.argv[3])))
