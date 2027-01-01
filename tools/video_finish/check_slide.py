"""how far planted hands and toes travel in a raw clip that starts at the top picture"""
import sys
from steady_join import *
F=load(sys.argv[1]);print(len(F),'frames; first vs last',np.abs(F[0].astype(float)-F[-1]).mean().round(2))
P={'near toe':(952,455),'far toe':(876,438),'near hand':(520,556),'far hand':(385,511)};Q={}
for n,c in P.items():
    p=np.array(c,float);R=[p.copy()]
    for a,b in zip(F,F[1:]):
        m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(p[0]),int(p[1])),(20,14) if 'toe' in n else (34,13),0,0,360,255,-1)
        q=cv2.goodFeaturesToTrack(g(a),50,.01,3,mask=m);z,s,_=cv2.calcOpticalFlowPyrLK(g(a),g(b),q,None,winSize=(13,13),maxLevel=3);r,_,_=cv2.calcOpticalFlowPyrLK(g(b),g(a),z,None,winSize=(13,13),maxLevel=3)
        ok=(s[:,0]==1)&(np.abs(r-q).max(2)[:,0]<.5);p=p+(np.median((z-q)[ok].reshape(-1,2),0) if ok.sum()>2 else 0);R.append(p.copy())
    Q[n]=np.array(R);print(n,'travel x,y',np.ptp(Q[n],0).round(1),'path',Q[n][::12,0].round(0).astype(int).tolist())
print('motion',[J for J in np.round([np.abs(g(F[i]).astype(float)-g(F[i-1])).mean() for i in range(1,len(F))],1)][::4])
ix=np.linspace(0,len(F)-1,12).astype(int)
r=[cv2.putText(cv2.resize(F[i][100:620,230:1050],(640,406)),str(i),(5,28),0,1,(0,0,255),2) for i in ix];cv2.imwrite('ideas/a.jpg',np.vstack([np.hstack(r[i:i+3]) for i in range(0,12,3)]))
r=[cv2.putText(cv2.resize(F[i][340:500,800:1040],(480,320)),str(i),(5,28),0,1,(0,0,255),2) for i in ix[:12]];cv2.imwrite('ideas/b.jpg',np.vstack([np.hstack(r[i:i+4]) for i in range(0,12,4)]))
