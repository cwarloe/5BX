"""Chart 3 storyboard + flipbook: plan and status. Stills only. Re-run after a picture or status changes."""
from board import *
SB='c3/sb/';R=lambda p:cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_AREA);DC=lambda n:R(f'c3/dec13/{n}.jpg');C2=lambda n:R(f'c2/flow/C2_{n}.jpg')
CH=json.load(open('/home/claude/5bx/data/5bx-charts.json'));secs=CH['timing']['secondsPerExercise'];LV=[c for c in CH['charts'] if c['id']==3][0]['levels'];lo=LV['D-'];hi=LV['A+']
gray=lambda x:cv2.cvtColor(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)
def card(name,still,seed):
    g=cv2.GaussianBlur(bw(still),(0,0),7)*.36;return film(text([('CHART 3','BoldCond',96,196,215),(name.upper(),'BoldCond',150 if len(name)<16 else 112,318,238)],g),seed)
COL={'READY':'#2e6b3a','NEEDS A FIX':'#9a6a00','MAKE NEW':'#a8321f','DECISION':'#3d4f8a'}
S=[];t=[0.]
def add(sec,img,d,title,see,hear,st='READY',ph=False,rep=False):
    n=len(S)+1;cv2.imwrite(f'{SB}{n:02d}.jpg',cv2.resize(gray(img) if ph else img,(960,540),interpolation=cv2.INTER_AREA),[1,84]);S.append(dict(n=n,sec=sec,t=t[0],d=d,title=title,see=see,hear=hear,st=st,ph=ph,rep=rep));t[0]+=0 if rep else d
top=R('c2/EX04_top_v2.jpg');lean=C2('EX01_3_back_bend');run=at('p2_round.mp4',82/60)
O='Opening'
add(O,count(3),5,'Countdown','Same as Charts 1 and 2.','Projector starts up, one beep.')
add(O,film(text([('5BX','Bold',250,250,235),('CHART 3','BoldCond',150,460,225)],bw(top)*.3),31),8,'Title card','Same design, “Chart 3”, new pose.','Same brass fanfare.','MAKE NEW')
add(O,film(bw(at('p_intro.mp4',1.)),50,.75),27,'Welcome back','Short clips of the five exercises, then Robbie looks at the camera.','New narration: “So, you’ve finished Chart Two…” (draft, estimated length)','MAKE NEW')
def ex(i,nm,hero,poses,turn,turnhear,st):
    X=f'Exercise {i} · {nm}';mm='Two minutes' if secs[i-1]==120 else 'Six minutes' if secs[i-1]==360 else 'One minute'
    add(X,card(nm,hero,60+i),3.25,'Exercise card',f'“Chart 3” and the exercise name. {mm}.','New narration line (draft written)','MAKE NEW')
    for p in poses:add(X,p[0],15/len(poses),p[1],p[2],p[3],p[4],*(p[5:] or (False,)))
    n=f'{lo["reps"][i-1]} to {hi["reps"][i-1]} on the chart' if i<5 else f'{lo["steps"]} to {hi["steps"]} steps on the chart'
    add(X,hero,secs[i-1],'Your turn, in color',f'{mm}. {n}. '+turn,turnhear,st)
    return X
N='MAKE NEW'
ex(1,'Toe touching',lean,[(lean,'Arms up, slight lean back','Start and end of every repetition. Approved Chart 2 picture.','“Feet apart, arms up high.”','READY'),
 (DC('EX01_P02'),'Touch outside one foot','Placeholder. Earlier try stops at the shins with a rounded back. New picture: flat back, fingertips on the floor.','“Touch the floor outside your left foot…”',N,True),
 (R('c2/F_EX01_flat.jpg'),'Touch between the feet','Approved Chart 2 picture: flat back, real floor touch.','“…then between your feet…”','READY'),
 (DC('EX01_P04'),'Touch outside the other foot','Placeholder, same problem as the first side.','“…then outside your right foot.”',N,True)],'Direction reverses halfway, so it needs one clip each way.','“Halfway there! Now start from the other side.”',N)
ex(2,'Sit-up',DC('EX02_P03'),[(DC('EX02_P01'),'Lie flat, hands behind head','Best start and end picture: his face is clear. Test one clip first.','“This time, your hands go behind your head.”','READY'),
 (DC('EX02_P02'),'Halfway','Guide only. Elbows stay wide, no pulling on the neck.','“Now sit all the way up…”','READY'),
 (DC('EX02_P03'),'Sit all the way up','Shoes line up with the lying picture within 2 px.','“…and lower yourself down again.”','READY')],'About twice as quick as Chart 2.','Music, coach calls.',N)
ex(3,'Back extension',DC('EX03_P02'),[(DC('EX03_P01'),'Face down, hands behind back','His eyes are closed and he looks asleep. Open his eyes and lift his chin just off the mat.','“Clasp your hands behind your back.”','NEEDS A FIX'),
 (DC('EX03_P02'),'Chest and both legs up','Good shape and height. Chest and thighs just clear of the mat.','“Just clear of the mat is plenty.”','READY')],'The quickest floor exercise: about 2 seconds each.','Music, coach calls.',N)
ex(4,'Chin-forehead push-up',top,[(top,'Arms straight','Approved Chart 2 picture. Start and end of every clip.','“Here’s a new one!”','READY'),
 (DC('EX04_P02'),'Chin low, in front of the hands','Right pose, and his hand and toes match the approved picture. Near shoe looks low-cut.','“Lower your chin, in front of your hands.”','NEEDS A FIX'),
 (DC('EX04_P03alt'),'Hips high, forehead behind the hands','Right pose, and hand and toes match. Head should stop just above the mat. Same shoe problem.','“Lift your hips, and bring your forehead down behind your hands.”','NEEDS A FIX')],'Hardest to get right, so this is tested first: one 18-credit clip. Pauses like Chart 2, and one hard one at the end.','“Chin, forehead, up! Keep the weight on your hands.”',N)
X=ex(5,'Running in place',run,[(run,'Run in place','The old run is too slow for this chart. New, quicker run clip.','“Count each time your left foot lands.”',N,True),
 (DC('EX05B_P01'),'Hands on hips','Shoes match the next picture exactly. Still to check: his size against the run.','“At seventy-five, stop for ten half knee bends.”','READY'),
 (DC('EX05B_P02'),'Half knee bend','Knees bent about halfway, back straight. Replaces the jumps.','“Bend your knees about halfway…”','READY')],'75 steps, 10 knee bends, five times, then the last 25.','Same big-band tune, or a new one.',N)
fin=at('p_fin.mp4',5.)
add('Finish',fin,7,'Hands on knees, looks up, smiles','Your idea from Chart 2. Placeholder shows the current hands-on-hips ending.','“And rest.”','DECISION',True)
add('Finish',film(bw(at('p_fin.mp4',5.8)),80,.75),17,'The End','He looks pleased, title card returns, fade to black.','New closing line: “Chart Three, all eleven minutes of it.”',N)
f=lambda x:'%d:%02d'%divmod(int(x+.001),60);cnt={k:sum(s['st']==k for s in S) for k in COL};print(len(S),f(t[0]),cnt)
I=['data:image/jpeg;base64,'+base64.b64encode(open(f'{SB}{s["n"]:02d}.jpg','rb').read()).decode() for s in S];B='';sec=None;h=html.escape
for s in S:
    if s['sec']!=sec:
        sec=s['sec'];q=[x for x in S if x['sec']==sec];B+=f'<div class="chapter"><h2>{h(sec)}</h2><span>{sum(x["st"]=="READY" for x in q)} of {len(q)} frames ready · starts about {f(s["t"])}</span></div>'
    B+=f'<article class="shot" data-i="{s["n"]-1}" tabindex="0"><div class="photo"><img alt="{h(s["title"])}"></div><div class="desc"><div class="lab"><b class="num">{s["n"]}</b><b class="tag" style="background:{COL[s["st"]]}">{s["st"]}</b>'+('<b class="tag ph">PLACEHOLDER</b>' if s['ph'] else '')+f'</div><strong>{h(s["title"])}</strong><small>{f(s["t"])} · {round(s["d"],1):g} s</small><p>{h(s["see"])}</p><p class="hear">{h(s["hear"])}</p></div></article>'
def need(s,x):return s if x in s else (_ for _ in ()).throw(SystemExit('template changed: '+x))
p=open('board_tpl.html').read()
for a,b in(('Chart 1 film storyboard (TEST)','Chart 3 film storyboard (PLAN, TEST)'),('5BX · Chart 1 film · TEST','5BX · Chart 3 film · PLAN · TEST'),('Storyboard for the revised cut','Chart 3 storyboard: where we are'),('@@N@@ frames, @@LEN@@ long.',f'{len(S)} frames, about {f(t[0])} long (narration lengths are estimates). No clips made yet and no credits spent.')):p=need(p,a).replace(a,b)
bar='<section class="status"><h2>Status</h2><div class="row">'+''.join(f'<span><b class="tag" style="background:{COL[k]}">{k}</b> {v}</span>' for k,v in cnt.items())+'</div><p>“Ready” means the picture can be used to make clips. None of it is approved by Charles yet, except pictures already accepted in Chart 2. Gray placeholder pictures only show the idea.</p></section>'
p=p.replace('<section class="board">',bar+'<section class="board">').replace('</style>','.status{background:#fffdf5;border:1px solid #c8c7b3;border-radius:11px;padding:14px 16px;margin:0 0 18px}.status h2{margin:0 0 8px;font-size:1.15rem}.row{display:flex;gap:18px;flex-wrap:wrap}.status p{margin:10px 0 0;color:#4d5b48}.status .tag{color:#fff}.ph{background:#666!important}</style>')
p=p.replace('@@BOARD@@',B).replace('@@DATA@@',json.dumps([dict(t=f(s['t']),d=min(s['d'],3.5),title=s['sec']+' · '+s['title'],hear=s['st'].capitalize()+'. '+s['see'],src=i) for s,i in zip(S,I)]))
assert '@@' not in p;open('C3_Robbie_Storyboard_TEST.html','w').write(p)
