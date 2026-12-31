"""Sound mix. python mix.py  -> c2a/mix.wav, from c2a/pic.json timings"""
import json,subprocess,numpy as np,wave
SR=48000;man=json.load(open('c2a/pic.json'));S={};
for n,t,d in man:S.setdefault(n,[]).append((t,d))
END=man[-1][1]+man[-1][2];N=int(END*SR)
def load(f):
    d='aud2' if f[0]=='v' or f in('calls','m_bed2') else 'aud'
    return np.frombuffer(subprocess.check_output(f'ffmpeg -v error -i {d}/{f}.mp3 -ac 1 -ar {SR} -f f32le -'.split()),np.float32).copy()
def lufs(x,t):
    # speech/music loudness by gated rms, close enough for setting relative levels
    b=x[:len(x)//4800*4800].reshape(-1,4800);r=np.sqrt((b**2).mean(1));r=r[r>r.max()*.1];return x*10**(t/20)/np.sqrt((r**2).mean())
def fade(x,a=.02,b=.02):
    x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a);x[len(x)-b:]*=np.linspace(1,0,b);return x
V=np.zeros(N,np.float32);M=np.zeros(N,np.float32);X=np.zeros(N,np.float32);G=np.ones(N,np.float32)
def put(B,x,t,g=1.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i);B[i:i+n]+=x[:n]*g
def span(n):a=S[n];return a[0][0],a[-1][0]+a[-1][1]
v={k:fade(lufs(load(k),-17)) for k in('v0','v1','v2','v3','v4','v5','v9')}
put(V,v['v0'],span('open')[0]+.9)
for i in range(1,6):put(V,v[f'v{i}'],span(f'card{i}')[0]+.5)
put(V,v['v9'],span('end')[0]+.5)
c=lufs(load('calls'),-17);w=json.load(open('aud2/asr.json'))['calls']
cut=lambda a,b:fade(c[int(a*SR):int(b*SR)],.01,.05)
C=dict(half=cut(0,2.0),ten=cut(2.6,4.05),rest=cut(4.75,5.95),jump=cut(6.7,9.1),run=cut(9.35,10.85),last=cut(11.3,13.5))
for i in range(1,5):
    a,b=span(f'ex{i}');put(V,C['half'],(a+b)/2);put(V,C['ten'],b-10);put(V,C['rest'],b-1.5)
I=json.load(open('c2/round5.json'));R=S['ex5'][1:];ST=json.load(open('c2/steps.json'))
for k,(t,d) in enumerate(R):put(V,C['jump'],t+I['js']-.9);put(V,C['run'],t+I['je']-.3)
put(V,C['half'],R[2][0]+5);put(V,C['last'],R[3][0]+5);put(V,C['rest'],span('fin')[0]+2.0)
# music
mo=lufs(load('m_open'),-19);mb=lufs(load('m_bed'),-24);mr=lufs(load('m_run'),-24);m2=lufs(load('m_bed2'),-24)
b1=span('demo1')[1];t0=span('title')[0]
put(M,fade(mo[:int((b1+1.5-t0)*SR)],.02,1.0),t0)
a,b=span('ex1');put(M,fade(mb[:int((b-a)*SR)],1.2,1.5),a)
for i,o,mb in((2,0,m2),(3,40,mb),(4,44,m2)):
    a=span(f'card{i}')[0];b=span(f'ex{i}')[1];L=b-a;x=mb[int(o*SR):int((o+L)*SR)];put(M,fade(x,.8,1.5),a)
e=span('fin')[1];rs=e-len(mr)/SR;a=span('card5')[0];mb=lufs(load('m_bed'),-24);put(M,fade(mb[int(80*SR):int((80+rs-a+.8)*SR)],.8,1.2),a)
put(M,fade(mr,.3,.05),rs)
q=span('end');L=q[1]-q[0];put(M,fade(mo[-int(L*SR):],.6,.3),q[0])
# effects: projector over the black-and-white film, gym tone and footsteps in colour
pj=lufs(load('proj'),0);rm=lufs(load('room'),0)
def bed(x,a,b,db,f=.25):
    n=int((b-a)*SR);put(X,fade(np.tile(x,n//len(x)+1)[:n],f,f),a,10**(db/20))
bed(pj,0,span('open')[0],-27);bed(pj,*span('open'),-37)
for i in range(1,6):bed(pj,span(f'card{i}')[0],span(f'demo{i}')[1],-37)
bed(pj,*q,-35)
for i in range(1,5):bed(rm,*span(f'ex{i}'),-46)
bed(rm,span('ex5')[0],span('fin')[1],-46)
t=np.arange(int(.0833*SR))/SR;put(X,fade(np.sin(2*np.pi*1000*t).astype(np.float32),.002,.002),4.0,.18)
s2=load('step2');hits=[1.032,1.836,2.669,3.438,4.276,5.106,5.908];H=[]
for h in hits:
    x=s2[int((h-.02)*SR):int((h+.30)*SR)];H.append(fade(x/np.abs(x).max(),.004,.12))
rng=np.random.default_rng(3);z=0
def feet(n,t):
    global z
    for a,k in ST[n]:
        x=H[z%len(H)];z+=1;g=10**(rng.normal(-23 if k!=9 else -18,1.0)/20);put(X,x,t+a-.02,g)
        if k==9:put(X,H[(z+3)%len(H)],t+a+.012,g*.7)
feet('p_intro',S['ex5'][0][0])
for t,d in R:feet('p2_round',t)
feet('p_fin',S['fin'][0][0])
# duck music under the voice: 9 dB, 0.25 s in, 0.6 s out
h=480;env=np.array([np.abs(V[i:i+h]).max() for i in range(0,N,h)])>.012
act=np.convolve(env,np.ones(80),'same')>0;tgt=np.where(act,10**(-10/20),1.);g=np.empty_like(tgt);y=1.
for i,x in enumerate(tgt):y+=(x-y)*(.12 if x<y else .035);g[i]=y
M*=np.interp(np.arange(N),np.arange(len(g))*h,g).astype(np.float32)
O=V+M+X;print('peak',np.abs(O).max(),'end',END)
for n,B in(('voice',V),('music',M),('fx',X)):print(n,'peak',np.abs(B).max())
O=np.tanh(O*1.0) if np.abs(O).max()>1.4 else O
w=wave.open('c2a/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(O*.5,-1,1)*32767).astype('<i2').tobytes());w.close()
