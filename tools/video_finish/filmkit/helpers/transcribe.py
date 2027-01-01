"""Word times for narration files, to check every word and to place cues. python3 transcribe.py out.json v0.mp3 v1.mp3 calls.mp3 ...
Needs the faster-whisper package. Listen before trusting it: it can mishear."""
import json, os, subprocess, sys
import numpy as np

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', compute_type='int8', cpu_threads=1); R = {}
    for f in sys.argv[2:]:
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), np.float32)
        w = R[os.path.splitext(os.path.basename(f))[0]] = [(q.word.strip(), round(q.start, 2), round(q.end, 2)) for s in m.transcribe(x, word_timestamps=True)[0] for q in s.words]
        print(f, ' '.join(a if i % 6 else f'[{b}]{a}' for i, (a, b, _) in enumerate(w)))
    json.dump(R, open(sys.argv[1], 'w'))
