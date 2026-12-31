"""Steady one finished loop: fixed background, matched colour, skipped moments filled. python3 steady.py in out x0 x1 [rough_empty_room.png]"""
import sys,cv2,numpy as np,subprocess
from steady_join import *
a,o,x0,x1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);c=cv2.VideoCapture(a);fps=c.get(5)
if fps>40:                                         # keep one copy of each held frame and how long it was held
    F=[];N=[];sm=None
    while 1:
        k,x=c.read()
        if not k:break
        y=cv2.resize(x,(320,180),interpolation=3).astype(np.float32)[:,x0//4:x1//4]
        if sm is not None and np.abs(y-sm).mean()<.42 and N[-1]<3:N[-1]+=1
        else:F.append(x);N.append(1);sm=y
else:F=load(a);N=[1]*len(F)
print(a,len(F),'source frames',fps,'fps')
J=Join({'x':F},(x0,x1),cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None);cv2.imwrite(o[:-4]+'_plate.jpg',J.plate.clip(0,255).astype(np.uint8))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r {fps} -i - -c:v libx264 -preset veryfast -crf 14 -g 9000 -sc_threshold 0 -pix_fmt yuv420p -video_track_timescale 15360 {o}'.split(),stdin=subprocess.PIPE)
if fps>40:
    for x,n in zip(F,N):
        b=J.fix(x).tobytes()
        for _ in range(n):p.stdin.write(b)
else:
    G,k=J.fill([J.fix(x) for x in F]);print('filled',k)
    for x in G:p.stdin.write(x.tobytes())
p.stdin.close();p.wait()
