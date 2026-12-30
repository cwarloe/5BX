"""EX01 loop: rebuild the blended join (frames 103-107) by moving the arms between clean frames 102 and 108."""
from seg import *
from scipy.interpolate import RBFInterpolator
X0,CW,CH=520,320,260
A=np.float64([[178,205],[212,165],[229,95],[233,48],[216,70],[245,62],[62,205],[57,160],[68,90],[75,31],[95,56],[60,48],[119,124],[132,201],[95,170],[147,155],[115,215]])
B=np.float64([[172,207],[192,160],[195,85],[193,40],[176,59],[204,48],[60,205],[46,160],[48,78],[50,24],[70,48],[37,38],[114,126],[129,198],[90,172],[142,155],[113,215]])
fx=np.float64([[x,y] for x in(0,80,160,240,319) for y in(255,)]+[[0,120],[319,120],[319,0],[0,0]]);A=np.vstack([A,fx]);B=np.vstack([B,fx])
L=loop(1);plate=np.median(np.stack(L[50:72]),0).astype(np.float32)[0:CH,X0:X0+CW]
def get(k):
    f=L[k][0:CH,X0:X0+CW].astype(np.float32);a=np.load(f'aud/a{k}.npy')[0:CH,X0:X0+CW].astype(np.float32)/255
    d=np.abs(f-plate).max(2);q=np.clip((cv2.GaussianBlur(d,(0,0),1)-14)/18,0,1);z=np.zeros((CH,CW),np.float32);z[0:46,25:115]=1;z[0:60,225:240]=np.maximum(z[0:60,225:240],1);z=cv2.GaussianBlur(z,(0,0),2)
    a=a*(1-z*(1-q));return f,a[...,None]
f0,a0=get(102);f1,a1=get(108)
gy,gx=np.mgrid[0:CH,0:CW];G=np.stack([gx.ravel(),gy.ravel()],1).astype(np.float64)
def warp(im,src,dst):   # backward map: for output points on dst find src
    m=RBFInterpolator(dst,src-dst,kernel='thin_plate_spline')(G)+G;m=m.astype(np.float32).reshape(CH,CW,2)
    o=cv2.remap(im,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return o if o.ndim==3 else o[...,None]
wy=np.clip((236-gy)/28,0,1)[...,None].astype(np.float32)
for i,k in enumerate(range(103,108),1):
    t=i/6;C=A*(1-t)+B*t
    al0,al1=warp(a0,A,C).clip(0,1),warp(a1,B,C).clip(0,1);p0,p1=warp(f0*a0,A,C),warp(f1*a1,B,C)
    s=np.clip((t-.3)/.4,0,1);al=al0*(1-s)+al1*s;o=plate*(1-al)+p0*(1-s)+p1*s
    x=L[k].copy();b=x[0:CH,X0:X0+CW].astype(np.float32);x[0:CH,X0:X0+CW]=(o*wy+b*(1-wy)).clip(0,255).astype(np.uint8);cv2.imwrite(f'aud/L1_{k}.png',x);L[k]=x
r=[cv2.putText(L[k][0:280,500:860].copy(),str(k),(5,270),0,1,(0,0,255),2) for k in range(101,111)]
cv2.imwrite('aud/hf.jpg',np.vstack([np.hstack(r[:5]),np.hstack(r[5:])]))
