import pycolmap as p,numpy as np,json,os,sys
from scipy.spatial.transform import Rotation
os.chdir('work')
gps=json.load(open('gps.json'))
def align(a,b):
 ac=a.mean(0);bc=b.mean(0)
 u,s,vt=np.linalg.svd((b-bc).T@(a-ac))
 R=u@np.diag([1,1,np.linalg.det(u@vt)])@vt
 k=s.sum()/np.sum((a-ac)**2)
 T=bc-k*R@ac
 return k,R,T
def getmod(which=0):return p.Reconstruction(f'sfm/{which}')
if __name__=='__main__':
 mod=getmod(int(sys.argv[1]) if len(sys.argv)>1 else 0)
 print(mod.summary(),mod.cameras)
 im=sorted(mod.images.values(),key=lambda i:i.name)
 a=np.array([i.projection_center() for i in im])
 b=np.array([gps[i.name][:3] for i in im])
 ids=np.ones(len(a),bool)
 for mx in [20,8,5]:
  k,R,T=align(a[ids],b[ids]);c=a@R.T*k+T;ids=np.linalg.norm(c-b,axis=1)<mx
 print('scale',k,'residual', np.percentile(np.linalg.norm(c-b,axis=1),[25,50,75,95]))
 r=np.deg2rad(20)
 H=np.array([[np.cos(r),-np.sin(r),0],[0,0,1],[-np.sin(r),-np.cos(r),0]])
 P=np.array([i.xyz for i in mod.points3D.values()])
 cloud=((P@R.T*k+T)@H.T)
 print('cloud',np.percentile(cloud,[10,50,90],axis=0))
 for i,v,q in zip(im,c@H.T,b@H.T):
  W=i.cam_from_world().rotation.matrix()@R.T@H.T
  print(i.name[:7],*('%6.1f'%x for x in v),'d',np.round(v-q,1),'dir',W[2].round(2))
 np.savez('rough.npz',k=k,R=H@R,T=H@T,cloud=cloud)
