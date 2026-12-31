"""Chart 2 EX01 from Gemini clip b1430e5e: remove the hop, give two real floor touches, trim the lean back. Forward frames only."""
import cv2,numpy as np,subprocess,sys
D='/home/claude/w/c2ex1/g1/'
F={k:cv2.imread(f'{D}f{k:03d}.png') for k in range(1,241)}
G={k:cv2.cvtColor(v,cv2.COLOR_BGR2GRAY) for k,v in F.items()}
R=(slice(20,710),slice(480,800))
def d(a,b):return float(np.abs(G[a][R].astype(float)-G[b][R]).mean())
def best(A,B,n=5):return sorted((round(d(a,b),2),a,b) for a in A for b in B)[:n]
if __name__=='__main__':
    print('J1 down->down',best(range(34,43),range(64,74)))
    print('J2 rise->down',best(range(92,100),range(64,73)))
    print('J3 lean out->in',best(range(152,162),range(182,196)))
    print('J4 end->start',best(range(196,240),range(1,10)))
    print('touch->touch',best(range(73,78),range(86,93)))
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gy,gx=np.mgrid[0:720,0:1280].astype(np.float32)
    def morph(a,b,n):
        A,B=F[a].astype(np.float32),F[b].astype(np.float32);f=dis.calc(G[a],G[b],None);r=dis.calc(G[b],G[a],None);o=[]
        for i in range(1,n+1):
            t=i/(n+1);t=t*t*(3-2*t)
            wa=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            wb=cv2.remap(B,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            o.append((wa*(1-t)+wb*t+.5).clip(0,255).astype(np.uint8))
        return o
    S=[];lab=[]
    def add(a,b):
        for k in range(a,b+1):S.append(F[k]);lab.append(str(k))
    def j(a,b,n):
        for i,x in enumerate(morph(a,b,n)):S.append(x);lab.append(f'{a}>{b}.{i+1}')
    add(6,38);j(38,69,2);add(69,75);j(75,91,2);add(91,98);j(98,67,3);add(67,75);j(75,91,2);add(91,155);j(155,188,5);add(188,222);j(222,6,5)
    print(len(S),'frames',round(len(S)/24,2),'s')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','24','-i','-','-r','60','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','C2_EX01_Robbie_TwoTouches_TEST.mp4'],stdin=subprocess.PIPE)
    for _ in range(3):
        for f in S:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
    def sh(ix,o,c,y0,y1,x0,x1,z):
        s=[cv2.putText(cv2.resize(S[i][y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_AREA),lab[i],(4,24),0,.7,(0,0,255),2) for i in ix]
        while len(s)%c:s.append(s[0]*0)
        cv2.imwrite(o,np.vstack([np.hstack(s[i:i+c]) for i in range(0,len(s),c)]))
    sh(range(30,70),'c2ex1/m1.jpg',8,330,710,520,800,.75)
    e=[i for i,l in enumerate(lab) if '155>' in l or '222>' in l];sh(e+[lab.index('155'),lab.index('150'),lab.index('200'),0],'c2ex1/m2.jpg',6,20,710,480,800,.8)
