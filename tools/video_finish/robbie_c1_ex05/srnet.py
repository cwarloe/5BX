import torch,torch.nn as nn,torch.nn.functional as F,numpy as np
torch.set_num_threads(2)
class S(nn.Module):
    def __init__(s,nf=64,nc=32,u=4):
        super().__init__();s.u=u;b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc):b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*u*u,3,1,1)];s.body=nn.ModuleList(b);s.up=nn.PixelShuffle(u)
    def forward(s,x):
        o=x
        for m in s.body:o=m(o)
        return s.up(o)+F.interpolate(x,scale_factor=s.u,mode='nearest')
a=torch.load('sr/g.pth',map_location='cpu',weights_only=True)['params'];b=torch.load('sr/gw.pth',map_location='cpu',weights_only=True)['params']
D=.35   # lower = keep more real texture
net=S();net.load_state_dict({k:D*a[k]+(1-D)*b[k] for k in a});net.eval()
def up(img):
    with torch.inference_mode():
        x=torch.from_numpy(img[...,::-1].copy()).permute(2,0,1)[None].float()/255
        y=net(x)[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]
    return (y*255+.5).astype(np.uint8)
