import cv2,numpy as np
from legs import fr,A
# name,file,time,hem centre,knee centre,ankle(sock top) centre, head height px   (1280x720 coords)
L=[('C1 situp',A,264,(733,472),(822,455),(965,478),119),
('C1 lie',A,232.5,(733,472),(822,472),(965,484),118),
('C2 sit',"c2/L2.mp4",2.8,(672,506),(582,503),(480,555),126),
('C2 lie',"c2/L2.mp4",0,None,None,None,0),
('C1 legback',A,300,None,None,None,0),
('C2 back ext',"c2/L3.mp4",0,(805,450),(850,440),(945,415),149),
('C2 pushup',"c2/L4.mp4",0,(790,400),(840,400),(925,398),140)]
if __name__=='__main__':
    R=[]
    for n,f,t,h,k,a,H in L:
        im=fr(f,t)
        if h is None:
            cv2.imwrite('z_'+n.replace(' ','_')+'.png',im);continue
        for p,q,w in((h,k,'thigh'),(k,a,'calf')):
            p=np.array(p,float);q=np.array(q,float);d=q-p;l=np.hypot(*d);u=d/l;v=np.array([-u[1],u[0]]);
            if v[1]<0:v=-v
            z=3;W=int(l+30)*z;Q=140*z
            M=np.float32([[u[0]/z,v[0]/z,p[0]-15*u[0]-70*v[0]],[u[1]/z,v[1]/z,p[1]-15*u[1]-70*v[1]]])
            c=cv2.warpAffine(im,M,(W,Q),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
            for y in range(0,Q,30):cv2.line(c,(0,y),(W,y),(0,255,255) if y%150==0 else (110,110,110),1);cv2.putText(c,str(y//3),(0,y+10),0,.35,(0,0,255),1)
            for x in range(0,W,30):cv2.line(c,(x,0),(x,Q),(110,110,110),1);cv2.putText(c,str(x//3),(x,10),0,.35,(255,0,0),1)
            cv2.putText(c,f'{n} {w} H{H}',(20,Q-8),0,.55,(0,0,255),2);R.append(c)
    rows=[]
    for i in range(0,len(R),4):
        r=np.hstack(R[i:i+4]);rows.append(r)
    m=max(r.shape[1] for r in rows);cv2.imwrite('legs2.jpg',np.vstack([cv2.copyMakeBorder(r,0,0,0,m-r.shape[1],0) for r in rows]))
    cv2.imwrite('z.jpg',np.vstack([cv2.imread('z_C2_lie.png'),cv2.imread('z_C1_legback.png')]))
