import cv2,numpy as np
rng=np.random.default_rng(3);NZ=cv2.GaussianBlur(rng.random((400,400)).astype(np.float32),(0,0),9);NZ=(NZ-NZ.min())/(NZ.max()-NZ.min())
def track(x):                       # x: 1062x492 crop. returns face centre/size and collar point
    b,g,r=[x[...,i].astype(np.int16) for i in range(3)]
    dark=(x.max(2)<78);col=np.arange(492)
    navy=dark&(b>=r)
    hair=dark[0:330,120:400];n=hair.sum(1);run=np.convolve(n>22,np.ones(28),'full')[27:27+len(n)]
    ys=np.where((n>22)&(run>=26))[0]
    if not len(ys):return None
    top=int(ys[0]);xs=np.where(hair[top:top+70].sum(0)>14)[0]+120
    if len(xs)<20:return None
    cx=float((xs.min()+xs.max())/2)
    # collar = first navy band below the face
    band=x[top+130:top+260,int(cx)-70:int(cx)+80];d=(band.max(2)<85);yy,xx=np.where(d)
    cy=top+130+np.percentile(yy,85) if len(yy)>40 else top+205
    kx=int(cx)-70+np.median(xx) if len(xx)>40 else cx
    return float(top),cx,float(cy),float(kx)
Y,X=np.mgrid[0:1062,0:492].astype(np.float32)
def G(cx,cy,sx,sy):return np.exp(-.5*(((X-cx)/sx)**2+((Y-cy)/sy)**2))
def apply(x,tr,s):
    if s<=.01 or tr is None:return x
    top,cx,cy,kx=tr;f=x.astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2]
    head=1/(1+np.exp(np.clip((Y-(cy-12))/6,-40,40)))
    skin=np.clip((r-b-42)/22,0,1)*np.clip((r-85)/40,0,1)*np.clip((245-r)/20,0,1)
    nearface=G(cx,top+105,48,62)
    sk=cv2.GaussianBlur(skin*head*nearface,(0,0),2)
    cheeks=G(cx-22,top+128,17,16)+G(cx+30,top+128,15,16)+.55*G(cx+4,top+115,12,18)
    fl=sk*(.12+.95*np.clip(cheeks,0,1))*s*(1-.6/(1+np.exp(np.clip(-(Y-(top+158))/5,-40,40))))
    f[...,1]*=1-.14*fl;f[...,0]*=1-.10*fl;f[...,2]*=1+.02*fl
    limb=cv2.GaussianBlur(skin*(1-head),(0,0),2)*s
    f[...,1]*=1-.035*limb;f[...,0]*=1-.03*limb
    # sheen: lift the highlights already on forehead, nose and cheekbones
    lum=f.mean(2);hi=np.clip((lum-cv2.GaussianBlur(lum,(0,0),9))/14,0,1)*sk
    f+=(hi*s*17)[...,None]
    # damp hair
    hair=(np.clip((95-x.max(2).astype(np.float32))/30,0,1))*G(cx,top+45,55,48)*head
    f*=(1-.16*cv2.GaussianBlur(hair,(0,0),1.5)*s)[...,None]
    # damp shirt below the collar, soft uneven edge
    white=cv2.GaussianBlur(np.clip((x.min(2).astype(np.float32)-120)/40,0,1),(0,0),2)
    e=G(kx+2,cy+36,34,46);oy,ox=int(cy),int(kx);n=np.zeros_like(e);y0=max(0,oy-60);x0=max(0,ox-150);h=min(400,1062-y0);w=min(300,492-x0);n[y0:y0+h,x0:x0+w]=NZ[:h,:w]
    d=np.clip((e*(.55+.9*n)-.22)/.40,0,1);below=1/(1+np.exp(np.clip(-(Y-(cy+2))/3,-40,40)))
    d=d*white*below*np.clip((s-.25)/.75,0,1)*.4
    f[...,0]*=1-.21*d;f[...,1]*=1-.19*d;f[...,2]*=1-.175*d
    return np.clip(f+.5,0,255).astype(np.uint8)
