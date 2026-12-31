import cv2,numpy as np,pickle,sys
from steady_join import load,g,H,W
out={}
for f,c0,r in (('L2_s',eval(sys.argv[1]),24),('L3_s',eval(sys.argv[2]),36)):
    F=load(f'c2/{f}.mp4');n=len(F);best=None
    def run(seq):
        p=np.array(c0,float);P=[p.copy()]
        for i,j in zip(seq,seq[1:]):
            a,b=F[i],F[j];m=np.zeros((H,W),np.uint8);cv2.circle(m,(int(p[0]),int(p[1])-4),r,255,-1)
            q=cv2.goodFeaturesToTrack(g(a),80,.01,3,mask=m);z,s,_=cv2.calcOpticalFlowPyrLK(g(a),g(b),q,None,winSize=(17,17),maxLevel=3);p=p+np.median((z-q)[s[:,0]==1].reshape(-1,2),0);P.append(p.copy())
        return np.array(P)
    A=run(list(range(n))+[0]);B=run([0]+list(range(n-1,-1,-1)))[::-1]      # forward and backward from the same start: average them, trusting the nearer one
    w=np.linspace(0,1,n+1)[:,None];P=(A*(1-w)+B*w)[:n];print(f,n,'loop closes within',np.abs(A[-1]-A[0]).round(1),'fwd/back differ',np.abs(A-B).max().round(1));out[f]=P
    rr=[]
    for i in np.linspace(0,n-1,14).astype(int):
        x=F[i].copy();q=P[i].astype(int);cv2.circle(x,tuple(q),2,(0,255,0),-1);y0,x0=max(0,q[1]-65),max(0,q[0]-65);rr.append(cv2.resize(x[y0:y0+130,x0:x0+130],(270,270),interpolation=3))
    cv2.imwrite(f'ideas/h_{f}.jpg',np.vstack([np.hstack(rr[:7]),np.hstack(rr[7:])]))
pickle.dump(out,open('c2/head23.pkl','wb'))
