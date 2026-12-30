import cv2,numpy as np,json,subprocess,sys
from srnet import up
from sweat import track,apply
from scipy.ndimage import gaussian_filter1d,median_filter
P=cv2.imread('plate_clean.png')
y=np.vstack([up(P[a:min(a+200,720)+0][:]) [0:(min(a+180,720)-a)*4] for a in range(0,720,180)]);BG=cv2.resize(y,(1920,1080),interpolation=cv2.INTER_AREA)
BG=cv2.addWeighted(BG,.8,cv2.resize(P,(1920,1080),interpolation=cv2.INTER_CUBIC),.2,0);cv2.imwrite('bg.png',BG)
x0,y0,w,h=714,9,492,1062
ax=np.clip(np.minimum(np.arange(w),w-1-np.arange(w))/36,0,1);ay=np.clip(np.minimum(np.arange(h),h-1-np.arange(h))/9,0,1)
A=(np.outer(ay,ax)[...,None]).astype(np.float32);R=BG[y0:y0+h,x0:x0+w].astype(np.float32)
def frame(k,s=0,tr=None):
    c=np.load(f'hd/{k}.npy')
    if s>.01:c[:640]=np.asarray(apply(c,tr,s))[:640]
    o=BG.copy();o[y0:y0+h,x0:x0+w]=(c*A+R*(1-A)+.5).astype(np.uint8);return o
if len(sys.argv)>1: cv2.imwrite('ft.png',frame(sys.argv[1]));sys.exit()
rd=json.load(open('round.json'));n=len(rd)
K=[(0,1),(1934,1),(1939,1.1),(1943,1.24),(1953,1.26),(1960,1.45),(1966,1.55),(2166,1.55),(2177,1),(n,1)]
sp=np.interp(np.arange(n),*zip(*K))
def tracks(keys):
    C={};
    for k in set(keys):C[k]=track(np.load(f'hd/{k}.npy'))
    T=np.array([C[k] if C[k] else (np.nan,)*4 for k in keys],float)
    for j in range(4):
        v=T[:,j];bad=np.isnan(v);v[bad]=np.interp(np.where(bad)[0],np.where(~bad)[0],v[~bad]);T[:,j]=gaussian_filter1d(median_filter(v,5),.8)
    return T
def enc(keys,spd,out,S=None):
    t=np.concatenate([[0],np.cumsum(1/spd)])/24;N=int(round(t[-1]*60))
    idx=np.clip(np.searchsorted(t,(np.arange(N)+.5)/60,side='right')-1,0,len(keys)-1);rep=np.bincount(idx,minlength=len(keys))
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 60 -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
    T=tracks(keys) if S is not None else None
    for j,(k,r) in enumerate(zip(keys,rep)):
        b=(frame(k,S[j],tuple(T[j])) if S is not None else frame(k)).tobytes()
        for _ in range(r):p.stdin.write(b)
    p.stdin.close();p.wait();print(out,N/60,flush=True)
i=json.load(open('intro.json'));enc(i,np.ones(len(i)),'h_intro.mp4',np.full(len(i),.18))
f=json.load(open('fin.json'));s=np.ones(len(f));s[-1]=1/24.;enc(f,s,'h_fin.mp4',np.interp(np.arange(len(f)),[0,45],[.75,0]))
for q in range(4):
    u=(q+np.arange(n)/n)/4            # 0..1 through the six minutes
    enc(rd,sp,f'h_r{q+1}.mp4',.18+.57*np.clip(u/.92,0,1))
