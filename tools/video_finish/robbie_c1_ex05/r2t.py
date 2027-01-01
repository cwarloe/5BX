exec(open('round2.py').read())
exec(open('plain.py').read().split("w=sys.argv[1]")[0])
o,js,xs=build(9);print(len(o),js,xs,'counts',"75 by same tally")
enc(o,speeds(len(o),js,xs),'p2_round.mp4')
I=list(range(js+50,js+50+96,2));c=[]
for i in I:
    x=cv2.resize(o[i][540:710,470:770],(200,113));cv2.putText(x,str(i-js),(3,14),0,.45,(0,0,255),1);c.append(x)
cv2.imwrite('s2.jpg',np.vstack([np.hstack(c[r:r+12]) for r in range(0,48,12)]))
