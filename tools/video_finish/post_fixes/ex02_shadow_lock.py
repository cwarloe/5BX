"""EX02 partial sit-up: replace the moving floor shadow with one constant shadow.
In the head-and-shoulders zone (left of the shorts) every non-body pixel (white floor
and the grey cast shadow that touches the floor) is set to clean white with one fixed,
soft contact shadow along the rest-frame floor line. Body pixels are untouched, so only
the shadow changes. Coordinates are for 854x480 and scale to the clip size."""
import sys,subprocess,numpy as np,cv2
src,dst=sys.argv[1],sys.argv[2]; REF=0; A=float(sys.argv[3]) if len(sys.argv)>3 else 0.12
pr=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(pr[0]),int(pr[1]); fps=pr[2]; k=W/854; S=lambda a:int(round(a*k))
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
ZX=S(395); FLOOR=S(288)
def nonbody(f):
    f=f.astype(np.float32); mx=f.max(2); mn=f.min(2); sat=(mx-mn)/(mx+1)
    neutral=(sat<0.13)&(mx>105)&(mx<252); bg=(mx>=252)&(sat<0.13)
    cand=neutral.copy(); cand[:,ZX:]=False
    n,lab,st,_=cv2.connectedComponentsWithStats(cand.astype(np.uint8),8)
    keep=np.zeros(n,bool); keep[1:]=st[1:,1]+st[1:,3]-1>=FLOOR
    nb=(keep[lab]|bg); nb[:,ZX:]=False
    return nb
# constant shadow: soft band just under the rest-frame contact line
nb0=nonbody(v[REF]); body0=~nb0; body0[:,ZX:]=True
cols=np.arange(W); c=np.full(W,np.nan)
for x in range(ZX):
    ys=np.nonzero(body0[:,x])[0]
    if len(ys): c[x]=ys.max()
xs=np.nonzero(~np.isnan(c))[0]; x_head=xs.min()
lo=xs[c[xs]>=np.nanmax(c)-3*k]            # columns that touch the floor
a_,b_=np.polyfit(lo,c[lo],1); c=a_*cols+b_  # the floor is flat: one straight contact line
yy=np.arange(H)[:,None].astype(np.float32); sig=2.6*k
shade=A*np.exp(-((yy-(c[None,:]-1*k))/sig)**2)
fade=np.clip((cols-(x_head-S(25)))/S(25),0,1)[None,:]   # soft start just past the head
shade*=fade; shade[:,ZX:]=0
plate=(255*(1-shade))[...,None]
taper=np.clip((ZX-cols)/S(10),0,1)[None,:]
out=np.empty_like(v)
for i,f in enumerate(v):
    m=cv2.GaussianBlur(nonbody(f).astype(np.float32),(0,0),0.7*k)*taper
    m=m[...,None]; out[i]=(f*(1-m)+plate*m).round().clip(0,255).astype(np.uint8)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait(); print('ok')
