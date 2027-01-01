"""Everything YouTube needs, worked out from the finished film's own timings. Nothing here is guessed or retyped.
python3 youtube_pack.py settings.json outfolder
Makes: description.txt (chapters filled in), captions.srt, title.txt, tags.txt, pinned_comment.txt. Stops if a YouTube limit or chapter rule is broken."""
import json,math,re,sys,os
def clock(s):return f'{int(s)//60}:{int(s)%60:02d}'
def spans(man):
    S={}
    for n,t,d in man:a,b=S.get(n,(t,t+d));S[n]=(min(a,t),max(b,t+d))
    return S
def chapter_second(t,voice=.5):
    """Next whole second if that still comes before the narrator speaks, otherwise the whole second before."""
    u=math.ceil(t-1e-6);return u if u<=t+voice else math.floor(t)
def chapters(man,names):
    S=spans(man);o=[(0 if k==names[0][0] else chapter_second(S[k][0]),n) for k,n in names]
    assert o[0][0]==0,'first chapter must be 0:00';assert len(o)>=3,'YouTube needs 3 or more chapters'
    for (a,x),(b,_) in zip(o,o[1:]):assert b-a>=10,f'chapter "{x}" is under 10 seconds'
    return o
def voice_cues(man,runround):
    """where each narration file starts in the film: same rules as the sound mix"""
    S=spans(man);R=[(t,d) for n,t,d in man if n=='ex5'][1:];c=[('v0',S['open'][0]+.9,0,99)]+[(f'v{i}',S[f'card{i}'][0]+.5,0,99) for i in range(1,6)]+[('v9',S['end'][0]+.5,0,99)]
    return S,R,c
def words(cfg):
    man=json.load(open(cfg['timings']));A=json.load(open(cfg['transcript']));C=cfg['calls'];I=json.load(open(cfg['run_round']));S,R,c=voice_cues(man,I);o=[]
    for i in range(1,5):
        a,b=S[f'ex{i}'];c+=[('calls:half',(a+b)/2,0,0),('calls:ten',b-10,0,0),('calls:rest',b-1.5,0,0)]
    for k,(t,d) in enumerate(R):c+=[('calls:jump',t+I['js']-.9,0,0)]+([('calls:run',t+I['je']-.3,0,0)] if k<len(R)-1 else [])   # last round goes straight to "And rest"
    c+=[('calls:half',R[2][0]+5,0,0),('calls:last',R[3][0]+5,0,0),('calls:rest',S['fin'][0]+2,0,0)]
    for k,t,_,_ in sorted(c,key=lambda z:z[1]):
        if k[:5]=='calls':a,b=C[k[6:]];W=[(w,p-a+t,min(q,b)-a+t) for w,p,q in A['calls'] if a-.05<=p<b-.05]
        else:W=[(w,p+t,q+t) for w,p,q in A[k]]
        assert W,f'no words found for {k}';o.append(W)
    return o
def captions(groups,fix,width=42,longest=5.5):
    L=[]
    for W in groups:
        cur=[]
        for w in W:
            cur.append(w);tx=' '.join(x[0] for x in cur)
            if re.search(r'[.!?]$',w[0]) and len(tx)>14 or len(tx)>width*1.6 or w[2]-cur[0][1]>longest:L.append(cur);cur=[]
        if cur:L.append(cur)
    o=[];T=lambda s:f'{int(s//3600):02d}:{int(s%3600//60):02d}:{int(s%60):02d},{int(round(s%1*1000))%1000:03d}'
    for i,c in enumerate(L):
        a=c[0][1];b=max(c[-1][2]+.25,a+1.1);n=L[i+1][0][1] if i+1<len(L) else 1e9;b=min(b,n-.04);x=' '.join(w[0] for w in c)
        for p,q in fix:x=x.replace(p,q)
        if len(x)>width:k=min((m.start() for m in re.finditer(' ',x)),key=lambda j:abs(j-len(x)/2));x=x[:k]+'\n'+x[k+1:]
        o.append((a,b,x))
    for (a,b,x),(c,_,y) in zip(o,o[1:]):assert a<b<=c,f'captions overlap at {clock(a)}'
    return '\n'.join(f'{i}\n{T(a)} --> {T(b)}\n{x}\n' for i,(a,b,x) in enumerate(o,1)),o
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True);man=json.load(open(cfg['timings']))
    ch=chapters(man,cfg['chapters']);d=cfg['description'].replace('{chapters}','\n'.join(f'{clock(t)} {n}' for t,n in ch));srt,_=captions(words(cfg),cfg['caption_fixes']);tags=', '.join(cfg['tags'])
    for n,v,m in(('title',cfg['title'],100),('description',d,5000),('tags',tags,500)):assert len(v)<=m,f'{n} is {len(v)} characters, limit {m}'
    assert '<' not in d and '>' not in d,'YouTube does not allow < or > in a description'
    for n,v in(('title.txt',cfg['title']+'\n\nAlternatives:\n'+'\n'.join(cfg['other_titles'])),('description.txt',d),('tags.txt',tags),('pinned_comment.txt',cfg['pinned_comment'])):open(f'{out}/{n}','w').write(v+'\n')
    open(f'{out}/captions.srt','w').write(srt);print(d);print('\ntitle',len(cfg['title']),'description',len(d),'tags',len(tags),'captions',srt.count(' --> '))
