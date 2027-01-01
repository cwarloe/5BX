import sys;sys.path=['/home/claude/w']+[p for p in sys.path if p]
from c2loops import *
c=Clip('c2ex4');c.add(18,83);c.j(83,100,4);c.add(100,175);c.j(175,18,6);c.save('c2/L4.mp4')
c=Clip('c2ex1/g1')
c.add(6,38);c.j(38,69,2);c.add(69,75);c.j(75,91,2);c.add(91,98);c.j(98,67,3);c.add(67,75);c.j(75,91,2);c.add(91,155);c.j(155,188,5);c.add(188,222);c.j(222,6,5);c.save('c2/L1.mp4')
