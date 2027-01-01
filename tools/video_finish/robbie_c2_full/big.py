import cv2,sys,numpy as np
f,o=sys.argv[1:3];ix=[int(i) for i in sys.argv[3].split(',')];n=int(sys.argv[4])
c=cv2.VideoCapture(f);F=[]
while 1:
    k,x=c.read()
    if not k:break
    F.append(x)
print(f,len(F));r=[cv2.putText(cv2.resize(F[min(i,len(F)-1)][10:700,530:790],None,fx=1.05,fy=1.05),str(i),(5,28),0,1,(0,0,255),2) for i in ix]
while len(r)%n:r.append(r[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
