"""EX01: same clip and cuts, but the small lift between touches is slowed and eased so his hands never stop dead."""
import cv2,numpy as np,subprocess
import ex1cut as E
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gy,gx=np.mgrid[0:720,0:1280].astype(np.float32)
def mid(a,b,t):
    if t<.02:return E.F[a]
    if t>.98:return E.F[b]
    A,B=E.F[a].astype(np.float32),E.F[b].astype(np.float32);f=dis.calc(E.G[a],E.G[b],None);r=dis.calc(E.G[b],E.G[a],None)
    wa=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1);wb=cv2.remap(B,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
    return (wa*(1-t)+wb*t+.5).clip(0,255).astype(np.uint8)
def path(keys,n,ein,eout):
    """n frames along the list of source frames, equal steps of real movement, eased at chosen ends"""
    s=np.concatenate([[0],np.cumsum([max(E.d(a,b),.05) for a,b in zip(keys,keys[1:])])]);o=[]
    for i in range(n):
        t=i/(n-1);t=t*t*(3-2*t) if ein and eout else (1-(1-t)**2 if eout else (t*t if ein else t))
        v=t*s[-1];j=min(np.searchsorted(s,v,'right')-1,len(keys)-2);o.append(mid(keys[j],keys[j+1],float((v-s[j])/(s[j+1]-s[j]))))
    return o
R=lambda a,b:list(range(a,b+1))
S=[E.F[k] for k in R(6,33)]
S+=path(R(34,38)+R(69,75),16,False,True)          # settle on to the floor
S+=[S[-1]]*2
S+=path([75]+R(91,97),16,True,True)               # small lift
S+=path([97,98]+R(68,75),18,True,True)            # back down
S+=[S[-1]]*2
S+=path([75]+R(91,104),22,True,False)             # leave the floor gently
S+=[E.F[k] for k in R(105,155)]
J=lambda a,b,n:[mid(a,b,(lambda t:t*t*(3-2*t))(i/(n+1))) for i in range(1,n+1)]
S+=J(155,188,5)+[E.F[k] for k in R(188,222)]+J(222,6,5)
if __name__=='__main__':
    print(len(S),'frames',round(len(S)/24,2),'s')
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i - -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart c2/L1_smooth.mp4'.split(),stdin=subprocess.PIPE)
    for f in S:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
    g=[cv2.cvtColor(x[E.R],cv2.COLOR_BGR2GRAY).astype(np.float32) for x in S]
    print([round(float(np.abs(g[i]-g[i-1]).mean()),1) for i in range(20,125)])
    s=[cv2.putText(S[i][330:700,500:760].copy(),str(i),(4,24),0,.7,(0,0,255),2) for i in range(26,122,4)]
    cv2.imwrite('c2ex1/sm.jpg',np.vstack([np.hstack(s[i:i+8]) for i in range(0,24,8)]))
