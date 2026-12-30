import cv2,numpy as np,subprocess,gc,sys
# original pixels only: no upscale, no sweat, no static background
def patch_init():
    P=cv2.imread('plate_clean.png').astype(np.float32);m=np.zeros((720,1280),np.float32)
    cv2.ellipse(m,(1160,600),(40,40),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),4)[540:660,1090:1230,None];return P[540:660,1090:1230]*m,1-m
PM,IM=patch_init()
def fix(x):
    x=x.copy();x[540:660,1090:1230]=(x[540:660,1090:1230]*IM+PM+.5).astype(np.uint8);return x
def enc(o,sp,out):
    t=np.concatenate([[0],np.cumsum(1/sp)])/24;N=int(round(t[-1]*60))
    idx=np.clip(np.searchsorted(t,(np.arange(N)+.5)/60,side='right')-1,0,len(o)-1);rep=np.bincount(idx,minlength=len(o))
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
    for x,r in zip(o,rep):
        b=fix(x).tobytes()
        for _ in range(r):p.stdin.write(b)
    p.stdin.close();assert p.wait()==0;print(out,N/60,flush=True)
w=sys.argv[1]
if w=='intro':
    exec(open('intro3.py').read().split("g.encode(o,'intro_raw.mp4')")[0]);enc(o,np.ones(len(o)),'p_intro.mp4')
if w=='fin':
    src=open('fin3.py').read().split("for x in F[1:]")[0];exec(src);s=np.ones(len(F)-1);s[-1]=1/24.;enc(F[1:],s,'p_fin.mp4')
if w=='round':
    exec(open('ex5f.py').read().split("for name,k in((")[0]);o,js,je,xs=build(9);n=len(o);assert n==2221
    K=[(0,1),(1934,1),(1939,1.1),(1943,1.24),(1953,1.26),(1960,1.45),(1966,1.55),(2166,1.55),(2177,1),(n,1)]
    enc(o,np.interp(np.arange(n),*zip(*K)),'p_round.mp4')
