"""Period head leader: timing target, punched dots, 3-2-1. Our own drawing, after the 1959 film's opening."""
from seg import *
def target():
    g=np.full((H,W),26,np.float32);c=(W//2,H//2);cv2.circle(g,c,318,205,13,cv2.LINE_AA)
    for a in(-1,1):
        o=17*a;cv2.line(g,(c[0]+o,c[1]-222),(c[0]+o,c[1]+222),226,15,cv2.LINE_AA);cv2.line(g,(c[0]-290,c[1]+o),(c[0]+290,c[1]+o),226,15,cv2.LINE_AA)
    for x in(c[0]-560,c[0]+560):
        cv2.line(g,(x-34,c[1]),(x+34,c[1]),170,6,cv2.LINE_AA);cv2.line(g,(x,c[1]-34),(x,c[1]+34),170,6,cv2.LINE_AA)
    return cv2.GaussianBlur(g,(0,0),1.6)
def dots():
    g=np.full((H,W),14,np.float32)
    for x,y in((420,210),(540,210),(660,210),(840,210),(420,360),(660,360),(900,360),(420,510),(540,510),(780,510),(900,510)):cv2.circle(g,(x,y),36,246,-1,cv2.LINE_AA)
    return cv2.GaussianBlur(g,(0,0),1.8)
