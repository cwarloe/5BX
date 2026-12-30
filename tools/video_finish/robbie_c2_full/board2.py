import base64, html, json, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
D='/tmp/claude-tool-results/7676c5d8-2c0a-5cd9-a6ad-28b0f21ea721/mcp-Google_Drive-blob-'
P={'EX01_P01':'1798662481890-nkxcrt-cfc31bc1.jpg','EX01_P02':'1798662491500-ptg7ki-8f4d4371.jpg','EX01_P03':'1798662491186-qzthcm-480042e9.jpg',
'EX02_P01':'1798662501370-9oamex-2ae6cdae.jpg','EX02_P03':'1798662501428-zo2jdc-dff4cd55.jpg','EX03_P01':'1798662514726-e178yu-44281904.jpg','EX03_P02':'1798662514635-8qvugp-25af77cd.jpg',
'EX04_P01':'1798662514552-5f94fx-32afab48.jpg','EX04_P03':'1798662514461-q96qrn-1db796a7.jpg','EX05A_P02':'1798662529488-lwci6g-2da37a57.jpg',
'EX05B_P01':'1798662529557-z35spa-61e2be60.jpg','EX05B_P02':'1798662529542-wz0km1-ea53b070.jpg'}
W,H=960,540
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def still(k): return Image.open(D+P[k]).convert('RGB').resize((W,H),Image.LANCZOS)
def bw(im,seed=1):
    g=ImageOps.grayscale(im); r=random.Random(seed)
    n=Image.effect_noise((W,H),18).convert('L'); g=Image.blend(g,n,.06)
    return ImageOps.autocontrast(g,cutoff=1).convert('RGB')
def card(lines,bg=None):
    im=(ImageOps.grayscale(bg).filter(ImageFilter.GaussianBlur(7)).point(lambda v:v*.36).convert('RGB') if bg else Image.new('RGB',(W,H),(22,22,22)))
    d=ImageDraw.Draw(im)
    for txt,size,y in lines: d.text((W/2,y),txt,font=F(size),fill=(232,232,232),anchor='mm')
    return im
def leader():
    im=Image.new('RGB',(W,H),(150,150,150));d=ImageDraw.Draw(im)
    d.line((0,H/2,W,H/2),fill=(40,40,40),width=2);d.line((W/2,0,W/2,H),fill=(40,40,40),width=2)
    for r in(160,143):d.ellipse((W/2-r,H/2-r,W/2+r,H/2+r),outline=(235,235,235),width=4)
    d.text((W/2,H/2),'3 2 1',font=F(120),fill=(18,18,18),anchor='mm');return im
S=[];t=[0.]
def add(sec,img,dur,title,see,hear,tag=''):
    n=len(S)+1;img.save(f'sb/{n:02d}.jpg',quality=84);S.append(dict(n=n,sec=sec,t=t[0],d=dur,title=title,see=see,hear=hear,tag=tag));t[0]+=dur
PH='PLACEHOLDER'
O='Opening'
add(O,leader(),5,'Countdown','Same leader as Chart 1: timing target, punched dots, then 3-2-1.','Projector starts up, one beep.','REUSE')
tc=card([('5BX',150,215),('CHART 2',70,335)])
add(O,tc,8,'Title card','The 5BX card in black and white. Needs a Chart 2 thumbnail made with thumb.py, with a new pose.','Brass fanfare (reuse the Chart 1 opening theme).','NEW CARD')
op=[('EX01_P01','Toe touching','“Welcome back to 5BX, the Five Basic Exercises!”',''),('EX02_P01','Sit-up','“Eleven minutes a day,”',''),
('EX03_P02','Back extension','“and today it’s Chart Two.”',PH),('EX04_P01','Push-up','(music carries on)',''),('EX05A_P02','Running in place','(music carries on)',PH)]
for i,(k,nm,h,tg) in enumerate(op):
    add(O,bw(still(k),i),3.46,f'Clip {i+1}: {nm}','Short moving clip, in workout order.'+(' Shown with an old still until the new pose is made.' if tg else ''),h,tg)
add(O,bw(still('EX05B_P01'),9),5,'Looks at the camera','He stands and looks at you. Needs a new 0-credit edit of a standing still, looking into the camera.','“Say hello again to Robbie. He’s worked his way all the way up Chart One, and now he’s ready for the next step.”',PH)
add(O,bw(still('EX05B_P01'),10),4.5,'Ready stance','Same shot carries on; a small nod or a shake of the arms.','“The exercises look familiar, but each one asks a little more of you. So don’t hurry.”',PH)
add(O,bw(still('EX05B_P01'),11),4.5,'Smiles, ready to go','He smiles at the camera.','“Move up only when you’ve earned it. And if you’re puffing hard, ease off… All set? Then let’s begin!”',PH)
EX=[(1,'Toe touching',120,'EX01_P01','EX01_P02','Feet apart, arms up. Touch the floor, press once more, stretch up, bend back.','Old still: hands stop at the shins. New edit: fingertips on the floor.',
'“Exercise number one: toe touching! Two minutes.”',15),
(2,'Sit-up',60,'EX02_P01','EX02_P03','Lie flat, then sit all the way up, knees only slightly bent.','Old still: knees bent sharply and the mat moves. New edit: sitting tall from the lying still.',
'“Exercise number two: the sit-up! One minute.”',15),
(3,'Back extension',60,'EX03_P01','EX03_P02','Face down, hands under thighs. Lift head, shoulders and both legs.','Old still: hands beside the thighs, not under. New edit: palms under thighs, then the lift.',
'“Exercise number three: the back extension! One minute.”',14),
(4,'Push-up',60,'EX04_P01','EX04_P03','Chest to the floor, then push up on hands and toes, back straight.','Old still: mat in a different place. New edit: chest down, from the arms-straight still. Flushed, light sweat.',
'“Exercise number four: the push-up! One minute.”',16)]
W2=['one','two','three','four']
for i,nm,secs,kkeep,kdemo,how,why,hear,nd in EX:
    X=f'Exercise {i} · {nm}'
    add(X,card([('CHART 2',44,200),(nm.upper(),76,300)],still(kkeep)),3,'Exercise card','Only “Chart 2” and the exercise name.',hear,'NEW CARD')
    add(X,bw(still(kdemo),20+i),nd,'Demonstration','Black and white, under the narration. '+why,how+' “And… begin!”',PH)
    add(X,still(kkeep),secs,'Your turn, in color','Full color for the whole exercise.'+(' Light flush.' if i==3 else ' Flushed, light sweat.' if i==4 else ''),'Light music. “Halfway there!” “Ten seconds to go!” “And rest.”','' if i!=3 else PH)
X='Exercise 5 · Running in place'
add(X,card([('CHART 2',44,200),('RUNNING IN PLACE',70,300)],still('EX05A_P02')),3,'Exercise card','Only “Chart 2” and the exercise name.','“And now, the big one! Exercise number five: running in place. Six minutes.”','NEW CARD')
add(X,bw(still('EX05B_P02'),30),20,'Demonstration','Running, then ten jumps, then running again. Old jump still has the arms too high; new edit has them just above the shoulders.','“…ten jumps. Feet together, arms at your sides. Jump your feet apart and swing your arms straight out… Here we go!”',PH)
add(X,still('EX05A_P02'),4*78.9+7.9,'The run, in color','He stands ready, then runs. Clearly tired from the first frame. Four rounds of 75 counts.','Big band, building. Footsteps.',PH)
add(X,still('EX05B_P02'),4*9.7,'Ten jumps, each round','Feet apart, arms straight out to just above the shoulders; back together. Foot slide on the first jump only. Plain wall behind his head at the top of the jump.','“Ten jumps! Feet apart, arms out!” “Keep those arms straight!” “And back to the run!”',PH)
X='Finish'
add(X,still('EX05B_P01'),8,'Tired finish','He slows, stops, hands on hips, catches his breath and smiles. New clip, like the Chart 1 finish.','“And rest.” Music ends.',PH)
add(X,bw(still('EX05B_P01'),40),6.2,'He looks pleased with his finish','The picture turns black and white and holds on his smile.','“And that’s Chart Two! Five exercises, eleven minutes, and every one a little tougher than before. Well done, Robbie! And well done, you.”',PH)
add(X,tc,3,'Title card returns','Slow dissolve from Robbie to the 5BX card.','“Same time tomorrow?”')
add(X,card([('THE END',90,270)]),8,'“The End” over the card','The words appear over the card, then it fades to black.','Theme finishes. Room for YouTube end-screen links.','REUSE')
f=lambda x:'%d:%02d'%divmod(int(x+.001),60)
I=['data:image/jpeg;base64,'+base64.b64encode(open(f'sb/{s["n"]:02d}.jpg','rb').read()).decode() for s in S]
B='';sec=None
for s in S:
    if s['sec']!=sec: sec=s['sec'];B+=f'<div class="chapter"><h2>{html.escape(sec)}</h2><span>starts {f(s["t"])}</span></div>'
    B+=f'<article class="shot" data-i="{s["n"]-1}" tabindex="0"><div class="photo"><img alt="{html.escape(s["title"])}"></div><div class="desc"><div class="lab"><b class="num">{s["n"]}</b>'+(f'<b class="tag">{s["tag"]}</b>' if s['tag'] else '')+f'</div><strong>{html.escape(s["title"])}</strong><small>{"about 10 s, once in each of four rounds" if s["title"].startswith("Ten jumps") else f(s["t"])+" · "+f"{round(s['d'],1):g} s"}</small><p>{html.escape(s["see"])}</p><p class="hear">{html.escape(s["hear"])}</p></div></article>'
tpl=open('board_tpl.html').read().replace('Chart 1 film storyboard (TEST)','Chart 2 film storyboard (TEST)').replace('5BX · Chart 1 film · TEST','5BX · Chart 2 film · Robbie 1961 · TEST').replace('Storyboard for the revised cut','Storyboard for Chart 2, before any clips')
tpl=tpl.replace('Every frame is shown whole.','Every frame is shown whole. Frames marked PLACEHOLDER use an older still until its Flow edit is made; the card says what changes.')
page=tpl.replace('@@BOARD@@',B).replace('@@DATA@@',json.dumps([dict(t=f(s['t']),d=s['d'],title=s['sec']+' · '+s['title']+(' (placeholder)' if s['tag']==PH else ''),hear=s['hear'],src=i) for s,i in zip(S,I)])).replace('@@LEN@@',f(t[0])).replace('@@N@@',str(len(S)))
open('C2_Robbie_Storyboard_TEST.html','w').write(page)
print(len(S),'frames', f(t[0]), sum(1 for s in S if s['tag']==PH),'placeholders')
