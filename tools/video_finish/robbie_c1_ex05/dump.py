import numpy as np,hashlib,cv2,os,json
src=open('assemble_round.py').read().split("for name,k in((")[0];exec(src)
o,js,je,xs=build(9)
print(len(o),'expect 2221')
os.makedirs('uq',exist_ok=True);seen={}
def key(x):
    c=np.ascontiguousarray(x[6:714,476:804]);k=hashlib.md5(c.tobytes()).hexdigest()[:12]
    if k not in seen:seen[k]=1;np.save(f'uq/{k}.npy',c)
    return k
json.dump([key(x) for x in o],open('round.json','w'));print('unique round',len(seen))
c=cv2.VideoCapture('intro_raw.mp4');q=[]
while True:
    k,x=c.read()
    if not k:break
    q.append(key(x))
json.dump(q,open('intro.json','w'));print('unique total',len(seen),'intro',len(q))
