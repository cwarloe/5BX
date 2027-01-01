"""python3 -I sheet.py clip outdir : split to frames + contact sheet + motion curve"""
import cv2,numpy as np,subprocess,sys,os
c,o=sys.argv[1:3];os.makedirs(o,exist_ok=True);subprocess.check_call(['ffmpeg','-v','error','-y','-i',c,f'{o}/f%03d.png'])
n=len([f for f in os.listdir(o) if f.startswith('f') and f.endswith('.png')]);s=[]
G=[cv2.imread(f'{o}/f{k:03d}.png') for k in range(1,n+1)]
for k in range(1,n+1,8):
    s.append(cv2.putText(cv2.resize(G[k-1],(426,240),interpolation=cv2.INTER_AREA),str(k),(4,24),0,.7,(0,0,255),2))
while len(s)%5:s.append(s[0]*0)
cv2.imwrite(f'{o}/s.jpg',np.vstack([np.hstack(s[i:i+5]) for i in range(0,len(s),5)]))
g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32) for x in G]
print(n,'motion',[(k+1,round(float(np.abs(g[k]-g[k-1]).mean()),1)) for k in range(1,n,4)])
p=[cv2.phaseCorrelate(g[0][:150,:],g[k][:150,:])[0] for k in range(0,n,30)];print('camera drift px',[(round(a,2),round(b,2)) for a,b in p])
