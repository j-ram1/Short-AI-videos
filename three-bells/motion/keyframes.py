"""Rebuild selected LivePortrait keyframes. Pass the ONNX model directory as argv[1]."""
import cv2 as cv,numpy as np
from pathlib import Path
def frame(k):return cv.imread('poses/p%d_s.png'%k)
import onnxruntime as ort,math,time,sys
o=ort.SessionOptions();o.intra_op_num_threads=2;o.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_ALL
def model(x):return ort.InferenceSession(str(Path(sys.argv[1])/(x+'.onnx')),o)
app=model('appearance_feature_extractor');exp=model('motion_extractor');gen=model('warping_spade')
boxes={0:(.5,.35,1.11),4:(.64,.34,.84),10:(.744,.29,.78)}
def ang(p):
 a=np.exp(p-p.max());return ((a@np.arange(66)/a.sum())*3-97.5).item()
def rot(x,y,z):
 a,b,c=np.radians([x,y,z]);s=np.sin;d=np.cos
 return (np.array([[d(c),-s(c),0],[s(c),d(c),0],[0,0,1]])@np.array([[d(b),0,s(b)],[0,1,0],[-s(b),0,d(b)]])@np.array([[1,0,0],[0,d(a),-s(a)],[0,s(a),d(a)]])).T
def run(k,count):
 im=frame(k);h,w=im.shape[:2];cx,cy,width=boxes[k];side=int(width*w);x=int(cx*w-side/2);y=int(cy*h-side/2)
 square=cv.copyMakeBorder(im,300,300,300,300,cv.BORDER_REFLECT)[300+y:300+y+side,300+x:300+x+side]
 t=cv.resize(square,(256,256))[:,:,::-1].transpose(2,0,1)[None].astype('f')/255
 feat=app.run(None,{'source_image':t})[0];p,j,r,T,E,sc,K=exp.run(None,{'x':t});T[:,2]=0
 pitch,yaw,roll=map(ang,[p,j,r]);K=K.reshape(1,21,3);E=E.reshape(1,21,3)
 def pos(v,blink):
  e=E.copy()
  for a in (11,13):e[:,a,1]+=.024*blink
  for a in (15,16):e[:,a,1]-=.009*blink
  for a in (11,15):e[:,a,0]+=.0002*v
  e[:,19,1]+=.010*jaw
  e[:,14,1]-=.004*jaw
  e[:,17,1]-=.003*jaw
  for eye in (11,15):e[:,eye,0]+=.011*gaze
  for eye in (13,16):e[:,eye,0]+=.009*gaze
  return ((K@rot(pitch+2.8*v,yaw-5.4*v,roll+1.4*v)+e)*sc+T[:,None,:]).astype('f')
 jaw=gaze=0;src=pos(0,0);yy,xx=np.mgrid[-1:1:256j,-1:1:256j];mask=cv.resize(np.clip((.94-xx**2-.88*yy**2)*4,0,1),(side,side))[:,:,None]

 for name,v,b,jaw,gaze in plans[k]:
  start=time.time()
  a=gen.run(None,{'feature_3d':feat,'kp_source':src,'kp_driving':pos(v,b)})[0]
  a=np.clip(a[0].transpose(1,2,0)[:,:,::-1]*255,0,255).astype('uint8')
  out=im.copy();blend=cv.resize(a,(side,side))*mask+square*(1-mask)
  out[max(0,y):min(h,y+side),max(0,x):min(w,x+side)]=blend[max(0,-y):min(side,h-y),max(0,-x):min(side,w-x)]
  cv.imwrite('poses/'+name+'.png',out);print(name,round(time.time()-start,2),flush=True)
boxes[10]=(.744,.29,.78)
plans={0:[('look',-.72,0,.9,-1),('catch',.55,0,1.5,1)],4:[('phone',.25,1.2,.1,0),('listen',-.7,0,-.3,-1)],10:[('dad',.3,.45,.4,-.35)]}
for k in plans:run(k,0)
