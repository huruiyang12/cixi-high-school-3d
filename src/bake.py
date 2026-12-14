from mesh import *
import ctypes,subprocess
from pathlib import Path
def divide(p,uv,col):
 d=max(math.dist(p[0],p[1]),math.dist(p[3],p[2]))
 e=max(math.dist(p[0],p[3]),math.dist(p[1],p[2]))
 if max(d,e)<2.4 or min(d,e)<.35:return [(p,uv,col)]
 nx=min(36,math.ceil(d/2.55));ny=min(19,math.ceil(e/2.55))
 u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1))
 a=np.stack(((1-u)*(1-v),u*(1-v),u*v,(1-u)*v),-1)
 q=np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:],a[1:,:-1]],2).reshape(-1,4,4)
 return list(zip(q@np.array(p),q@np.array(uv),q@np.array(col)))
def bake():
 source=Path('src/occlude.cpp');lib=Path('work/occlude.dylib')
 if not lib.exists() or lib.stat().st_mtime<source.stat().st_mtime:
  subprocess.run(['clang++','-std=c++17','-dynamiclib','-O3','-ffast-math',str(source),'-o',str(lib)],check=True)
 mesh=[];query=[];index=[]
 for name,groups in batches.items():
  if not name[:2].isdigit():continue
  num=int(name[:2])
  if num in (18,19,20) or num>20:continue
  for mat,items in groups.items():
   if mat in ('iron','centennial','tree1','crown','bloom','lily','water','stairs','entry'):continue
   mesh.extend(a[0] for a in items)
   items[:]=[p for it in items for p in divide(*it)]
   index.append((items,len(query),mat));query.extend(v[0] for v in items)
 mesh=np.ascontiguousarray(mesh,'f');query=np.ascontiguousarray(query,'f');dst=np.zeros(query.shape[:2],'f')
 dll=ctypes.CDLL(str(lib));fn=dll.bake;fn.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];fn.restype=None
 fn(mesh.ctypes.data,len(mesh),query.ctypes.data,len(query),dst.ctypes.data)
 print('Ambient light samples',dst.size*32,np.round(np.percentile(dst,[10,50,90]),3))
 for items,first,mat in index:
  strength=.39 if mat in ('LibraryRear','LibEast','LibWest','GymNorth','GymMonolith','NorthPlinth','gate','hall','east','west','portico','groove','pane','base','dorm') else .89
  for j,(v,uv,c) in enumerate(items):
   a=dst[first+j]; shade=1-(1-a)*strength
   items[j]=(v,uv,shade[:,None]*np.array(c))
