exec(open('ex5f.py').read().split("def build(loops)")[0])
YY,XX=np.mgrid[0:720,0:1280].astype(np.float32)
def shift(img,cx,dx):          # slide one planted foot sideways, fading out up the shin
    if abs(dx)<.3:return img
    y0,y1,x0,x1=520,680,int(cx)-75,int(cx)+75
    yy,xx=YY[y0:y1,x0:x1],XX[y0:y1,x0:x1]
    wy=np.clip((yy-528)/64,0,1);wy=wy*wy*(3-2*wy)*np.clip((672-yy)/22,0,1)
    a=np.abs(xx-(cx+dx));wx=np.clip((56-a)/22,0,1);wx=wx*wx*(3-2*wx)
    o=img.copy();o[y0:y1,x0:x1]=cv2.remap(img,xx-dx*wx*wy,yy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return o
A_={41:597,42:593,43:588,44:584,45:580,46:578,47:578,48:578,49:579,50:582,51:584,52:587}
B_={21:554,22:549,23:545,24:543,25:541,26:541,27:541,28:542,29:543,30:545,31:547}
HS=list(HP)
for i,x in A_.items():HS[i]=shift(HP[i],x,(590-x)*(1 if 42<=i<=51 else .5))
for i,x in B_.items():HS[i]=shift(HP[i],x,(547-x)*(1 if 22<=i<=30 else .5))
NS=[shift(x,542+(i>1)*(i-1),max(0,5-i)) for i,x in enumerate(N2[:6])]+N2[6:]
def build(loops):
    o=[]
    def add(x):o.extend(x)
    add(T2[85:a1[0]-1]);cur=a1[1]+2;add(g.morph(T2[a1[0]-2],R[cur],3))
    if loops:
        for _ in range(loops):
            add(R[cur:lo[0]-1]);add(g.morph(R[lo[0]-2],R[lo[1]+2],3));cur=lo[1]+2
        add(R[cur:l2[0]-1]);add(g.morph(R[l2[0]-2],R[l2[1]+2],3));cur=l2[1]+2
    add(R[cur:c1[0]-1]);add(g.morph(R[c1[0]-2],T1[c1[1]+2],3))
    add(T1[c1[1]+2:100]);js=len(o);add(N1[:67]);add(g.morph(N1[66],HP[29],3))
    add(HP[29:34]+HS[34:60])
    for _ in range(3):add(HS[20:60])
    add(HS[20:29]);add(g.morph(HS[28],NS[0],2));xs=len(o);add(NS)
    return o,js,xs
def speeds(n,js,xs):
    K=[(0,1),(js+39,1),(js+44,1.1),(js+48,1.24),(js+58,1.26),(js+65,1.45),(js+71,1.55),(xs+17,1.55),(xs+28,1),(n,1)]
    return np.interp(np.arange(n),*zip(*K))
