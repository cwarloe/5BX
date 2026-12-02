import subprocess,numpy as np,sys
src,dst=sys.argv[1],sys.argv[2];W,H=1280,720
r=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
n=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    # left pole: x 0..19 all rows -> copy mean of columns 22..30 per row
    f[:,0:20]=f[:,22:31].mean(1,keepdims=True).astype(np.uint8)
    # bottom-left legs: y>=585, x<100 -> per-row value from x 102..112
    f[585:,0:100]=f[585:,102:113].mean(1,keepdims=True).astype(np.uint8)
    # bottom-right legs: y>=615, x>=1190 -> per-row value from x 1176..1186
    f[615:,1190:]=f[615:,1176:1187].mean(1,keepdims=True).astype(np.uint8)
    w.stdin.write(f.tobytes()); n+=1
w.stdin.close(); w.wait(); print('frames',n)
