import cv2,numpy as np
from legs import fr,A
from slim import maps,ap
def g(im,x,y,w,h,z,o,t):
    c=cv2.resize(im[y:y+h,x:x+w],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
    for X in range((x+9)//10*10,x+w,10):
        b=X%50==0;cv2.line(c,((X-x)*z,0),((X-x)*z,h*z),(0,255,255) if b else (120,120,120),1)
        if b:cv2.putText(c,str(X),((X-x)*z+2,12),0,.45,(0,0,255),1)
    for Y in range((y+9)//10*10,y+h,10):
        b=Y%50==0;cv2.line(c,(0,(Y-y)*z),(w*z,(Y-y)*z),(0,255,255) if b else (120,120,120),1)
        if b:cv2.putText(c,str(Y),(2,(Y-y)*z+12),0,.45,(0,0,255),1)
    cv2.putText(c,t,(40,h*z-8),0,.7,(0,0,255),2);cv2.imwrite(o,c)
s=fr(A,184);g(s,540,110,180,570,3,'b1.jpg','C1 stand')
g(fr(A,40),540,80,200,600,3,'b2.jpg','C1 arms down')
g(fr(A,376),100,130,860,330,2,'b3.jpg','C1 pushup')
g(fr(A,300),180,280,860,330,2,'b4.jpg','C1 back ext')
import json
c=cv2.VideoCapture('C2_FULL_Robbie_Chart2_TEST.mp4');r=[]
for t in(20,30,45,52,440,455,820,828):
    c.set(0,t*1000);x=c.read()[1];r.append(cv2.putText(cv2.resize(x,(640,360)),str(t),(5,30),0,1,(0,0,255),2))
cv2.imwrite('b5.jpg',np.vstack([np.hstack(r[i:i+4]) for i in(0,4)]))
