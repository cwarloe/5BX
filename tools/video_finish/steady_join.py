#!/usr/bin/env python3
"""Join separate AI clips of one person, shot with a locked camera, so the joins do not show. Works for any character or exercise.
What it does: (1) builds one empty-room picture from the clips themselves, (2) matches every frame's colour to it and shows that one
background throughout, (3) blends joins only between near-identical poses, (4) changes speed by holding real frames on a 60 fps timeline,
never by blending moving hands, (5) fills the moments where the AI clip skips time, (6) reports numbers and FAILS if a join is visible.
Needs: same camera position in every clip (checked), and pinned start/end pictures so the person matches (checked by pose difference)."""
import cv2,numpy as np,subprocess
H,W=720,1280
gy,gx=np.mgrid[0:H,0:W].astype(np.float32);_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
def load(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,x=c.read()
        if not k:return o
        o.append(x if x.shape[:2]==(H,W) else cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA))
def low(x,s=48):                      # wide blur, done small for speed
    y=cv2.GaussianBlur(cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),s/8);return cv2.resize(y,(W,H),interpolation=cv2.INTER_LINEAR)
class Join:
    def __init__(s,clips,zone,rough=None):
        """clips: {name:[frames]}; zone: (x0,x1) columns the person can ever reach; rough: optional approximate empty-room picture"""
        s.c=clips;s.x0,s.x1=zone;s.out=np.ones((H,W),bool);s.out[:,s.x0:s.x1]=False
        pool=[X[i] for X in clips.values() for i in range(0,len(X),max(4,len(X)*len(clips)//60))]
        med=np.median(np.stack(pool),0).astype(np.float32);r=med if rough is None else rough.astype(np.float32)
        r=s.tone(r,med,s.out);A=np.stack([s.tone(x.astype(np.float32),med,s.out) for x in pool])
        M=np.stack([cv2.dilate(s._mask(a,r,9),np.ones((15,15)))>0 for a in A]);A[M]=np.nan
        import warnings;warnings.simplefilter('ignore');p=np.nanmedian(A,0);s.never=np.isnan(p[...,0]);p[s.never]=r[s.never];s.plate=p.astype(np.float32)
    def tone(s,x,ref,known):          # smooth colour field so x matches ref, measured only where the room is visible
        w=known.astype(np.float32);return x+low((ref-x)*w[...,None])/(low(w)[...,None]+2e-3)
    def _mask(s,x,p,th):
        d=cv2.GaussianBlur(np.abs(x-p).max(2),(0,0),1.8);m=(d>th).astype(np.uint8);m[:,:s.x0]=0;m[:,s.x1:]=0
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));n,l,st,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
        for i in range(1,n):
            if st[i,4]>500:k[l==i]=1
        return k
    def fix(s,x):
        x=x.astype(np.float32);x=s.tone(x,s.plate,s.out);m=s._mask(x,s.plate,10)|s.never.astype(np.uint8);m=cv2.dilate(m,cv2.getStructuringElement(2,(21,21)))
        x=s.tone(x,s.plate,m==0);a=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7))).astype(np.float32),(0,0),6)[...,None]
        return (x*a+s.plate*(1-a)+.5).clip(0,255).astype(np.uint8)
    def d(s,a,b):return round(float(np.abs(g(a)[:,s.x0:s.x1].astype(float)-g(b)[:,s.x0:s.x1]).mean()),2)
    def best(s,A,ra,Bb,rb):return min((s.d(A[i],Bb[j]),i,j) for i in ra for j in rb)
    def blend(s,A,C,n):
        f=_dis.calc(g(A),g(C),None);r=_dis.calc(g(C),g(A),None);A=A.astype(np.float32);C=C.astype(np.float32);o=[]
        for i in range(1,n+1):
            t=i/(n+1);t=t*t*(3-2*t);a=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1);c=cv2.remap(C,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
            o.append((a*(1-t)+c*t+.5).clip(0,255).astype(np.uint8))
        return o
    def fill(s,F):
        """AI clips skip time at regular points (Flow: about frames 12, 36, 60, 84): he moves nearly twice as far in one frame. Add the missing frame."""
        e=[s.d(F[i],F[i-1]) for i in range(1,len(F))];o=[F[0]];k=[]
        for i in range(1,len(F)):
            nb=[e[j] for j in(i-2,i) if 0<=j<len(e)];b=e[i-1]
            if b>.9 and nb and b>1.38*(sum(nb)/len(nb)):o+=s.blend(F[i-1],F[i],1);k.append(i)
            o.append(F[i])
        return o,k
    def build(s,steps,out,loop=True,crf=14):
        """steps: (clip,first,last,speed0,speed1) or ('join',frames). Joins fall between the steps either side; a final join closes the loop."""
        P=[[s.fix(x) for x in s.c[k[0]][k[1]:k[2]+1]] if k[0]!='join' else k[1] for k in steps];sk=[]
        for q,k in enumerate(steps):
            if k[0]!='join':P[q],z=s.fill(P[q]);sk+=[f'{k[0]} {k[1]+i}' for i in z]
        S=[];V=[];J=[];N=len(P)
        for q,(k,p) in enumerate(zip(steps,P)):
            if k[0]=='join':
                A,C=P[q-1][-1],P[(q+1)%N][0];J.append((s.d(A,C),len(S)));S+=s.blend(A,C,p);V+=[1.2]*p
            else:S+=p;V+=list(np.linspace(k[3],k[4],len(p)))
        w=np.hanning(13)[1:-1];v=np.convolve(np.pad(V,5,mode='wrap' if loop else 'edge'),w/w.sum(),'valid')
        c=np.concatenate([[0],np.cumsum(2.5/v)]);n=int(round(c[-1]));ix=[min(np.searchsorted(c,(k+.5)*c[-1]/n,'right')-1,len(S)-1) for k in range(n)]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 60 -i - -c:v libx264 -crf {crf} -g 9000 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
        for i in ix:p.stdin.write(S[i].tobytes())
        p.stdin.close();assert p.wait()==0
        T=S+([S[0]] if loop else []);bg=[float(np.abs(T[i].astype(float)-T[i-1])[s.out].mean()) for i in range(1,len(T))];bd=[s.d(T[i],T[i-1]) for i in range(1,len(T))]
        jb=[max(bd[max(0,i-1):i+8]) for _,i in J];R=dict(seconds=round(n/60,2),background_flash=round(max(bg),2),pose_gap_at_joins=[a for a,_ in J],step_at_joins=jb,frames=len(S),joins=[i for _,i in J])
        left=[i for i in range(2,len(bd)-2) if bd[i]>1.5 and bd[i]>1.6*(bd[i-1]+bd[i+1])/2];R.update(skips_filled=sk,skips_left=left)
        R['PASS']=bool(not left and max(bg)<.6 and all(a<6 for a,_ in J) and all(b<2.5 for b in jb));return R,S,bd
