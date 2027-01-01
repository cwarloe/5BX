"""No media needed: python3 test_checks.py"""
import sys,os,numpy as np,cv2
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')]
from check_pictures import moved
from check_motion import speed,jag
from youtube_pack import chapters,clock,captions
def test_planted_points():
    r=np.random.default_rng(1);a=cv2.GaussianBlur(r.integers(0,255,(720,1280,3),np.uint8),(0,0),3);b=np.roll(a,20,1)
    assert moved(a,a,{'x':(600,400)})[0][4]=='PASS';assert moved(a,b,{'x':(600,400)})[0][1:5:3]==(20,'FAIL')
def test_speed_sees_stretching():
    true=[3. if i%5 in(0,2) else .05 for i in range(300)];slow=[3. if i%3==0 else .05 for i in range(300)]
    assert abs(speed(np.array(true),60)[0][0]-24)<.7;assert speed(np.array(slow),60)[0][0]<20.5
def test_jerky_edge():
    def L(d):return np.array([[255. if x>20+.2*i+d*(-1)**i else 0. for x in range(60)] for i in range(80)])
    assert jag(L(3))>2*jag(L(0))
def test_chapters():
    man=[['leader',0,5],['open',13.2,20],['ex1',58.617,60]];n=[['leader','a'],['open','b'],['ex1','c']];assert [clock(t) for t,_ in chapters(man,n)]==['0:00','0:13','0:59']
def test_captions_never_overlap():
    s,o=captions([[['Hello',0,.2],['there.',.2,.5]],[['Again',.9,1.1],['now.',1.1,1.4]]],[]);assert o[0][1]<=o[1][0]
if __name__=='__main__':
    for k,f in list(globals().items()):
        if k[:5]=='test_':f();print('ok',k)
