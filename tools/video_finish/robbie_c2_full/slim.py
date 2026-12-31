"""Slim the legs in the locked-camera sit-up: one fixed, smooth warp for every frame. No regeneration, no smoothing."""
import cv2,numpy as np,subprocess,sys
gy,gx=np.mgrid[0:720,0:1280].astype(np.float32)
ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def leg(P,T,R,m,k):
    """P axis points, T half thickness, R reduction at each point, m falloff px"""
    P=np.float32(P);best=np.full(gx.shape,1e9,np.float32);S=np.zeros_like(best);TT=S.copy();RR=S.copy()
    seg=np.hypot(*(P[1:]-P[:-1]).T);
    # dense axis, smooth normals
    u=np.concatenate([[0],np.cumsum(seg)]);t=np.linspace(0,u[-1],160)
    ax=np.stack([np.interp(t,u,P[:,0]),np.interp(t,u,P[:,1])],1).astype(np.float32);K=cv2.getGaussianKernel(31,8)[:,0]
    ax=np.stack([np.convolve(np.pad(ax[:,i],15,mode='reflect',reflect_type='odd'),K,'valid') for i in(0,1)],1)
    d=np.gradient(ax,axis=0);d/=np.hypot(*d.T)[:,None];n=np.stack([-d[:,1],d[:,0]],1);n*=np.sign(n[:,1:2])
    th=np.interp(t,u,T);rr=np.interp(t,u,R)*k;NX=S.copy();NY=S.copy()
    for i in range(160):
        D=np.hypot(gx-ax[i,0],gy-ax[i,1]);b=D<best;best[b]=D[b]
        s=(gx-ax[i,0])*n[i,0]+(gy-ax[i,1])*n[i,1]
        S[b]=s[b];TT[b]=th[i];RR[b]=rr[i];NX[b]=n[i,0];NY[b]=n[i,1]
    end=1-ss((np.sqrt(np.maximum(best**2-S**2,0)))/25)   # fade past the ends
    g=RR/(1-RR);Tn=TT*(1-RR);a=np.abs(S)
    off=np.where(a<Tn,g*a,g*Tn*(1-ss((a-Tn)/m)))*np.sign(S)*end
    q=lambda x:cv2.GaussianBlur(x.astype(np.float32),(0,0),2.5)
    return q(off*NX),q(off*NY)
def maps(k):
    # far leg first, near leg on top of it
    fx,fy=leg([(655,450),(596,461),(520,478),(455,502),(392,520)],[36,30,24,24,17],[0,.17,.05,.13,0],30,k)
    nx,ny=leg([(735,500),(672,508),(622,503),(578,508),(530,533),(478,556)],[52,42,37,28,30,22],[0,.19,.18,.05,.15,0],34,k)
    mx,my=gx+nx,gy+ny
    return mx+cv2.remap(fx,mx,my,1),my+cv2.remap(fy,mx,my,1)
def ap(im,M):return cv2.remap(im,M[0],M[1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    from legs import fr
    M1,M2=maps(1),maps(1.45);r=[]
    for t in(2.8,0):
        a=fr('c2/L2.mp4',t);r.append(np.hstack([x[90 if t else 330:640,200:850] for x in(a,ap(a,M1),ap(a,M2))]))
    cv2.imwrite('slim.jpg',np.vstack(r))
