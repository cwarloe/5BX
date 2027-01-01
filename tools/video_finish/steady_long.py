"""Same as steady.py for long 60 fps files: reads and writes as a stream. python3 steady_long.py in out x0 x1 rough.png [shared.npz: reuse one empty-room picture across files that play back to back]"""
import sys,cv2,numpy as np,subprocess
from steady_join import *
a,o,x0,x1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);c=cv2.VideoCapture(a);n=int(c.get(7));P=[]
for i in np.linspace(0,n-1,44).astype(int):c.set(1,int(i));P.append(c.read()[1])
import os
SH=sys.argv[6] if len(sys.argv)>6 else None
J=Join({'x':[p for p in P for _ in range(4)]},(x0,x1),cv2.imread(sys.argv[5]))
if SH and os.path.exists(SH):q=np.load(SH);J.plate,J.never=q['p'],q['n']
elif SH:np.savez(SH,p=J.plate,n=J.never)
cv2.imwrite(o[:-4]+'_plate.jpg',J.plate.clip(0,255).astype(np.uint8))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -preset veryfast -crf 13 -g 9000 -sc_threshold 0 -pix_fmt yuv420p -video_track_timescale 15360 {o}'.split(),stdin=subprocess.PIPE)
c=cv2.VideoCapture(a);sm=None;b=None;h=0;u=0
while 1:
    k,x=c.read()
    if not k:break
    y=cv2.resize(x,(320,180),interpolation=3).astype(np.float32)[:,x0//4:x1//4]
    if sm is not None and np.abs(y-sm).mean()<.42 and h<3:h+=1
    else:b=J.fix(x).tobytes();sm=y;h=1;u+=1
    p.stdin.write(b)
p.stdin.close();p.wait();print('done',u,'unique of',n)
