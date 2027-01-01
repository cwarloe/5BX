import glob,os,cv2,numpy as np
from srnet import up
for p in sorted(glob.glob('uq/*.npy')):
    q='hd/'+os.path.basename(p)
    if os.path.exists(q):continue
    x=np.load(p);h,w=x.shape[:2];s=(w*3//2,h*3//2)
    y=cv2.resize(up(x),s,interpolation=cv2.INTER_AREA);b=cv2.resize(x,s,interpolation=cv2.INTER_CUBIC)
    np.save('hd/t.npy',cv2.addWeighted(y,.8,b,.2,0));os.replace('hd/t.npy',q)
