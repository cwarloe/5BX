"""Save the exact frames where clips must meet, for use as start/end pictures and for colour matching: writes ends/*.png.
assemble_round.py, finish_clip.py and intro work need them. Run in the clip folder, with assemble_round.py beside it or given as an argument."""
import os, sys
import cv2

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'assemble_round.py'
    G = {}; exec(open(src).read().split("E={k:")[0], G)         # the first half of that script: load the clips, rescale the jump clip
    T1, T2, R, HP = G['T1'], G['T2'], G['R'], G['HP']; os.makedirs('ends', exist_ok=True)
    for n, x in dict(RUN_T1_100=T1[100], RUN_T1_124=T1[124], JUMP_H28=HP[28], JUMP_H46=HP[46], RUN_T2_84=T2[84], RUN_R35=R[35]).items():
        cv2.imwrite(f'ends/{n}.png', x)
    print('wrote ends/')
