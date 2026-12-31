"""Chart 2 EX04: deeper push-up. Three one-clip full push-ups, each pinned to the SAME picture at both ends, so hands and toes stay planted. No body edits, nothing reversed."""
import json,sys
from steady_join import *
import pickle
C={k:load(f'c2/EX04_{k}.mp4') for k in('rep','rep_deep','rep_hard')}
J=Join(C,(150,1100))
hull=np.zeros((H,W),np.uint8);cv2.fillPoly(hull,[np.array([(245,110),(530,110),(780,235),(1040,310),(1040,500),(570,610),(310,570),(245,480)])],1)
J.never=hull>0                                   # he covers part of the mat in every frame, so never paste the room picture there
X={}
for k,v in C.items():X[k],z=J.fill([J.fix(x) for x in v]);print(k,'skips filled',z)
# --- track the head from frame 0 with features on the head only
E0={k:(399,247) for k in C}   # near-cheek centre, first frame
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
R={k:list(zip(X[k],K[k])) for k in X}
def join(A,B,n):return [(f,A[1]*(1-(i+1)/(n+1))+B[1]*(i+1)/(n+1)) for i,f in enumerate(J.blend(A[0],B[0],n))]
S=[];jn=[];reps=[]
def add(F,sec):S.append((F,sec))
# every push-up plays forwards. Frames 0-14 and after 118 are his own breathing at the top: used only for the pauses
near=lambda c,i:min(range(max(0,i-4),i+5),key=lambda j:J.d(R[c][j][0],S[-1][0][-1][0])) if S else i
def rep(c,sec,breath_in=0,breath_out=0,lo=14,hi=118):
    i=0 if breath_in else near(c,lo)
    if S:add(join(S[-1][0][-1],R[c][i],5),.12)
    if breath_in:add(R[c][0:lo],breath_in);i=lo
    add(R[c][i:hi],sec);reps.append(sec)
    if breath_out:add(R[c][hi:],breath_out)
B,A,HD='rep_deep','rep','rep_hard'
rep(B,4.3,.4);rep(A,4.3);rep(B,4.3);rep(A,4.4);rep(B,4.5,0,1.3)
rep(A,4.5,.7);rep(B,4.6);rep(A,4.8,0,1.5)
rep(B,4.8,.9);rep(A,5.0,0,1.5)
rep(HD,5.3,.7,1.1,hi=122)
tot=sum(s for _,s in S);k=60/tot if len(sys.argv)<2 else 1;print('push-ups',len(reps),reps,'raw total',round(tot,2))
seq=[]
for F,s in S:
    n=max(1,round(s*k*60));seq+=[F[min(int((i+.5)*len(F)/n),len(F)-1)] for i in range(n)]
N=len(seq);out='c2/L4_v4.mp4'
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 60 -i - -c:v libx264 -crf 14 -g 9000 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
pr=None;st=[];bg=[];rim=(~J.never)
for i,(f,c) in enumerate(seq):
    t=i/N;y=flush(f,c,-.25+1.05*t**1.15);p.stdin.write(y.tobytes())
    if pr is not None and f is not pf:st.append((J.d(y,pr),i));bg.append((float(np.abs(y.astype(float)-pr)[rim].mean()),i))
    pr=y;pf=f
p.stdin.close();assert p.wait()==0
print("joins at",[round(sum(s for _,s in S[:i])*k,2) for i,(F,s) in enumerate(S) if s==.12])
print('seconds',N/60,'largest steps',sorted(st)[-6:],'background',max(bg))
