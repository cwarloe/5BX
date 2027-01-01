"""Chart 1 sit-up: same fixed leg warp, side view (TEST preview)"""
import cv2,numpy as np
from slim import leg,gx,gy,ap,maps
from legs import fr,A
def maps1(k):
    fx,fy=leg([(690,425),(735,430),(790,432),(830,434),(880,442),(950,452)],[34,34,28,24,24,20],[0,.10,.10,.03,.05,0],24,k)
    nx,ny=leg([(690,470),(735,472),(780,464),(822,459),(885,481),(962,477)],[42,39,32,28,26,21],[0,.17,.16,.05,.10,0],30,k)
    mx,my=gx+nx,gy+ny
    return mx+cv2.remap(fx,mx,my,1),my+cv2.remap(fy,mx,my,1)
if __name__=='__main__':
    M=maps1(1);r=[]
    for t in(264,232.5):
        a=fr(A,t);r.append([a,ap(a,M)])
    b=fr('c2/L2.mp4',2.8);r.append([b,ap(b,maps(1)),ap(b,maps(1.45))])
    def lab(x,t):
        x=x.copy();cv2.putText(x,t,(14,34),0,.9,(0,0,0),5);cv2.putText(x,t,(14,34),0,.9,(255,255,255),2);return x
    c=lambda x:x[150:560,225:1105]
    cv2.imwrite('C1_EX02_Legs_Compare.png',np.vstack([np.hstack([lab(c(r[i][0]),'CHART 1 NOW'),lab(c(r[i][1]),'CHART 1 SLIMMER')]) for i in(0,1)]))
    z=lambda x:cv2.resize(x[400:530,660:960],None,fx=3,fy=3,interpolation=2)
    k=np.hstack([z(r[0][0]),z(r[0][1])])
    for y in range(0,390,30):cv2.line(k,(0,y),(k.shape[1],y),(120,120,120),1);cv2.putText(k,str(400+y//3),(0,y+10),0,.4,(0,0,255),1)
    cv2.imwrite('c1z.jpg',k)
