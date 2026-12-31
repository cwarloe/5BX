import sys;sys.path=['/home/claude/w']+[p for p in sys.path if p]
from c2loops import *
c=Clip('c2ex2f')
m=lambda k:np.array([c.F[k][...,i][:300].mean() for i in range(3)]).round(2)
print('wall colour',m(1),m(72),m(101),m(172))
print(c.best(range(64,73),range(101,116)),c.best(range(164,173),range(1,9)))
_,a,b=c.best(range(66,73),range(106,114))[0];_,e,f=c.best(range(168,173),range(3,8))[0]
c.add(f,a);c.j(a,b,4);c.add(b,e);c.j(e,f,5);c.save('c2/L2.mp4')
