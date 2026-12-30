import cv2,numpy as np,gemini_loop as g
R,T1,T2,H=[g.load(n+'.mp4') for n in('run','t1','t2','hop')]
A=np.load('hopA.npy');P=cv2.imread('plate.png')
v=cv2.imread('plate_v.jpg')[:,1280:].astype(int);hole=(v[...,2]>200)&(v[...,1]<70)&(v[...,0]<70)
hole=cv2.dilate(hole.astype(np.uint8),np.ones((7,7)))>0
B=np.float32([[1/1.0048,0,-18.5957/1.0048],[0,1/1.0048,.16]])
xs=[]
for i in range(0,72,3):
    m=cv2.warpAffine(cv2.dilate(A[i],np.ones((15,15))),B,(1280,720),borderValue=255)
    q=cv2.warpAffine(H[i],B,(1280,720)).astype(np.float32);q[m>30]=np.nan;xs.append(q)
import warnings;warnings.simplefilter('ignore')
q=np.nanmedian(np.stack(xs),0);use=hole&~np.isnan(q[...,0]);print('filled',use.sum(),'of',hole.sum())
w=cv2.GaussianBlur(use.astype(np.float32),(0,0),2)[...,None]*(~np.isnan(q[...,:1]))
P=(np.nan_to_num(q)*w+P*(1-w)).astype(np.uint8)
S=.91;W=np.float32([[S,0,51],[0,S,46]]);sz=(1280,720)
# --- foot-switch clip: person scaled to match, on the run's gym
def clean(a):
    b=cv2.morphologyEx((a>128).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)))
    n,l,st,_=cv2.connectedComponentsWithStats(b);k=1+np.argmax(st[1:,4])
    keep=cv2.dilate((l==k).astype(np.uint8),np.ones((5,5)))
    return (a*keep).astype(np.float32)/255
def comp(i):
    a=clean(A[i]);a=np.clip((cv2.GaussianBlur(a,(0,0),1)-.35)/.5,0,1)
    x=cv2.warpAffine(H[i],W,sz,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    a=cv2.warpAffine(a,W,sz)
    ell=np.zeros((720,1280),np.float32);cv2.ellipse(ell,(620,655),(105,38),0,0,360,1,-1)
    ell=cv2.GaussianBlur(ell,(0,0),16)            # keeps his real floor shadow/reflection
    m=np.maximum(a,ell)[...,None]
    return (x*m+P*(1-m)).astype(np.uint8)
HP=[comp(i) for i in range(len(H))]
s=lambda x:cv2.resize(x[60:700,460:820],(90,160)).astype(np.int16)

E={k:cv2.imread(f'ends/{k}.png').astype(float) for k in('RUN_T1_100','JUMP_H28','RUN_T2_84')}
def load(n,a,b):
    f=g.load(n+'.mp4');K=[]
    for x,y in((f[0],E[a]),(f[-1],E[b])):
        K.append([np.polyfit(x[...,c].astype(float).ravel()[::5],y[...,c].ravel()[::5],1) for c in range(3)])
    K=np.array(K);o=[]
    for i,x in enumerate(f):
        k=K[0]+(K[1]-K[0])*i/(len(f)-1);o.append(np.clip(x*k[:,0]+k[:,1]+.5,0,255).astype(np.uint8))
    return o
N1=load('n1','RUN_T1_100','JUMP_H28');N2=load('n2','JUMP_H28','RUN_T2_84')
sc={k:[s(x) for x in v] for k,v in dict(R=R,T1=T1,T2=T2,H=HP,N1=N1,N2=N2).items()}
def seam(a,ra,b,rb):
    v,i,j=min((float(np.abs(sc[a][i]-sc[b][j]).mean()),i,j) for i in range(*ra) for j in range(*rb));print(a,i,'->',b,j,round(v,2));return i,j
lo=seam('R',(206,232),'R',(19,45));l2=seam('R',(74,94),'R',(19,45))
a1=seam('T2',(138,160),'R',(20,42));c1=seam('R',(46,68),'T1',(19,41))
h1=seam('N1',(63,67),'H',(29,33));hh=seam('H',(62,72),'H',(22,33));h2=seam('H',(62,72),'N2',(0,6))
ID={}
for n,v in dict(R=R,T1=T1,T2=T2,H=HP,N1=N1,N2=N2).items():
    for i,x in enumerate(v):ID[id(x)]=(n,i)
LIFT=dict(R=[30,56,84,110,135,161,189],T1=[29,52,77],N1=[1,30],N2=[30,64],T2=[106,129,148])
AIR=dict(N1=[53],H=[38,58],N2=[13])
def build(loops):
    o=[];M=[]
    def add(x):o.extend(x)
    def join(x,y,n):M.append(len(o));add(g.morph(x,y,n))
    add(T2[85:a1[0]-1]);cur=a1[1]+2;join(T2[a1[0]-2],R[cur],3)
    if loops:
        for _ in range(loops):
            add(R[cur:lo[0]-1]);join(R[lo[0]-2],R[lo[1]+2],3);cur=lo[1]+2
        add(R[cur:l2[0]-1]);join(R[l2[0]-2],R[l2[1]+2],3);cur=l2[1]+2
    add(R[cur:c1[0]-1]);join(R[c1[0]-2],T1[c1[1]+2],3)
    add(T1[c1[1]+2:100]);js=len(o);add(N1[:h1[0]+1]);je=len(o);join(N1[h1[0]],HP[h1[1]],3)
    for k in range(4):
        add(HP[(h1 if k==0 else hh)[1]:(hh if k<3 else h2)[0]+1])
        if k<3:join(HP[hh[0]],HP[hh[1]],3)
    xs=len(o);join(HP[h2[0]],N2[h2[1]],3);add(N2[h2[1]:])
    q=[ID.get(id(x)) for x in o]
    L=[i for i,z in enumerate(q) if z and z[1] in LIFT.get(z[0],[])];J=[i for i,z in enumerate(q) if z and z[1] in AIR.get(z[0],[])]
    print('frames',len(o),round(len(o)/24,2),'s; run counts',len(L)+loops,'(217-lift sits on each loop join:',loops,') jumps',len(J),'at',J)
    d=[float(np.abs(s(o[i])-s(o[(i+1)%len(o)])).mean()) for i in range(len(o))]
    big=sorted(((round(v,1),i) for i,v in enumerate(d)),reverse=True)[:6];print('  biggest frame-to-frame steps',big,'| at N1 start',round(d[js-1],1),'N1->H',[round(v,1) for v in d[je-1:je+4]],'H->N2',[round(v,1) for v in d[xs-1:xs+4]],'wrap N2->T2',round(d[-1],1))
    return o,js,je,xs
for name,k in(('full5',9),('short5',0)):
    o,js,je,xs=build(k);g.encode(o,name+'.mp4')
c=lambda x:cv2.resize(x[20:710,440:840],(180,310))
w=lambda i:c(o[i%len(o)])
cv2.imwrite('v5.jpg',np.vstack([np.hstack([w(i) for i in r]) for r in(range(js-6,js+6),range(je-6,je+6),range(xs-6,xs+6),range(len(o)-6,len(o)+6))]))
