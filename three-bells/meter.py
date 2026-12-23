import cv2 as c,numpy as n,wave,math
from PIL import Image,ImageFont,ImageDraw
c.setNumThreads(1)
rng=n.random.default_rng(214)
W,H=1000,1600
Y,X=n.indices((H,W),dtype='f')
def exp(x):return n.exp(-x*x)
def glow(x,y,r,h):return exp((X-x)/r)*exp((Y-y)/h)
def col(a,b):return a[:,:,None]*n.array(b,dtype='f')
def rgb(im):return n.uint8(n.clip(im,0,255))
def label(im,t,xy,s,fill,style='DejaVuSans-Bold.ttf'):
 a=Image.fromarray(im);d=ImageDraw.Draw(a);d.text(xy,t,fill=fill,anchor='mm',font=ImageFont.truetype(style,s));im[:]=n.asarray(a)
def rim(im,x,y,a,b):
 for i,r in enumerate([4,2,0,-3,-6,-7,-8,-11,-18,-20]):
  l=[6,24,80,48,11,2,3,15,8,0][i]
  c.rectangle(im,(x-r,y-r),(a+r,b+r),(int(l*1.13),l,int(l*.89)),-1,c.LINE_AA)
def dial(t,r):return (round(500+r*math.sin(t)),round(1020-r*math.cos(t)))
def base():
 im=rgb(col(1+glow(760,150,550,600)*1.3,(24,19,16)))
 for j in range(12):
  a=65+j*76;c.line(im,(a,168),(a,277),(91,79,67),26,16);c.line(im,(a,164),(a,275),(6,4,3),26,16)
 rim(im,66,335,934,904)
 rim(im,213,995,787,1200)
 im[1016:1180,234:767]=(9,5,84)
 label(im,'ON AIR',(500,1096),111,(170,233,255))
 for x in [111,889]:
  for y in [377,863,1090]:
   for r,col1 in [(26,(1,1,1)),(20,(72,67,59)),(18,(37,37,32))]:c.circle(im,(x,y),r,col1,-1,16)
   c.ellipse(im,(x,y),(18,18),0,196,302,(123,126,127),2,16)
   s=rng.uniform(-3,3);a,b=round(math.cos(s)*15),round(math.sin(s)*15)
   c.line(im,(x+a,y+b),(x-a,y-b),(9,7,6),6,16)
 for x in range(60,1000,148):
  for l,col1 in [(75,(6,6,6)),(62,(92,75,54)),(58,(16,14,14)),(39,(36,32,25))]:c.circle(im,(x,1442),l,col1,-1,16)
  c.line(im,(x,1440),(x-17,1395),(170,164,146),7,16)
 zone=rgb(col(.63+glow(210,415,400,230)*.63+glow(871,419,410,240)*.61,(84,181,243)))
 dk=(14,17,27);red=(9,25,164)
 for j in range(69):
  t=(j-34)*.0155;clr=red if j>=49 else dk
  c.line(zone,dial(t,609),dial(t,555 if j%4==0 else 583),clr,4 if j%4==0 else 2,16)
  c.line(zone,dial(t,616),dial(t+.016,616),clr,7,16)
 for j,txt in [(0,'−20'),(10,'−10'),(22,'−7'),(30,'−5'),(38,'−3'),(44,'−1'),(49,'0'),(55,'1'),(61,'2'),(67,'3')]:
  label(zone,txt,dial((j-34)*.0155,644),26,red if j>=49 else dk)
 label(zone,'VU',(500,588),55,dk)
 label(zone,'L I N E    0 1',(500,665),24,dk)
 im[362:819,152:848]=zone[362:819,152:848]
 bottom=im[819:].copy()
 c.ellipse(im,(500,940),(235,180),0,0,360,(8,9,12),-1,16)
 c.ellipse(im,(500,944),(230,180),0,0,360,(32,27,20),-1,16)
 im[819:]=bottom
 shadow=(1-.35*exp((X-150)/40)-.35*exp((X-850)/40))*(1-.58*exp((Y-819)/50))
 im=im.astype('f')*shadow[:,:,None]
 # tungsten spill around the tally and reflected practicals
 im+=col(glow(501,1092,313,120),(1,4,93))+col(glow(840,340,250,450),(32,21,12))
 im+=rng.standard_normal((H,W,1),dtype='f')*4.8
 for i in range(1900):
  x,y=int(rng.uniform(0,W)),int(rng.uniform(0,H));l=int(rng.uniform(27,145));c.line(im,(x,y),(x+int(rng.uniform(-4,4)),y+1),(l,l,l),1,16)
 for k in [14,24,45]:
  im[985:1220,183:817]+=c.GaussianBlur(n.maximum(im[985:1220,183:817]-136,0),(0,0),k)*.62
 return rgb(im)
body=base()
glass=(col(exp((X+.34*Y-682)/32)*glow(445,482,400,140),(35,33,34))+col(glow(121,471,472,106),(42,36,28))+col(glow(841,431,286,80),(12,30,58)))
glass[:363]=0;glass[819:]=0;glass[:,:152]=0;glass[:,848:]=0
def panel(f,t):
 im=body.copy()
 # Pointer, with its shadow cast behind the scale.
 shadow=n.zeros((H,W),dtype='uint8')
 c.line(shadow,dial(t,635),dial(t,173),230,6,16);shadow[779:]=0
 im=rgb(im*(1-c.GaussianBlur(n.roll(shadow,(11,-6),(0,1)),(17,17),5)[:,:,None]/610))
 c.line(im,dial(t,635),dial(t,180),(7,10,42),5,16)
 c.line(im,dial(t,634),dial(t,176),(14,14,23),2,16)
 u=f/45
 im=rgb(im+n.roll(glass,int(-60*u),axis=1))
 quad=n.float32([[0,0],[W,0],[W,H],[0,H]])
 src=n.float32([[15+90*u,68+90*u],[884-45*u,8+112*u],[1016-98*u,1500-140*u],[88+43*u,1610-137*u]])
 cam=c.getPerspectiveTransform(src,n.float32([[0,0],[720,0],[720,1280],[0,1280]]))
 out=c.warpPerspective(im,cam,(720,1280),flags=c.INTER_LINEAR,borderMode=c.BORDER_REPLICATE)
 y,x=n.indices((1280,720),dtype='f')
 focus=n.minimum(1,((y+.22*x-740+330*u)/490)**2)[:,:,None]
 b=c.resize(c.GaussianBlur(c.resize(out,(180,320)),(9,9),1.38),(720,1280))
 return rgb((out*(1-focus)+b*focus)*((1-.55*((x-360)/535)**2-.38*((y-550)/685)**2)[:,:,None]))
def meter():
 with wave.open('edit/Speech.wav','rb') as w:amp=n.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f').reshape(-1,2000).std(1)
 v=0;pos=-.49
 for j in range(291,376):
  target=max(-.52,min(.51,.218+.363*math.log(max(.01,amp[j]/5810))))
  v=v*.59+(target-pos)*.29;pos=min(.53,max(-.53,pos+v))
  if j>=329:yield panel(j-329,pos)
if __name__=='__main__':
 import subprocess as sp
 p=sp.Popen('ffmpeg -v error -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p Meter.mp4'.split(),stdin=sp.PIPE)
 for i,image in enumerate(meter()):
  if i==43:break
  p.stdin.write(image.tobytes())
 p.stdin.close();assert p.wait()==0
