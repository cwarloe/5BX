import cv2,numpy as np,gemini_loop as g
f=g.load('n0.mp4');T=g.load('t2.mp4');c=cv2.VideoCapture('round6.mp4');r0=c.read()[1];r=[r0]+[c.read()[1] for _ in range(5)]
print(len(f),'drift',g.drift(f),'end err',np.abs(f[-1].astype(int)-T[0]).mean().round(2))
y=T[0].astype(float);K=np.array([np.polyfit(f[-1][...,k].astype(float).ravel()[::5],y[...,k].ravel()[::5],1) for k in range(3)]);print(K.round(3).tolist())
F=[np.clip(x*K[:,0]+K[:,1]+.5,0,255).astype(np.uint8) for x in f]
o=F+T[1:85]
s=lambda x:cv2.resize(x[60:700,460:820],(90,160)).astype(int)
d=[np.abs(s(a)-s(b)).mean().round(1) for a,b in zip(o+r,(o+r)[1:])]
print('join1',d[len(F)-4:len(F)+4],'join2',d[len(o)-4:len(o)+4],'max',max(d))
g.encode(o,'intro_raw.mp4')
w=lambda x:cv2.resize(x[20:710,440:840],(150,259))
cv2.imwrite('in1.jpg',np.vstack([np.hstack([w(o[i]) for i in np.linspace(0,119,14).astype(int)]),np.hstack([w(o[i]) for i in np.linspace(120,203,14).astype(int)])]))
h=lambda x:cv2.resize(x[70:270,520:720],(300,300))
cv2.imwrite('in2.jpg',np.hstack([h(o[i]) for i in(0,30,60,80,95,110,121)]))
