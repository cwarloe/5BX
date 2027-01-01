from seg import *
from matte_fn import mt
L=loop(1);cv2.imwrite('aud/wm2.png',cv2.resize(L[0][500:700,1020:1280],None,fx=3,fy=3))
figs=[]
def add(fr,op,dx=0):
    m=cv2.GaussianBlur(mt(fr).astype(np.float32)/255,(0,0),1);A=np.float32([[.86,0,1280*.07+dx],[0,.86,-4]])
    figs.append((cv2.warpAffine(m,A,(W,H)),cv2.warpAffine(bw(fr),A,(W,H)),op))
add(L[42],.42,60);add(L[126],.42,-70);add(L[84],.42,10);add(L[0],.97)
np.save('aud/figs.npy',np.array([[m*op,x] for m,x,op in figs],np.float16))
class S:
    def __init__(s):s.f=[]
    def put(s,x):s.f.append(x)
o=S();leader(o);a=[o.f[10],o.f[40],o.f[100]];o=S();cards(o,figs);a+=[o.f[40],o.f[150]]
o=S();excard(o,1,'Toe touching','Two minutes',L[126]);a+=[o.f[40]]
cv2.imwrite('aud/k.jpg',np.vstack([np.hstack(a[:2]),np.hstack(a[2:4]),np.hstack(a[4:])])[::2,::2])
