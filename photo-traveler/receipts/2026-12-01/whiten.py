"""White-normalize a white-studio clip: fit a smooth (quadratic) backdrop per channel from backdrop pixels of the
temporal-median frame, then lift backdrop-like pixels to white by flat-field division; pixels that differ from the
backdrop (the boy, hair edges, contact shadow) blend back to their original values. Source file is never modified."""
import subprocess,sys,json,numpy as np
src,dst=sys.argv[1],sys.argv[2]; W,H=1280,720
def read(n_skip=1):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
# median of up to 40 evenly spaced frames, downscaled 4x
fr=[f[::4,::4].astype(np.float32) for i,f in enumerate(read()) if i%6==0][:60]
med=np.median(np.stack(fr),0); h,w=med.shape[:2]
lum=med.mean(2); sat=med.max(2)-med.min(2)
bgmask=(lum>165)&(sat<22)
yy,xx=np.mgrid[0:h,0:w]; X=xx/w; Y=yy/h
A=np.stack([np.ones_like(X),X,Y,X*X,X*Y,Y*Y],-1)[bgmask]
coef=[np.linalg.lstsq(A,med[...,c][bgmask],rcond=None)[0] for c in range(3)]
YY,XX=np.mgrid[0:H,0:W]; XF=XX/W; YF=YY/H
B=np.stack([np.ones_like(XF),XF,YF,XF*XF,XF*YF,YF*YF],-1).astype(np.float32)
bg=np.stack([B@coef[c] for c in range(3)],-1).astype(np.float32); bg=np.clip(bg,60,255)
gain=255.0/bg
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
stats=dict(bg_before=[],bg_after=[],subj_delta=[])
for i,f in enumerate(read()):
    x=f.astype(np.float32)
    d=np.abs(x-bg).max(2)                       # distance from backdrop
    t=np.clip((d-12)/(40-12),0,1); keep=(t*t*(3-2*t))[...,None]   # 0 backdrop .. 1 subject
    lifted=np.clip(x*gain,0,255)
    out=lifted*(1-keep)+x*keep
    wr.stdin.write(out.astype(np.uint8).tobytes())
    if i%24==0:
        m=keep[...,0]<0.05; s=keep[...,0]>0.95
        stats['bg_before'].append(float(x[m].mean())); stats['bg_after'].append(float(out[m].mean()))
        stats['subj_delta'].append(float(np.abs(out[s]-x[s]).mean()))
wr.stdin.close(); wr.wait()
print(json.dumps({k:round(float(np.mean(v)),2) for k,v in stats.items()}|{'bg_fit_min':round(float(bg.min()),1),'bg_fit_max':round(float(bg.max()),1),'bgmask_frac':round(float(bgmask.mean()),2)}))
