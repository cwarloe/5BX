import cv2,numpy as np,json
from scipy.ndimage import gaussian_filter1d
P=cv2.imread('plate_clean.png').astype(np.int16)[520:700,480:760]
def track(f):
    c=cv2.VideoCapture(f);Y=[]
    while 1:
        k,x=c.read()
        if not k:break
        x=x[520:700,480:760].astype(np.int16);d=(np.abs(x-P).sum(2)>90)&(x.max(2)<95);r=[]
        for a,b in((40,160),(160,250)):
            q=np.where(d[:,a:b].sum(1)>5)[0];r.append(q.max() if len(q) else 0)
        Y.append(r)
    return np.array(Y,float)
R={}
for n in('p_intro','p2_round','p_fin'):
    Y=track(n+'.mp4');np.save(f'aud/{n}_y.npy',Y);ev=[]
    for s in(0,1):
        y=gaussian_filter1d(Y[:,s],2.5);lo=np.array([np.percentile(y[max(0,i-60):i+60],92) for i in range(len(y))]);up=False
        for i in range(len(y)):
            h=lo[i]-y[i]
            if h>5:up=True
            elif up and h<2:ev.append((round(i/60,3),s));up=False
    ev.sort();m=[]
    for t,s in ev:
        if m and t-m[-1][0]<.09:m[-1][1]=2
        else:m.append([t,s])
    R[n]=m;print(n,len(m),[sum(1 for a in m if a[1]==k) for k in(0,1,2)]);
    d=np.diff([a[0] for a in m]);print('gap med',np.median(d) if len(d) else 0,'max',d.max() if len(d) else 0,'min',d.min() if len(d) else 0)
    if n=='p2_round':print('first',m[:8]);print('late',[a for a in m if a[0]>76])
json.dump(R,open('aud/steps.json','w'))
