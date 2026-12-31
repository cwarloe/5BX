"""EX01 v4. Every standing frame comes from Flow clips pinned to the same pictures; the top is one pinned lean-back picture, never a join between different clips.
dn2 = lean-back > floor, dn = arms-up > floor (flatter back), t1 = touches (Gemini), up2 = floor > lean-back."""
import cv2,numpy as np,subprocess,sys
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,x=c.read()
        if not k:return o
        o.append(x)
D2,DN,T,UP=[rd(f'c2/v3/{k}.mp4') for k in('dn2','dn','t1','up2')]
g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
R=(slice(20,710),slice(480,860))
def d(a,b):return round(float(np.abs(g(a)[R].astype(float)-g(b)[R]).mean()),2)
if __name__=='__main__' and len(sys.argv)<2:
    print(sorted((d(D2[i],DN[j]),i,j) for i in range(8,50) for j in range(2,45))[:12])
    print('lean wrap',d(UP[95],D2[0]),'touch>up',sorted((d(T[i],UP[j]),i,j) for i in range(28,46,2) for j in range(0,8,2))[:3])
    m=min((d(D2[i],DN[j]),i,j) for i in range(8,50) for j in range(2,45));a,b=D2[m[1]],DN[m[2]]
    cv2.imwrite('jn.jpg',np.hstack([x[10:700,500:860] for x in(a,b,cv2.absdiff(a,b)*3)]))
def build(out,D2=D2):
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gy,gx=np.mgrid[0:720,0:1280].astype(np.float32)
    def mid(A,B,t):
        if t<.03:return A
        if t>.97:return B
        f=dis.calc(g(A),g(B),None);r=dis.calc(g(B),g(A),None);A=A.astype(np.float32);B=B.astype(np.float32)
        wa=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1);wb=cv2.remap(B,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
        return (wa*(1-t)+wb*t+.5).clip(0,255).astype(np.uint8)
    S=[];V=[]
    def add(X,a,b,v0,v1=None):S.extend(X[a:b+1]);V.extend(np.linspace(v0,v1 or v0,b-a+1))
    def j(A,B,n):S.extend(mid(A,B,i/(n+1)) for i in range(1,n+1));V.extend([1.]*n)
    add(D2,1,12,1.0,1.3);add(D2,13,48,1.35);add(D2,49,56,1.4,2.1);add(D2,57,82,2.1);add(D2,83,92,2.0,1.2)
    j(D2[92],T[0],1);add(T,0,31,1.05);j(T[31],UP[3],2);add(UP,3,60,1.35);add(UP,61,95,1.4,1.0);j(UP[95],D2[1],2)
    # 60 fps timeline, real frames only (no blending of moving hands); each frame is simply held for its share of time
    w=np.hanning(13)[1:-1];v=np.convolve(np.pad(V,5,mode='wrap'),w/w.sum(),'valid')
    c=np.concatenate([[0],np.cumsum(60/24/v)]);n=int(round(c[-1]));o=[S[min(np.searchsorted(c,(k+.5)*c[-1]/n,'right')-1,len(S)-1)] for k in range(n)]
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
    for f in o:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait();print(out,n,'frames',round(n/60,2),'s, reps in 2 min',round(120*60/n,1))
if __name__=='__main__' and len(sys.argv)>1:build(sys.argv[1])
