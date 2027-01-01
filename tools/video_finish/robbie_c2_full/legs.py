import cv2,numpy as np
def fr(f,t):
    c=cv2.VideoCapture(f);c.set(0,t*1000);return c.read()[1]
A='C1_FULL_Robbie_Chart1_TEST.mp4'
S=[('C1 stand',A,184,(500,20,240,680)),('C1 lie',A,232.5,(240,300,900,340)),('C1 situp',A,264,(240,160,900,480)),('C2 stand',"c2/L1.mp4",0,(500,20,240,680)),('C2 lie',"c2/L2.mp4",0,(230,340,860,340)),('C2 sit',"c2/L2.mp4",2.8,(230,100,860,580)),('C2 back ext',"c2/L3.mp4",0,(180,250,960,420)),('C2 pushup',"c2/L4.mp4",0,(150,150,1000,500)),('C2 run',"c2/round5.mp4",3,(450,60,300,640))]
