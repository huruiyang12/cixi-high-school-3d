from mesh import *
from textures import save,tex,cv2
def natural():
 # from the same summer footage, preserve local tonal variation instead of stretching the orthophoto
 rng=np.random.default_rng(198)
 from scipy.ndimage import gaussian_filter
 N=768;u,v=np.meshgrid(np.linspace(-1,1,N),np.linspace(-1,1,N))
 Y=tex('145_083',[[290,621],[1210,621],[1268,860],[225,860]],N,N).astype(float)
 a=cv2.resize(Y,(N//2,N//2));a=np.vstack([np.hstack([a,a[:,::-1]]),np.hstack([a[::-1],a[::-1,::-1]])])
 a=(a-cv2.GaussianBlur(a,(0,0),9))*.85+[56,120,90]
 a+=rng.normal(0,10,(N,N,1))
 save('sod',a,93)
 # high frequency fibres over the orthorectified low-frequency patches of the original lawn
 ground=cv2.imread('work/tex/grounds.jpg')
 field=ground[3657:4411,1627:2257]
 field=cv2.resize(field,(1600,1920),interpolation=cv2.INTER_CUBIC).astype('f')
 field=field*.97+np.array([.0,8.,-3.])+rng.normal(0,8,field.shape[:2])[:,:,None]
 field+=cv2.resize(rng.normal(0,5,(85,67)),(1600,1920),interpolation=2)[:,:,None]
 save('meadow',field,93)
 mat=np.full((N,N,3),[154,162,169],float)+rng.normal(0,6,(N,N,1))
 for j in range(12):
  for i in range(8):
   y=j*64;x=i*96
   mat[y:y+64,x:x+96]+=rng.normal(0,6)
   mat[y,x:x+96]*=.59;mat[y:y+64,x]*=.61;mat[y+1,x:x+96]*=1.14
 mat+=cv2.resize(rng.normal(0,9,(24,24)),(N,N),interpolation=2)[:,:,None]
 save('lithic',mat,96)
 # Drop shadow texture with an irregular penumbra
 h=216;u,v=np.meshgrid(np.linspace(-1,1,h),np.linspace(-1,1,h))
 radius=np.hypot(u,v);noise=gaussian_filter(rng.normal(0,1,radius.shape),4)
 alpha=166*np.clip(1-radius+.39*noise,0,1)**1.38
 save('shade',np.dstack([np.ones((h,h,3))*8,alpha]))
 # rough stone masses for the western end of the pond
 a=tex('157_012',[[1013,432],[1115,432],[1115,479],[1013,479]],360,218)
 save('rock',a,95)
 for name,coords in [('highRise',[[621,15],[745,14],[742,95],[620,91]]),('residential',[[1087,74],[1160,78],[1156,191],[1080,190]])]:
  save(name,tex('154_026',coords,328,325))
def details(trees):
 part('26 绿化带与铺装')
 # cast the root and foliage shadows onto the thin surfaces themselves
 for j,(x,z,h,r,k) in enumerate(trees):
  if z<-300 or x>159 or x<-160 or (abs(x)<42 and z>0):
   if 173.5<x<192:continue
   plane(x-.36,z-.3,r*3.7,r*3.45,.147+.00017*(j%14),'shade')
   if x<=196 and z>-303:plane(x,z,r*1.43,r*1.52,.156+.00016*(j%14),'shade')
 # avenue
 for s in [-1,1]:
  x=s*33.51+.26
  plane(x,32.15,12.80,65.2,.054,'lithic',1.04)
  box(s*26.9,.021,32.11,.148,.086,64.32,S,.76)
 # eastern strip and both banks
 plane(158.79,-100,6.08,380,.051,'PathGrit',.96)
 plane(167.66,-100,11.51,380,.062,'sod',.91)
 plane(153.52,-100,4.12,380,.042,'Verge',.70)
 for x in [155.85,161.26]:plane(x,-100,.144,379.73,.077,'#dad8cb',.91)
 plane(194.2,-102.4,4.76,392,.071,'lithic')
 plane(193.2,-102.4,.91,392,.073,'sod',.94)
 box(173.35,-.17,-105,.38,.34,391,S)
 box(192.09,-.37,-105,.51,.88,391,'quayside',.91)
 for j in range(163):
  z=-300.55+2.4*j
  box(192.16,.48,z,.087,1.06,.099,'#403937')
  for v in range(1,8):box(192.16,.51,z+v*.30,.028,.94,.046,'#3c3431')
 for h in [.54,1.46]:box(192.16,h,-105,.095,.097,391,'#332928')
 # pond edge and cascade
 box(.13,.01,65.01,48.27,.88,1.19,'Verge',.58)
 face(.09,.055,65.624,48.27,.84,'HedgeBox',1,1,[(0,0),(3,0),(3,1),(0,1)])
 face(.15,.02,71.25,47.75,.32,'cascade',1,1,[(0,0),(8,0),(8,1),(0,1)])
 box(.19,.36,71.02,47.73,.055,.41,'#acaaa3')
 plane(.2,32.87,53.14,63.1,.022,'meadow',1.01)
 for i in range(30):
  x=-23.45+i*1.64
  box(x,.24,66.44,.073,.27,.092,'#75654e')
  box(x,.01,71.32,.051,.263,.042,'#c1bdb5')
 # paths and planters
 box(111.71,.04,42.63,5.83,.57,2.73,'#794e47')
 box(111.71,.59,42.63,5.68,.26,2.65,'#482631')
 plane(111.73,42.73,11.09,7.23,.071,'lithic')
 for s in [-1,1]:
  plane(-89+12*s,-45.57,17.64,5.32,.08,'lithic')
  for j in range(7):
   x=32.5*s;z=5+j*8.63
   plane(x,z,2.55,4.33,.076,'shade')
def rocks():
 import trimesh
 r=np.random.default_rng(54)
 hull=trimesh.creation.icosphere(subdivisions=1,radius=1.)
 for j in range(38):
  x=-12+(j%10)*1.24;z=-136.97+(j//10)*.57+r.uniform(-.8,.8)
  s=r.uniform(.73,1.41)
  p=hull.vertices.copy()
  p=np.sign(p)*np.abs(p)**.62
  p*=r.uniform(.77,1.13,size=(len(p),1))
  p=p*[1.33,.87,.89]*s+[x,.53+.68*(j//10),z]
  for f in hull.faces:
   a,b,c=p[f]
   def uv(v):return ((v[0]-x)*.21+.5,(v[1]-.53-.68*(j//10))*.3+.49)
   quad(a,b,c,c,'rock',r.uniform(.77,1.14),[uv(a),uv(b),uv(c),uv(c)])
