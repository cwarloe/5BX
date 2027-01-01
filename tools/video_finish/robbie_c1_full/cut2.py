"""Revised cut from the approved storyboard. Reuses the demo and exercise segments built by chart1.py."""
from lead import *
from board import excard2,at
old=json.load(open('aud/pic_full.json')) if not os.path.exists('aud/v1_full.json') else json.load(open('aud/v1_full.json'))
if not os.path.exists('aud/v1_full.json'):json.dump(old,open('aud/v1_full.json','w'))
man=[];parts=[];t=0.
def cat(n,f,d):
    global t
    parts.append(f);man.append([n,round(t,3),round(d,3)]);t+=d
def seg(n,fn):
    o=Out(f'aud/h_{n}.mp4');fn(o);o.close();cat(n,f'h_{n}.mp4',o.n/60)
def grab(f,a,n):
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_FRAMES,int(a*60));o=[];j=0
    while len(o)<n:
        k,x=c.read()
        if not k:break
        if j>=len(o)*2.5:o.append(x)
        j+=1
    return o
def leader(o):
    T,D=target(),dots()
    for i in range(41):
        g=T*(1 if i%11 else .8)
        if i<3:g=np.full((H,W),225,np.float32)*(1-i/4)
        o.put(film(g,i,2.))
    for i in range(7):o.put(film(D if i<5 else np.full((H,W),12,np.float32),50+i,2.))
    for i in range(72):
        n=3-i//24;f=(i%24+1)/24;g=np.full((H,W),150,np.float32);c=(W//2,H//2);cv2.ellipse(g,c,(900,900),-90,0,360*f,98,-1)
        cv2.line(g,(0,H//2),(W,H//2),40,2);cv2.line(g,(W//2,0),(W//2,H),40,2);an=math.radians(-90+360*f);cv2.line(g,c,(int(c[0]+900*math.cos(an)),int(c[1]+900*math.sin(an))),30,3,cv2.LINE_AA)
        for r in(300,268):cv2.circle(g,c,r,235,7,cv2.LINE_AA)
        im=Image.fromarray(np.zeros((H,W),np.uint8));ImageDraw.Draw(im).text((W/2,H/2),str(n),font=ft('Bold',430),fill=255,anchor='mm');a=np.asarray(im)/255.
        o.put(film((g*(1-a)+18*a).astype(np.float32),100+i,2.))
tc=cv2.cvtColor(cv2.imread('C1_YouTube_Thumbnail_Robbie.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)-16
L={i:loop(i) for i in(1,2,3,4)}
seg('leader',leader);seg('title',lambda o:[o.put(film(fade(tc,i,192,8,8),400+i)) for i in range(192)])
F=grab('p_fin.mp4',0,142);last=F[-1]
op=L[1][16:99]+L[2][38:121]+L[3][98:181]+L[4][8:91]+grab('p2_round.mp4',20,83)+grab('p_intro.mp4',0,190)+F;op+=[last]*(759-len(op));print('open',len(op))
seg('open',lambda o:[o.put(film(bw(x),5000+i,.75)) for i,x in enumerate(op)])
N=['Toe touching','Partial sit-up','Leg raise','Knee push-up','Running in place'];ST=[L[1][126],L[2][70],L[3][150],L[4][25],at('p2_round.mp4',20.1)]
def card(o,i):
    g=cv2.GaussianBlur(bw(ST[i-1]),(0,0),7)*.36;g=text([('CHART 1','BoldCond',96,196,215),(N[i-1].upper(),'BoldCond',150,318,238)],g)
    for k in range(78):o.put(film(fade(g,k,78,6,6),600+i*100+k))
dd={}
for n,_,d in old:dd.setdefault(n,[]).append(d)
for i in range(1,6):
    seg(f'card{i}',lambda o:card(o,i));cat(f'demo{i}',f'g_demo{i}.mp4',dd[f'demo{i}'][0])
    if i<5:
        for d in dd[f'ex{i}']:cat(f'ex{i}',f'g_loop{i}.mp4',d)
    else:
        cat('ex5','../p_intro.mp4',475/60)
        for _ in range(4):cat('ex5','../p2_round.mp4',5317/60)
        cat('fin','../p_fin.mp4',355/60)
def end(o):
    c=last.astype(np.float32);s=bw(last)
    te=text([('THE END','BoldCond',230,214,245)],tc*.38);n=413;a0,a1=149,221   # smile, card, card + The End
    for i in range(n):
        if i<a0:g=s
        elif i<a1:q=min(1,(i-a0)/20);g=s*(1-q)+tc*q
        else:q=min(1,(i-a1)/14);g=tc*(1-q)+te*q
        if i>n-34:g=g*max(0,(n-6-i)/28)
        x=film(g.astype(np.float32),20000+i,.75 if i<a0 else 1.)
        if i<14:q=(i+1)/15;x=(c*(1-q)+x*q).astype(np.uint8)
        o.put(x)
seg('end',end)
open('aud/list2.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.check_call('ffmpeg -v error -y -f concat -safe 0 -i aud/list2.txt -c copy aud/pic_full.mp4'.split());json.dump(man,open('aud/pic_full.json','w'))
seen=set();print(t);[print(n,'%d:%05.2f'%divmod(a,60)) or seen.add(n) for n,a,_ in man if n not in seen]
