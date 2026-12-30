"""Storyboard + flipbook for the revised Chart 1 film. Stills only."""
from seg import *
import base64,html
from lead import target,dots
SB='aud/sb/';FILM='C1_FULL_Robbie_Chart1_TEST.mp4'
def excard2(name,still,seed):      # new exercise card: Chart 1 + exercise name, nothing else
    g=cv2.GaussianBlur(bw(still),(0,0),7)*.36
    return film(text([('CHART 1','BoldCond',96,196,215),(name.upper(),'BoldCond',150,318,238)],g),seed)
def count(n,frac=.35):
    g=np.full((H,W),150,np.float32);c=(W//2,H//2);cv2.ellipse(g,c,(900,900),-90,0,360*frac,98,-1)
    cv2.line(g,(0,H//2),(W,H//2),40,2);cv2.line(g,(W//2,0),(W//2,H),40,2);an=math.radians(-90+360*frac);cv2.line(g,c,(int(c[0]+900*math.cos(an)),int(c[1]+900*math.sin(an))),30,3,cv2.LINE_AA)
    for r in(300,268):cv2.circle(g,c,r,235,7,cv2.LINE_AA)
    im=Image.fromarray(np.zeros((H,W),np.uint8));ImageDraw.Draw(im).text((W/2,H/2),str(n),font=ft('Bold',430),fill=255,anchor='mm');a=np.asarray(im)/255.
    return film((g*(1-a)+18*a).astype(np.float32),n,2.)
def at(f,t):
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_FRAMES,int(t*60));return c.read()[1]
if __name__=='__main__':
    L={i:loop(i) for i in(1,2,3,4)};M=lambda x,s:film(bw(x),s,.75);T=json.load(open('aud/pic_full.json'));t0={n:t for n,t,d in reversed(T)};dd={n:d for n,t,d in T}
    S=[];t=[0.]
    def add(sec,img,d,title,see,hear,tag=''):
        n=len(S)+1;cv2.imwrite(f'{SB}{n:02d}.jpg',cv2.resize(img,(960,540),interpolation=cv2.INTER_AREA),[1,84]);S.append(dict(n=n,sec=sec,t=t[0],d=d,title=title,see=see,hear=hear,tag=tag));t[0]+=d
    O='Opening'
    tc=cv2.cvtColor(cv2.imread('C1_YouTube_Thumbnail_Robbie.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)-16
    add(O,film(target(),21,2.),1.7,'Timing target','Our own version of the target that opens the 1959 film.','Projector starts up.','NEW')
    add(O,film(dots(),22,2.),.3,'Punched dots','A quick flash, like the lab marks in the original.','Projector noise.','NEW')
    for n in(3,2,1):add(O,count(n),1,f'Countdown {n}','One second per number.','Projector noise'+(', one beep.' if n==1 else '.'),'SHORTER')
    add(O,film(tc,31),8,'Title card','Your thumbnail in black and white, on screen for 8 seconds instead of 5.','Brass fanfare, which is 8 seconds long.','LONGER')
    r=at('p2_round.mp4',20.1)
    for i,(im,nm,h) in enumerate(((L[1][50],'Toe touching',"“Eleven minutes a day. That's all it takes!”"),(L[2][75],'Partial sit-up','“No fancy equipment. No gymnasium membership.”'),(L[3][150],'Leg raise','“Just you, a patch of floor, and a little get-up-and-go.”'),(L[4][25],'Knee push-up','“These are the Five Basic Exercises…”'),(r,'Running in place','“…and this is Chart One, where everybody begins.”'))):
        add(O,M(im,40+i),3.46,f'Clip {i+1}: {nm}','Short moving clip, in workout order.',h,'NEW ORDER')
    add(O,M(at('p_intro.mp4',1.),50),5,'Looks at the camera','He stands and looks at you, then turns to start.',"“Say hello to Robbie. Now, Robbie's no champion athlete. He's a beginner, the same as you!”")
    add(O,M(at('p_intro.mp4',6.9),51),2.9,'Starts to jog','Same clip carries on into the jog.','“So follow along at your own pace.”')
    add(O,M(at('p_fin.mp4',2.4),52),3,'Catches his breath','Hands on hips, breathing hard.','“And if you run short of breath, why, just ease up, and carry on when you’re ready.”','NEW SHOT')
    add(O,M(at('p_fin.mp4',5.),53),3.4,'Smiles, ready to go','He smiles at the camera.','“All set? Then let’s begin!”','NEW SHOT')
    E=[('Toe touching',126,L[1],42,'Bend, touch the floor, stretch up, bend gently back.'),('Partial sit-up',70,L[2],75,'Lift just far enough to see your heels.'),('Leg raise',150,L[3],150,'Raise your head and one leg, then the other.'),('Knee push-up',25,L[4],25,'Push up, then lower your chest to the floor.')]
    W2=['one','two','three','four'];mins=['Two minutes.']+['One minute.']*3
    for i,(nm,k,l,k2,how) in enumerate(E,1):
        X=f'Exercise {i} · {nm}';ln=sum(d for n,_,d in T if n==f'ex{i}')
        add(X,excard2(nm,l[k],60+i),dd[f'card{i}'],'Exercise card','Only “Chart 1” and the exercise name.',f'“Exercise number {W2[i-1]}…” {mins[i-1]}','NEW CARD')
        add(X,M(l[k2],70+i),dd[f'demo{i}'],'Demonstration','Black and white, shown under the narration.',how+' “And… begin!”')
        add(X,l[k2],ln,'Your turn, in color','Full color for the whole exercise.','Light music. “Halfway there!” “Ten seconds to go!” “And rest.”')
    X='Exercise 5 · Running in place'
    add(X,excard2('Running in place',r,65),dd['card5'],'Exercise card','Only “Chart 1” and the exercise name.','“And now, the big one! Exercise number five…” Six minutes.','NEW CARD')
    add(X,M(at('p2_round.mp4',20.4),75),dd['demo5'],'Demonstration','Running, then jumps, then running again.','Count each left foot to 75, then ten jumps. “Here we go!”')
    add(X,at('p2_round.mp4',20.1),4*78.9+7.9,'The run, in color','He stands ready, then runs. Four rounds of 75 counts.','Big band, building. Footsteps.')
    add(X,at('p2_round.mp4',81.1),4*9.72,'Ten jumps, each round','Foot slides on the first jump only.','“Ten jumps! Switch those feet!” “And back to the run!”')
    X='Finish'
    add(X,at('p_fin.mp4',5.),dd['fin'],'Tired finish','He slows, catches his breath and smiles.','“And rest.” Music ends.')
    z=at('p_fin.mp4',5.8);add(X,M(z,80),6.2,'He looks pleased with his finish','The picture turns black and white and holds on his smile.','“And there you have it! Five exercises, eleven minutes. Well done, Robbie! And well done, you.”','NEW')
    add(X,film(tc,81),3,'Title card returns','Slow dissolve from Robbie to the 5BX card.','“Same time tomorrow?”','NEW')
    te=text([('THE END','BoldCond',230,214,245)],tc*.38);add(X,film(te,82),8,'“The End” over the card','The words appear over the card, then it fades to black.','Theme finishes. Room for YouTube end-screen links.','NEW')
    json.dump(S,open('aud/board.json','w'));print(len(S),'frames; film length %d:%02d'%divmod(round(t[0]),60))
    f=lambda x:'%d:%02d'%divmod(int(x+.001),60)
    I=[ 'data:image/jpeg;base64,'+base64.b64encode(open(f'{SB}{s["n"]:02d}.jpg','rb').read()).decode() for s in S]
    B='';sec=None
    for s in S:
        if s['sec']!=sec:
            sec=s['sec'];B+=f'<div class="chapter"><h2>{html.escape(sec)}</h2><span>starts {f(s["t"])}</span></div>'
        B+=f'<article class="shot" data-i="{s["n"]-1}" tabindex="0"><div class="photo"><img alt="{html.escape(s["title"])}"></div><div class="desc"><div class="lab"><b class="num">{s["n"]}</b>'+(f'<b class="tag">{s["tag"]}</b>' if s['tag'] else '')+f'</div><strong>{html.escape(s["title"])}</strong><small>{"about 10 s, once in each of four rounds" if s["title"].startswith("Ten jumps") else f(s["t"])+" · "+f"{round(s['d'],1):g} s"}</small><p>{html.escape(s["see"])}</p><p class="hear">{html.escape(s["hear"])}</p></div></article>'
    page=open('board_tpl.html').read().replace('@@BOARD@@',B).replace('@@DATA@@',json.dumps([dict(t=f(s['t']),d=s['d'],title=s['sec']+' · '+s['title'],hear=s['hear'],src=i) for s,i in zip(S,I)])).replace('@@LEN@@',f(t[0])).replace('@@N@@',str(len(S)))
    open('C1_Robbie_Storyboard_v2_TEST.html','w').write(page)
    cv2.imwrite('aud/sbs.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(f'{SB}{k:02d}.jpg'),(384,216)) if k<=len(S) else np.zeros((216,384,3),np.uint8) for k in range(a,a+6)]) for a in range(1,len(S)+1,6)]))
