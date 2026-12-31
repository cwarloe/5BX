"""Chart 2 EX01: lean-back > floor (Flow), two touches (Gemini), floor > lean-back (Flow)"""
import cv2,json,sys
from steady_join import *
C={'fold':load('c2/v3/dn2.mp4'),'touch':load('c2/v3/t1.mp4')[:52],'rise':load('c2/v3/up2.mp4')}
J=Join(C,(430,930),cv2.imread('plate_clean.png'));cv2.imwrite('plate5.jpg',J.plate)
a=J.best(C['fold'],range(88,96),C['touch'],range(0,3));b=J.best(C['touch'],range(34,47),C['rise'],range(0,7));print('best joins',a,b)
R,S,bd=J.build([('fold',1,12,1,1.3),('fold',13,48,1.35,1.35),('fold',49,56,1.4,2.1),('fold',57,82,2.1,2.1),('fold',83,a[1],2,1.4),('join',7),
 ('touch',a[2],33,1.15,1.15),('touch',34,b[1],1.5,2),('join',6),('rise',b[2],10,2,1.4),('rise',11,60,1.35,1.35),('rise',61,95,1.4,1),('join',5)],'c2/L1_v5.mp4')
print(json.dumps(R));print(bd)
