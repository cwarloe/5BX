"""EX04 knee push-up: lock the floor.
Tracks the planted contacts (knee on the floor, shoes, far-hand fingertips) against the
top frame, fits one rotation+scale+shift per frame that puts them back, and warps the
frame by it. This removes the zoom/tilt that makes the floor look like it moves.
Coordinates are for 854x480 and scale to the clip size."""
import sys,subprocess,numpy as np,cv2
src,dst=sys.argv[1],sys.argv[2]; REF=0
pr=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(pr[0]),int(pr[1]); fps=pr[2]; k=W/854; S=lambda a:int(round(a*k))
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
g=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in v]
ANCH=[(240,290,300,312),(220,200,300,250),(575,312,632,332)]   # knee contact, shoes, far fingertips
WT=[1.0,0.6,1.0]
def track(box,R=30):
    x0,y0,x1,y1=map(S,box); R=S(R); t=g[REF][y0:y1,x0:x1]; res=[]
    for f in g:
        s=f[max(0,y0-R):y1+R,max(0,x0-R):x1+R]; ox,oy=max(0,x0-R),max(0,y0-R)
        r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED); _,mv,_,(x,y)=cv2.minMaxLoc(r); fx,fy=float(x),float(y)
        if 0<x<r.shape[1]-1: a,b,c=r[y,x-1],r[y,x],r[y,x+1]; fx+=0.5*(a-c)/(a-2*b+c+1e-9)
        if 0<y<r.shape[0]-1: a,b,c=r[y-1,x],r[y,x],r[y+1,x]; fy+=0.5*(a-c)/(a-2*b+c+1e-9)
        res.append((fx+ox-x0,fy+oy-y0,mv))
    return np.array(res)
T=[track(b) for b in ANCH]
C=[np.array([(b[0]+b[2])/2*k,(b[1]+b[3])/2*k]) for b in ANCH]
out=np.empty_like(v); log=[]
for i in range(len(v)):
    src_pts=np.array([C[j]+T[j][i,:2] for j in range(3)],np.float32)   # where the contacts are now
    dst_pts=np.array(C,np.float32)                                     # where they were in the top frame
    # weighted least-squares similarity (rotation, uniform scale, shift)
    w=np.array(WT)*np.array([T[j][i,2] for j in range(3)]).clip(0.3,1)
    A=[];B=[]
    for (x,y),(u,vv),ww in zip(src_pts,dst_pts,w):
        A+= [[x*ww,-y*ww,ww,0],[y*ww,x*ww,0,ww]]; B+=[u*ww,vv*ww]
    a,b,tx,ty=np.linalg.lstsq(np.array(A),np.array(B),rcond=None)[0]
    M=np.array([[a,-b,tx],[b,a,ty]],np.float32)
    log.append((np.hypot(a,b),np.degrees(np.arctan2(b,a)),tx,ty))
    out[i]=cv2.warpAffine(v[i],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255))
log=np.array(log); np.save(dst.replace('.mp4','_log.npy'),log)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
print('scale %.4f..%.4f  rot %.2f..%.2f deg  shift x %.1f..%.1f y %.1f..%.1f'%(log[:,0].min(),log[:,0].max(),log[:,1].min(),log[:,1].max(),log[:,2].min(),log[:,2].max(),log[:,3].min(),log[:,3].max()))
