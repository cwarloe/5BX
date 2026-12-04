"""Lock planted body parts to a reference frame.
Usage: region_lock.py in.mp4 out.mp4 ref_frame "x0,y0,x1,y1[,feather]" [...more boxes]
Each box is pasted from the reference frame onto every frame with a feathered edge.
Coordinates are given for a 854x480 frame and are scaled to the clip's real size,
so the same call works on the 480p review copy and on the 720p/1080p original."""
import sys,subprocess,numpy as np,cv2
src,dst,ref=sys.argv[1],sys.argv[2],int(sys.argv[3]); boxes=[list(map(float,b.split(','))) for b in sys.argv[4:]]
pr=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(pr[0]),int(pr[1]); fps=pr[2]; k=W/854
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
mask=np.zeros((H,W),np.float32)
for b in boxes:
    x0,y0,x1,y1=[int(round(c*k)) for c in b[:4]]; fe=max(1,int(round((b[4] if len(b)>4 else 6)*k)))
    m=np.zeros((H,W),np.float32); m[y0+fe:y1-fe,x0+fe:x1-fe]=1
    m=cv2.GaussianBlur(m,(0,0),fe/1.5); mask=np.maximum(mask,m)
R=v[ref].astype(np.float32); M=mask[...,None]
out=(v.astype(np.float32)*(1-M)+R*M).round().clip(0,255).astype(np.uint8)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
np.save(dst.replace('.mp4','_mask.npy'),mask)
print('ok',W,H,len(v))
