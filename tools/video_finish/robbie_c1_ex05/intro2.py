exec(open('intro.py').read().split("o=F+T[1:85]")[0])
hd=lambda x:cv2.GaussianBlur(x[80:270,540:690],(5,5),0).astype(int);bd=lambda x:cv2.resize(x[80:700,480:740],(130,310)).astype(int)
H=[hd(x) for x in F];B=[bd(x) for x in F]
q=sorted((float(np.abs(H[a]-H[b]).mean()+np.abs(B[a]-B[b]).mean()),a,b) for a in range(40,72) for b in range(88,108));print(q[:5])
_,a,b=q[0]
o=F[:a+1]+g.morph(F[a],F[b],4)+F[b+1:]
j2=len(o);o+=g.morph(F[-1],T[1],3)+T[2:85]
g.encode(o,'intro_raw.mp4');print('len',len(o)/24,'cut',a,b)
h=lambda x:cv2.resize(x[70:270,520:720],(200,200))
R1=[h(o[i]) for i in range(a-4,a+8)];R2=[h(o[i]) for i in np.linspace(a+8,j2+6,12).astype(int)];cv2.imwrite('in3.jpg',np.vstack([np.hstack(R1),np.hstack(R2)]))
