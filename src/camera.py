import numpy as np,cv2,json,os
from functools import lru_cache
def uvmap(P,c):
 v=(np.asarray(P)-c['o'])@np.array(c['R']).T
 uv=v[...,:2]/v[...,2:]
 return np.array([800,450])+uv*(c['f']*(1+c['k']*(uv**2).sum(-1,keepdims=True)))
def ray(uv,c):
 z=(np.asarray(uv)-[800,450])/c['f']
 d=z.copy()
 for _ in range(5):d=z/(1+c['k']*(d**2).sum(-1,keepdims=True))
 return np.c_[d,np.ones(len(d))]@np.array(c['R'])
def plane(uv,c,y=0,ax=1):
 r=ray(uv,c);return c['o']+r*((y-c['o'][ax])/r[:,ax:ax+1])
def calibrate(mod,k,R,T):
 return {i.name[:7]:dict(o=(k*R@i.projection_center()+T).tolist(),R=(i.cam_from_world().rotation.matrix()@R.T).tolist(),f=i.camera.params[0],k=i.camera.params[-1]) for i in mod.images.values()}
def grade(img,gain=1):
 v=np.arange(256)/255.
 lut=np.interp(v,[0,.12,.20,.30,.4,.5,.6,.7,.8,.9,1],[.012,.032,.076,.204,.35,.515,.673,.828,.931,.984,1])*gain
 im=cv2.LUT(img,np.uint8(np.clip(lut*255,0,255)))
 return cv2.addWeighted(im,1.19,cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),-.19,0)
@lru_cache(8)
def photo(key):
 return grade(cv2.imread('work/frames/'+key+'.jpg'))
if os.path.exists('work/cal.json'): cams=json.load(open('work/cal.json'))
