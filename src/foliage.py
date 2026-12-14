"""Branch hierarchies and reusable crown meshes. Local crown radius 1, tree height 1."""
from mesh import *
from spray import spray
from camera import photo,cv2
from textures import save
from pathlib import Path
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(12)
def atlas():
 # Multi-scale leaf and twig clusters, isolated from the canal and courtyard frames.
 N=416;res=np.zeros((4*N,4*N,4),'uint8')
 tiles=[
 ('150_008',820,580,86),('150_008',740,371,73),('150_008',210,760,108),('150_008',835,729,111),
 ('149_000',641,334,56),('149_000',473,680,57),('149_000',812,751,61),('150_008',813,678,81),
 ('145_010',327,305,97),('145_010',1271,281,78),('145_058',175,304,98),('145_058',1248,291,60),
 ('157_012',822,379,73),('157_012',1193,328,88),('150_008',753,655,66),('145_010',335,603,8)]
 for i,(k,x,y,l) in enumerate(tiles):
  im=photo(k);a=int((x-l)*2.4);b=int((x+l)*2.4);c=int((y-l)*2.4);d=int((y+l)*2.4)
  im=cv2.resize(im[c:d,a:b],(N,N),interpolation=cv2.INTER_CUBIC).astype('f')
  X,Y=np.meshgrid(np.linspace(-1,1,N),np.linspace(-1,1,N))
  noise=sum(cv2.resize(rng.normal(0,s,(m,m)),(N,N),interpolation=2)for s,m in [(.06,11),(.062,31),(.046,64),(.032,128),(.029,186)])
  theta=np.arctan2(X,Y);dist=np.hypot(X,Y)
  edge=.796+noise+.067*np.sin(6*theta+i)+.06*np.sin(11*theta+.63*i)
  B,G,R=cv2.split(im)
  green=np.minimum(G-R*.94,G-B*.95)
  density=np.clip((green-2.3)*.091,0,1)
  alpha=np.clip((edge-dist)*20,0,1)*np.clip((green-.8)/7.7,0,1)
  if i in (8,9,10,11):
   alpha=np.clip((.84-dist+.60*noise)*13,0,1)*np.clip((green-7)*.13,0,1)*np.clip((145-R)/30,0,1)
  elif i in (12,13):
   alpha=np.clip((.88-dist+noise)*17,0,1)*np.clip((green-3)/6,0,1)*np.clip((142-B)/29,0,1)
  elif i==15:
   grain=gaussian_filter(rng.normal(size=(N,N)),(.5,2))*13+gaussian_filter(rng.normal(size=(N,N)),(14,1))*73+gaussian_filter(rng.normal(size=(N,N)),(23,3))*236
   im=np.array([64,72,79])+grain[:,:,None]
   alpha=np.ones_like(X)
  else:
   # mask unselected background, keep an opaque core at a distance
   alpha=np.maximum(alpha,np.clip((.45-dist+noise)*20,0,1)*density)
  if i<15:
   im=im*(.96-.14*Y-.075*dist)[:,:,None]
   # bleed green through transparent borders for bilinear filtering
   im=np.where((alpha<.24)[:,:,None],np.array([35,76,48]),im)
   alpha[:4]=0;alpha[-4:]=0;alpha[:,:4]=0;alpha[:,-4:]=0
  res[N*(i//4):N*(i//4+1),N*(i%4):N*(i%4+1)]=spray(i,im) if i<15 else np.uint8(np.clip(np.dstack([im,alpha*255]),0,255))
 save('arbor',res)
 cv2.imwrite('work/r2/leaves.jpg',cv2.resize((res[:,:,:3]*(res[:,:,3:]/255)+(1-res[:,:,3:]/255)*200).astype('uint8'),(670,670)))
def uv(i,pts=((0,0),(1,0),(1,1),(0,1))):
 return [((i%4+.012+.976*u)/4,(i//4+.012+.976*v)/4) for u,v in pts]
def stick(a,b,r,s,n,light):
 u=np.array(b)-a;u/=np.linalg.norm(u)
 i=np.cross(u,[1,0,0]);i/=np.linalg.norm(i);j=np.cross(i,u)
 def vec(q):return i*cos(q)+j*sin(q)
 for k in range(n):
  l=vec(k*2*pi/n);m=vec((k+1)*2*pi/n)
  quad(np.array(b)+l*s,np.array(b)+m*s,np.array(a)+m*r,np.array(a)+l*r,'arbor',light*(.83+.18*l[2]+.061*l[0]),uv(15))
def bunch(x,y,z,w,h,ot,lean,cell,shade):
 # two facets sharing a crease. A random tilt breaks the edge-on silhouette.
 u=np.array([cos(ot),.15*h/w*sin(ot*3.16),sin(ot)])*w
 v=np.array([sin(ot)*lean*w,h,-cos(ot)*lean*w])
 p=np.array([x,y,z])
 k=np.array([sin(ot)*.22*w,0,-cos(ot)*.22*w])
 quad(p-u+v,p+v+k,p-v+k,p-v-u,'arbor',(.98*shade,1.06*shade,.70*shade,.69*shade),uv(cell,[(0,0),(.5,0),(.5,1),(0,1)]))
 quad(p+v+k,p+u+v,p+u-v,p-v+k,'arbor',(1.06*shade,shade,.76*shade,.70*shade),uv(cell,[(.5,0),(1,0),(1,1),(.5,1)]))
def prototype(kind,variation):
 r=random.Random(450+variation+kind*91);dr=r.uniform
 part('Canopy'+str(kind)+'_'+str(variation))
 young=kind==1;willow=kind==2;low=kind==3;far=kind==4
 light=dr(.97,1.19) if not young else dr(1.01,1.22)
 stem=.061 if not young else .052
 h0=.30 if not young else .49
 if not low:
  stick([0,-.014,0],[.016,h0,.016],stem,.031,6,1.02)
  stick([.016,h0,.016],[.01,.922,.008],.031,.008,4,1.04)
  if young:
   for i in range(3):
    t=i*2*pi/3+.3
    stick([.58*cos(t),0,.58*sin(t)],[.024,.296,0],.009,.007,3,.82)
 branches=17 if young else 24 if willow else 8 if low else 9 if far else 17
 for j in range(branches):
  t=j*2.399963+dr(-.2,.2)
  s=(j+.2)/branches
  h=.42+.48*s if young else .61+.2*s if willow else .33+.42*s if low else .47+.39*s
  h+=dr(-.052,.044)
  radius=(.94-.66*s*s)*dr(.72,1.02) if not willow else dr(.72,.98)
  a,b=cos(t),sin(t)
  x=radius*a;z=radius*b
  m=[.39*x,h-.131,.47*z]
  if not low and not far:
   stick([0,h*.64-.036,0],m,.014,.008,3,.96)
   stick(m,[x,h,z],.009,.0023,3,.91)
  for k in range(3 if not far and not young else 2):
   q=t+dr(-.65,.65)+pi*.53*k
   rr=dr(.69,1.09) if k!=1 else .53
   cell=r.randrange(8,12) if young else r.randrange(12,14) if willow else r.randrange(0,8)
   if willow:
    a1=dr(.157,.364)
    bunch(x*rr,h-a1*.56,z*rr,dr(.17,.32),a1+.074,q,dr(-.47,.49),cell,light*dr(.83,1.12))
   elif young:
    bunch(x*rr,h+dr(-.037,.043),z*rr,dr(.29,.57),dr(.093,.183),q,dr(-.41,.41),cell,light*dr(.92,1.1))
   else:
    w=dr(.43,.68)*(1.28 if far else 1)
    H=dr(.163,.246) if not low else dr(.19,.31)
    bunch(x*rr,h+dr(-.041,.055),z*rr,w,H,q,dr(-.71,.81),cell,light*dr(.77,1.1)*(.78+.30*s))
  if not young and not willow and (j%3==0 or low):
   # overhead foliage follows the branch slope, using a second set of masks
   x*=.74;z*=.74;w=dr(.33,.53);h+=.036
   u=np.array([w*a,-.046,w*b]);v=np.array([w*b,.042,-w*a]);c=np.array([x,h,z])
   quad(c-u+v,c+u+v,c+u-v,c-u-v,'arbor',light*dr(.75,.97),uv(r.randrange(0,8)))
def generate(seeds):
 import mesh
 atlas()
 loc=random.Random(199)
 variants=[6,4,3,4,3]
 for k,count in enumerate(variants):
  for i in range(count):prototype(k,i)
 for x,z,h,r,kind in seeds:
  name='Canopy'+str(kind)+'_'+str(loc.randrange(variants[kind]))
  t=loc.uniform(0,math.pi);scale=loc.uniform(.89,1.11)
  mesh.copies[name].append(([float(x),-.022,float(z)],[0.,sin(t),0.,cos(t)],[r*scale,h,r/scale]))
if __name__=='__main__':atlas()
