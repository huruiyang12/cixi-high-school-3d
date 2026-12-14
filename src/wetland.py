"""Static banks and individually rooted plants. +Z faces the school entrance."""
from mesh import *
from shapely.geometry import Polygon,LineString,Point,box as rect
from shapely.ops import unary_union
import shapely
from camera import photo,cv2
from textures import save
import mesh
piece=random.Random(706)
r=piece.uniform
pi2=2*pi
WATER=.072
shore=[(-15,-109),(-13,-119),(-11.1,-130),(-9.7,-134.1),(-6,-135.7),(3,-135.95),(13,-139.5),(23,-139.82),(32,-142.94),(43.2,-143.6),(49.39,-139.36),(49.39,-116.6),(51.31,-111.6),(51.61,-100.99),(50,-97.19),(46,-95.99),(-9,-95.99),(-12.18,-99.4)]
pool=Polygon(shore).buffer(-1.11).buffer(1.11,quad_segs=4)
trail=[(-19.8,-109),(-9,-109),(-9,-114),(-3,-114),(-2,-111),(7.1,-111),(7.1,-106),(9.2,-103.3),(11.66,-103.3),(11.66,-94.19)]
bridge=unary_union([LineString(trail).buffer(1.165,cap_style=2,join_style=2),rect(-2.82,-117.27,4.15,-110.41)]).simplify(.03)
deck=Polygon([(45.5,-139.9),(51.06,-139.9),(51.06,-136.51),(56.65,-136.51),(56.65,-125.55),(51.06,-125.55),(51.06,-119.76),(45.5,-119.76)])
def surface(poly,y,mat,scale=3.8,shade=1,origin=(0,0)):
 # Constrained triangulation keeps the concave shoreline and bridge corners intact.
 for tri in shapely.get_parts(shapely.constrained_delaunay_triangles(poly)):
  pts=list(tri.exterior.coords)[:3]
  if tri.exterior.is_ccw==False:pts.reverse()
  pts=pts+[pts[-1]]
  quad(*[(x,y,z)for x,z in pts],mat,shade,[((x-origin[0])/scale,(z-origin[1])/scale)for x,z in pts])
def rim(poly,y,h,mat,scale=4,shade=1):
 for a,b in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
  x,z=a;X,Z=b
  if math.dist(a,b)<.001:continue
  w=math.dist(a,b)/scale;v=h/scale
  quad((x,y+h,z),(X,y+h,Z),(X,y,Z),(x,y,z),mat,shade,[(0,0),(w,0),(w,v),(0,v)])
def add(name,x,y,z,angle,scale=(1,1,1)):
 copies[name].append(([float(x),float(y),float(z)],[0.,sin(angle*.5),0.,cos(angle*.5)],list(scale)))
def pads():
 # green and blue-green discs from the overhead lotus clip
 res=np.zeros((1024,1024,3),'uint8')
 yy,xx=np.mgrid[-1:1:256j,-1:1:256j]
 angle=np.arctan2(yy,xx);rad=np.hypot(xx,yy)
 original=photo('158_001')
 for j,(x,z,R) in enumerate([(1301,565,57),(470,698,50),(660,446,42),(895,444,46),(794,420,38),(151,459,47),(973,631,38),(375,88,37),(789,817,40),(338,526,38),(385,238,34),(1046,302,37),(840,253,31),(305,144,31),(1001,310,33)]):
  patch=cv2.remap(original,np.float32((x+R*xx)*2.4),np.float32((z+R*yy)*2.4),cv2.INTER_CUBIC)
  g=patch[:,:,1].astype('f')
  y0,x0=divmod(j,4)
  v=(g-np.median(g))*.46+6*np.cos(angle*(21+j%4))*rad+16*(np.cos(angle*(21+j%4))>.965)*np.exp(-rad)
  colors=[[61,119,81],[67,138,87],[58,135,99],[71,126,75],[49,98,70],[64,137,102],[48,97,65],[54,117,82]]
  vv=(.87+.145*rad+.12*np.cos(angle+.42*j)*rad)*(.95+.05*cos(j))
  res[256*y0:256*(y0+1),256*x0:256*(x0+1)]=np.uint8(np.clip(np.array(colors[j%8])*vv[:,:,None]+v[:,:,None]+47*np.exp(-rad[:,:,None]*50),0,255))
 res[768:,768:]=[58,89,64];save('lotusDisc',res,95)
def disc(x,z,h,radius,i):
 k=piece.randrange(15);v,u=divmod(k,4)
 rot=r(0,pi2);s=r(-.35,.35);t=r(-.39,.39);rise=r(.115,.42)
 def at(j,f):
  a=(j%12)*pi/6
  m=f*radius*(1+.069*sin(5*a+rot)+.054*cos(4*a))
  return x+cos(a+rot)*m,h+m*(rise*f+cos(a)*s+sin(a)*t+.164*f*sin(4*a+rot)),z+sin(a+rot)*m
 def uv(j,f):return ((u+.5+f*.455*cos(j*pi/6))/4,(v+.5+f*.455*sin(j*pi/6))/4)
 cover=r(.84,1.15) if h>.42 else r(.67,.89)
 for j in range(0,12,2):
  ids=[(j,0),(j,1),(j+1,1),(j+2,1)]
  quad(*[at(*a)for a in ids],'lotusDisc',(cover*.67,cover*.94,cover,cover*.98),[uv(*a) for a in ids])
 for dx,dz in [(.012,0),(0,.012)]:
  quad((x-dx,h,z-dz),(x+dx,h,z+dz),(x+dx,.0,z+dz),(x-dx,.0,z-dz),'lotusDisc',.78,[(.88,.88),(.89,.88),(.89,.89),(.88,.89)])
def blossom(name,opened):
 part(name)
 stem='#648645'
 rod(0,0,0,.83,.012,stem,4)
 for j in range(3):
  for k in range(6+j*2):
   a=pi2*k/(6+j*2)+j*.7;H=(.116+.006*j)*r(.93,1.08);W=.048-.005*j
   def p(f,g):
    v=H*(f**1.43)*opened*(1.07-j*.24)+.018
    w=W*g*pow(max(0.,sin(f*pi)),.69)
    return (cos(a)*v-sin(a)*w,.829+H*f*(1.51-.82*opened+.21*j)-.024*g*g*sin(f*pi),sin(a)*v+cos(a)*w)
   for k1 in range(5):
    f=k1/5;g=f+.20
    for d in [-1,1]:
     quad(p(f,0),p(g,0),p(g,d),p(f,d),['#d0be86','#d9b7a5','#ecbccc','#e5a2c3','#ca6891'][k1],(.85,1.0,.97,.81))
 rod(0,0,.83,.081,.041,'#f3b649',9)
def plants(trees):
 pads()
 for j in range(8):
  part('Lotus%02d'%j)
  for i in range(27):
   x=((i%5)+r(.14,.91)-2.5)*.55
   z=((i//5)+r(.02,.93)-2.5)*.55
   disc(x,z,r(.244,.746),r(.248,.474),i)
 for j in range(4):blossom('Petal%02d'%j,.35+.26*j)
 interior=pool.buffer(-1.76).difference(bridge.buffer(2.06)).difference(deck.buffer(2.18))
 for x in np.arange(-12.7,51,2.72):
  for z in np.arange(-142.7,-95,2.72):
   a,b=x+r(-.31,.34),z+r(-.31,.34)
   if not interior.contains(Point(a,b)):continue
   # Deliberate open water in small pockets.
   if sin(a*.43+b*.51)*cos(b*.28)>.91:continue
   add('Lotus%02d'%piece.randrange(8),a,WATER,b,piece.randrange(4)*pi/2+r(-.12,.12),(r(.98,1.08),r(.79,1.21),r(.96,1.06)))
   if piece.random()>.68:add('Petal%02d'%piece.randrange(4),a+r(-.64,.64),WATER,b+r(-.78,.78),r(0,pi2),(r(.77,1.23),r(.85,1.23),r(.77,1.23)))
 # Reeds and bank sedges have solid tapered surfaces rather than overlapping transparent masks.
 for j in range(6):
  part('Rush%02d'%j)
  for i in range(21 if j<4 else 14):
   a=i*2.399+r(-.23,.23);h=r(.52,1.18);u,v=cos(a),sin(a);w=r(.018,.042);rad=r(.03,.34)
   def p(t,g):
    b=rad+t*t*(.71 if j<4 else .25);z=w*g*(1-t*.94)
    return (u*b-v*z,t*h*(1.33-.66*t*t if j<4 else 1.),v*b+u*z)
   color=piece.choice(['#597937','#527237','#728e41','#5a7639','#8e9b4a','#597759'])
   for k in range(2):
    f=k*.5;g=f+.5
    quad(p(g,-1),p(g,1),p(f,1),p(f,-1),color,(.82+.27*g,1.08,.74*f+.34,.61*f+.27))
   if j>=4 and i%6==0:beam(p(.91,0),p(1.13,0),.019,'#8e643d',4)
 for j in range(375):
  p=pool.exterior.interpolate(j*pool.length/375)
  if p.x>44 and -142<p.y<-117 or p.y>-97.65 and 6<p.x<18 or p.x<-10 and -115<p.y<-106:continue
  if p.y>-97.6 and j%8<4:continue
  i=piece.randrange(6)
  if p.y>-100:i%=4
  add('Rush%02d'%i,p.x+r(-.57,.38),.102,p.y+r(-.51,.53),r(0,pi2),(.88,r(.47,1.44),.88))
 for j in range(122):
  x=r(-12,44);z=r(-147,-140)
  if pool.buffer(.21).contains(Point(x,z)):continue
  trees.append((x,z,r(.93,2.35),r(.67,1.93),3))
 # Smaller hedge masses on the other edges of the reflecting water.
 for side in [-1,1]:
  for j in range(54):
   x=side*(42+j*1.82)
   if x<-126:continue
   trees.append((x,92.2+r(-.25,.47),r(.78,1.54),r(.91,1.51),3))
   add('Rush%02d'%(j%4),x,.106,91.61+r(-.49,.25),r(0,pi2),(.78,r(.43,.82),.78))
def pond():
 part('20 荷塘 · 水岸与曲桥')
 surface(pool,WATER,'water',9)
 stone=pool.buffer(.37,quad_segs=3)
 rim(stone,.03,.196,'quayside')
 surface(stone.difference(pool),.226,'quayside')
 # One connected slab, with mitred bends and a single foundation at the pavilion.
 surface(bridge,.713,'Gway',4.68)
 rim(bridge,.025,.688,'quayside')
 for (x,z),(X,Z) in zip(bridge.exterior.coords,list(bridge.exterior.coords)[1:]):
  L=math.hypot(x-X,z-Z)
  if L<.02 or z>-94.36 and Z>-94.36 or max(x,X)<-19:continue
  segments=max(1,round(L/1.66))
  for j in range(segments):
   a=x+(X-x)*j/segments;b=z+(Z-z)*j/segments
   box(a,.716,b,.176,.847,.176,'#aaa9a3')
   box(a,1.553,b,.21,.077,.21,'#c4c0b6')
  for h in [1.018,1.449]:beam((x,h,z),(X,h,Z),.075,'#d7d2c4',4)
  for j in range(segments):
   f=j/segments;g=(j+1)/segments
   a=x+(X-x)*f;b=z+(Z-z)*f;c=x+(X-x)*g;d=z+(Z-z)*g
   quad((a,1.37,b),(c,1.37,d),(c,.816,d),(a,.816,b),'Gcourt',.91,[(0,0),(.28,0),(.28,.091),(0,.091)])
  for j in range(segments*3):
   t=(j+.5)/(segments*3)
   box(x+(X-x)*t,1.008,z+(Z-z)*t,.077,.44,.077,'#a7a499')
 for x in [-1.33,2.67]:
  for z in [-115.76,-111.92]:
   rod(x,z,.72,3.23,.151,'#543a2d',10);rod(x,z,.72,.35,.245,'#79756d',8)
   rod(x,z,3.24,.33,.21,'#392e29',8)
 for s in [-1,1]:
  for j in range(6):
   x=-1.36+j*.81
   beam((x,3.54,-113.87),(x,3.49,-113.87+s*2.82),.077,'#684838',4)
  box(.65,3.22,-113.87+1.96*s,4.26,.24,.22,'#413028')
  box(.65+s*1.98,3.22,-113.87,.22,.24,4.26,'#413028')
 hip(.65,-113.84,6.53,6.03,3.83,1.42,.24,'slate',.59)
 for sx in [-1,1]:
  for sz in [-1,1]:rod(.65+.72*sx,-113.84+.72*sz,4.89,.96,.08,'#46382e',5)
 hip(.65,-113.84,2.71,2.56,5.85,.74,.15,'slate',.63)
 rod(.65,-113.84,6.55,.29,.102,D)
 from finish import rocks
 rocks()
