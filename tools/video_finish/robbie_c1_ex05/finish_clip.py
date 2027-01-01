import cv2,numpy as np,gemini_loop as g,hashlib,json
f=g.load('fin.mp4');e=cv2.imread('ends/RUN_T2_84.png').astype(float)
K=np.array([np.polyfit(f[0][...,c].astype(float).ravel()[::5],e[...,c].ravel()[::5],1) for c in range(3)])
F=[np.clip(x*K[:,0]+K[:,1]+.5,0,255).astype(np.uint8) for x in f];q=[]
for x in F[1:]:
    c=np.ascontiguousarray(x[6:714,476:804]);k='z'+hashlib.md5(c.tobytes()).hexdigest()[:12];np.save(f'uq/{k}.npy',c);q.append(k)
json.dump(q,open('fin.json','w'))
# clean plate: real floor from the finish clip where the mark sat
P=cv2.imread('plate.png').astype(np.float32);C=np.median(np.stack(F[40::4]),0).astype(np.float32)
m=np.zeros((720,1280),np.float32);cv2.ellipse(m,(1160,600),(42,42),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),5)[...,None]
C+= (P[545:655,1040:1105].reshape(-1,3).mean(0)-C[545:655,1040:1105].reshape(-1,3).mean(0))
P=(C*m+P*(1-m)).clip(0,255).astype(np.uint8);cv2.imwrite('plate_clean.png',P)
g.encode(F,'fin_c.mp4')
