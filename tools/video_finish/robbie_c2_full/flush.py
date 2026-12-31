"""Facial flush: colour only, on skin only, around a tracked cheek. strength 0 = as filmed, 1 = strong."""
import cv2,numpy as np
def flush(x,c,s,r=(36,28)):
    if abs(s)<.02:return x
    cx,cy=c;hx,hy=int(r[0]*2.1),int(r[1]*2.5);x0,y0=max(0,int(cx)-hx),max(0,int(cy)-hy);q=x[y0:y0+2*hy,x0:x0+2*hx];h,w=q.shape[:2]
    lab=cv2.cvtColor(q.astype(np.float32)/255,cv2.COLOR_BGR2LAB);yy,xx=np.mgrid[y0:y0+h,x0:x0+w];W=np.exp(-(((xx-cx)/r[0])**2+((yy-cy)/r[1])**2)**1.5)
    L,a,b=cv2.split(lab);k=((L>34)&(a>5)&(a<34)&(b>4)&(b<36)).astype(np.float32);W=(W*cv2.GaussianBlur(k,(0,0),1.1 if r[0]<24 else 2.2)).astype(np.float32)*s
    lab[...,1]+=8*W;lab[...,0]-=2.2*W;lab[...,2]+=1.2*W;o=x.copy();o[y0:y0+h,x0:x0+w]=(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255+.5).clip(0,255).astype(np.uint8);return o
