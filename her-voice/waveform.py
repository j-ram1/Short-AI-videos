"""Recreate the message waveform as a standalone 36-frame overlay on black."""
import wave
from pathlib import Path
import cv2
import numpy as np

with wave.open(str(Path(__file__).parent / 'edit/Speech.wav')) as f:
    assert f.getframerate()==48000 and f.getnchannels()==1
    samples=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')
level=np.sqrt(np.mean(samples.reshape(-1,2000)**2,axis=1))
bars=np.clip(level[350:417]/np.percentile(level,95),0,1)
out=cv2.VideoWriter('waveform.mp4',cv2.VideoWriter_fourcc(*'mp4v'),24,(720,1280))
if not out.isOpened(): raise RuntimeError('MP4 encoder unavailable')
for frame in range(337,373):
    pic=np.zeros((1280,720,3),np.uint8)
    for j,h in enumerate(bars):
        x,r=96+j*8,int(6+122*h)
        color=(132,201,255) if j<frame-350 else (119,122,126)
        cv2.line(pic,(x,584-r),(x,584+r),color,4,cv2.LINE_AA)
    out.write(pic)
out.release()
