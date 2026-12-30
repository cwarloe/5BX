import sys,os,json,math
from film import *
F='/usr/share/fonts/truetype/adf/GilliusADF-%s.otf'
def ft(n,s):return ImageFont.truetype(F%n,s,layout_engine=ImageFont.Layout.BASIC)
def text(lines,base,shadow=True):
    """lines: (string,font,size,y,shade); centred"""
    im=Image.new('L',(W,H),0);sh=Image.new('L',(W,H),0);o=base.copy()
    for s,f,z,y,v in lines:
        d=ImageDraw.Draw(im);d.rectangle((0,0,W,H),fill=0);fo=ft(f,z);w=d.textlength(s,font=fo);d.text(((W-w)/2,y),s,font=fo,fill=255)
        a=cv2.GaussianBlur(np.asarray(im).astype(np.float32)/255,(0,0),.9)
        if shadow:
            b=np.roll(cv2.GaussianBlur(a,(0,0),2.5),(4,4),(0,1))[...];o=o*(1-.65*b)
        o=o*(1-a)+v*a
    return o
def patch1(x):
    s=x[495:595,1080:1200].copy();m=np.zeros(s.shape[:2],np.uint8);cv2.ellipse(m,(60,50),(36,34),0,0,360,255,-1)
    return cv2.seamlessClone(s,x,m,(1160,600),cv2.NORMAL_CLONE)
def loop(i):
    f=frames(f'aud/L{i}.mp4')
    if i==1:
        p=patch1(f[0]).astype(np.float32);m=np.zeros((H,W),np.float32);cv2.ellipse(m,(1160,600),(31,30),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),2)[...,None]
        f=[(x*(1-m)+p*m+.5).astype(np.uint8) for x in f]
    return f
def dur(n,est):
    f=f'aud/v{n}.mp3'
    return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}',shell=True)) if os.path.exists(f) else est
def fade(g,i,n,a=8,b=8):return g*min(1,(i+1)/a if a else 1,(n-i)/b if b else 1)
def leader(o):
    for i in range(24*8):
        n=8-i//24;f=(i%24)/24
        if n>=3:
            g=np.full((H,W),150,np.float32);c=(W//2,H//2)
            cv2.ellipse(g,c,(900,900),-90,0,360*(i%24+1)/24,98,-1)
            cv2.line(g,(0,H//2),(W,H//2),40,2);cv2.line(g,(W//2,0),(W//2,H),40,2)
            an=math.radians(-90+360*(i%24+1)/24);cv2.line(g,c,(int(c[0]+900*math.cos(an)),int(c[1]+900*math.sin(an))),30,3,cv2.LINE_AA)
            for r in(300,268):cv2.circle(g,c,r,235,7,cv2.LINE_AA)
            im=Image.fromarray(np.zeros((H,W),np.uint8));d=ImageDraw.Draw(im);d.text((W/2,H/2),str(n),font=ft('Bold',430),fill=255,anchor='mm')
            a=np.asarray(im)/255.;g=(g*(1-a)+18*a).astype(np.float32);k=2.
        elif i==24*6:g=np.full((H,W),240,np.float32);k=2.
        else:g=np.full((H,W),12,np.float32);k=1.2
        o.put(film(g,i,k))
def cards(o,figs):
    bg=np.full((H,W),62,np.float32);n=84
    g=text([('ROBBIE','BoldCond',150,150,232),('in','Bold',44,322,215),('CHART ONE','BoldCond',150,372,232)],bg)
    for i in range(n):o.put(film(fade(g,i,n),300+i))
    # title: multiple exposure of Robbie's own poses
    base=np.full((H,W),188,np.float32)
    for k,(m,x,op) in enumerate(figs):base=base*(1-m*op)+x*m*op
    base[560:]=22;t=text([('The Five Basic Exercises','Bold',84,590,232)],base,False)
    n=120
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);d.polygon([(0,70),(400,56),(400,206),(0,190)],fill=255);b=np.asarray(im)/255.;t=t*(1-b)+22*b
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);d.text((205,130),'5BX Plan',font=ft('BoldItalic',86),fill=255,anchor='mm');b=np.asarray(im)/255.;t=t*(1-b)+232*b
    for i in range(n):o.put(film(fade(t.astype(np.float32),i,n),400+i))
def excard(o,num,name,mins,still):
    n=78;g=cv2.GaussianBlur(bw(still),(0,0),7)*.36
    g=text([('EXERCISE','BoldCond',70,96,215),(str(num),'Bold',250,150,238),(name.upper(),'BoldCond',104,432,238),(mins,'Bold',50,568,215)],g)
    for i in range(n):o.put(film(fade(g,i,n,6,6),600+num*100+i))
