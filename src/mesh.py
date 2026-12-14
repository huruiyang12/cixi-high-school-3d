"""Small glTF builder. Metres, Y up, +Z to the entrance. A material is a texture stem or #sRGB."""
import os,json,struct,math,random
from math import sin,cos,pi,sqrt
from collections import defaultdict
import numpy as np
from functools import lru_cache
random.seed(48)
copies=defaultdict(list)
batches=defaultdict(lambda:defaultdict(list))
group='site'
def part(name):
 global group
 group=name
tile={'sod':9.18,'HedgeBox':15,'lithic':7.89,'Bark':1.65,'asphalt':6.2,'Verge':8.13,'mulch':2.41,'pavingR':4.6,'quayside':4.16,'brick':4.3,'stone':7.2,'slate':6.4,'concrete':10,'water':12,'lotus':12,'sash':4,'cascade':12,'entry':5.9}
W='#edeae2';K='#292833';G='#333440';D='#191a24';B='brick';S='stone';R='slate'
@lru_cache(None)
def rgba(s):
 return tuple(int(s[i:i+2],16) for i in (1,3,5))
def quad(a,b,c,d,mat,shade=1,uv=None):
 if mat.startswith('#'): col=rgba(mat);mat='Colour'
 else:col=(255,255,255)
 if uv is None:
  if mat in tile:
   u=math.dist(a,b)/tile[mat];v=math.dist(a,d)/tile[mat];uv=((0,0),(u,0),(u,v),(0,v))
  else:uv=((0,0),(1,0),(1,1),(0,1))
 if isinstance(shade,(float,int,np.floating)):
  col=tuple(x*shade for x in col); col=(col,)*4
 else: col=[tuple(x*s for x in col) for s in shade]
 batches[group][mat].append(((a,b,c,d),uv,col))
def face(x,y,z,w,h,mat,shade=1,side=1,uv=None):
 a=x-w*side/2;b=x+w*side/2
 quad((a,y+h,z),(b,y+h,z),(b,y,z),(a,y,z),mat,shade,uv)
def plane(x,z,w,d,y,mat,shade=1,uv=None):
 a=x-w/2;b=x+w/2;c=z-d/2;e=z+d/2
 quad((a,y,c),(b,y,c),(b,y,e),(a,y,e),mat,shade,uv)
def box(x,y,z,w,h,d,m,shade=1,top=True,base=False):
 if w<=0 or h<=0 or d<=0:raise ValueError([x,y,z,w,h,d])
 a=x-w/2;b=x+w/2;c=z-d/2;e=z+d/2;t=y+h
 low=shade*(.73 if y<.15 and h>1 else .95)
 face(x,y,e,w,h,m,(shade,shade,low,low))
 face(x,y,c,w,h,m,(.91*shade,.91*shade,.90*low,.90*low),-1)
 quad((a,t,c),(a,t,e),(a,y,e),(a,y,c),m,(.82*shade,.82*shade,low*.81,low*.81))
 quad((b,t,e),(b,t,c),(b,y,c),(b,y,e),m,(.96*shade,.96*shade,low*.94,low*.94))
 if top:plane(x,z,w,d,t,m,shade*1.08)
 if base:plane(x,z,w,-d,y,m,shade*.6)
def beam(a,b,r,m,n=5,shade=1,r2=None):
 # polygonal strut of arbitrary orientation
 ax,ay,az=a;bx,by,bz=b;u,v,w=bx-ax,by-ay,bz-az;L=sqrt(u*u+v*v+w*w)
 if L<1e-6:return
 u/=L;v/=L;w/=L
 l=sqrt(u*u+w*w)
 i,j,k=(w/l,0,-u/l) if l>1e-7 else (1,0,0)
 X,Y,Z=v*k-w*j,w*i-u*k,u*j-v*i
 for t in range(n+1):
  p=cos(t*2*pi/n);q=sin(t*2*pi/n)
  x=i*p+X*q;y=j*p+Y*q;z=k*p+Z*q
  s=r if r2 is None else r2
  A=(ax+x*r,ay+y*r,az+z*r);E=(bx+x*s,by+y*s,bz+z*s)
  if t:quad(A0,A,E,E0,m,shade*(.85+.1*y+.09*x+.065*z))
  A0,E0=A,E
def rod(x,z,y,h,r,m,n=6):beam((x,y,z),(x,y+h,z),r,m,n)
def wall(x0,x1,z0,z1,y,t,m,sh=1):box((x0+x1)/2,y,(z0+z1)/2,x1-x0,t-y,z1-z0,m,sh)
def hip(x,z,w,d,y,rise,lip=.37,mat=R,shade=1,depth=None):
 # hipped roof with an overhanging, layered fascia and hips
 h=y+rise;a=x-w/2;b=x+w/2;c=z-d/2;e=z+d/2
 q=min(w,d)*.5 if depth is None else depth
 U=(a+q,h,c+q);V=(b-q,h,c+q);M=(b-q,h,e-q);N=(a+q,h,e-q)
 corners=[(a,y,c),(b,y,c),(b,y,e),(a,y,e)]
 top=[U,V,M,N]
 for j in range(4):
  i=(j+1)%4
  L=(w if j%2==0 else d);u=tile.get(mat,6.4);s=q/u
  quad(top[i],top[j],corners[j],corners[i],mat,shade*[1,.92,.85,1][j],[((L-q)/u,0),(s,0),(0,s),(L/u,s)])
  beam(corners[j],top[j],.079,'#555460',4)
 if d>2*q and w>2*q:plane(x,z,w-2*q,d-2*q,h,'concrete',1.13*shade)
 if d>2*q:beam(U,N,.088,'#535462')
 if w>2*q:beam(U,V,.095,'#535461')
 box(x,y-lip,z,w,lip,d,'#32313a',shade,False,True)
 box(x,y-lip-.1,z,w-.13,.13,d-.13,'#676775',shade,False)
def export(path,report="work/r2/geometry.json"):
 doc=dict(asset={'version':'2.0','generator':'Cixi 2022 | calibrated aerial reconstruction'},scene=0,scenes=[{'name':'慈溪中学 2022.06','nodes':[]}],nodes=[],meshes=[],bufferViews=[],accessors=[],materials=[],textures=[],images=[],buffers=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497),dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)])
 data=bytearray()
 def add(typ,val):
  l=doc[typ];l.append(val);return len(l)-1
 def view(blob,target=None):
  o=len(data);data.extend(blob); data.extend(b'\x00'*(-len(data)%4))
  spec=dict(buffer=0,byteOffset=o,byteLength=len(blob))
  if target:spec['target']=target
  return add('bufferViews',spec)
 def accessor(a,t,comp=5126,normal=False,pos=False):
  item=dict(bufferView=view(a.tobytes(),34963 if t=='SCALAR' else 34962),componentType=comp,count=len(a),type=t)
  if normal:item['normalized']=True
  if pos:item.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  return add('accessors',item)
 @lru_cache(None)
 def material(name):
  pbr={'metallicFactor':0,'roughnessFactor':.9}; mat={'name':name,'doubleSided':True,'pbrMetallicRoughness':pbr}
  if name=='water':pbr.update(roughnessFactor=.22,metallicFactor=.06)
  if name!='Colour':
   png=os.path.exists(f'work/tex/{name}.png'); typ='png' if png else 'jpg'
   image=add('images',dict(bufferView=view(open(f'work/tex/{name}.{typ}','rb').read()),mimeType='image/png' if png else 'image/jpeg',name=name))
   pbr['baseColorTexture']={'index':add('textures',dict(source=image,sampler=0 if name in tile else 1))}
   if name=='shade':mat.update(alphaMode='BLEND')
   elif png:mat.update(alphaMode='MASK',alphaCutoff=.365 if name=='arbor' else .39)
  return add('materials',mat)
 count=0;extra=0
 for name,mats in batches.items():
  primitives=[]
  for mat,items in mats.items():
   v,uv,color=zip(*items);v=np.array(v,'<f4'); uv=np.array(uv,'<f4').reshape((-1,2));color=np.clip(np.array(color,'f').reshape((-1,3))/255,0,1)
   color=np.column_stack([np.where(color>.04045,((color+.055)/1.055)**2.4,color/12.92),np.ones(len(color),'f')])
   norm=np.cross(v[:,3]-v[:,1],v[:,2]-v[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),.0000001)
   bad=np.linalg.norm(norm,axis=1)<.9;norm[bad]=[0,1,0]
   attr={'POSITION':accessor(v.reshape(-1,3),'VEC3',pos=True),'NORMAL':accessor(np.repeat(norm,4,axis=0),'VEC3'),'COLOR_0':accessor((color*255+.5).astype('u1'),'VEC4',5121,True)}
   if mat!='Colour':attr['TEXCOORD_0']=accessor(uv,'VEC2')
   idx=(np.arange(len(v))[:,None]*4+np.array([0,2,1,0,3,2])).reshape(-1,3)
   vs=v.reshape(-1,3)[idx];idx=idx[np.sum(np.cross(vs[:,1]-vs[:,0],vs[:,2]-vs[:,0])**2,axis=1)>1e-14]
   count+=len(idx);extra+=max(len(copies.get(name,[]))-1,0)*len(idx);idx=idx.ravel()
   small=idx.max()<65535
   primitives.append(dict(attributes=attr,material=material(mat),indices=accessor(idx.astype('<u2' if small else '<u4'),'SCALAR',5123 if small else 5125)))
  mesh=add('meshes',dict(name=name,primitives=primitives))
  if name in copies:
   children=[add('nodes',dict(name=name+'_'+str(j),mesh=mesh,translation=t,rotation=q,scale=sc)) for j,(t,q,sc) in enumerate(copies[name])]
   node=add('nodes',dict(name=name,children=children))
  else:node=add('nodes',dict(name=name,mesh=mesh))
  doc['scenes'][0]['nodes'].append(node)
 doc['buffers'].append(dict(byteLength=len(data)))
 js=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
 with open(path,'wb') as f:
  f.write(struct.pack('<4s4I',b'glTF',2,len(js)+len(data)+28,len(js),0x4e4f534a));f.write(js);f.write(struct.pack('<II',len(data),0x004e4942));f.write(data)
 json.dump(dict(meshes=len(batches),materials=len(doc['materials']),prototype_triangles=count,scene_triangles=extra+count,trees=sum(len(v) for k,v in copies.items() if k.startswith('Canopy')),lotus_leaves=27*sum(len(v) for k,v in copies.items() if k.startswith('Lotus')),blossoms=sum(len(v) for k,v in copies.items() if k.startswith('Petal')),vehicles=sum(len(v) for k,v in copies.items() if k.startswith('Traffic')),counts={k:len(v) for k,v in copies.items()}),open(report,'w'),indent=2)
 print(len(batches),'groups',len(doc['materials']),'materials',count,'triangles',len(data)/1e6,'MB')
