from seg import *
from matte_fn import mt
R=lambda n:cv2.resize(cv2.imread(f'c2/{n}'),(W,H),interpolation=cv2.INTER_AREA)
import sys
MAIN=sys.argv[1] if len(sys.argv)>1 else 'F_EX05_out.jpg'   # swap for the full-size still when it is available
S=1.02
def cut(fr,dx,dy=0,s=S):
    m=cv2.GaussianBlur(mt(fr).astype(np.float32)/255,(0,0),.8);A=np.float32([[s,0,dx],[0,s,dy]])
    return cv2.warpAffine(m,A,(W,H),flags=cv2.INTER_CUBIC).clip(0,1)[...,None],cv2.warpAffine(fr,A,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)
bg=np.zeros((H,W,3),np.float32);bg[:]=(186,220,236)          # warm cream, BGR
g=np.exp(-(((xx-980)/420)**2+((yy-330)/380)**2))[...,None];bg=bg+(255-bg)*g*.55
for fr,dx,op in((R('flow/C2_EX01_1_arms_up.jpg'),420,.34),(R('F_EX01_flat.jpg'),150,.34)):
    m,x=cut(fr,dx,-14)
    k=cv2.morphologyEx((m[...,0]>.4).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)));n,lb,st,_=cv2.connectedComponentsWithStats(k)
    k=cv2.dilate((lb==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5)));m=m*cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)[...,None]
    if dx==420:                                                    # ceiling lamp behind his hand: keep only the fingers there
        q=np.zeros((H,W),np.float32);cv2.fillPoly(q,[np.array([(995,36),(996,19),(1002,17),(1004,10),(1009,9),(1012,8),(1017,8),(1019,12),(1024,12),(1025,24),(1023,36)])],1.);q=cv2.GaussianBlur(q,(0,0),.8)
        m[0:34,975:1050,0]*=q[0:34,975:1050]
    b=np.repeat(bw(x.clip(0,255).astype(np.uint8))[...,None],3,2)*np.float32([.86,.96,1.03]);bg=bg*(1-m*op)+b*m*op
m,x=cut(R(MAIN),345,-14);k=(m[...,0]>.5).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(k);k=cv2.dilate((lb==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5)));m=m*k[...,None];sh=cv2.GaussianBlur(np.roll(m[...,0],(8,10),(0,1)),(0,0),9)[...,None];bg=bg*(1-.22*sh)
bg=bg*(1-m)+np.clip((x-128)*1.08+134,0,255)*m
im=Image.fromarray(cv2.cvtColor(bg.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2RGB));d=ImageDraw.Draw(im)
navy=(24,34,66);red=(196,40,32);cream=(250,240,214)
d.text((28,212),'5BX',font=ft('Bold',400),fill=red,anchor='lm',stroke_width=8,stroke_fill=red)
d.text((38,478),'CHART 2',font=ft('BoldCond',196),fill=navy,anchor='lm',stroke_width=3,stroke_fill=navy)
d.rectangle((0,600,W,H),fill=navy);d.text((40,660),'11-MINUTE FOLLOW-ALONG WORKOUT',font=ft('BoldCond',68),fill=cream,anchor='lm')
o=np.asarray(im).astype(np.float32)+GR[0][...,None]*.35;Image.fromarray(o.clip(0,255).astype(np.uint8)).save('C2_YouTube_Thumbnail_Robbie_v2.png')
im.resize((246,138)).save('aud2/th_s.png')
