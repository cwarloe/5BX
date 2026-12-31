"""Keep hands and toes planted. AI clips slide them when the pinned start/end pictures disagree. Moves only the person (cut-out), never the room."""
import pickle
from steady_join import *
from scipy.ndimage import gaussian_filter1d as gf
sm=lambda v:(lambda t:t*t*(3-2*t))(np.clip(v,0,1))
A,T=pickle.load(open('c2/feet.pkl','rb'));Z=pickle.load(open('c2/hands.pkl','rb'))
for k in A:                                     # the cut-out sometimes drops a planted hand: put back its usual shape
    M=np.zeros((len(A[k]),H,W),np.uint8)
    for i,m in enumerate(A[k]):M[i,90:640,200:1080]=m
    for Q,(rx,ry) in zip(Z[k],((62,30),(58,28))):
        P=[M[i][int(round(y))-ry:int(round(y))+ry,int(round(x))-rx:int(round(x))+rx] for i,(x,y) in enumerate(Q)]
        S=(np.percentile(np.stack(P),65,axis=0)).astype(np.uint8)
        for (x,y),p in zip(Q,P):np.maximum(p,S,out=p)
    A[k]=[m[90:640,200:1080] for m in M]
PIN=dict(tn=(960,452),tf=(885,437),hn=(529,557.5),hf=(379,511.5))   # halfway between the two pictures, so each moves as little as possible
def room():
    B=[];ref=None
    for k in A:
        F=load(f'c2/EX04_{k}.mp4')
        for i in range(0,len(F),5):
            a=np.zeros((H,W),np.uint8);a[90:640,200:1080]=A[k][i];m=cv2.dilate(a,cv2.getStructuringElement(2,(25,25)))>20;x=F[i].astype(np.float32);x[m]=np.nan;B.append(x)
    import warnings;warnings.simplefilter('ignore');p=np.nanmedian(np.stack(B),0);h=np.isnan(p[...,0]);print('never seen empty',round(float(h.mean()),3))
    _,lab=cv2.distanceTransformWithLabels(h.astype(np.uint8),2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.where(~h);L=np.zeros(lab.max()+1,int);L[lab[~h]]=np.arange(len(ys));q=L[lab];p[h]=p[ys[q[h]],xs[q[h]]]
    bl=cv2.GaussianBlur(p,(0,0),3);p[h]=bl[h];return p.astype(np.float32),h
import os
if os.path.exists('c2/room4.npz'):_r=np.load('c2/room4.npz');PL,NEV=_r['p'],_r['h']
else:PL,NEV=room();np.savez('c2/room4.npz',p=PL,h=NEV)
def plant(k,F):
    q=lambda Q,p,s=.7:gf(np.array(p)-Q,s,axis=0);dn,df=q(T[k][0],PIN['tn']),q(T[k][1],PIN['tf']);hn,hf=q(Z[k][0],PIN['hn']),q(Z[k][1],PIN['hf']);O=[]
    ramp=sm((gx-640)/250)[...,None];lv=sm((gy-391)/10);lr=(sm((gx-893)/45)*(1-lv)+sm((gx-920)/24)*lv)[...,None]
    rad=lambda c,r0,r1:(1-sm((np.hypot(gx-c[0],(gy-c[1])*1.0)-r0)/(r1-r0)))[...,None]
    for i,x in enumerate(F):
        a=np.zeros((H,W),np.float32);a[90:640,200:1080]=A[k][i]/255.
        D=ramp*(df[i]*(1-lr)+dn[i]*lr)+rad(Z[k][0][i],52,135)*hn[i]+rad(Z[k][1][i],48,125)*hf[i];D=D.astype(np.float32)
        M=cv2.dilate(a,cv2.getStructuringElement(2,(17,17)));M=cv2.GaussianBlur(M,(0,0),2.5)
        y=cv2.remap(x,gx-D[...,0],gy-D[...,1],cv2.INTER_CUBIC,borderMode=1).astype(np.float32);Mw=cv2.remap(M,gx-D[...,0],gy-D[...,1],1)
        per=cv2.dilate(a,cv2.getStructuringElement(2,(21,21)))>.12;kn=(~per).astype(np.float32)[...,None]
        X=x.astype(np.float32);lo=cv2.GaussianBlur((X-PL)*kn,(0,0),14)/(cv2.GaussianBlur(kn[...,0],(0,0),14)[...,None]+1e-3)
        pf=cv2.GaussianBlur(per.astype(np.float32),(0,0),1.5)[...,None];b=X*(1-pf)+(PL+lo)*pf;mv=cv2.GaussianBlur((np.abs(D).sum(2)>.25).astype(np.float32),(0,0),3)[...,None]
        y=y*Mw[...,None]+b*(1-Mw[...,None]);y=y*mv+X*(1-mv)
        O.append((y+.5).clip(0,255).astype(np.uint8));continue
        O.append((y*Mw[...,None]+b.astype(np.float32)*(1-Mw[...,None])+.5).clip(0,255).astype(np.uint8))
    return O
if __name__=='__main__':
    r=[]
    for k in A:
        F=load(f'c2/EX04_{k}.mp4');O=plant(k,F);pickle.dump(O,open(f'c2/planted_{k}.pkl','wb'));row=[]
        for i in np.linspace(0,len(F)-1,5).astype(int):
            x=O[i].copy()
            for v in PIN.values():cv2.drawMarker(x,(int(v[0]),int(v[1])),(0,255,0),0,9,1)
            row.append(cv2.resize(x[330:610,300:1060],(570,210)))
        r.append(np.hstack(row))
    cv2.imwrite('ideas/planted.jpg',np.vstack(r))
    F=load('c2/EX04_down.mp4');O=pickle.load(open('c2/planted_down.pkl','rb'))
    cv2.imwrite('ideas/planted2.jpg',np.vstack([np.hstack([cv2.resize(X[i][s],(640,int(640*(s[0].stop-s[0].start)/(s[1].stop-s[1].start)))) for X,i in((O,0),(O,40),(O,71))]) for s in((slice(340,510),slice(780,1060)),(slice(450,610),slice(330,640)))]))
