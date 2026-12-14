"""Track the 42 s frame to known 3D points, then calibrate the entrance signage."""
from camera import *
from pathlib import Path
def prepare():
 import pycolmap as pc
 from track import parse,interp
 root=Path('work/r4/ref')
 model=pc.Reconstruction("work/sfm/0")
 z=np.load('work/P.npz')
 cam=cams['145_040'];f=cam["f"];K=np.float64([[f,0,800],[0,f,450],[0,0,1]])
 coeff=np.array([cam["k"],0,0,0,0])
 def gray(im):return cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(1600,900),interpolation=cv2.INTER_AREA)
 ref=cv2.imread(str(root/'t42.jpg'));tar=gray(ref)
 X=[];U=[]
 for file in ['145_040','145_045','145_032']:
  im=next(i for i in model.images.values() if i.name.startswith(file))
  pts=[p for p in im.points2D if p.has_point3D()]
  u=np.float32([p.xy for p in pts])-.5
  world=np.array([model.points3D[p.point3D_id].xyz for p in pts])@z['R'].T*z['k']+z['T']
  src=gray(cv2.imread('work/frames/'+file+'.jpg'))
  v,g,err=cv2.calcOpticalFlowPyrLK(src,tar,u,None,winSize=(31,31),maxLevel=4)
  uu,_,_=cv2.calcOpticalFlowPyrLK(tar,src,v,None,winSize=(31,31),maxLevel=4)
  ok=(g.ravel()==1)&(np.linalg.norm(u-uu,axis=1)<.75)&(err.ravel()<11.)
  X.extend(world[ok]);U.extend(v[ok]+.5)
 X=np.array(X);U=np.array(U)
 ok,rv,tv,ids=cv2.solvePnPRansac(X,U,K,coeff,iterationsCount=500,reprojectionError=2.1,confidence=.999)
 assert ok and len(ids)>50
 rv,tv=cv2.solvePnPRefineLM(X[ids[:,0]],U[ids[:,0]],K,coeff,rv,tv)
 R=cv2.Rodrigues(rv)[0];o=(-R.T@tv).flatten()
 t=json.load(open(root/'times.json'))['42'];a=interp(parse(145)[0],t)
 current=dict(o=o.tolist(),R=R.tolist(),f=f,k=cam["k"],srt=dict(t=t,altitude=a[2],ct=a[3],ev=a[4],iso=a[6],shutter=a[7]))
 views=json.load(open('work/r2/poses.json'));views['145_042']=current
 print('fit',len(ids),o,'median',np.median(np.linalg.norm(uvmap(X[ids[:,0]],current)-U[ids[:,0]],axis=1)))
 for v in [87.7,88.1]:
  print('stele',plane([[520,718],[1105,718],[520,767]],current,v,2))
 json.dump(views,open('work/r2/poses.json','w'),indent=1)
 json.dump(current,open('work/r4/mottoCam.json','w'),indent=1)
 grid=K.copy();grid[:2]*=1.6;K[:2]*=2.4
 m,n=cv2.initUndistortRectifyMap(K,coeff,None,grid,(2560,1440),cv2.CV_16SC2)
 cv2.imwrite('work/lens/145_042.jpg',cv2.remap(grade(ref),m,n,cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':prepare()
