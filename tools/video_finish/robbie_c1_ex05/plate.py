import cv2,numpy as np,gemini_loop as g,time
from rembg import remove,new_session
s=new_session('u2netp');t=time.time()
C={n:g.load(n+'.mp4') for n in('run','t1','t2')}
X=[];M=[]
for n,ix in(('run',(0,18,40,56,96,135)),('t1',(6,28,76,101,128,140,150,165,185,235)),('t2',(0,24,64,106,150,190))):
    for i in ix:
        x=C[n][i];a=remove(cv2.cvtColor(x,4),session=s,only_mask=True)
        X.append(x);M.append(cv2.dilate((a>40).astype(np.uint8),np.ones((13,13)))>0)
print(time.time()-t)
X=np.stack(X).astype(np.float32);M=np.stack(M);X[M]=np.nan
P=np.nanmedian(X,0);hole=np.isnan(P[...,0]).astype(np.uint8)
print('hole',hole.sum())
P=cv2.inpaint(np.nan_to_num(P).astype(np.uint8),hole*255,7,cv2.INPAINT_TELEA)
cv2.imwrite('plate.png',P);v=P.copy();v[hole>0]=(0,0,255);cv2.imwrite('plate_v.jpg',np.hstack([P,v])[:, :])
