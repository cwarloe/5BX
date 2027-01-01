import cv2,numpy as np,json,subprocess,sys
from faster_whisper import WhisperModel
f='C2_FULL_Robbie_Chart2_TEST.mp4';c=cv2.VideoCapture(f);T=[1.,3.5,8,15,18,21,24,27,30,34,38,41,47,52,60,64,90,177,183,190,196,205,257,263,270,280,340,345,352,358,412,418,424,430,436,440,520,522,524,530,614,620,806,818,825,831,836,838]
s=[]
for t in T:
    c.set(0,t*1000);k,x=c.read();s.append(cv2.putText(cv2.resize(x,(320,180),interpolation=cv2.INTER_AREA),f'{int(t//60)}:{t%60:04.1f}',(5,18),0,.55,(0,0,255),2) if k else np.zeros((180,320,3),np.uint8))
cv2.imwrite('c2a/qa.jpg',np.vstack([np.hstack(s[i:i+6]) for i in range(0,48,6)]))
m=WhisperModel('base.en',compute_type='int8');man=json.load(open('c2a/pic.json'));S={}
for n,t,d in man:S.setdefault(n,[]).append((t,d))
sp=lambda n:(S[n][0][0],S[n][-1][0]+S[n][-1][1])
W=[(sp('open')[0],sp('open')[1])]+[(sp(f'card{i}')[0],sp(f'demo{i}')[1]+1) for i in range(1,6)]
for i in(1,2,3,4):a,b=sp(f'ex{i}');W+=[((a+b)/2-1,(a+b)/2+4),(b-11,b+.3)]
W+=[(S['ex5'][1][0]+80,S['ex5'][1][0]+94),(S['ex5'][4][0],S['ex5'][4][0]+9),(sp('fin')[0],sp('end')[1])]
for a,b in W:
    x=np.frombuffer(subprocess.check_output(f'ffmpeg -v error -ss {a} -t {b-a} -i {f} -vn -ac 1 -ar 16000 -f f32le -'.split()),np.float32)
    print('%d:%04.1f'%divmod(a,60),' '.join(q.text.strip() for q in m.transcribe(x)[0]))
