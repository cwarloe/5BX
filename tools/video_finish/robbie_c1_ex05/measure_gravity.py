import cv2,numpy as np
P=cv2.imread('plate.png').astype(int)
c=cv2.VideoCapture('full5.mp4');c.set(1,1935);F=[c.read()[1] for _ in range(90)]
c.set(1,2150);G=[c.read()[1] for _ in range(28)]
def hip(x):
    s=x[230:520,540:710].astype(int);nv=(s.max(2)<80)&(s[...,0]>=s[...,2]);r=np.where(nv.sum(1)>60)[0]
    return 230+r.min()           # waistband (rigid body point)
def feet(x):                      # clearance under the lower shoe: lowest shoe pixel in either column band
    d=np.abs(x.astype(int)-P).sum(2);q=(x.max(2)<85)&(d>60);y=np.where(q[540:716,500:760].sum(1)>8)[0];return 540+y.max()
px=573/1.73;gpf=9.81*px/576;print('px/m',round(px),'real gravity = %.2f px/frame^2'%gpf)
for nm,S,o in(('F',F,1935),('G',G,2150)):
    h=np.array([hip(x) for x in S],float);f=np.array([feet(x) for x in S],float)
    print(nm,[(o+i,int(a),int(b)) for i,(a,b) in enumerate(zip(h,f))])
    k=np.convolve(h,[.25,.5,.25],'same')
    for i in range(5,len(S)-5):
        if k[i]<=k[i-4:i+5].min()+1e-6 and h[i]<310:
            for w in(3,4,5):
                t=np.arange(-w,w+1);a=2*np.polyfit(t,h[i-w:i+w+1],2)[0];print('  apex',o+i,'+-',w,'accel %.2f px/f^2 = %.0f%% of g -> speed-up x%.2f'%(a,100*a/gpf,(gpf/a)**.5))
