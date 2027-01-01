import cv2,numpy as np,subprocess
from slim import maps,ap
M=maps(1.45);c=cv2.VideoCapture('c2/L2.mp4');fps=c.get(5);print('L2 fps',fps,c.get(7))
def w(f,W,H):return subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart {f}'.split(),stdin=subprocess.PIPE)
p=w('c2/L2_slim.mp4',1280,720);q=w('c2/_cmp.mp4',1280,1440);n=0
while 1:
    k,x=c.read()
    if not k:break
    y=ap(x,M);p.stdin.write(y.tobytes())
    z=np.vstack([x,y]);
    for i,t in enumerate(('BEFORE','SLIMMER LEGS')):cv2.putText(z,t,(24,720*i+50),0,1.2,(0,0,0),6);cv2.putText(z,t,(24,720*i+50),0,1.2,(255,255,255),2)
    q.stdin.write(z.tobytes());n+=1
for r in(p,q):r.stdin.close();r.wait()
