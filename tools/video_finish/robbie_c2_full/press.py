"""EX01 Chart 2 trial: approved Chart 1 loop + one small press at the bottom, made by replaying clean frames 54..47..54."""
from seg import *
L=loop(1);TOP=47
order=list(range(0,55))+list(range(53,TOP-1,-1))+list(range(TOP+1,55))+list(range(55,len(L)))
F=[L[k] for k in order];print(len(F),len(F)/24)
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i - -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -movflags +faststart C2_EX01_Robbie_SmallPress_TEST.mp4'.split(),stdin=subprocess.PIPE)
for _ in range(3):
    for f in F:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[300:710,540:800].astype(np.float32) for f in F]
d=[float(np.abs(g[i]-g[i-1]).mean()) for i in range(1,len(g))];print('change per frame 45-80',[round(x,1) for x in d[44:80]])
# fingertip lift: lowest skin pixel below the wrists, right hand column
for k in(47,50,54):
    h=cv2.cvtColor(L[k],cv2.COLOR_BGR2HSV)[560:670,690:750];m=((h[...,0]<14)&(h[...,1]>60)&(h[...,1]<150)&(h[...,2]>120));print(k,'mean y of hand',round(560+float(np.nonzero(m)[0].mean()),1))
s=[cv2.putText(F[i][300:710,540:800].copy(),str(i),(4,30),0,.9,(0,0,255),2) for i in range(52,72,2)]
cv2.imwrite('c2ex1/p.jpg',np.vstack([np.hstack(s[:5]),np.hstack(s[5:])]))
