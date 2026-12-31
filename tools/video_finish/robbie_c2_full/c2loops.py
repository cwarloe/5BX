"""Chart 2 loops: join helper + EX02/EX03/EX04 cuts, 24 fps frames"""
import cv2,numpy as np,subprocess,os
class Clip:
    def __init__(s,d):
        s.F={int(f[1:4]):cv2.imread(f'{d}/{f}') for f in sorted(os.listdir(d)) if f[0]=='f' and f.endswith('.png')};s.G={k:cv2.cvtColor(v,cv2.COLOR_BGR2GRAY) for k,v in s.F.items()};s.S=[];s.lab=[]
        s.dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    def d(s,a,b):return float(np.abs(s.G[a].astype(np.float32)-s.G[b]).mean())
    def best(s,A,B,n=5):return sorted((round(s.d(a,b),2),a,b) for a in A for b in B)[:n]
    def add(s,a,b):
        for k in range(a,b+1):s.S.append(s.F[k]);s.lab.append(str(k))
    def j(s,a,b,n):
        gy,gx=np.mgrid[0:720,0:1280].astype(np.float32);A,B=s.F[a].astype(np.float32),s.F[b].astype(np.float32);f=s.dis.calc(s.G[a],s.G[b],None);r=s.dis.calc(s.G[b],s.G[a],None)
        for i in range(1,n+1):
            t=i/(n+1);t=t*t*(3-2*t);wa=cv2.remap(A,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1);wb=cv2.remap(B,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
            s.S.append((wa*(1-t)+wb*t+.5).clip(0,255).astype(np.uint8));s.lab.append(f'{a}>{b}.{i}')
    def save(s,f):
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
        for x in s.S:p.stdin.write(x.tobytes())
        p.stdin.close();p.wait();print(f,len(s.S),round(len(s.S)/24,2),'s')
