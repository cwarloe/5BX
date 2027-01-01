import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720;R=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=1-.42*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)**1.3/2
GR=[cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)*13 for _ in range(12)]
def film(g,i,k=1.):
    """grey float image -> scratched, flickering, weaving 16mm look"""
    r=np.random.default_rng(1000+i)
    M=np.float32([[1,0,r.normal(0,.5)*k],[0,1,r.normal(0,.8)*k]]);g=cv2.warpAffine(g.astype(np.float32),M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    g=g*VIG*(1+r.normal(0,.018)*k)+GR[r.integers(12)]*k
    for _ in range(r.poisson(1.1*k)):
        c=(int(r.integers(W)),int(r.integers(H)));cv2.ellipse(g,c,(int(r.integers(1,4)),int(r.integers(1,3))),float(r.integers(180)),0,360,float(r.choice([25,225])),-1)
    if r.random()<.10*k:
        x=int(r.integers(W));cv2.line(g,(x,0),(x+int(r.integers(-3,4)),H),215.,1)
    if r.random()<.03*k:
        p=np.cumsum(r.normal(0,5,(14,2)),0)+[r.integers(W),r.integers(H)];cv2.polylines(g,[p.astype(np.int32)],False,30.,1,cv2.LINE_AA)
    g=np.clip(g,0,255);return np.clip(np.stack([g*.90,g*.97,g*1.02],-1),0,255).astype(np.uint8)
def bw(x):
    g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;return np.clip((g-.5)*1.12+.5,0,1)*235+8
class Out:
    def __init__(s,f,crf=20):
        s.p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -preset veryfast -crf {crf} -g 9000 -sc_threshold 0 -pix_fmt yuv420p -video_track_timescale 15360 {f}'.split(),stdin=subprocess.PIPE);s.t=0;s.n=0
    def put(s,x): # one 24fps frame, nearest-repeated to 60
        s.t+=1;k=round(s.t*2.5)-s.n;b=x.tobytes()
        for _ in range(k):s.p.stdin.write(b)
        s.n+=k
    def close(s):s.p.stdin.close();assert s.p.wait()==0
def frames(f):
    c=cv2.VideoCapture(f);o=[]
    while 1:
        k,x=c.read()
        if not k:return o
        o.append(x)
