"""EX01 v3 (flat back). Flow down clip + touches from Gemini take 1 + Flow up clip + small lean from last night's clip b1430e5e. Forward frames only."""
import cv2,numpy as np,subprocess
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,x=c.read()
        if not k:return o
        o.append(x)
import ex1cut as O
DN,T,UP=rd('c2/v3/dn.mp4'),rd('c2/v3/t1.mp4'),rd('c2/v3/up.mp4');L=[O.F[k] for k in sorted(O.F)]
g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
R=(slice(20,710),slice(480,800))
def d(a,b):return round(float(np.abs(g(a)[R].astype(float)-g(b)[R]).mean()),2)
if __name__=='__main__':
    b=lambda A,ra,B,rb,n=4:sorted((d(A[i],B[j]),i,j) for i in ra for j in rb)[:n]
    print('dn>touch',b(DN,range(56,72,2),T,range(0,3)))
    print('touch>up',b(T,range(28,48,2),UP,range(0,8,2)))
    print('up>lean',b(UP,range(60,72,2),L,range(112,150,2)))
    print('lean out>in',b(L,range(140,162,2),L,range(180,200,2)))
    print('lean>dn',b(L,range(196,240,3),DN,range(0,6,2)))
    print('touch motion',[d(T[i],T[i-1]) for i in range(1,50)])
    print('dn motion',[d(DN[i],DN[i-1]) for i in range(1,72)]);print('up motion',[d(UP[i],UP[i-1]) for i in range(1,72)])
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gy,gx=np.mgrid[0:720,0:1280].astype(np.float32)
    def mid(A,B,t):
        if t<.03:return A
        if t>.97:return B
        f=dis.calc(g(A),g(B),None);r=dis.calc(g(B),g(A),None);A=A.astype(np.float32);B=B.astype(np.float32)
        wa=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1);wb=cv2.remap(B,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
        return (wa*(1-t)+wb*t+.5).clip(0,255).astype(np.uint8)
    S=[];V=[]                       # frames, playback speed at each
    def add(X,a,b,v):S.extend(X[a:b+1]);V.extend([v]*(b-a+1))
    def j(A,B,n,v=1.):S.extend(mid(A,B,i/(n+1)) for i in range(1,n+1));V.extend([v]*n)
    add(DN,2,68,1.35);j(DN[68],T[0],1);add(T,0,33,1.0);j(T[33],UP[2],3);add(UP,2,60,1.35);j(UP[60],L[126],6,1.1)
    add(L,126,158,1.1);j(L[158],L[184],4);add(L,184,216,1.1);j(L[216],DN[2],6)
    v=np.convolve(np.pad(V,6,mode='wrap'),np.hanning(15)[1:-1]/np.hanning(15).sum(),'valid')
    c=np.concatenate([[0],np.cumsum(1/v)]);n=int(round(c[-1]));o=[]
    for k in range(n):
        p=k*c[-1]/n;i=min(np.searchsorted(c,p,'right')-1,len(S)-1);o.append(mid(S[i],S[(i+1)%len(S)],float((p-c[i])/(c[i+1]-c[i]))))
    print(len(S),'->',n,'frames',round(n/24,2),'s')
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart c2/L1_v3.mp4'.split(),stdin=subprocess.PIPE)
    for f in o:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
    m=[d(o[i],o[i-1]) for i in range(n)];print([(i,x) for i,x in enumerate(m)])
