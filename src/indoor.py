"""Three editable interior scenes, in metres. Approximate dimensions, site photos indexed in the evidence page."""
from mesh import *
from pathlib import Path
from site_study import ceiling,classroom_back
import mesh
from random import Random
from math import *
r=Random(53);rng=r.uniform
tile.update({'Sapele':1.42,'Beech':1.2,'Walnut':2.3,'Acoustic':3.85,'Paint':3.66,'Porcelain':4.8,'LectureFloor':5.76,'StageBoards':4.5,'Cork':1.3,'Silver':1.42,'Fabric':.728,'Velvet':3.11})
d=Path('慈中漫游/建模资料/室内');d.mkdir(parents=True,exist_ok=True)
def side(x,y,z,width,height,m,tone=1,sg=1):
 a=z+width/2*sg;b=z-width/2*sg
 quad((x,y+height,a),(x,y+height,b),(x,y,b),(x,y,a),m,tone)
def inst(name,x,y,z,phi=0,sc=(1.,1.,1.)):
 copies[name].append(([x,y,z],[0.,sin(phi/2),0.,cos(phi/2)],list(sc)))
def local(turn,dx,dz):
 name=mesh.group;start={k:len(v) for k,v in batches[name].items()}
 def apply():
  c=cos(turn);s=sin(turn)
  for k,items in batches[name].items():
   for i in range(start.get(k,0),len(items)):
    v,uv,col=items[i]
    items[i]=([(dx+x*c+z*s,y,dz+z*c-x*s)for x,y,z in v],uv,col)
 return apply
def roundpanel(x,y,z,w,h,d,r,mat,shade=1,steps=4):
 def p(a):
  return x+(w*.5-r)*(1 if cos(a)>0 else -1)+r*cos(a),y+(h*.5-r)*(1 if sin(a)>0 else -1)+r*sin(a)
 ang=[j*pi*.5+(.0001+(pi*.5-.0002)*k/steps) for j in range(4)for k in range(steps+1)]
 pts=[p(a) for a in ang]
 for a,b in zip(pts,pts[1:]+pts[:1]):
  u,v=a;U,V=b
  quad((u,v,z+d/2),(U,V,z+d/2),(U,V,z-d/2),(u,v,z-d/2),mat,shade*.83)
  for sg in [-1,1]:
   Z=z+sg*d/2
   quad((x,y,Z),(u,v,Z),(U,V,Z),(x,y,Z),mat,shade if sg<0 else shade*.72,[(.5,.5),(.5+(u-x)/w,.5-(v-y)/h),(.5+(U-x)/w,.5-(V-y)/h),(.5,.5)])
def disc(x,y,z,rh,mat,sg=1,N=24):
 for i in range(N):
  def p(j):return cos(j*2*pi/N),sin(j*2*pi/N)
  vs=[(0,0),p(i),p(i+1),(0,0)]
  quad(*[(x+a*rh,y+b*rh,z)for a,b in vs],mat,1,[(.5+.5*a*sg,.5-.5*b)for a,b in vs])
def cap(x,y,z,rad,m,n=20,sh=1):
 for j in range(n):
  a=pi*2*j/n;b=a+2*pi/n
  quad((x,y,z),(x+rad*cos(a),y,z+rad*sin(a)),(x+rad*cos(b),y,z+rad*sin(b)),(x,y,z),m,sh)
def torus(x,y,z,R,t,m,N=16):
 for i in range(N):
  a=i*2*pi/N;b=(i+1)*2*pi/N
  beam((x+R*cos(a),y,z+R*sin(a)),(x+R*cos(b),y,z+R*sin(b)),t,m,5)
def drape(x,z,width,y,h,m,n,offset=.12,osc=0,depth=.08):
 for j in range(n):
  def P(k,b):
   f=k/n;u=f*pi*2*n/8+osc;v=sin(u)+.26*sin(2*u+1.7)
   return (x+(f-.5)*width*(1.0+.045*b),y+h*(1-b)+b*.034*cos(u),z+offset*v+depth*(b-.5)*cos(5*f+osc))
  def c(k):return .77+cos(k*pi/4+osc)*.223
  quad(P(j,0),P(j+1,0),P(j+1,1),P(j,1),m,(c(j),c(j+1),c(j+1)*.76,c(j)*.76),[(j/n,0),((j+1)/n,0),((j+1)/n,1),(j/n,1)])
def cushion():
 # Ergonomic seat with curved upholstered front and a moulded timber back.
 part('SeatRed')
 for s in (-1,1):
  box(s*.277,.025,.044,.037,.393,.20,'#2c2726',.85)
  box(s*.277,.004,.042,.077,.042,.501,'#251f21')
  box(s*.278,.335,.011,.039,.238,.43,'#8e2821')
  box(s*.28,.566,.00,.057,.043,.53,'#4e3026')
  box(s*.28,.603,-.048,.057,.024,.212,'#2d2623')
  box(s*.276,.575,.121,.078,.039,.147,'Walnut')
 for i in range(8):
  def point(i,h,thick):
   f=(i-4)/4;edge=abs(f)**6
   return f*(.255-.016*h),.339+h*(.725-.059*edge),.171+.132*h-.042*f*f+thick
  for j in range(5):
   a=j/5;b=(j+1)/5
   for t,m in [(-.064,'Fabric'),(.052,'#8a3028')]:
    st=(.69+.26*b)*(.88+.11*cos(i*.69))
    quad(point(i,b,t),point(i+1,b,t),point(i+1,a,t),point(i,a,t),m,(st+.08,st+.08,st-.05,st-.05),[(i/8,1-b),((i+1)/8,1-b),((i+1)/8,1-a),(i/8,1-a)])
  quad(point(i,1,-.064),point(i+1,1,-.064),point(i+1,1,.052),point(i,1,.052),'#bd3f36')
  for side0 in [0,8] if i==0 else []:quad(point(side0,1,-.064),point(side0,1,.052),point(side0,0,.052),point(side0,0,-.064),'#913029')
 box(0,.344,-.071,.49,.116,.467,'Fabric')
 box(0,.308,-.079,.466,.067,.422,'#3d2525')
 box(0,.906,.351,.062,.024,.01,'#e2c996',.89)
def screen_side(s):
 x=s*12.75
 box(x,0,.39,.35,12.61,41.56,'Acoustic',.76)
 for i in range(9):
  z=-5.12+2.91*i
  box(12.46*s,3.33,z,.34,8.81,2.865,'Acoustic',1.02-.09*(i%2))
  box(12.216*s,3.33,z-1.38,.233,8.9,.076,'Walnut')
  for j in [5.22,5.41,6.92,7.09,7.265,7.44,7.615,7.79,9.5,9.68]:
   box(12.248*s,j,z,.091,.043,2.865,'#683e26')
  if i in [0,4,7]:
   z+=.9;box(12.18*s,5.81,z,.26,4.35,.68,'Acoustic')
   box(12.025*s,6.19,z,.052,3.54,.423,'#4c2b20')
   for h in [6.65,9.12]:box(11.979*s,h,z,.08,.41,.394,'#fff3c7')
 for z in [-3.34,11.93,18.3]:
  y=max(0,.178*(z+2))
  box(12.484*s,y,z,.248,2.675,2.31,'Sapele')
  for a in [-1,1]:
   box(12.27*s,y+.08,z+a*.51,.092,2.45,.962,'Walnut',.78)
   box(12.207*s,y+.977,z+a*.153,.076,.05,.21,'#bfae81')
   box(12.201*s,y+1.34,z+a*.56,.051,.786,.264,'#5a5b50')
  side(12.294*s,y+2.73,z,.673,.215,'Letter0',1.,-s)
 box(12.17*s,4.28,-3.56,.267,2.79,2.37,'#241f1d')
 for z in [-5.66,-2.07]:
  box(12.25*s,3.56,z,.22,1.11,.95,'#292325')
  for k in range(11):box(12.123*s,3.57+k*.093,z,.036,.025,.91,'#6d5140')
def auditorium():
 cushion();part('HallShell')
 # Local stage opening, sides, dark returns and the stage proper.
 plane(0,-5,26,32,0,'Velvet',1.25)
 box(0,0,-11.65,25.39,1.057,13.31,'Acoustic',.78)
 plane(0,-11.65,25.42,13.33,1.066,'StageBoards')
 box(0,1.031,-4.964,25.4,.073,.106,'#c59752')
 box(0,.941,-4.931,25.43,.052,.088,'#513226')
 for s in [-1,1]:
  screen_side(s)
  for i in range(7):box(10.67*s,.0,-4.801+.302*i,1.49,1.056-.148*i,.315,'StageBoards')
  for i in range(2):
   box(s*(10.635+.5*i),1.07,-13.37,3.78,9.87,10.83,'#18191a')
  for j in range(3):drape(s*(10.0-j*.45),-7.16-j*3.26,2.96,1.118,8.33,'Emerald',72,.146,j*.79)
  drape(10.2*s,-6.17,1.25,1.117,8.28,'CurtainRed',40,.147,s*.59)
  box(s*11.99,1,-7.13,1.25,10,1.5,'Acoustic')
  for j in range(5):box(7.6*s,1.071,-11.4-.4*j,1.42,.21*(j+1),.439,'#716b66')
 box(0,1.0,-17.01,25.5,10.7,1.06,'#171519')
 box(0,1.11,-15.8,15.18,8.07,.237,'#0b0f13')
 face(0,1.346,-15.657,14.69,7.58,'Gala',1.04)
 drape(0,-6.74,20.19,9.057,1.031,'Emerald',224,.071)
 drape(0,-6.02,21.66,9.45,1.581,'CurtainRed',234,.047)
 box(0,10.73,-6.35,25,1.94,1.2,'Acoustic')
 for k in range(3):
  z=-7.2-k*2.61
  beam((-10.38,9.24,z),(10.38,9.24,z),.051,'#272322')
  for i in range(15):
   x=(i-7)*1.337
   rod(x,z,8.83,.376,.149,'#17191e',10)
   cap(x,8.824,z,.107,'#f6fbff' if k==0 or i%3 else '#98c3fa',12)
   box(x,8.71,z-.136,.272,.16,.055,'#19191d')
 # Bouquet trough across front of ceremony
 part('HallFloral')
 for j in range(48):
  x=-8.98+.383*j
  box(x,.031,-4.68,.31,.24,.268,'#795133')
  for i in range(7):
   y=rng(.326,.72);a=x+rng(-.16,.16);b=-4.68+rng(-.175,.175)
   beam((x,.227,-4.68),(a,y,b),.016,'#505832',3)
   c=r.choice(['#d6b07b','#faf1c5','#f5c796','#bb8473','#ffeacc'])
   for n in range(5):
    d=n*pi*.4
    quad((a,y,b),(a+.089*cos(d),y+.091,b+.087*sin(d)),(a+.098*cos(d+.88),y+.076,b+.098*sin(d+.88)),(a,y,b),c)
 # Rostrum and two gooseneck microphones
 part('HallPodium');x=-6.27;z=-6.74
 for a,b,w,d0 in [(1.067,.117,1.075,.692),(1.181,.92,.83,.506),(2.101,.08,.946,.584),(2.182,.22,1.218,.73)]:
  box(x,a,z,w,b,d0,'Sapele')
 for i in range(14):
  u=x+(i-7)*.086;v=u+.087
  H=lambda q:2.494-.135*((q-x)/.625)**2
  quad((u,H(u),z+.37),(v,H(v),z+.37),(v,2.356,z+.37),(u,2.356,z+.37),'Sapele')
 disc(x,1.732,z+.257,.231,'SchoolSeal')
 for s in [-1,1]:
  a=(x+s*.335,2.415,z-.1);b=(x+s*.363,2.64,z-.187);c=(x+s*.234,2.84,z-.317)
  beam(a,b,.012,K);beam(b,c,.013,K);beam(c,(c[0]-.036*s,2.88,c[2]-.05),.022,'#15191a')
 # Main rake and balcony
 part('HallSeats')
 for level,(n,z0,y0,dy) in enumerate([(17,-1.02,0,.182),(6,14.1,6.46,.235)]):
  for j in range(n):
   z=z0+j*1.033;y=y0+j*dy
   box(0,y-.193,z,25.2,.191,1.039,'Velvet',1.4)
   for sx in [-1,1]:
    for a in [5.25,11.53]:
     box(a*sx,y-.069,z,1.22,.073,1.036,'#3b526b',.79)
     box(a*sx,y-.003,z-.47,1.22,.021,.045,'#cdb79a')
     box((a-.61)*sx,y+.017,z-.361,.069,.024,.109,'#ffc472')
   for i in range(-17,18):
    if 7<abs(i)<10:continue
    x=i*.614
    if abs(i)>15:continue
    inst('SeatRed',x,y,z+.127+.00168*x*x,-x*.004)
   for a in [-10,-4.73,4.73,10]:
    box(a,y+.1,z+.19,.047,.48,.54,'#80211b')
    disc(a,y+.4,z+.469,.052,'SchoolSeal')
 box(0,6.01,16.95,25.4,.224,8.25,'Acoustic')
 for k in range(-6,7):
  z=12.92-.014*k*k
  box(k*1.91,6.086,z,1.94,1.27,.246,'Acoustic')
  box(k*1.91,7.434,z,1.96,.056,.084,'#be8d51')
  rod(k*1.91,z,7.28,.16,.041,'#87513a')
 box(0,0,20.63,25.16,12.71,.32,'Walnut')
 for q in (3.1,7.68):
  for x in [-8.4,0,8.4]:
   box(x,q,20.36,2.34,2.3,.27,'#604030')
   face(x,q+2.36,20.12,.63,.209,'Letter0',1,-1)
 # Suspended folded ceiling, rings of recessed house lights and aisle strips
 part('HallCeiling')
 plane(0,1.6,26,39.28,12.68,'Paint',.67)
 plane(0,-12,25.3,14,10.05,'#191921')
 for j in range(11):
  z=-4.96+j*2.447;h=10.95+j*.135
  box(0,h,z,25.15,.285,2.37,'#efd2ac',.998,True,True)
  plane(0,z,25.14,2.37,h-.014,'Paint',.90)
  box(0,h-.067,z-1.149,24.85,.073,.056,'#ffe3ac')
  for i in range(-5,6):
   x=i*2.117
   cap(x,h-.035,z,.186,'#8e704d',14)
   cap(x,h-.044,z,.124,'#fff7de',16)
   cap(x,h-.031,z+.67,.082,'#ffeed5',12)
def geometrydesk():
 part('DeskSet')
 # wooden desk, inset apron and pencil groove
 box(0,.733,0,.711,.045,.493,'Beech',1,True,True)
 box(0,.718,-.069,.632,.021,.286,'Walnut')
 box(0,.572,-.195,.65,.152,.024,'Beech')
 box(0,.574,.036,.658,.032,.438,'Beech',.79)
 for s in (-1,1):
  box(s*.304,.563,0,.036,.153,.417,'Beech',.91)
  for t in [-1,1]:
   box(s*.298,.01,t*.164,.048,.712,.05,'Beech',.88)
   box(s*.298,0,t*.164,.052,.035,.056,'#574634')
  box(s*.302,.212,.0,.035,.047,.314,'Beech')
 for sg in [-1,1]:
  slot=sg*.158
  plane(slot,-.173,.172,.028,.779,'Walnut',.94)
  for t in [-1,1]:cap(slot+.087*t,.779,-.173,.014,'#926336',10)
  box(0,.472,-.191,.625,.102,.032,'Beech',.79) if sg==1 else None
 box(0,.164,-.153,.582,.042,.033,'Beech')
 part('DeskChair')
 box(0,.437,0,.414,.04,.392,'Beech',.98,True,True)
 for s in [-1,1]:
  box(s*.174,.018,-.166,.038,.431,.045,'Beech')
  beam((s*.177,.006,.149),(s*.178,.861,.224),.03,'#a47144',5)
  box(s*.178,.21,0,.035,.044,.35,'Beech',.85)
  box(0,.17,s*.182,.355,.04,.04,'Beech',.82)
 for k in range(-1,2):
  box(k*.093,.44,.191,.056,.376,.026,'Beech')
 roundpanel(0,.816,.221,.425,.09,.051,.041,'Beech',1.12)
 box(0,.501,.183,.337,.035,.028,'Beech')
def books(x,z,h,count):
 n=r.randrange(6)
 for j in range(count):
  a=local(rng(-.23,.23),x+rng(-.018,.018),z+rng(-.021,.021))
  b=rng(.012,.036);w=rng(.161,.19);l=w*1.36
  box(0,h,0,w,b,l,'#e3e1cf')
  plane(0,0,w+.004,l+.005,h+b+.001,'Textbook'+str((n+j)%6))
  box(-w*.5,h+.001,0,.003,b+.002,l+.005,['#56726c','#a76451','#5475a4','#baa850','#acc9b1','#ffcc95'][(n+j)%6])
  h+=b+.003;a()
def paper(x,z,h,turn):
 a=local(turn,x,z)
 plane(0,0,.184,.256,h,'Notepaper',1.04)
 beam((.027,h+.006,-.082),(.044,h+.006,.117),.0059,'#284774')
 beam((.027,h+.006,-.082),(.024,h+.006,-.11),.0066,'#20272f')
 a()
def math_desk():
 part('PolySeat')
 rod(0,.0,.389,.058,.174,'#174bb4',28);cap(0,.451,0,.172,'#2566d3',28)
 cap(0,.384,0,.157,'#132644',24)
 rod(0,0,.045,.34,.034,'Silver',14)
 rod(0,0,.021,.205,.044,'#848985',12)
 torus(0,.152,0,.172,.012,'#bfc5c2',18)
 for j in range(4):
  t=pi*.5*j
  beam((0,.123,0),(.168*cos(t),.04,.168*sin(t)),.012,'#abb3b2')
  rod(.168*cos(t),.168*sin(t),0,.048,.017,K)
 for nm,col in enumerate(['#adcde0','#c0d5b4','#efe4c3']):
  part('PolyDesk'+str(nm))
  # single hexagonal tabletop with white PVC rim and angled legs
  for i in range(6):
   a=i*pi/3+pi/6;b=a+pi/3
   def p(t,y,r):return(r*cos(t),y,r*sin(t))
   C=(0,.754,0)
   quad(C,p(a,.754,.437),p(b,.754,.437),C,col)
   quad(p(a,.754,.437),p(b,.754,.437),p(b,.719,.437),p(a,.719,.437),'#f8f4e7',.91)
   if i%2==0:
    beam(p(a,.722,.305),p(a,.049,.379),.022,'Silver',7)
    rod(.379*cos(a),.379*sin(a),.0,.059,.024,'#3e72b6')
def curtain(x,z,w,h):
 a=local(-pi/2,x,z);drape(0,0,w,.17,h,'Rose',48,.049,.2,.04)
 box(0,1.359,.005,w*.91,.077,.14,'#b99869')
 a()
def classroom(special=False):
 if special:math_desk()
 else:geometrydesk()
 W=5.26;L=6.1;H=3.83
 part('ClassEnvelope')
 plane(0,0,W*2,L*2,0,'Porcelain' if special else 'LectureFloor')
 box(0,-.07,-L,10.58,H+.11,.23,'Paint')
 box(0,-.07,L,10.58,H+.11,.23,'Paint')
 for s in [-1,1]:
  for i in range(5):
   box(s*W,.0,-4.8+2.40*i,.24,H,.33,'Paint')
  box(s*W,0,0,.24,.994,L*2,'Paint',.863)
  box(s*W,H-.495,0,.24,.501,L*2,'Paint',1.01)
  box(s*W,0,0,.44,.141,L*2,'#989086')
  box(0,0,L*s,W*2,.142,.42,'#998e7e')
  box(0,0,s*(L-.13),10.46,.971,.121,'#c3b7a1')
  box(0,.931,s*(L-.206),10.42,.053,.067,'#b09e86')
  box(s*(W-.137),.973,0,.067,.046,L*2,'#8d8172')
 box(W,1.0,0,.235,2.45,L*2,'Paint')
 box(0,H-.07,0,W*2+.1,.15,2*L,'Paint',1,True,True)
 # Low standing platform, display and board
 box(0,.0,-5.15,7.14,.153,1.69,'Porcelain',.93)
 box(0,.13,-4.307,7.22,.025,.04,'Silver')
 if not special:
  for i in range(8):box(0,1.14+i*.214,-5.98,6.02,.21,.041,'Acoustic',1.23)
  box(.0,1.075,-5.852,5.81,1.84,.183,'Walnut')
  face(.0,1.13,-5.746,5.67,1.71,'Blackboard0')
  box(-1.35,1.11,-5.686,2.856,1.703,.086,'Silver')
  face(-1.35,1.146,-5.638,2.77,1.617,'Projector')
  box(.69,1.802,-5.622,.017,1.013,.021,'#4d6359',.8)
  # right-hand board uses geometry figures and accompanying parallel-line proof
  face(1.525,1.14,-5.724,2.62,1.68,'Blackboard0',1.16,1,[(.46,.0),(1,0),(1,1),(.46,1)])
  box(-1.4,3.24,-5.67,.152,.32,.32,'Silver')
  box(-1.4,3.063,-5.355,.51,.185,.584,'#d1d1c9')
  box(-1.479,3.114,-5.065,.164,.049,.028,'#495353')
  for j in range(8):box(-1.177,3.092,-5.203-j*.04,.076,.085,.019,'#6c6d6e')
  for s in [-1,1]:
   box(s*1.931,3.518,-5.15,2.103,.152,.49,'#d9d9d4',1,True,True)
   plane(s*1.931,-5.15,1.976,.4,3.517,'#fffef4')
 else:
  box(0,1.025,-5.86,6.1,1.85,.16,'#21222a')
  face(0,1.102,-5.756,5.97,1.707,'Blackboard2')
  box(.327,1.09,-5.735,2.689,1.693,.082,K)
  face(.327,1.12,-5.687,2.572,1.596,'Projector')
  for s in [-1,1]:
   box(s*3.57,3.01,-5.87,.327,.46,.224,K)
   box(s*1.455,3.34,-5.12,2.49,.139,.235,'#ebece1')
  box(.26,2.998,-5.73,.21,.136,.175,'#25242a')
  box(0,.963,-5.764,6.01,.091,.234,'Silver')
 box(.08,1.032,-5.658,5.885,.048,.197,'Silver')
 for k in range(11):box(1.83+.053*k,1.09,-5.617,.02,.02,.095,r.choice(['#f1efde','#efd287','#e8a0be']))
 box(-2.08,1.074,-5.605,.25,.061,.115,'#948376')
 for k in range(6):
  box(3.44+k*.122,1.114,-5.891,.116,.104,.055,'#e9e5df')
  box(3.44+k*.122,1.147,-5.857,.042,.048,.021,'#969597')
 # Teacher desk, microphone, school badge
 part('ClassLectern')
 box(.313,.164,-4.852,1.476,.824,.633,'#adb5ad',.91)
 box(.313,.367,-4.516,1.46,.541,.065,'#a9ada5',1.08)
 box(.313,.945,-4.817,1.685,.125,.86,'Beech' if not special else '#d5cab2')
 box(.316,.273,-4.477,1.42,.061,.043,'Silver')
 disc(.315,.711,-4.477,.186,'SchoolSeal')
 for s in [-1,1]:
  for k in range(9):
   for j in range(6):face(.304+s*(.322+k*.033),.574+j*.037,-4.48,.01,.013,'#64665e')
 box(-.042,1.075,-4.933,.562,.024,.34,'#393c40')
 box(-.042,1.096,-4.75,.53,.33,.022,'#404654')
 beam((.957,1.074,-4.71),(.928,1.307,-4.893),.009,K)
 beam((.928,1.307,-4.893),(.87,1.383,-4.98),.016,D)
 books(.533,-4.84,1.08,3)
 # Windows and mathematical culture display
 part('ClassDaylight')
 for k in range(4):
  z=-4.51+3.01*k
  side(-5.297,.944,z,3.054,2.51,'#f1f8fb',1)
  for j in [-1,1]:
   box(-5.139,.915,z+j*1.432,.18,2.509,.11,'#454144')
   box(-5.125,.93,z+j*.45,.099,2.47,.051,'#5e6261')
  for a in [.94,2.814,3.316]:box(-5.136,a,z,.187,.076,2.98,'#444543')
  box(-5.045,.906,z,.36,.07,3.10,'#d7d2bc')
  if special:
   side(-5.031,1.09,z,2.65,1.639,'Maths'+str(2*k),1.05)
   box(-5.0,2.74,z,.098,.095,2.89,'#777875')
   side(-4.971,1.02,z-.947,.714,1.642,'Maths'+str(2*k+1))
   for i in range(3):
    x=-4.914;zz=z-.89+i*.249
    if i==1:box(x,1.016,zz,.185,.229,.179,'#2f74b2')
    else:
     beam((x,.986,zz),(x,1.24,zz),.103,'#32886d' if i==2 else '#ddae39',9,r2=.0)
  else:
   curtain(-4.98,z+1.248,.635,3.28)
   curtain(-4.98,z-1.281,.53,3.28)
   box(-5.07,3.499,z,.163,.105,2.99,'#e4d6cb')
   side(-5.274,1.04,z,2.85,1.755,'WindowGarden'+str(k),1.14)
 # Right side door and wall posters
 for z in [-4.55,4.623]:
  box(5.034,.012,z,.123,2.389,1.23,'Sapele')
  box(4.96,.06,z,.045,2.223,1.062,'Walnut',.75)
  box(4.932,1.263,z,.045,.627,.342,'Silver')
  box(4.909,1.298,z,.02,.544,.288,'#566663')
  beam((4.842,.944,z-.412),(4.842,.944,z-.237),.018,'#cdcbc0')
  side(4.923,2.47,z,.971,.255,'Letter2' if special else 'Letter3',1.,-1)
 if special:
  rod(4.891,-2.6,0,3.74,.052,'#bd4336')
  for i in range(4):side(5.069,1.262,-1.92+i*1.36,1.071,1.561,f'Maths{7-i}',1,-1)
  for i in range(5):face(-2.72+i*1.32,1.22,5.915,1.07,1.612,'Maths'+str(i),1.,-1)
 else:
  for i in range(3):side(5.025,1.273,-2.49+i*1.53,.98,1.51,'Maths'+str(i),.92,-1)
  classroom_back()
  side(-4.96,1.15,3.021,.621,1.45,'Rules3')
 if special:
  for i in range(9):
   x=-4.174+i*1.019
   box(x,.0,5.55,1,.74,.639,'Beech',.81)
   for k in [-1,1]:
    box(x+k*.246,.073,5.227,.473,.58,.044,'Beech',1.04)
    box(x+k*.093,.332,5.191,.032,.18,.037,'Silver')
   if i in [1,4,7]:books(x,5.54,.75,4)
 disc(3.47,3.167,-5.754,.244,'Clock')
 # Light fixtures and ceiling grids
 part('ClassCeiling')
 if special:
  plane(0,0,10.49,12.19,3.738,'#2c3037')
  for i in range(53):box((i-26)*.201,3.637,0,.017,.077,12.18,'#52565a')
  for i in range(61):box(0,3.628,(i-30)*.202,10.53,.072,.016,'#46494f')
  for row in range(4):
   for col in range(4):
    x=(col-1.5)*2.36;z=(row-1.5)*2.63
    box(x,3.551,z,.687,.107,.677,'#888c8a')
    plane(x,z,.656,.641,3.545,'#fffef5',1.)
 else:ceiling(cap,torus)
 part('ClassStudy')
 if not special:
  for row in range(6):
   for j in range(6):
    x=(j-2.5)*.974+(-.364 if j<3 else .364)+rng(-.048,.048);z=-3.10+row*1.426+rng(-.074,.052)
    inst('DeskSet',x,0,z,rng(-.007,.007))
    # A few cleaned-up places alongside the in-use desks in the portrait clip.
    raised=(row,j) in [(3,0),(4,0),(4,1),(4,4),(5,1),(5,4),(5,5)]
    if raised:
     ang=rng(-.12,.12)
     if (row,j)==(4,1):
      ang=0
      jacket(x,z)
     inst('DeskChair',x,.778,z,ang)
     books(x-.273,z+.018,.781,r.randrange(1,4))
     continue
    inst('DeskChair',x+rng(-.05,.05),0,z+rng(.43,.64),rng(-.137,.137))
    if r.random()<.85:books(x-.178,z-.042,.781,r.randrange(2,8))
    if r.random()<.82:paper(x+.097,z+.007,.781,rng(-.18,.27))
    if r.random()<.53:books(x+.055,z+.024,.607,2)
    if r.random()<.39:
     color=r.choice(['#8e9a9d','#849ba8','#8a6560','#ced3b8']);rod(x+.276,z-.149,.779,.196,.032,color,8)
     rod(x+.276,z-.149,.97,.027,.034,'Silver',8)
     cap(x+.276,.998,z-.149,.034,color)
    elif r.random()<.43:
     for k in range(6):
      u=x+.216+k*.018
      box(u,.779,z-.011,.017,.244-k*.006,.177,'#e7dfca')
      box(u,.779,z+.078,.017,.244-k*.006,.004,r.choice(['#6f695e','#b7754d','#78979a']))
     for a in [.204,.327]:box(x+a,.779,z,.006,.153,.129,'#485867')

 else:
  for j,(x,z) in enumerate([(x,z) for x in [-2.68,2.48] for z in [-2.201,.673,3.48]]):
   for i in range(7):
    a=pi*i/3
    u=x+(.766*cos(a) if i<6 else 0);v=z+(.766*sin(a) if i<6 else 0)
    inst('PolyDesk'+str((i+1)%3 if i<6 else 0),u,.0,v,0.)
    if i<6:inst('PolySeat',x+1.302*cos(a),0,z+1.302*sin(a))
    if i in (0,2,4):paper(u,v,.756,a+.521)
    if i in (1,5):books(u,v,.757,r.randrange(1,3))
def jacket(x,z):
 # Fold a strip of uniform fabric over the curved backrest, piping at the two seams.
 def draped(u,i):
  ys=[1.27,1.402,1.574,1.642,1.649,1.637,1.58,1.359,1.141,.982]
  zs=[.108,.159,.18,.186,.22,.256,.269,.301,.361,.408]
  return x+u*.134,ys[i]+.012*cos(6*u)+u*.016,z+zs[i]+.009*sin(8*u)
 for i in range(9):
  for j in range(22):
   u=j/11-1;v=(j+1)/11-1
   c='#2c3546' if j in (0,1,3,18,20,21) or i==8 else '#e8e2d6' if j in (2,19) else '#9da3aa'
   quad(draped(u,i),draped(u,i+1),draped(v,i+1),draped(v,i),c,.88+.125*cos(8*u))
 disc(x,1.405,z+.163,.041,'SchoolSeal',-1)
 # Pleated canvas tote on the near upright.
 X=x+.196;Z=z+.306
 for i in range(16):
  def P(k):
   a=k*pi/16
   return X+.095*cos(a),1.236+.395*sin(a),Z-.079*sin(a)
  beam(P(i),P(i+1),.011,'#e5dcc6',6)
 for i in range(24):
  def pt(k,lower):
   a=k*2*pi/24;rr=1+.09*sin(5*a)
   return X+.127*rr*cos(a),1.25-.357*lower+.01*sin(a*3),Z+.067*rr*sin(a)+.047*lower
  quad(pt(i,0),pt(i+1,0),pt(i+1,1),pt(i,1),'#ebe6d6',.925+.074*sin(i))
 box(X,.886,Z+.048,.199,.026,.103,'#e3dccb')

def memory_walk():
 geometrydesk()
 part('GalleryFloor')
 plane(0,0,3.88,28.4,0,'LectureFloor',.877)
 part('Gallery')
 box(0,3.36,0,4.21,.22,28.4,'Paint',.98,True,True)
 plane(0,0,4.2,28.4,3.34,'Paint',.96)
 for n in range(14):
  z=(n-6.5)*1.97
  rod(-.251,z,3.273,.073,.161,'#414246',16)
  cap(-.251,3.27,z,.145,'#dcd8ca',16)
  if n%2==0:
   box(.766,3.318,z,.41,.029,.41,'Silver',.95,True,True)
   plane(.766,z,.379,.379,3.316,'#babdc1')
 for s in [-1,1]:
  box(0,0,s*14.18,3.91,3.46,.212,'Paint')
  face(0,.936,s*14.064,2.69,2.022,'WindowGarden1',1.37,-s)
  for i in [-1,0,1]:box(1.328*i,.896,s*14.03,.066,2.091,.083,'#303537')
  for y in [.886,2.576,2.945]:box(0,y,s*14.036,2.72,.071,.085,'#333435')
  box(s*1.828,0,0,.133,.133,28.28,'#4b4848')
 box(-1.936,.0,0,.155,3.36,28.33,'Paint')
 box(-1.841,1.41,0,.04,.195,28.25,'#a42121')
 box(-1.832,.127,0,.062,.763,28.09,'Porcelain')
 for i in range(7):
  z=-10.066+3.98*i
  box(1.995,0,z,.456,3.42,.61,'brick')
  box(1.961,0,z-1.975,.288,.949,3.46,'Porcelain')
  box(1.952,.931,z-1.975,.407,.093,3.651,'#6c6360')
  side(2.119,.997,z-1.981,3.547,2.402,'WindowGarden'+str(i%4),1.27)
  for dz in [-1.398,-.52,.455,1.422]:box(1.963,.97,z-1.94+dz,.105,2.47,.078,'#46474b')
  for y in [1.02,2.9,3.22]:box(1.973,y,z-1.982,.092,.071,3.31,'#3d4142')
  if i%2==0:
   box(-1.799,.0,z,.137,2.439,1.399,'#4a4140')
   box(-1.728,.046,z,.042,2.321,1.258,'Sapele')
   box(-1.694,1.292,z,.055,.646,.393,'#445456')
   beam((-1.611,.984,z-.501),(-1.611,.984,z-.289),.021,'Silver')
   box(-1.679,2.596,z,.235,.451,1.318,'Silver',.8)
   side(-1.559,2.65,z,1.192,.358,'Letter3')
  if i!=3:
   inst('DeskSet',1.408,0,z-1.58,pi/2)
   inst('DeskSet',1.408,0,z-2.335,pi/2)
   if i in [1,5,6]:
    for v in [1.58,2.33]:inst('DeskChair',1.408,.78,z-v,pi*.5+rng(-.19,.19))
   else:books(1.364,z-1.78,.782,4)
   inst('DeskChair',1.192,0,z-.798,rng(-.4,.41))
  if i in [1,4,6]:
   for k in [-1,0,1]:
    zz=z-2+k*.768
    box(-1.789,1.846,zz,.168,1.041,.697,'#51372d')
    side(-1.698,1.91,zz,.59,.908,'Maths'+str((i+k)%8))
 # Back from mid-corridor to the date plate.
 box(-1.793,1.244,0.025,.092,.519,2.414,'Silver')
 side(-1.735,1.248,0.025,2.388,.508,'CampusTime')

if __name__=='__main__':
 import cv2
 img=cv2.imread('work/r4/ref/t42.jpg')
 h,w=img.shape[:2]
 for j in range(4):
  x=int((.671+j*.078)*w)
  crop=img[int(h*.377):int(h*.58),x:x+int(w*.112)]
  garden=cv2.GaussianBlur(cv2.resize(crop,(584,360)),(19,19),4.5)
  cv2.imwrite('work/tex/WindowGarden%d.jpg'%j,np.uint8(np.clip(87.+garden*1.32,0,255)))
 for key,name in [('hall','艺术馆'),('class','普通教室'),('math','数学学科教室'),('gallery','教学楼走廊')]:
  batches.clear();copies.clear()
  if key=='hall':auditorium()
  elif key=='gallery':memory_walk()
  else:classroom(key=='math')
  export(d/(name+'.glb'),'work/r4/'+key+'.json')
