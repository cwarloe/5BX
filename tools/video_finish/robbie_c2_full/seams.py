# every seam of the finished film: one-step change of the empty room exactly at the joint
import cv2,json,numpy as np
Z=dict(ex1=(430,930),ex2=(230,1010),ex3=(170,1070),ex4=(150,1100),ex5=(380,900),fin=(380,900));c=cv2.VideoCapture('C2_FULL_Robbie_Chart2_TEST.mp4');m=json.load(open('c2a/pic.json'));w={}
for a,b in zip(m,m[1:]):
    if b[0] in Z and (a[0]==b[0] or b[0]=='fin'):
        x0,x1=Z[b[0]];k=round(b[1]*60);c.set(1,k-3);p=None
        for i in range(7):
            x=c.read()[1].astype(np.float32)
            if p is not None:e=np.abs(x-p).mean(2);w[b[0]]=max(w.get(b[0],0),float(np.concatenate([e[:,:x0],e[:,x1:]],1).mean()))
            p=x
print({k:round(v,2) for k,v in w.items()})
