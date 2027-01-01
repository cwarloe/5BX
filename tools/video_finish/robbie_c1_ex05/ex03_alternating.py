# EX03: near-leg rep + far-leg rep, joined with short optical-flow morphs.
import cv2,numpy as np,gemini_loop as g
N=g.load('near.mp4');F=g.load('far.mp4')
s=lambda x:cv2.resize(x,(320,180)).astype(np.int16)
sn=[s(x) for x in N];sf=[s(x) for x in F]
d=lambda a,b:float(np.abs(a-b).mean())
# join1: near end -> far start ; join2: far end -> near start
j1=min((d(sn[a],sf[b]),a,b) for a in range(98,116) for b in range(116,132))
j2=min((d(sf[a],sn[b]),a,b) for a in range(206,222) for b in range(6,20))
print(j1,j2)
_,ne,fs=j1;_,fe,ns=j2;M=10
loop=N[ns:ne+1]+g.morph(N[ne],F[fs],M)+F[fs:fe+1]+g.morph(F[fe],N[ns],M)
L=len(loop);print('loop',L,L/24)
P='C1_EX03_Robbie_Alternating_NavyCollar'
g.encode(loop,P+'_LOOP.mp4')
g.encode((loop*(2880//L+1))[:2880],'full.mp4')
c=lambda x:cv2.resize(x[230:700,180:1200],(408,188))
rows=[np.hstack([c(loop[(i)%L]) for i in range(k,k+16,4)]) for k in ((ne-ns)-2,L-M-3)]
cv2.imwrite('joins.jpg',np.vstack(rows))
idx=np.linspace(0,L-1,24).astype(int)
cv2.imwrite('sheet.jpg',np.vstack([np.hstack([cv2.resize(loop[i],(320,180)) for i in idx[r:r+6]]) for r in range(0,24,6)]))
dd=[d(s(loop[i]),s(loop[(i+1)%L])) for i in range(L)];print('max step',max(dd),int(np.argmax(dd)),'join steps',[round(x,1) for x in dd[ne-ns-1:ne-ns+M+2]],[round(x,1) for x in dd[-M-2:]])
cv2.imwrite('last.jpg',loop[5])
