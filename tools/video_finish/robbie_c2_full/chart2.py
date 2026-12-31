"""Chart 2 film, from the approved storyboard. Needs c2/L1..L4.mp4 (24 fps loops) and c2/round5.mp4 (60 fps run+jumps round). Reuses Chart 1 leader, intro and finish."""
from lead import *
from board import at
import shutil
man=[];parts=[];t=0.
def cat(n,f,d):
    global t
    parts.append(f);man.append([n,round(t,3),round(d,3)]);t+=d
def seg(n,fn,crf=20):
    o=Out(f'c2a/{n}.mp4',crf);fn(o);o.close();cat(n,f'{n}.mp4',o.n/60)
def grab(f,a,n):
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_FRAMES,int(a*60));o=[];j=0
    while len(o)<n:
        k,x=c.read()
        if not k:break
        if j>=len(o)*2.5:o.append(x)
        j+=1
    return o
ad=lambda n:float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 aud2/{n}.mp3',shell=True))
flen=lambda f:float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}',shell=True))
tc=cv2.cvtColor(cv2.imread('C2_YouTube_Thumbnail_Robbie_DRAFT.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)-16
L={i:frames(f'c2/L{i}_s.mp4') for i in(2,3,4)};L60=frames('c2/L1_v5.mp4');L[1]=[L60[min(round(i*2.5),len(L60)-1)] for i in range(round(len(L60)/2.5))];RJ='c2/round5_s.mp4';info=json.load(open('c2/round5.json'))
secs=json.load(open('/home/claude/5bx/data/5bx-charts.json'))['timing']['secondsPerExercise']
shutil.copy('aud/h_leader.mp4','c2a/leader.mp4');cat('leader','leader.mp4',flen('c2a/leader.mp4'))
seg('title',lambda o:[o.put(film(fade(tc,i,192,8,8),400+i)) for i in range(192)])
F=grab('p_fin.mp4',0,142);last=F[-1];cyc=lambda v,a,n:[v[(a+i)%len(v)] for i in range(n)]
v0=ad('v0');cl=round((13.9+.9)/5*24)
op=cyc(L[1],14,cl)+cyc(L[2],json.load(open('c2/marks.json')).get('L2clip',0),cl)+cyc(L[3],10,cl)+cyc(L[4],8,cl)+grab(RJ,20,cl)+grab('p_intro.mp4',0,190)+F;n=round((v0+.9+.6)*24);op=op[:n]+[last]*max(0,n-len(op))
seg('open',lambda o:[o.put(film(bw(x),5000+i,.75)) for i,x in enumerate(op)])
N=['Toe touching','Sit-up','Back extension','Push-up','Running in place'];mk=json.load(open('c2/marks.json'))
ST=[L[i][mk[f'hero{i}']] for i in(1,2,3,4)]+[at(RJ,20.1)]
def card(o,i):
    g=cv2.GaussianBlur(bw(ST[i-1]),(0,0),7)*.36;g=text([('CHART 2','BoldCond',96,196,215),(N[i-1].upper(),'BoldCond',150,318,238)],g)
    for k in range(78):o.put(film(fade(g,k,78,6,6),600+i*100+k))
for i in range(1,6):
    seg(f'card{i}',lambda o:card(o,i));D=round((ad(f'v{i}')+.65-3.25)*24)
    if i<5:
        dm=cyc(L[i],0,D);seg(f'demo{i}',lambda o:[o.put(film(bw(x),1000*i+k,.75)) for k,x in enumerate(dm)])
        n1=len(L60)/60 if i==1 else len(L[i])/24;r=max(1,round(secs[i-1]/n1));o=Out(f'c2a/loop{i}.mp4',15);print(N[i-1],r,'reps loop',round(r*n1,1))
        for q in range(r):                                  # one continuous take: no step at each restart
            t0=t+o.n/60
            if i==1:
                for x in L60:o.p.stdin.write(x.tobytes());o.n+=1
            else:
                for x in L[i]:o.put(x)
            man.append([f'ex{i}',round(t0,3),round(n1,3)])
        o.close();parts.append(f'loop{i}.mp4');t+=o.n/60
    else:
        a=int(D*.36);js=info['js'];b=D-a
        dm=grab(RJ,20,a)+grab(RJ,js-1.2,b);dm+=grab(RJ,20,D-len(dm)) if len(dm)<D else []
        seg('demo5',lambda o:[o.put(film(bw(x),7000+k,.75)) for k,x in enumerate(dm)])
        [shutil.copy(f'c2/{f}_s.mp4',f'c2a/{f}.mp4') for f in('intro5','fin5')]
        shutil.copy(RJ,'c2a/round5.mp4');rd=flen(RJ);I5=flen('c2/intro5_s.mp4');cat('ex5','intro5.mp4',I5)
        q=round((secs[4]-I5)/rd);print('rounds',q,round(q*rd+I5,1))
        for _ in range(q):cat('ex5','round5.mp4',rd)
        cat('fin','fin5.mp4',flen('c2/fin5_s.mp4'))
def end(o):
    c=last.astype(np.float32);s=bw(last);te=text([('THE END','BoldCond',230,214,245)],tc*.38);v9=ad('v9');n=round((v9+8)*24);a0=round((v9-1.9)*24);a1=a0+72
    for i in range(n):
        if i<a0:g=s
        elif i<a1:q=min(1,(i-a0)/20);g=s*(1-q)+tc*q
        else:q=min(1,(i-a1)/14);g=tc*(1-q)+te*q
        if i>n-34:g=g*max(0,(n-6-i)/28)
        x=film(g.astype(np.float32),20000+i,.75 if i<a0 else 1.)
        if i<14:q=(i+1)/15;x=(c*(1-q)+x*q).astype(np.uint8)
        o.put(x)
seg('end',end)
open('c2a/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.check_call('ffmpeg -v error -y -f concat -safe 0 -i c2a/list.txt -c copy c2a/pic.mp4'.split());json.dump(man,open('c2a/pic.json','w'))
seen=set();print('%d:%05.2f'%divmod(t,60));[print(n,'%d:%05.2f'%divmod(a,60)) or seen.add(n) for n,a,_ in man if n not in seen]
