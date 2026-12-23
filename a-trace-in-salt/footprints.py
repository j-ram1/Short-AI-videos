import cv2 as c,numpy as np,math,subprocess as sp
from pathlib import Path
c.setNumThreads(1)
rng=np.random.default_rng(848)
H,W=1280,720
y,x=np.indices((H,W),dtype='f')
def grain(r):return c.resize(rng.standard_normal((H//r,W//r),dtype='f'),(W,H),interpolation=c.INTER_CUBIC)
dust=grain(1)*11+grain(3)*5+grain(24)*5+grain(100)*6+np.sin(.33*y+.12*x+grain(45))*6
paper=np.clip(np.array([189,225,245])+dust[:,:,None]-(.00011*(x-360)**2+.00004*(y-500)**2)[:,:,None],0,255).astype('uint8')
for i in range(1350):
 a,b=rng.integers([0,0],[W,H]);c.line(paper,(a,b),(a+int(rng.integers(2,18)),b-3),(144,192,216),1,16)
m=np.zeros((440,240),'uint8')
pts=np.array([[35,166],[24,108],[25,67],[38,31],[63,14],[93,9],[131,17],[168,40],[200,85],[214,131],[214,174],[199,230],[187,284],[182,365],[167,397],[145,411],[97,415],[65,401],[49,368],[48,321],[67,264],[64,225]])
c.fillPoly(m,[pts],255,16);m=c.GaussianBlur(m,(23,23),6);m=(m>120).astype('uint8')*255
for i in [58,86,227,249,311,338,365,392]:
 c.polylines(m,[np.array([[0,i],[117,i-23],[240,i]])],False,0,7,16)
m[277:292]=0
c.circle(m,(119,149),70,0,-1,16);c.circle(m,(119,149),65,255,-1,16)
for j in range(8):
 a=math.pi*j/4;c.ellipse(m,(119+round(35*math.cos(a)),149+round(35*math.sin(a))),(23,11),j*45,0,360,0,-1,16)
c.circle(m,(119,149),9,0,-1,16)
m[rng.random(m.shape)<.065]=0
def stamp(im,X,Y,h,col):
 w=round(h*240/440);mask=c.resize(m,(w,h),interpolation=c.INTER_AREA)
 a,b=X-w//2,Y-h//2
 l,r=max(0,a),min(W,a+w);u,v=max(0,b),min(H,b+h)
 if l>=r or u>=v:return
 roi=im[u:v,l:r];alpha=mask[u-b:v-b,l-a:r-a,None].astype('f')/255
 roi[:]=roi*(1-alpha)+alpha*(np.array(col)+dust[u:v,l:r,None]*.65)
navy=(59,37,18);red=(29,42,172)
def shot(t):
 im=paper.copy()
 if t<88:
  for j in range(10):
   dt=t-1-8*j
   if dt<0:continue
   X=256+200*(j%2);Y=844-168*(j//2)-40*(j%2)
   stamp(im,X,Y,round(157+32*math.exp(-dt)),red if t>=65+j else navy)
   if dt<8:
    for a in range(0,360,5):
     z=math.radians(a);p=(int(X+(40+dt*4)*math.cos(z)),int(Y+(70+dt*4)*math.sin(z)))
     c.circle(im,p,2 if dt<3 else 1,navy,-1,16)
  for X in [150,562]:c.line(im,(X,42),(X,925),navy,2,16)
  for i in range(45):
   for X in [150,562]:c.line(im,(X,44+20*i),(X+(17 if i%5==0 else 7)*(1 if X==150 else -1),44+20*i),navy,1,16)
 else:
  z=min(1,(t-88)/22);z=z*z*(3-2*z)
  for j in range(2):
   X=round(202+316*j+(1-2*j)*158*z)
   stamp(im,X,524,520+round(160*z),red if j else navy)
  if t>=110:
   r=round(130-30*min(1,(t-110)/6))
   c.ellipse(im,(360,415),(r,r),-35,0,min(355,45*(t-109)),navy,4,16)
 return im
if __name__=='__main__':
 cmd='ffmpeg -n -v error -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -pix_fmt yuv420p footprints.mp4'
 process=sp.Popen(cmd.split(),stdin=sp.PIPE)
 for frame in range(123):
  process.stdin.write(shot(frame).tobytes())
 process.stdin.close()
 if process.wait():raise RuntimeError('FFmpeg export failed')
