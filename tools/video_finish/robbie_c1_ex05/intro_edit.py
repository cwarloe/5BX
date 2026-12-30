exec(open('intro.py').read().split("o=F+T[1:85]")[0])
hd=lambda x:cv2.GaussianBlur(x[80:270,540:690],(5,5),0).astype(int);bd=lambda x:cv2.resize(x[80:700,480:740],(130,310)).astype(int)
H=[hd(x) for x in F];B=[bd(x) for x in F]
q=sorted((float(np.abs(H[a]-H[b]).mean()+.6*np.abs(B[a]-B[b]).mean()),a,b) for a in range(24,46) for b in range(98,102));print(q[:4])
_,a,b=q[0]
o=F[:59]+F[57:a-1:-1];a0=len(o)-1;o+=g.morph(F[a],F[b],4)+F[b+1:]
j2=len(o);o+=g.morph(F[-1],T[1],3)+T[2:85]
g.encode(o,'intro_raw.mp4');print('len',len(o)/24,'cut',a,b)
h=lambda x:cv2.resize(x[70:270,520:720],(200,200))
R1=[h(o[i]) for i in range(a0-4,a0+8)];R2=[h(o[i]) for i in np.linspace(a0+8,j2+6,12).astype(int)];cv2.imwrite('in3.jpg',np.vstack([np.hstack(R1),np.hstack(R2)]))

cv2.imwrite('in4.jpg',np.hstack([cv2.resize(o[i][20:710,440:840],(160,276)) for i in (0,30,58,75,a0,a0+3,a0+6,a0+12,j2-1,j2+1,j2+4,j2+14)]))
