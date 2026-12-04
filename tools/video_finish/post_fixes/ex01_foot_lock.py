"""EX01 toe touch: keep both feet planted.
1) Track each ankle (sock patch) against the reference frame.
2) Bend each lower leg so its ankle returns to the reference spot (full shift at the
   ankle, fading to none at knee height), so legs stay attached.
3) Paste the reference shoes below the ankle with a soft edge, so the shoes stop
   changing shape.
Coordinates are for 854x480 and scale to the clip size."""
import sys,subprocess,numpy as np,cv2
src,dst=sys.argv[1],sys.argv[2]; REF=0
pr=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(pr[0]),int(pr[1]); fps=pr[2]; k=W/854
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
S=lambda a:int(round(a*k))
g=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in v]
def track(box,R):
    x0,y0,x1,y1=map(S,box); R=S(R); t=g[REF][y0:y1,x0:x1]; out=[]
    for f in g:
        s=f[y0-R:y1+R,x0-R:x1+R]; r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED)
        _,mv,_,(x,y)=cv2.minMaxLoc(r); fx,fy=float(x),float(y)
        if 0<x<r.shape[1]-1:
            a,b,c=r[y,x-1],r[y,x],r[y,x+1]; fx+=0.5*(a-c)/(a-2*b+c+1e-9)
        if 0<y<r.shape[0]-1:
            a,b,c=r[y-1,x],r[y,x],r[y+1,x]; fy+=0.5*(a-c)/(a-2*b+c+1e-9)
        out.append((fx-R,fy-R))
    a=np.array(out); 
    return cv2.GaussianBlur(a.astype(np.float32),(1,5),0)  # light temporal smoothing
dL=track((384,398,408,420),12); dR=track((426,396,450,418),12)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
y_knee,y_ank=S(330),S(402)
w=np.clip((yy-y_knee)/(y_ank-y_knee),0,1); w=w*w*(3-2*w)
bL=np.clip(1-np.abs(xx-S(396))/S(20),0,1); bR=np.clip(1-np.abs(xx-S(438))/S(20),0,1)
# feet paste mask from the reference frame
m=np.zeros((H,W),np.float32); fe=S(5); m[S(407)+fe:S(472)-fe,S(372)+fe:S(484)-fe]=1; m[S(436):S(472),S(340):S(530)]=1
m=cv2.GaussianBlur(m,(0,0),fe/1.5)[...,None]
ref=v[REF].astype(np.float32); out=np.empty_like(v)
for i,f in enumerate(v):
    mx=xx+w*(bL*dL[i,0]+bR*dR[i,0]); my=yy+w*(bL*dL[i,1]+bR*dR[i,1])
    wf=cv2.remap(f,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    out[i]=(wf*(1-m)+ref*m).round().clip(0,255).astype(np.uint8)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
print('max ankle shift L %.1f R %.1f px'%(np.abs(dL).max(),np.abs(dR).max()))
