from camera import *
from align import getmod, Rotation
mod=getmod()
n=np.load('rough.npz')
k,R,T,C=(n[i] for i in ['k','R','T','cloud'])
q=C[(abs(C[:,0])<140)&(abs(C[:,2]+70)<200)]
A=np.c_[q[:,0],q[:,2],np.ones(len(q))]
w=np.array([0,-.009,-5.6])
for d in [2,1.6,1.3,.85,.55,.35,.28,.25,.24]:
 mask=abs(A@w-q[:,1])<d
 w=np.linalg.lstsq(A[mask],q[mask,1],rcond=None)[0]
 print(np.sum(mask),w)
U=Rotation.align_vectors([0,1,0],[-w[0],1,-w[1]])[0].as_matrix()
R=U@R;T=U@(T-[0,w[2],0])
c=calibrate(mod,k,R,T)
ref=plane([[812,378],[815,845],[813,179],[694,379],[935,379]],c['145_151'])
print(ref)
v=ref[1]-ref[2]
yaw=-np.arctan2(v[0],v[2])
U=Rotation.from_euler('y',yaw).as_matrix()
R=U@R;T=U@(T-ref[0])
c=calibrate(mod,k,R,T)
for nm,uv in {'145_183':[[285,285],[538,285],[543,547],[289,547],[413,118],[414,685],[656,64],[711,166],[684,114],[688,331],[215,652],[828,463]],'145_151':[[812,378],[815,845],[813,179],[694,379],[935,379]],'162_038':[[835,784],[835,441],[565,741],[1305,740]]}.items():print(nm,plane(uv,c[nm]).round(2))
P=np.array([pt.xyz for pt in mod.points3D.values()])@R.T*k+T
print('yaw',yaw)
json.dump(c,open('cal.json','w'),indent=1)
np.savez('P.npz',P=P,k=k,R=R,T=T,color=np.array([pt.color for pt in mod.points3D.values()]))
for nm in ['145_010','145_058','145_115','145_183','143_039','154_062']:print(nm,c[nm]['o'])
