"""masks + toe tracks for the push-up clips"""
import pickle,time
from steady_join import *
from rembg import new_session,remove
ss=new_session('isnet-general-use');A={};T={}
TOE={'down':((952,455),(876,438)),'down_tired':((952,455),(876,438)),'up_tired':((972,450),(898,438))}
for k,v in TOE.items():
    F=load(f'c2/EX04_{k}.mp4');t=time.time()
    A[k]=[np.array(remove(x[90:640,200:1080][...,::-1],session=ss,only_mask=True)) for x in F];print(k,len(F),round(time.time()-t),flush=True)
    P=[]
    for c in v:
        # match toe-cap patch to first frame AND last-pose patch, coarse-to-fine, near previous position
        p=np.array(c,float);Q=[p.copy()]
        for a,b in zip(F,F[1:]):
            m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(p[0]),int(p[1])),(20,15),0,0,360,255,-1)
            q=cv2.goodFeaturesToTrack(g(a),40,.01,3,mask=m);n,s,_=cv2.calcOpticalFlowPyrLK(g(a),g(b),q,None,winSize=(13,13),maxLevel=3);r,s2,_=cv2.calcOpticalFlowPyrLK(g(b),g(a),n,None,winSize=(13,13),maxLevel=3)
            ok=(s[:,0]==1)&(np.abs(r-q).max(2)[:,0]<.5);p=p+(np.median((n-q)[ok].reshape(-1,2),0) if ok.sum()>2 else 0);Q.append(p.copy())
        P.append(np.array(Q))
    T[k]=P
    for n,Q in zip(('near','far'),P):print(k,n,[tuple(x) for x in Q[::8].round(0).astype(int).tolist()],Q[-1].round(1))
pickle.dump((A,T),open('c2/feet.pkl','wb'))
r=[]
for k in T:
    F=load(f'c2/EX04_{k}.mp4');row=[]
    for i in np.linspace(0,len(F)-1,6).astype(int):
        x=F[i].copy();al=A[k][i];e=cv2.findContours((al>127).astype(np.uint8),0,1)[0];cv2.drawContours(x,[c+np.array([200,90]) for c in e],-1,(0,255,0),1)
        for Q in T[k]:cv2.circle(x,tuple(Q[i].astype(int)),3,(0,0,255),-1)
        row.append(cv2.resize(x[300:520,760:1060],(390,286)))
    r.append(np.hstack(row))
cv2.imwrite('ideas/feet2.jpg',np.vstack(r))
