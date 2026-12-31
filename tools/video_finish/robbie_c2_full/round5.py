"""Chart 2 EX05 round: approved Chart 1 run + Gemini clip c7dba99b (jog, side jumps, jog) with the jumps repeated to ten. Writes c2/round5.mp4, intro5, fin5, steps.json, round5.json"""
import sys;sys.path=['/home/claude/w']+[p for p in sys.path if p]
import cv2,numpy as np,subprocess,json
from c2loops import Clip
S0,S1,E0=82,4738,113;A,B=1271,1474   # frames A..B are played twice: three more counts
P=cv2.imread('plate_clean.png').astype(np.float32);m=np.zeros((720,1280),np.float32);cv2.ellipse(m,(1160,600),(40,40),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),4)[540:660,1090:1230,None]
c=Clip('c2ex5')
def rd(f,a,b):
    v=cv2.VideoCapture(f);v.set(1,a);i=a
    while i<b:
        k,x=v.read()
        if not k:return
        yield x;i+=1
ra=next(rd('p2_round.mp4',S1-1,S1)).astype(np.float32);rb=next(rd('p2_round.mp4',S0,S0+1)).astype(np.float32)
bg=np.ones((720,1280),bool);bg[60:700,400:900]=0;bg[540:660,1090:1230]=0
fit=lambda x,y:np.array([np.polyfit(x[...,i][bg][::7].astype(float),y[...,i][bg][::7],1) for i in range(3)])
K0,K1=fit(c.F[1],ra),fit(c.F[120],rb);patch=P[540:660,1090:1230]
for k in range(1,125):
    t=min(1,(k-1)/119);K=K0*(1-t)+K1*t;x=c.F[k].astype(np.float32)*K[:,0]+K[:,1]
    p=patch+(x[500:540,1090:1230].mean((0,1))-P[500:540,1090:1230].mean((0,1)));x[540:660,1090:1230]=x[540:660,1090:1230]*(1-m)+p*m
    c.F[k]=x.clip(0,255).astype(np.uint8);c.G[k]=cv2.cvtColor(c.F[k],cv2.COLOR_BGR2GRAY)
c.F[999]=rb.astype(np.uint8);c.G[999]=cv2.cvtColor(c.F[999],cv2.COLOR_BGR2GRAY)
c.add(1,72);c.j(72,51,2)
for _ in range(3):c.add(51,93);c.j(93,51,3)
c.add(51,120);c.j(120,999,3)
def out(f):return subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 60 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -video_track_timescale 15360 {f}'.split(),stdin=subprocess.PIPE)
o=out('c2/round5.mp4');n=0
for a_,b_ in((S0,B),(A,S1)):
    for x in rd('p2_round.mp4',a_,b_):o.stdin.write(x.tobytes());n+=1
j0=n;T={}
for i,x in enumerate(c.S):
    T.setdefault(i,n/60);r=round((i+1)*2.5)-(n-j0)
    for _ in range(r):o.stdin.write(x.tobytes())
    n+=r
o.stdin.close();assert o.wait()==0
o=out('c2/intro5.mp4');[o.stdin.write(x.tobytes()) for f,a,b in(('p_intro.mp4',0,9999),('p2_round.mp4',0,S0)) for x in rd(f,a,b)];o.stdin.close();o.wait()
o=out('c2/fin5.mp4');[o.stdin.write(x.tobytes()) for f,a,b in(('p2_round.mp4',S0,E0),('p_fin.mp4',0,9999)) for x in rd(f,a,b)];o.stdin.close();o.wait()
s=json.load(open('aud/steps.json'));at=lambda f:[T[i] for i,l in enumerate(c.lab) if l==str(f)]
land=sorted(sum([at(k) for k in(41,50,61,70,81,91)],[]));ev=[[round(t-S0/60,3),k] for t,k in s['p2_round'] if S0/60<=t<B/60]+[[round(t-S0/60+(B-A)/60,3),k] for t,k in s['p2_round'] if A/60<=t<S1/60]+[[round(t,3),9] for t in land]+[[round(t,3),0] for t in at(101)+at(115)]
fin=[[round(t+(E0-S0)/60,3),k] for t,k in s['p_fin']]+[[round(t-S0/60,3),k] for t,k in s['p2_round'] if S0/60<=t<E0/60]
json.dump(dict(p_intro=s['p_intro']+[[round(t+475/60,3),k] for t,k in s['p2_round'] if t<S0/60],p2_round=sorted(ev),p_fin=sorted(fin)),open('c2/steps.json','w'))
json.dump(dict(js=at(29)[0],je=at(93)[-1] if at(93) else at(94)[-1],landings=len(land),dur=n/60),open('c2/round5.json','w'));print(open('c2/round5.json').read(),'landings',len(land))
z=lambda x:cv2.resize(x[60:700,440:840],(160,256));L=c.S;q=[i for i,l in enumerate(c.lab) if '>' in l]
v=[cv2.putText(z(L[i]).copy(),c.lab[i],(2,14),0,.45,(0,0,255),1) for i in q[:6]+q[-3:]]+[z(ra.astype(np.uint8)),z(L[0]),z(rb.astype(np.uint8))]
cv2.imwrite('c2ex5/j.jpg',np.vstack([np.hstack(v[:6]),np.hstack(v[6:12])]));cv2.imwrite('c2ex5/full.jpg',L[40])
