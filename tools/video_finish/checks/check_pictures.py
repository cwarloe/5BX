"""BEFORE paying for a clip: are the planted hands and feet in the same place in the start and end pictures?
python3 check_pictures.py start.jpg end.jpg "near toe:952,455" "far toe:876,438" "near hand:520,556" ...   (points on the 1280x720 start picture)
PASS = every point moved 4 px or less. Chart 2's first push-up failed because this was never checked."""
import sys,cv2,numpy as np
def moved(a,b,pts,limit=4,half=(26,15),reach=(60,30)):
    f=lambda x:cv2.cvtColor(cv2.resize(x,(1280,720),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY);a,b=f(a),f(b);o=[]
    for n,(x,y) in pts.items():
        t=a[y-half[1]:y+half[1],x-half[0]:x+half[0]];x0,y0=max(0,x-half[0]-reach[0]),max(0,y-half[1]-reach[1]);w=b[y0:y+half[1]+reach[1],x0:x+half[0]+reach[0]]
        _,v,_,p=cv2.minMaxLoc(cv2.matchTemplate(w,t,cv2.TM_CCOEFF_NORMED));dx,dy=x0+p[0]+half[0]-x,y0+p[1]+half[1]-y;d=float(np.hypot(dx,dy));o.append((n,dx,dy,round(v,2),'PASS' if d<=limit and v>=.6 else 'FAIL'))
    return o
if __name__=='__main__':
    P={s.split(':')[0]:tuple(map(int,s.split(':')[1].split(','))) for s in sys.argv[3:]};assert P,'name at least one planted point'
    R=moved(cv2.imread(sys.argv[1]),cv2.imread(sys.argv[2]),P)
    for n,dx,dy,v,r in R:print(f'{r} {n}: moved {dx:+d} across, {dy:+d} down (match {v})')
    sys.exit(any(r[4]=='FAIL' for r in R))
