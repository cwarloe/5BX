"""AFTER building an exercise: catches stretched footage, edge shimmer and flickering background.
python3 check_motion.py exercise.mp4 --edge x0,x1,y   (a short line crossing a moving edge, e.g. his heel)   --still x0,y0,x1,y1   (an area he never enters)
Optional --from s --to s. Limits were set on Robbie Chart 2: the rejected versions fail and the approved one passes."""
import argparse,sys,cv2,numpy as np
SLOW,JAG,STILL=22.,2.,1.5
def scan(f,edge=None,still=None,t0=0,t1=1e9):
    c=cv2.VideoCapture(f);fps=c.get(5);i=0;p=None;D=[];line=[];st=[]
    while 1:
        k,x=c.read()
        if not k:break
        t=i/fps;i+=1
        if not t0<=t<t1:continue
        y=x[::2,::2].astype(np.int16);d=99. if p is None else float(np.abs(y-p).mean());p=y;D.append(d)
        if d>.25:
            if edge:line.append(x[edge[2],edge[0]:edge[1]].mean(1))
            if still:st.append(x[still[1]:still[3],still[0]:still[2]].mean())
    return fps,np.array(D),np.array(line),np.array(st)
def speed(D,fps,new=.25,move=.9,win=1.5):
    """new pictures a second in every 1.5 s stretch where he is clearly moving. Camera footage at true speed gives 24; less means it was slowed down."""
    i=np.flatnonzero(D>new);o=[]
    for s in np.arange(0,len(D)/fps-win,.25):
        k=i[(i>=s*fps)&(i<(s+win)*fps)]
        if len(k)>8 and np.median(D[k])>move and np.diff(k).max()<=max(4,fps/8):o.append((fps*(len(k)-1)/(k[-1]-k[0]),s))
    return sorted(o)
def jag(line):
    """how jerkily the edge moves: size of back-and-forth steps in its position, in pixels"""
    g=np.abs(np.diff(line,axis=1));g=np.where(g>np.percentile(g,70,axis=1,keepdims=True),g,0);x=np.arange(g.shape[1]);pos=(g*x).sum(1)/(g.sum(1)+1e-6);a=np.diff(pos);return float(np.percentile(np.abs(np.diff(a)),95))
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('file');q.add_argument('--edge');q.add_argument('--still');q.add_argument('--from',dest='a',type=float,default=0);q.add_argument('--to',dest='b',type=float,default=1e9);z=q.parse_args()
    n=lambda s:tuple(map(int,s.split(','))) if s else None;fps,D,l,st=scan(z.file,n(z.edge),n(z.still),z.a,z.b);bad=0
    def say(ok,t):
        global bad;bad|=not ok;print('PASS' if ok else 'FAIL',t)
    v=speed(D,fps)
    if v:low=v[len(v)//20];say(low[0]>=SLOW,f'speed: {low[0]:.1f} new pictures a second at the slowest moving part, near {z.a+low[1]:.0f} s (true speed is 24, limit {SLOW})')
    else:print('SKIP speed: not enough clear movement to judge')
    if len(l):j=jag(l);say(j<=JAG,f'edge: {j:.2f} px of jerkiness (limit {JAG})')
    if len(st):r=float(np.ptp(st));say(r<=STILL,f'still area: brightness drifts {r:.2f} (limit {STILL})')
    sys.exit(bad)
