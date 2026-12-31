import pickle
from steady_join import *
A,T=pickle.load(open('c2/feet.pkl','rb'));Hn={'down':((520,556),(385,511)),'down_tired':((520,556),(385,511)),'up_tired':((535,558),(372,512))};Z={}
rr=[]
for k,v in Hn.items():
    F=load(f'c2/EX04_{k}.mp4');P=[]
    for c in v:
        p=np.array(c,float);Q=[p.copy()]
        for a,b in zip(F,F[1:]):
            m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(p[0]),int(p[1])),(34,13),-12,0,360,255,-1)
            q=cv2.goodFeaturesToTrack(g(a),50,.01,3,mask=m);n,s,_=cv2.calcOpticalFlowPyrLK(g(a),g(b),q,None,winSize=(13,13),maxLevel=3);r,s2,_=cv2.calcOpticalFlowPyrLK(g(b),g(a),n,None,winSize=(13,13),maxLevel=3)
            ok=(s[:,0]==1)&(np.abs(r-q).max(2)[:,0]<.5);p=p+(np.median((n-q)[ok].reshape(-1,2),0) if ok.sum()>2 else 0);Q.append(p.copy())
        P.append(np.array(Q))
    Z[k]=P
    for n,Q in zip(('near','far'),P):print(k,n,Q[::12].round(0).astype(int).tolist(),Q[-1].round(1))
    row=[]
    for i in np.linspace(0,len(F)-1,6).astype(int):
        x=F[i].copy()
        for Q in P:cv2.circle(x,tuple(Q[i].astype(int)),3,(0,0,255),-1)
        row.append(cv2.resize(x[440:600,310:630],(390,195)))
    rr.append(np.hstack(row))
pickle.dump(Z,open('c2/hands.pkl','wb'));cv2.imwrite('ideas/hands.jpg',np.vstack(rr))
