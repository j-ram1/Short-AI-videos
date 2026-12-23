import cv2 as c,numpy as n,math
from functools import lru_cache
from pathlib import Path
c.setNumThreads(1)
def ease(p):
 p=max(0,min(1,p));return p*p*(3-2*p)
def tween(a,b):
 d=c.DISOpticalFlow_create(c.DISOPTICAL_FLOW_PRESET_MEDIUM)
 gray=lambda x:c.cvtColor(x,c.COLOR_BGR2GRAY)
 ac=gray(a);bc=gray(b)
 p=d.calc(ac,bc,None);q=d.calc(bc,ac,None)
 xy=n.indices(ac.shape,dtype='f')[::-1].transpose(1,2,0).copy()
 def go(u):
  if u<=0:return a
  if u>=1:return b
  l=c.remap(a,xy-p*u,None,1,borderMode=1);r=c.remap(b,xy-q*(1-u),None,1,borderMode=1)
  return c.addWeighted(l,1-u,r,u,0)
 return go
def view(p,cx,scale=1.,cy=.42):
 h,w=p.shape[:2];hh=h/scale;ww=hh*9/16
 offset=max(.4,min(w-ww-.4,cx*w-ww/2))
 return c.warpAffine(p,n.array([[ww/720,0,offset],[0,hh/1280,(h-hh)*cy]],'f'),(720,1280),flags=c.INTER_CUBIC|c.WARP_INVERSE_MAP,borderMode=1)
import wave,subprocess as sp
base=Path(__file__).resolve().parent
@lru_cache(None)
def pose(name):
 return c.imread(str(base/'poses'/(name+'.png')))
@lru_cache(None)
def move(i,j):return tween(pose(i),pose(j))
def act(keys,t):
 for (f,a),(g,b) in zip(keys,keys[1:]):
  if t<=g:return move(a,b)(ease((t-f)/(g-f))) if a!=b else pose(a)
 return pose(keys[-1][1])
with wave.open(str(base/'../edit/Speech.wav'),'rb') as w:
 voice=n.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f')/32768
# A phosphor monitor tracks the time-domain speech signal with three fading traces.
def scope(k):
 im=n.zeros((800,620,3),n.uint8)
 im[:]=(18,19,17)
 for a,v in enumerate([65,43,12,5,2,13,28]):
  c.rectangle(im,(13+a*2,58+2*a),(606-a*2,634-a*2),(v,v,v),2)
 im[74:618,29:591]=(23,31,12)
 for x in range(40,586,45):c.line(im,(x,76),(x,616),(42,59,27))
 for y in range(76,617,45):c.line(im,(30,y),(590,y),(42,59,27))
 for x in range(40,586,9):c.line(im,(x,342),(x,350),(90,126,60))
 c.putText(im,'CH 1   /   TEL',(58,139),0,.87,(126,211,155),2,16)
 c.putText(im,'5 ms',(444,139),0,.87,(126,211,155),2,16)
 for i in range(5):
  y=685+i*21;c.line(im,(246,y),(565,y),(4,6,4),10,16);c.line(im,(246,y+6),(565,y+6),(47,44,36),1,16)
 c.circle(im,(79,693),12,(27,114,252),-1,16)
 c.putText(im,'LINE',(104,702),0,.74,(165,164,157),2,16)
 glow=n.zeros_like(im)
 for i in range(4):
  start=k*2000-300*i
  sig=voice[start:start+2640:5];yy=346+144*n.tanh(sig*6)
  pts=n.column_stack([n.arange(len(sig))+46,yy]).astype('int32')
  layer=n.zeros_like(im);c.polylines(layer,[pts],False,(135,248,169),2,16)
  glow=c.addWeighted(glow,1,layer,.46**i,0)
 im=c.add(im,c.GaussianBlur(glow,(31,31),7));im=c.add(im,glow)
 im[::3]=im[::3]*.81
 m=c.getRotationMatrix2D((310,346),5.5,(1.58+.012*(k-96)))
 m[:,2]+=(40,201)
 return c.warpAffine(im,m,(720,1280),borderMode=1)
rain=n.random.default_rng(102).uniform(0,1,(320,3))
def glass(a,t,exterior=False):
 layer=a.copy()
 for x,y,s in rain:
  speed=(10+s*31) if exterior else (.6+5*s*s)
  py=int((y*1440+t*speed)%1440-100);px=int((x*770-t*speed*.13)%770-20)
  l=int(4+speed*1.6)
  c.line(layer,(px,py),(px+int(l*.13),py-l),(193,167,136),1+int(s>.86),16)
  if not exterior:c.circle(layer,(px,py),int(s*2)+1,(214,205,181),-1,16)
 return c.addWeighted(a,.85,layer,.15,0)
def shot(j,a):
 if j<26:
  p=act([(0,'listen'),(6,'p4_s'),(11,'p4_s'),(14,'phone'),(18,'p4_s'),(25,'listen')],j)
  return view(p,.665,1.01+.09*ease(j/25),.42)
 if 96<=j<115:return scope(j)
 if 257<=j<289:return glass(a,j-257,True)
 if 289<=j<329:
  t=j-289
  p=act([(0,'look'),(7,'look'),(11,'p0_s'),(17,'catch'),(27,'catch'),(39,'p0_1')],t)
  return view(p,.505,1.015+.108*ease(t/39))
 if 372<=j<398:
  p=act([(0,'p4_s'),(10,'listen'),(25,'listen')],j-372)
  return view(p,.667,1.26-.11*ease((j-372)/25),.35)
 if 438<=j<491:
  t=j-438
  p=act([(0,'p10_s'),(6,'dad'),(12,'p10_0'),(21,'p10_1'),(30,'p10_0'),(39,'p10_1'),(50,'p10_s')],t)
  pic=view(p,.635+.075*ease(t/52),1.015+.21*ease(t/52),.34)
  return glass(c.convertScaleAbs(pic,alpha=1+.15*math.exp(-((t-5)/2.1)**2)),t)
 if 491<=j<526:
  t=j-491
  p=act([(0,'catch'),(8,'catch'),(15,'p0_s'),(20,'look'),(31,'p0_0')],t)
  return view(p,.51,1.22+.17*ease(t/34),.28)
 return a
if __name__=='__main__':
 v=c.VideoCapture(str(base/'../edit/Picture.mp4'))
 cmd='ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -i ../promo.mp4'.split()
 for lang,sub in [('en','English'),('te','title')]:
  cmd+=f'-map 0:v -map 1:a -vf eq=gamma=1.04:contrast=1.02:saturation=0.95,ass=../edit/{sub}.ass -c:a copy -c:v libx264 -threads 2 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart {lang}.mp4'.split()
 proc=sp.Popen(cmd,cwd=base,stdin=sp.PIPE)
 for j in range(580):
  ok,a=v.read();assert ok
  proc.stdin.write(shot(j,a).tobytes())
 proc.stdin.close();assert proc.wait()==0
