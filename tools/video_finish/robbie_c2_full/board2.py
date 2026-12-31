"""Chart 2 storyboard + flipbook. Stills only. Run after thumb2.py."""
from board import *
SB='aud2/sb/';R=lambda n:cv2.resize(cv2.imread(f'c2/{n}'),(W,H),interpolation=cv2.INTER_AREA);F=lambda n:R(f'flow/C2_{n}.jpg')
secs=json.load(open('/home/claude/5bx/data/5bx-charts.json'))['timing']['secondsPerExercise']
dur=lambda n:float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 aud2/{n}.mp3',shell=True))
M=lambda x,s:film(bw(x),s,.75)
def card(name,still,seed):
    g=cv2.GaussianBlur(bw(still),(0,0),7)*.36;return film(text([('CHART 2','BoldCond',96,196,215),(name.upper(),'BoldCond',150,318,238)],g),seed)
S=[];t=[0.]
def add(sec,img,d,title,see,hear,tag='',rep=False):
    n=len(S)+1;cv2.imwrite(f'{SB}{n:02d}.jpg',cv2.resize(img,(960,540),interpolation=cv2.INTER_AREA),[1,84]);S.append(dict(n=n,sec=sec,t=t[0],d=d,title=title,see=see,hear=hear,tag=tag,rep=rep));t[0]+=0 if rep else d
C1='SAME AS CHART 1';NS='NEW STILL'
O='Opening';tc=cv2.cvtColor(cv2.imread('C2_YouTube_Thumbnail_Robbie_DRAFT.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)-16
add(O,film(target(),21,2.),1.7,'Timing target','Same start as Chart 1.','Projector starts up.',C1)
add(O,film(dots(),22,2.),.3,'Punched dots','A quick flash.','Projector noise.',C1)
for n in(3,2,1):add(O,count(n),1,f'Countdown {n}','One second per number.','Projector noise'+(', one beep.' if n==1 else '.'),C1)
add(O,film(tc,31),8,'Title card','Same design as Chart 1, with “Chart 2” and a new pose.','Same brass fanfare.','NEW CARD')
u=R('N_EX01_touch.png');ly=R('N_EX02_lying.png');fd=R('N_EX03_start.png');lo=R('N_EX04_bottom.png');tg=R('N_EX05_together.png');ou=R('N_EX05_out.png')
v=dur('v0');cl=(13.9+.9)/5
for i,(im,nm,h) in enumerate(((u,'Toe touching','“Welcome back!”'),(F('EX02_3_sitting'),'Sit-up','“So, you’ve finished Chart One. Well done!”'),(F('EX03_2_raised'),'Back extension','“Now it’s time to step up to Chart Two.”'),(F('EX04_1_top'),'Push-up','“The same five exercises, the same eleven minutes…”'),(F('EX05_2_run_left'),'Running in place','“…and just a little more to ask of you.”'))):
    add(O,M(im,40+i),cl,f'Clip {i+1}: {nm}','Short moving clip, in workout order.',h)
add(O,M(at('p_intro.mp4',1.),50),3.4,'Looks at the camera','The approved Chart 1 clip, used again.','“Robbie’s ready. He’s been practicing!”','CLIP WE HAVE')
add(O,M(at('p_intro.mp4',6.9),51),1.5,'Starts to jog','Same clip carries on into the jog.','“Take it at your own pace…”','CLIP WE HAVE')
add(O,M(at('p_fin.mp4',2.4),52),3.8,'Catches his breath','The approved Chart 1 clip, used again.','“…and if you run short of breath, ease up, and carry on when you’re ready.”','CLIP WE HAVE')
add(O,M(at('p_fin.mp4',5.),53),v+.9+.6-13.9-.9-3.4-1.5-3.8,'Smiles, ready to go','He smiles at the camera.','“All set? Then let’s begin!”','CLIP WE HAVE')
E=[('Toe touching','two',[(F('EX01_1_arms_up'),'Arms up','Feet apart, arms up high.',''),(u,'Touch the floor','Bend down, touch, bounce, and touch once more.',NS),(F('EX01_3_back_bend'),'Bend back','Stretch up tall, then bend gently backward.','')],u),
('Sit-up','one',[(ly,'Lie flat','Flat on your back, arms at your sides.',NS),(F('EX02_2_halfway'),'Halfway','On the way up, feet stay on the floor.',''),(F('EX02_3_sitting'),'Sit all the way up','Up to sitting, then lower down again.','')],F('EX02_3_sitting')),
('Back extension','one',[(fd,'Face down','Palms under your thighs.',NS),(F('EX03_2_raised'),'Raise up','Head, shoulders and both legs together.','')],F('EX03_2_raised')),
('Push-up','one',[(F('EX04_1_top'),'Arms straight','On palms and toes, back straight.',''),(F('EX04_2_halfway'),'Halfway down','Body stays in one line.',''),(lo,'Chest to the floor','Then push back up.',NS)],F('EX04_1_top'))]
for i,(nm,m,ps,hero) in enumerate(E,1):
    X=f'Exercise {i} · {nm}';mm='Two minutes' if m=='two' else 'One minute'
    add(X,card(nm,hero,60+i),3.25,'Exercise card','“Chart 2” and the exercise name.',f'“Exercise number {["one","two","three","four"][i-1]}…” {mm}.','NEW CARD')
    D=dur(f'v{i}')+.65-3.25
    for j,(im,ti,hr,tg_) in enumerate(ps):add(X,M(im,70+i*5+j),D/len(ps),f'Demonstration: {ti.lower()}','Black and white, under the narration.',hr+(' “And… begin!”' if j==len(ps)-1 else ''),tg_)
    add(X,hero,secs[i-1],'Your turn, in color',f'{mm}, whole repetitions.',('The new tune.' if i%2==0 else 'The Chart 1 tune.')+' “Halfway there!” “Ten seconds to go!” “And rest.”')
X='Exercise 5 · Running in place'
add(X,card('Running in place',F('EX05_2_run_left'),65),3.25,'Exercise card','“Chart 2” and the exercise name.','“And now, the big one! Exercise number five…” Six minutes.','NEW CARD')
D=dur('v5')+.65-3.25
for j,(im,ti,hr,k) in enumerate(((F('EX05_2_run_left'),'left foot up','Lift your feet about four inches.',''),(F('EX05_3_run_right'),'right foot up','Count each time your left foot lands, to seventy-five.',''),(ou,'jump out','“Jump your feet apart and swing your arms out, just above your shoulders.”',NS),(tg,'jump in','“Jump back together, and that’s one!” “Here we go!”',NS))):add(X,M(im,95+j),D/4,f'Demonstration: {ti}','Black and white, under the narration.',hr,k)
add(X,F('EX05_1_run_ready'),8,'Stands ready, then runs','He gets set and starts to jog.','Big band starts.')
add(X,F('EX05_2_run_left'),secs[4]-8,'The run, in color','Rounds of 75 counts, already a little flushed.','Same big-band track. Footsteps.')
add(X,ou,10,'Ten jumps: out','Lands feet apart, arms just above his shoulders.','“Ten jumps! Out, and in!”',NS,True)
add(X,tg,10,'Ten jumps: in','Feet together, arms at his sides. That counts as one.','“And back to the run!”',NS,True)
X='Finish'
add(X,at('p_fin.mp4',5.),5.9,'Tired finish','The approved Chart 1 ending, used again.','“And rest.” Music ends.','CLIP WE HAVE')
z=at('p_fin.mp4',5.8);add(X,M(z,80),6.8,'He looks pleased','The picture turns black and white and holds on his smile.','“And there you have it! Chart Two, all eleven minutes of it. Fine work, Robbie! And fine work, you.”','CLIP WE HAVE')
add(X,film(tc,81),3,'Title card returns','Slow dissolve to the Chart 2 card.','“Same time tomorrow?”')
te=text([('THE END','BoldCond',230,214,245)],tc*.38);add(X,film(te,82),8,'“The End” over the card','Then it fades to black.','Theme finishes. Room for YouTube end-screen links.')
json.dump(S,open('aud2/board.json','w'));f=lambda x:'%d:%02d'%divmod(int(x+.001),60);print(len(S),'frames',f(t[0]))
I=['data:image/jpeg;base64,'+base64.b64encode(open(f'{SB}{s["n"]:02d}.jpg','rb').read()).decode() for s in S];B='';sec=None
for s in S:
    if s['sec']!=sec:sec=s['sec'];B+=f'<div class="chapter"><h2>{html.escape(sec)}</h2><span>starts {f(s["t"])}</span></div>'
    tm='once in every round' if s['rep'] else f(s['t'])+' · '+f"{round(s['d'],1):g} s"
    B+=f'<article class="shot" data-i="{s["n"]-1}" tabindex="0"><div class="photo"><img alt="{html.escape(s["title"])}"></div><div class="desc"><div class="lab"><b class="num">{s["n"]}</b>'+(f'<b class="tag">{s["tag"]}</b>' if s['tag'] else '')+f'</div><strong>{html.escape(s["title"])}</strong><small>{tm}</small><p>{html.escape(s["see"])}</p><p class="hear">{html.escape(s["hear"])}</p></div></article>'
p=open('board_tpl.html').read().replace('Chart 1 film storyboard (TEST)','Chart 2 film storyboard (TEST)').replace('5BX · Chart 1 film · TEST','5BX · Chart 2 film · TEST').replace('Storyboard for the revised cut','Chart 2 storyboard').replace('@@BOARD@@',B).replace('@@DATA@@',json.dumps([dict(t=f(s['t']),d=min(s['d'],3.5),title=s['sec']+' · '+s['title'],hear=s['hear'],src=i) for s,i in zip(S,I)])).replace('@@LEN@@','about '+f(t[0])).replace('@@N@@',str(len(S)))
open('C2_Robbie_Storyboard_TEST.html','w').write(p)
cv2.imwrite('aud2/sbs.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(f'{SB}{k:02d}.jpg'),(320,180)) if k<=len(S) else np.zeros((180,320,3),np.uint8) for k in range(a,a+6)]) for a in range(1,len(S)+1,6)]))
