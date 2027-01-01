import sys;sys.path=['/home/claude/w']+[p for p in sys.path if p]
from c2loops import *
c=Clip('c2ex3');print(c.best(range(100,122),range(120,136)),c.best(range(196,226),range(14,28)))
_,a,b=c.best(range(108,116),range(124,132))[0];_,e,f=c.best(range(205,220),range(16,26))[0]
c.add(f,a);c.j(a,b,4);c.add(b,e);c.j(e,f,5);c.save('c2/L3.mp4')
