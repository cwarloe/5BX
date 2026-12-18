import sys,math,os,json
sys.path.insert(0,'/home/claude/5bx/tools/video_finish')
import video_finish as vf
import numpy as np
cfg=vf.load_config(None); L=cfg['loop']
jobs=[('EX01_toe_touch','ex01_clean',3.5),('EX02_partial_situp','ex02_trim',2.5),('EX03_leg_raise','ex03_join',None),
      ('EX04_knee_pushup','ex04_trim',3.0),('EX05A_run_in_place','ex05a_trim',1.0),('EX05B_scissor_hops','ex05b_trim',1.2)]
rep={}
for name,src,mc in jobs:
    p=f'/home/claude/vf/prep/{src}.mp4'; W,H,fps=vf.probe(p)
    G=vf.read_frames(p,0,None,size=(160,round(160*H/W)),gray=True)
    if mc is None:
        s,e=0,len(G)
        med=np.median(np.abs(np.diff(G.astype(float),axis=0)).mean(axis=(1,2)))
        j=float(np.abs(G[-1].astype(float)-G[0].astype(float)).mean()/med)
    else:
        s,e,j=vf.find_loop(G,fps,mc,L['window_frames'],L['must_cover_fraction_of_motion'])
    F=vf.read_frames(p,0,None); T=L['target_seconds']
    order=list(range(s,e)); N=max(2,math.ceil(T*fps/len(order)))
    out=f'/home/claude/vf/out/{name}_TEST_loop.mp4'
    vf.write_video((F[k] for _ in range(N) for k in order),out,W,H,fps)
    rep[name]=dict(source=src,start=s,end=e,cycle_s=round((e-s)/fps,2),joint=round(j,2),verdict=vf.joint_verdict(j,cfg),repeats=N)
    print(name,rep[name],flush=True)
json.dump(rep,open('/home/claude/vf/out/loop_report.json','w'),indent=1)
