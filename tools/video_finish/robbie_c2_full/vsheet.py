import cv2,sys,numpy as np
f,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);x0,y0,w,h=map(int,sys.argv[4:8]) if len(sys.argv)>7 else (440,0,460,720)
c=cv2.VideoCapture(f);N=int(c.get(7));r=[]
for i in np.linspace(0,N-1,n).astype(int):
    c.set(1,int(i));k,x=c.read()
    if k:r.append(cv2.putText(cv2.resize(x[y0:y0+h,x0:x0+w],None,fx=.62,fy=.62,interpolation=3),str(i),(4,26),0,.8,(0,0,255),2))
C=8
while len(r)%C:r.append(r[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+C]) for i in range(0,len(r),C)]))
