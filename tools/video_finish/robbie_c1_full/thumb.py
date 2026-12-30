from seg import *
from matte_fn import mt
L=loop(1);S=1.02
def cut(fr,dx,dy=0,s=S):
    m=cv2.GaussianBlur(mt(fr).astype(np.float32)/255,(0,0),.8);A=np.float32([[s,0,dx],[0,s,dy]])
    return cv2.warpAffine(m,A,(W,H),flags=cv2.INTER_CUBIC).clip(0,1)[...,None],cv2.warpAffine(fr,A,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)
bg=np.zeros((H,W,3),np.float32);bg[:]=(186,220,236)          # warm cream, BGR
g=np.exp(-(((xx-980)/420)**2+((yy-330)/380)**2))[...,None];bg=bg+(255-bg)*g*.55
for fr,dx,op in((L[42],480,.38),(L[126],285,.38)):
    m,x=cut(fr,dx,-14)
    if dx==480:
        k=((m[...,0]>.5)).astype(np.uint8);k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((17,17))),np.ones((9,9)));m=m*cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)[...,None]
    b=np.repeat(bw(x.clip(0,255).astype(np.uint8))[...,None],3,2)*np.float32([.86,.96,1.03]);bg=bg*(1-m*op)+b*m*op
m,x=cut(L[150],385,-14);k=(m[...,0]>.5).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(k);k=cv2.dilate((lb==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5)));m=m*k[...,None];sh=cv2.GaussianBlur(np.roll(m[...,0],(8,10),(0,1)),(0,0),9)[...,None];bg=bg*(1-.22*sh)
bg=bg*(1-m)+np.clip((x-128)*1.08+134,0,255)*m
im=Image.fromarray(cv2.cvtColor(bg.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2RGB));d=ImageDraw.Draw(im)
navy=(24,34,66);red=(196,40,32);cream=(250,240,214)
d.text((28,212),'5BX',font=ft('Bold',400),fill=red,anchor='lm',stroke_width=8,stroke_fill=red)
d.text((40,480),'CHART ONE',font=ft('BoldCond',150),fill=navy,anchor='lm',stroke_width=3,stroke_fill=navy)
d.rectangle((0,600,W,H),fill=navy);d.text((40,660),'11-MINUTE FOLLOW-ALONG WORKOUT',font=ft('BoldCond',68),fill=cream,anchor='lm')
o=np.asarray(im).astype(np.float32)+GR[0][...,None]*.35;Image.fromarray(o.clip(0,255).astype(np.uint8)).save('C1_YouTube_Thumbnail_Robbie.png')
im.resize((246,138)).save('aud/th_s.png')
