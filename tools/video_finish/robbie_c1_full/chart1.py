"""Chart 1 film picture build. python chart1.py [full]   (preview by default). Uses aud/vN.mp3 lengths when present, else estimates."""
from seg import *
full='full' in sys.argv
EX=[('Toe touching','Two minutes',22),('Partial sit-up','One minute',19),('Leg raise','One minute',19),('Knee push-up','One minute',19),('Running in place','Six minutes',24)]
secs=json.load(open('/home/claude/5bx/data/5bx-charts.json'))['timing']['secondsPerExercise']
CARD=78/24;LEADIN=.5
man=[];parts=[];t=0.
def seg(name,fn):
    global t
    o=Out(f'aud/g_{name}.mp4');fn(o);o.close();parts.append(f'g_{name}.mp4');man.append([name,round(t,3),round(o.n/60,3)]);t+=o.n/60
def cat(name,f,d):
    global t
    parts.append(f);man.append([name,round(t,3),round(d,3)]);t+=d
def grab(f,a,n): # n 24fps frames from 60fps file, from second a
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_FRAMES,int(a*60));o=[];j=0
    while len(o)<n:
        k,x=c.read()
        if not k:break
        if j>=len(o)*2.5:o.append(x)
        j+=1
    return o
def mono(o,fr,seed):
    for i,x in enumerate(fr):o.put(film(bw(x),seed+i,.75))
arr=np.load('aud/figs.npy').astype(np.float32);figs=[(m,x,1.) for m,x in arr]
seg('leader',leader);seg('title',lambda o:cards(o,figs))
L={i:loop(i) for i in(1,2,3,4)}
N=int(round((dur(0,34)+1)*24))
shots=[L[1][:110],grab('p2_round.mp4',10,96),L[4][10:110],L[3][:100],grab('p_intro.mp4',.2,150),L[2][:130],grab('p2_round.mp4',80,96),L[1][20:]]
op=[x for s in shots for x in s];op=(op+op)[:N];seg('open',lambda o:mono(o,op,5000))
for i,(name,mins,est) in enumerate(EX,1):
    D=int(round((dur(i,est)+LEADIN-CARD+.15)*24))
    if i<5:
        n=len(L[i]);still=L[i][{1:126,2:70,3:150,4:25}[i]];demo=[L[i][(k-D)%n] for k in range(D)]
    else:
        a=int(D*.45);b=int(D*.36);still=grab('p2_round.mp4',20.1,1)[0]
        demo=grab('p2_round.mp4',20,a)+grab('p2_round.mp4',79.5,b)+grab('p2_round.mp4',30,D-a-b)
    seg(f'card{i}',lambda o:excard(o,i,name,mins,still));seg(f'demo{i}',lambda o:mono(o,demo,6000+i*1000))
    if i<5:
        o=Out(f'aud/g_loop{i}.mp4',15)
        # two repeats so 24->60 cadence closes on a whole frame count
        for x in L[i]*2:o.put(x)
        o.close();d2=o.n/60;r=max(1,round(secs[i-1]/d2)) if full else 1
        for k in range(r):cat(f'ex{i}',f'g_loop{i}.mp4',d2)
    else:
        cat('ex5','../p_intro.mp4',475/60)
        if full:
            for k in range(4):cat('ex5','../p2_round.mp4',5317/60)
        else:
            subprocess.check_call('ffmpeg -v error -y -ss 74 -i p2_round.mp4 -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -video_track_timescale 15360 aud/g_r5.mp4'.split())
            cat('ex5','g_r5.mp4',88.617-74)
        cat('fin','../p_fin.mp4',355/60)
def end(o):
    f=grab('p_fin.mp4',5.8,1)[0];g=cv2.GaussianBlur(bw(f),(0,0),6)*.4;n=int((dur(9,9)+2.5)*24)
    g=text([('WELL DONE','BoldCond',120,200,238),('Same time tomorrow','BoldItalic',58,380,215)],g)
    e=text([('THE END','BoldCond',150,270,238)],np.full((H,W),30,np.float32));c=n-72
    for i in range(n):o.put(film(fade(g,i,c,8,8) if i<c else fade(e,i-c,72,8,16),20000+i))
seg('end',end)
open('aud/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
out='aud/pic_full.mp4' if full else 'aud/pic_preview.mp4'
subprocess.check_call(f'ffmpeg -v error -y -f concat -safe 0 -i aud/list.txt -c copy {out}'.split())
json.dump(man,open(out[:-4]+'.json','w'));print(out,t);print([m for k,m in enumerate(man) if not k or m[0]!=man[k-1][0]])
