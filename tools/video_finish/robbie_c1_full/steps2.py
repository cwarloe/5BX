import numpy as np,json
from scipy.ndimage import median_filter
def land(Y,s,dr):
    y=median_filter(Y[:,s],5);b=median_filter(y,121,mode='nearest');up=False;e=[]
    for i in range(len(y)):
        h=b[i]-y[i]
        if h>=dr:up=True
        elif up and h<=max(1.5,dr*.35):e.append(i/60);up=False
    return e
J=[81.28,81.97,82.46,83.05,83.54,84.12,84.60,85.20,85.70,86.42]
R={}
for n in('p_intro','p2_round','p_fin'):
    Y=np.load(f'aud/{n}_y.npy');e=[(t,0) for t in land(Y,0,4)]+[(t,1) for t in land(Y,1,9)]
    if n=='p2_round':e=[a for a in e if a[0]<80.7 or a[0]>86.7]
    e.sort();m=[]
    for t,s in e:
        if not m or t-m[-1][0]>.28:m.append([t,s])
    if n=='p2_round':
        k=[m[0]]
        for a in m[1:]:
            g=a[0]-k[-1][0]
            if g>.8 and a[0]<80.7:
                q=round(g/.527)
                for z in range(1,q):k.append([k[-1][0]+g/q,2])
            k.append(a)
        m=k+[[t,9] for t in J];m.sort()
    R[n]=[[round(a,3),b] for a,b in m];r=[a for a in m if a[1]!=9 and a[0]<80.7];d=np.diff([a[0] for a in r]);print(n,len(m),'run steps',len(r),'inserted',sum(a[1]==2 for a in m),'gaps',np.round(np.percentile(d,[0,50,100]),2) if len(d) else d)
print(R['p_intro'],R['p_fin'])
json.dump(R,open('aud/steps.json','w'))
