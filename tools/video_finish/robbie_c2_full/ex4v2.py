"""Chart 2 EX04: deeper push-up. Clean pair = Flow 'down' played forward then backward (the 'up' clip lifts a hand, not used); tired pair = Flow up_tired / down_tired.
60 s, 11 push-ups, slowing. Face flush grows with time (colour only, cheeks tracked)."""
import json,sys
from steady_join import *
C={k:load(f'c2/EX04_{k}.mp4') for k in('down','down_tired','up_tired')}
J=Join(C,(150,1100))
hull=np.zeros((H,W),np.uint8);cv2.fillPoly(hull,[np.array([(245,110),(530,110),(780,235),(1040,310),(1040,500),(570,610),(310,570),(245,480)])],1)
J.never=hull>0                                   # he covers part of the mat in every frame, so never paste the room picture there
X={}
for k,v in C.items():X[k],z=J.fill([J.fix(x) for x in v]);print(k,'skips filled',z)
# --- track the head from frame 0 with features on the head only
E0={'down':(399,247),'down_tired':(399,247),'up_tired':(343,474)}   # near-cheek centre, first frame
def track(F,c):
    P=[np.array(c,float)];p=np.array(c,float)
    for a,b in zip(F,F[1:]):
        m=np.zeros((H,W),np.uint8);cv2.circle(m,(int(p[0]),int(p[1])-8),42,255,-1)
        q=cv2.goodFeaturesToTrack(g(a),80,.01,4,mask=m);n,s,_=cv2.calcOpticalFlowPyrLK(g(a),g(b),q,None,winSize=(21,21),maxLevel=3)
        p=p+np.median((n-q)[s[:,0]==1].reshape(-1,2),0);P.append(p.copy())
    return P
K={k:track(X[k],E0[k]) for k in X}
if len(sys.argv)>1:
    r=[]
    for k in X:
        for i in np.linspace(0,len(X[k])-1,6).astype(int):
            x=X[k][i].copy();cx,cy=K[k][i].astype(int);cv2.ellipse(x,(cx,cy),(34,26),0,0,360,(0,255,0),1);y0=max(0,cy-110);r.append(cv2.resize(x[y0:y0+220,max(0,cx-110):cx+110],(330,330)))
    cv2.imwrite('ideas/track.jpg',np.vstack([np.hstack(r[i:i+6]) for i in(0,6,12)]));sys.exit()
def flush(x,c,s):
    if abs(s)<.02:return x
    cx,cy=c;x0,y0=int(cx)-75,int(cy)-70;r=x[y0:y0+140,x0:x0+150];lab=cv2.cvtColor(r.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    yy,xx=np.mgrid[y0:y0+140,x0:x0+150];w=np.exp(-(((xx-cx)/36)**2+((yy-cy)/28)**2)**1.5)
    L,a,b=cv2.split(lab);skin=((L>38)&(a>5)&(a<34)&(b>6)&(b<36)).astype(np.float32);w=(w*cv2.GaussianBlur(skin,(0,0),2.2)).astype(np.float32)*s
    lab[...,1]+=8*w;lab[...,0]-=2.2*w;lab[...,2]+=1.2*w
    o=x.copy();o[y0:y0+140,x0:x0+150]=(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255+.5).clip(0,255).astype(np.uint8);return o
D=[(f,p) for f,p in zip(X['down'],K['down'])];DT=list(zip(X['down_tired'],K['down_tired']));UT=list(zip(X['up_tired'],K['up_tired']))
def join(A,B,n):return [(f,A[1]*(1-(i+1)/(n+1))+B[1]*(i+1)/(n+1)) for i,f in enumerate(J.blend(A[0],B[0],n))]
S=[];jn=[];reps=[]
def add(F,sec):S.append((F,sec))
clean=lambda s:(add(D,s*.5),add(D[::-1][1:],s*.5))
for s in(4.5,)*5+(5.0,):reps.append(s);clean(s)
def mix(a,sa,sb):
    prev=S[-1][0][-1];
    if a is DT:add(join(prev,a[1],6),.15);a=a[1:]
    add(a,sa);add(join(a[-1],UT[1],6),.15);add(UT[1:],sb);reps.append(round(sa+sb+.3,1))
mix(D,2.45,3.0);mix(DT,2.85,2.95);mix(DT,3.0,3.1);mix(DT,3.3,3.3);mix(DT,3.7,3.7)
tot=sum(s for _,s in S);k=60/tot;print('push-ups',len(reps),reps,'raw total',round(tot,2))
seq=[]
for F,s in S:
    n=max(1,round(s*k*60));seq+=[F[min(int((i+.5)*len(F)/n),len(F)-1)] for i in range(n)]
N=len(seq);out='c2/L4_v2.mp4'
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 60 -i - -c:v libx264 -crf 14 -g 9000 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
pr=None;st=[];bg=[];rim=(~J.never)
for i,(f,c) in enumerate(seq):
    t=i/N;y=flush(f,c,-.25+1.0*t**1.3);p.stdin.write(y.tobytes())
    if pr is not None and f is not pf:st.append((J.d(y,pr),i));bg.append((float(np.abs(y.astype(float)-pr)[rim].mean()),i))
    pr=y;pf=f
p.stdin.close();assert p.wait()==0
print("joins at",[round(sum(s for _,s in S[:i])*k,2) for i,(F,s) in enumerate(S) if s==.15])
print('seconds',N/60,'largest steps',sorted(st)[-6:],'background',max(bg))
