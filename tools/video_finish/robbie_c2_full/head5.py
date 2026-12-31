"""track his head in upright clips by picture matching: several reference heads, no drift"""
import cv2,numpy as np,pickle,sys
out={};TM=[]   # (template gray, offset of cheek centre)
def add(gr,c):TM.append((gr[int(c[1])-34:int(c[1])+22,int(c[0])-24:int(c[0])+24].copy()))
for f,c0 in (('round5_s',None),('intro5_s',None),('fin5_s',None)):
    c=cv2.VideoCapture(f'c2/{f}.mp4');R=[];p=None;i=0;pos=None;low=[]
    while 1:
        k,x=c.read()
        if not k:break
        y=cv2.resize(x,(320,180),interpolation=3).astype(np.float32)
        if p is None or np.abs(y-p).mean()>=.1:
            gr=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
            if not TM:pos=np.array(eval(sys.argv[1]),float);add(gr,pos)
            x0,x1,y0,y1=(560,760,40,330) if pos is None else (int(pos[0])-60,int(pos[0])+60,max(0,int(pos[1])-80),int(pos[1])+70)
            w=gr[y0:y1,x0:x1];best=max(((lambda m:(m[1],m[3]))(cv2.minMaxLoc(cv2.matchTemplate(w,t,cv2.TM_CCOEFF_NORMED))) for t in TM[-14:]+TM[:2]),key=lambda z:z[0])
            pos=np.array([x0+best[1][0]+24,y0+best[1][1]+34],float)
            if best[0]<.86 and len(TM)<60:add(gr,pos)
            R.append((i,pos.copy(),best[0]));p=y
        i+=1
    out[f]=(i,R);print(f,i,len(R),'min match',round(min(r[2] for r in R),2),'refs',len(TM),flush=True)
    r=[]
    for j in np.linspace(0,len(R)-1,14).astype(int):
        c.set(1,R[j][0]);x=c.read()[1];q=R[j][1].astype(int);cv2.circle(x,tuple(q),2,(0,255,0),-1);r.append(cv2.resize(x[q[1]-60:q[1]+50,q[0]-55:q[0]+55],(270,270),interpolation=3))
    cv2.imwrite(f'ideas/h_{f}.jpg',np.vstack([np.hstack(r[:7]),np.hstack(r[7:])]))
pickle.dump(out,open('c2/head5.pkl','wb'))
