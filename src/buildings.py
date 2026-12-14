from envelope import library,gym,hall_rear
from mesh import *
def baywall(x,z,w,y,h,n,floors,direction=1,arc=False,belt=True):
 # recessed bands, north or south face
 step=w/n;dy=h/floors;sig=direction
 for i in range(n):
  cx=x-w/2+step*(i+.5)
  sh=random.uniform(.81,1.10)
  for k in range(floors):
   uy=y+k*dy
   face(cx,uy+dy*.17,z+sig*.055,step*.70,dy*.71,'pane',sh*(.85 if not k else 1),sig)
  if i>0:box(cx-step/2,y,z+sig*.21,step*.19,h-.3,.46,B,.95*sh)
  if belt:box(cx,y+h-.69,z+sig*.25,step*.77,.23,.53,'#dfddda')
def sidewindows(x,z,w,d,y,h,n,fl,blank=False):
 for s in [-1,1]:
  a=x+s*(w*.5+.036)
  for k in range(fl):
   for i in range(n):
    if blank and i not in [0,n-1]:continue
    t=z-d/2+d/n*(i+.5);r=d/n*(.18 if blank else .29);b=y+h/fl*(k+.20);e=b+h/fl*.62
    quad((a,e,t+s*r),(a,e,t-s*r),(a,b,t-s*r),(a,b,t+s*r),'pane',.92)
def frosted(x,z,w,y,h,n,sg=1):
 face(x,y,z+sg*.07,w,h,'sash',.91,sg,uv=[(0,0),(n,0),(n,1),(0,1)])
 for i in range(n+1):
  box(x-w/2+w/n*i,y,z+.23*sg,.36,h,.51,G,.8)
def course(x,z,w,d,y,h):
 box(x,y,z,w+.48,.38,d+.48,'#55545c')
 box(x,y+.4,z,w,h,d,'#25232a')
 for s in [-1,1]:frosted(x,z+s*d/2,w,y+.46,h-.11,max(3,round(w/4)),s)
def stair(x,z,w,n,H,D,mat='#b7a59e'):
 for i in range(n):
  box(x,0,z+(i+.5)*D/n,w,H*(1-i/n),D/n+.003,mat,.95+.045*(i%3))
def gate():
 part('01 南门 · 校名与铁艺')
 plane(0,126.18,16.88,22.14,.085,'entry',.96)
 for s in [-1,1]:
  plane(7.37*s,126.18,.35,22.25,.101,'#585456')
  for z1 in [121.7,132.08]:
   plane(9.1*s,z1,2.93,2.55,.115,'#745f4e')
   for k in [-1,1]:
    box(s*9.1+k*1.41,0,z1,.089,.17,2.59,S)
    box(s*9.1,0,z1+1.27*k,2.87,.17,.081,S)
 # side chapiters, masonry fins, lintel shoulders
 z=114.52
 for s in [-1,1]:
  box(s*8.20,0,z,4.23,8.76,2.67,S,.737)
  box(s*8.20,8.76,z,4.23,3.66,2.67,S,.75)
  box(s*8.62,12.42,z,1.29,1.42,2.7,S,.82)
  box(s*7.78,12.42,z,.39,.68,2.3,S,.68)
  face(s*6.82,.12,115.865,1.37,8.50,'groove',1)
  for j in range(9):
   box(s*9.74,12.28+j*.164,z,1.08,.085,2.78,'#adaba5')
  for j in range(43):
   box(s*6.12,.25+j*.19,z,.14,.085,2.65,'#aca79e',.88)
  for q in [1,-1]:
   box(s*7.45,.1,z+q*1.36,.125,8.57,.14,S,.81)
  # chamfered underside
  for q in [1,-1]:
   a=z+q*1.335
   quad((s*6.09,10.7,a),(s*3.48,10.7,a),(s*3.48,10.18,a),(s*6.09,8.70,a),S,.81)
  quad((s*6.09,8.70,z-1.335),(s*3.48,10.18,z-1.335),(s*3.48,10.18,z+1.335),(s*6.09,8.70,z+1.335),S,.57)
  box(s*4.79,10.41,z,2.6,.29,2.608,S,.86,True,True)
  box(s*4.21,10.19,z,1.46,.22,2.616,S,.8,True,True)
  box(s*16.63,0,113.85,3.15,10.68,4.04,S,.85)
  box(s*16.58,10.68,113.85,3.45,.24,4.31,'#b7b5ae')
  box(s*12.75,7.53,113.85,5.2,1.47,2.6,S,.79,True,True)
  for j in range(3):box(s*(11+j*1.68),0,113.98,.52,7.7,.66,S,.81)
  box(s*17.8,0,109.1,7.7,4.86,5.1,S,.83)
  box(s*17.8,4.86,109.1,8.04,.33,5.42,'#bab4ad')
  face(s*17.66,1.24,111.67,6.02,2.7,'sash',.85)
  for j in range(14):
   rod(s*(11+.295*j),113.45,.04,3.5,.03,D,4)
  for h in [.31,2.91,3.4]:box(s*12.9,h,113.45,4,.08,.09,D)
 box(-.04,10.62,z,15.35,3.18,2.67,S,.81,True,True)
 face(-.04,10.625,115.863,15.31,3.20,'gate')
 for s in [-1,1]:
  box(5.05*s,11.9,115.91,.125,1.35,.15,'#aca9a3')
 for h in (11.46,13.34):box(0,h,115.92,9.78,.08,.16,'#a9a59f')
 face(-.03,.11,113.49,12.36,5.14,'iron')
 for j in range(3):box(6*(j-1),0,113.43,.094,5.16 if j==1 else 3.84,.155,'#29242a')
 for s in [-1,1]:
  a=(0,5.21,113.47)
  for i in range(1,21):
   x=6*i/20;b=(s*x,3.59+1.62*math.exp(-((x/2.35)**2)),113.47);beam(a,b,.055,'#252228',5);a=b
def hall():
 part('02 行政图书楼 · 主体')
 # plinth and entrance
 x=.40
 for j in [-1,0,1]:
  if j:cx=x+j*31.1;w=17.7;z=-65.35;d=24.12;h=27.35;mat='east' if j>0 else 'west';n=4;floors=4
  else:cx=x;w=57.3;z=-66.75;d=22.73;h=37.27;mat='hall';n=10;floors=6
  front=z+d/2;back=z-d/2
  box(cx,-.35,z,w,8.15,d,S,.90)
  box(cx,7.72,z,w+.49,.33,d+.5,'#bcbbb4')
  box(cx,7.97,z,w,h-7.97,d,B,.91)
  face(cx,7.80,front+.046,w,h-7.80,mat)
  if j:
   face(cx,.06,front+.045,w,7.61,'base',.92)
   for k in range(3):
    xx=cx+(k-1)*3.56+(-.71 if j<0 else .68)
    box(xx,7.95,front+.22,.83,15.11,.46,B,.93)
   for k in range(4):
    xx=cx+(k-1.5)*3.56+(-.71 if j<0 else .68)
    box(xx,22.76,front+.21,2.6,.22,.52,W,.94)
   for k in range(5):box(cx+(k-2)*3.54,.03,front+.17,.65,7.36,.35,S,.84)
  else:
   for k in range(2):
    face(cx+(-1 if k==0 else 1)*14.25,.03,front+.04,28.5,7.67,'base')
   # vertical fins tied to the texture pitch
   for k in range(9):box(cx+(k-4)*4.7,7.93,front+.30,1.08,22.90,.65,B,.94)
   for k in range(10):box(cx+(k-4.5)*4.7,30.54,front+.39,3.64,.24,.92,W,.96)
   for k in range(11):box(cx+(k-5)*4.72,.0,front+.29,.83,7.69,.62,S,.87)
  box(cx,h-4.44,z,w+.48,.28,d+.58,'#54545e')
  box(cx,h-4.13,z-.12,w+.01,4.12,d-.11,D)
  for k in range((4 if j else 12)+1):
   m=4 if j else 12
   box(cx+w*(k/m-.5),h-4.3,front+.25,.38,4.26,.52,K,.8)
  library(cx,back,w,h,j)
  sidewindows(cx,z,w,d,0,h-4.5,5,floors+2,True)
  if j:
   hip(cx,z,21.1,27.1,h+.41,2.5,depth=4.2)
   box(cx,27.14,z+13.36,20.92,.19,.27,'#666675')
  else:
   hip(cx,-66.86,64.1,26.6,h+.52,5.41)
   for k in range(12):
    l=cx+(k-5.5)*4.70
    for s in [-1,1]:box(l,39.04,-66.86+s*10.15,4.3,.16,.45,'#202127')
 part('03 门廊 · 石阶')
 # stairs with stacked hedges and balustrades
 box(.41,0,-52.99,20.32,11.98,5.43,S,.90)
 face(.41,3.86,-50.23,20.1,8.25,'portico')
 for s in [-1,1]:
  for u,r in [(9.42,1.63),(4.13,.91)]:box(.41+s*u,3.88,-50.06,r,7.15,.34,S,.92)
  for u in [5,9.72]:
   for i in range(27):
    h=4.32-(i/26)*3.79
    box(.41+s*u,0,-50.28+.253*i,.52,h,.259,S,.91)
  for i in range(5):
   x=.41+s*7.31;y=3.14-.66*i;z=-49.52+1.25*i
   box(x,0,z,4.27,y+.04,1.28,S,.7)
   box(x,y+.05,z,4.14,.80,1.22,'#34511e',.82+.045*i)
   plane(x,z,4.12,1.21,y+.86,'crown',1.22)
   face(x,y+.1,z+.62,4.13,.73,'hedgerow',.96,1,[(.12,0),(.55,0),(.55,1),(.12,1)])
 box(.41,11.70,-52.64,21.24,.56,5.96,S,.94,True,True)
 stair(.41,-50.18,9.52,25,3.96,6.63,'#967775')
 for i in range(25):
  z=-50.17+6.63*(i+.5)/25
  plane(.41,z,9.53,6.63/25,3.96*(1-i/25)+.012,'stairs',.92,[(0,i/25),(1,i/25),(1,(i+1)/25),(0,(i+1)/25)])
 part('04 旗台与草坪')
 box(.22,0,-10.44,6.32,.37,5.88,W)
 box(.22,.37,-10.44,5.65,.45,4.85,'#dbd8d0')
 for s in [-1,1]:
  for i in range(4):box(.22+s*2.63,.7,-12.65+i*1.48,.18,.83,.18,W)
  box(.22+s*2.63,1.48,-10.4,.13,.12,4.55,W)
 rod(.15,-10.33,.27,17.69,.098,'#bbbbbb',10)
 face(.35,.08,5.04,7.48,2.96,'centennial')
 for j in range(23):box(-3+j*.30,.14,4.93,.10,2.9,.11,W)
 part('05 旗面')
 for i in range(32):
  def point(j,b):
   f=j/32
   return (.15-f*(1.08+.25*b)-.32*sin(f*4.7+b*1.72),17.52-f*f*2.1-1.99*b+.10*f*sin(f*10)+.18*b*f,-10.33+.55*f*sin(f*11+b*.38))
  quad(point(i,0),point(i+1,0),point(i+1,1),point(i,1),'ensign',.89+.11*cos(i/3),[(i/32,0),((i+1)/32,0),((i+1)/32,1),(i/32,1)])
def archpanel(x,z,w,y,h,zout,dir=1):
 r=w*.43;t=y+h*.69
 box(x,y,z+dir*.60,w,h,1.22,B)
 face(x,y+.37,z+dir*1.25,r*2,t-y-.31,'#222532',1,dir)
 for j in range(16):
  a=pi*j/16;b=a+pi/16
  def p(t1,r1):return (x+r1*cos(t1),t+2.69*r1/r*sin(t1),z+dir*1.267)
  quad(p(a,r),p(b,r),(x+r*cos(b),t-.05,z+dir*1.26),(x+r*cos(a),t-.05,z+dir*1.26),'#252632')
  beam(p(a,r+.06),p(b,r+.06),.139,'#753336',4)
 for j in range(-3,4):
  box(x+j*r/4,y+.3,z+dir*1.34,.127,h*.74+1.4*math.cos(j*pi/8),.22,'#555461')
 for j in range(3):
  v=y+j*(h*.67/3)+.18
  box(x,v,z+dir*1.40,2*r,.5,.32,'#3b3a46')
  face(x,v+.47,z+dir*1.355,2*r-.1,h*.67/3-.56,'sash',.79,dir,[(0,0),(3,0),(3,1),(0,1)])
 # front facing hip run
 hip(x,z+dir*.37,w+.52,4.35,h+y+3.9,1.98)
def passage(x,z,width,length,height=8,spans=3,axis='z'):
 # paired arcade walls with open spandrels
 def v(a,b,c):return (x+c,b,z+a) if axis=='z' else (x+a,b,z+c)
 def block(a,b,c,l,h,w,m,sh=1):
  box(*v(a,b,c),w if axis=='z' else l,h,l if axis=='z' else w,m,sh)
 block(0,height-.45,0,length,.45,width,S,.92)
 block(0,height/2-.38,0,length,.38,width,'#555465',.82)
 L=length/spans
 for s in [-1,1]:
  o=s*(width/2-.21)
  block(0,height-.91,o,length,1.20,.48,B)
  block(0,height+.24,o,length,.16,.58,'#a6a7a3')
  for j in range(spans+1):
   a=j*L-length/2
   block(a,0,o,1.11,height-.74,.46,B,.98)
   block(a,0,o,1.20,.78,.57,S,.88)
  for j in range(spans):
   a=L*(j+.5)-length/2;r=L/2-.53
   for k in range(10):
    def p(i):
     t=pi*i/10
     return (a+r*cos(t),height-2.96+1.96*sin(t))
    (u,f),(w,g)=p(k),p(k+1)
    quad(v(u,height-.82,o+s*.23),v(w,height-.82,o+s*.23),v(w,g,o+s*.23),v(u,f,o+s*.23),B)
    quad(v(u,f,o+s*.23),v(w,g,o+s*.23),v(w,g,o-s*.23),v(u,f,o-s*.23),B,.65)
def academic(cx,z,w,d,h,n,arches=(),tall=False):
 H=h-3.6
 box(cx,-.18,z,w,H+.18,d,B)
 box(cx,.0,z,w+.12,.77,d+.12,S,.77)
 box(cx,3.98,z,w+.58,.38,d+.57,S,.89)
 for s in [-1,1]:
  baywall(cx,z+s*d/2,w,.15,H-.38,n,4,s) if s>0 else hall_rear(cx,z-d/2,w,H,n)
 course(cx,z,w,d,H,3.6)
 sidewindows(cx,z,w,d,.21,H,5,4,True)
 hip(cx,z,w+3.0,d+2.78,h+.35,2.38,depth=5.85 if tall else None)
 if tall:plane(cx,z,w-10,d-9,h+2.76,'wear' if z<0 else 'wear2',1.07,[(.22,.28),(.78,.28),(.78,.72),(.22,.72)])
 for a in arches:
  x=cx+a
  archpanel(x,z+d/2,11.48,4.25,H-4.25,z+d/2+1.3)
  hip(x,z+d/2-2.3,12.5,9.81,h+.46,2.67)
def geodesic(x,y,z,r):
 import trimesh
 sphere=trimesh.creation.icosphere(subdivisions=3,radius=r)
 verts=sphere.vertices+[x,y,z]
 for i,t in enumerate(sphere.faces):
  a,b,c=verts[t]
  if max(a[1],b[1],c[1])<y-1.48:continue
  N=sphere.face_normals[i]
  shade=(.785+.185*N[1]+.065*N[0]+.02*N[2])*random.uniform(.93,1.03)
  quad(a,b,c,c,'#ebe7de',shade)
 for a,b in verts[sphere.edges_unique]:
  if max(a[1],b[1])<y-1.4:continue
  beam(a,b,.025,'#635f62',3)
def teaching():
 part('06 教学楼 A · 北院')
 academic(101.50,-68.9,100.15,15.14,20.5,22,[-24,-5,23,39])
 passage(45,-65.42,5.45,14.6,12.8,2,'x')
 for i,z in enumerate([-20.8,23.0]):
  part(['07 教学楼 B · 中院','08 教学楼 C · 南院'][i])
  academic(72.96,z,33.9,19.06,20.46,8,tall=True)
  academic(122.13,z-3,58.7,12.13,20.37,13,[-20,-1])
  box(90.69,0,z-3,4.8,16.73,9.3,B)
 part('09 实验楼 · 球顶')
 for x,w in [(74.79,42.42),(129.38,39.72)]:
  academic(x,66.9,w,19.85,18.67,round(w/4.2))
 box(102.68,0,66.94,14.82,15.11,15.67,B)
 box(102.68,15.11,66.94,14.95,.5,15.91,S)
 baywall(102.65,74.79,12.92,0,15.08,3,3)
 rod(102.70,67.11,15.44,1.47,5.42,'#969191',36)
 geodesic(102.7,17.9,67.11,5.68)
 part('10 教学连廊')
 for z,L in [(-45.1,34.4),(1.1,27.9),(44.3,29.0)]:
  passage(59.02,z,4.85,L,12.51,4)
  passage(131.02,z,3.88,L+4.87,8.5,4)
  if z<10:
   box(59.20,0,z,8.95,14.65,16.6,B)
   box(59.2,14.65,z,9.25,.32,16.93,'concrete',1.23)
   for s in [-1,1]:
    box(59.2+s*4.54,14.94,z,.21,.52,16.96,S,.84)
    box(59.2,14.94,z+s*8.38,9.24,.52,.21,S,.83)
   for j in range(4):box(59.2,15.01,z+(j-1.5)*4.08,8.66,.29,.24,S,.83)
   for i in range(5):
    quad((54.68,13.78,z+i*2.9-7),(54.68,13.78,z+i*2.9-6.2),(54.68,10.87,z+i*2.9-6.2),(54.68,10.87,z+i*2.9-7),D)
   archpanel(59.2,z+8.33,8.41,.0,9.73,z+8.5)
 box(139.11,0,-1.65,12.67,8.25,17.8,B)
 hip(139.11,-1.65,14.44,19.02,8.57,.96,depth=2.3)
def dorm(cx,z,w,d,rev=False):
 box(cx,-.11,z,w,18.27,d,B)
 box(cx,3.64,z,w+.66,.39,d+.64,S)
 box(cx,18.15,z,w,2.87,d,'#502f35')
 box(cx,17.93,z,w+.33,.37,d+.45,G)
 baywall(cx,z-d/2,w,0,18.2,10,5,-1)
 frosted(cx,z-d/2,w,18.25,2.83,9,-1)
 sidewindows(cx,z,w,d,0,18.2,4,5,True)
 f=z+d/2
 sg=-1 if rev else 1
 face(cx-2.45*sg,3.79,f+.09,34.21,17.20,'dorm',1,sg)
 for j in range(11):
  x=cx-2.45*sg+(j-5)*3.409
  box(x,3.82,f+.32,.68,13.6,.65,B,.92)
  box(x,18.03,f+.24,.29,2.98,.48,K)
  if j<10:
   box(x+1.70,16.21,f+.41,2.5,.247,.79,W,.95)
   face(x+1.70,.24,f+.08,2.67,3.10,'pane',.78)
 box(cx+sg*(w/2-1.58),.31,f+.27,1.02,17.44,.55,B)
 hip(cx,z,w+2.72,d+2.84,21.46,1.83,depth=5.23)
 plane(cx,z,w-8.12,d-7.97,23.31,'concrete')
 for i in range(3):
  u=z+3.44*(i-1)
  for j in range(9):
   a=cx+(j-4)*3.55
   quad((a-1.7,24.27,u-1.51),(a+1.7,24.27,u-1.51),(a+1.7,23.39,u+1.51),(a-1.7,23.39,u+1.51),'collector',random.uniform(.81,1.11))
   box(a-1.72,23.35,u-1.45,.11,.87,.21,'#c3c2c1')
def plant(x,z,n):
 for j in range(n):
  a=x+j*2.6
  box(a,0+z[1],z[0],2.22,1.32,2.28,'#d4d4d0')
  rod(a,z[0],z[1]+1.32,.15,.85,'#726e6d',12)
  for k in range(4):box(a,z[1]+1.46,z[0]+(k-1.5)*.32,1.58,.06,.05,'#afaca4')
def residence():
 part('11 生活区 · 南北公寓')
 for j,z in enumerate([-183.66,-228.78,-274.74]):
  for side in [-1,1]:dorm(98.72+side*(31.04 if j<2 else 29.4),z,42.9 if j<2 else 46.37,20.12,side<0)
 box(98.7,0,-274.77,15.04,17.72,17.32,B)
 face(98.7,.18,-264.05,15.31,17.62,'passage')
 for sx in [-1,1]:box(98.7+sx*7.64,.17,-265.17,.31,17.6,2.26,B)
 box(98.7,17.68,-265.17,15.54,.27,2.26,'#69646c')
 box(98.78,5.38,-263.05,5.27,.31,2.17,S,.91)
 box(98.78,0,-263.05,5.27,.32,2.17,S,.91)
 plant(93.3,(-273.3,17.72),5)
 for x in [52,145]:
  for z in [-206,-251.7]:
   box(x,0,z,9.67,11.97,25.8,B)
   box(x,11.97,z,10.44,.44,26,S)
   for s in [-1,1]:box(x+s*4.98,12.4,z,.25,.72,25.8,S)
   sidewindows(x,z,9.68,25.8,0,12.05,6,3)
   if z==-206:plant(x-3,(z,12.44),3)
 box(98.69,0,-177.4,21.17,4.69,5.47,B)
 face(98.69,.28,-174.62,6.21,3.15,'sash')
 hip(98.69,-177.4,22.48,6.3,4.72,.93)
 part('12 食堂')
 box(114.85,0,-130.91,65.5,14.56,38.55,B)
 for s in [-1,1]:
  baywall(114.85,-130.91+19.28*s,65.52,0,14.3,14,3,s)
  box(114.85,14.50,-130.91+19.47*s,66.07,.61,.42,S)
  box(114.85+s*32.9,14.50,-130.91,.42,.61,39.22,S)
 sidewindows(114.85,-130.91,65.52,38.57,.18,14.27,9,3)
 plane(114.85,-130.91,65.49,38.51,14.59,'concrete',1.14)
 box(115,14.59,-130.77,49.8,3.73,28.57,B)
 for s in [-1,1]:frosted(115,-130.77+s*14.285,46,14.72,3.57,12,s)
 hip(115,-130.77,53.36,32.45,18.54,1.46,depth=5.02)
 plant(97.5,(-129,20.05),7)
 for j in range(9):box(115,20.01,-140.67+2.53*j,42,.12,.082,'#737378')
 for j in range(15):box(95+j*2.9,20.01,-130.68,.085,.14,22,'#6d6d71')
def west():
 part('13 体育游泳馆')
 box(-87,.0,-6.6,78.8,5.24,58.9,S,.86)
 box(-87,5.18,-6.6,78.82,12.84,58.95,B,1.08)
 for s in [-1,1]:
  z=-6.6+29.55*s
  baywall(-87,z,59.5,0,5.28,13,1,s,belt=False)
  for a in [-1,1]:
   face(-87+a*24.32,4.58,z+.06*s,4.05,13.52,'sash',.75,s,[(0,0),(1,0),(1,4),(0,4)])
  box(-87,17.88,z,79.6,.38,.49,'#aaa4a1')
  box(-87+39.52*s,17.88,-6.6,.49,.38,59.51,'#a19c98')
  box(-87,5.18,z+.06*s,42.73,.64,.36,'#292930')
  for j in range(-5,6):box(-87+j*2.67,7.15+1.86*(1-abs(j)/5),z+.175*s,.34,1.86,.25,'#502a29')
  face(-87,1.66,z+.31*s,12,3.83,'sash',.84,s,[(0,0),(3,0),(3,1),(0,1)])
  box(-87,.01,z+2.62*s,14.36,1.74,5.82,S,.96)
 for x in [-126.62]:
  for i in range(14):
   z=-32.07+3.75*i
   quad((x,15.54,z),(x,15.54,z+2.89),(x,11.57,z+2.89),(x,11.57,z),D)
  for z in [-23.33,8.92]:
   for j in range(4):
    for s in [-1,1]:box(x+4.02,.47+j*2.35,z+3.74*s,.47,2.48,.49,S,.85)
   for j in range(3):
    box(x+4.1,1.14+j*2.53,z,.12,.16,9.81,S)
    for q in range(11):rod(x+4.11,z+q*.91-4.55,.48+j*2.53,.68,.036,'#888282',4)
   for j in range(3):
    box(x,2.54*j,z,8.72,.42,10.11,S)
    for s in [-1,1]:box(x+4,2.54*j,z+s*4.78,.49,2.55,.51,S)
 gym()
 from gym_entry import build as east_gate
 east_gate()
 plane(-87,-6.6,78.78,58.94,18.04,'concrete',1.02)
 box(-87.78,18.02,-5.15,70.3,4.27,49.21,'#35323a')
 for s in [-1,1]:
  quad((-124,22.46,-5.15+s*25.5),(-51.51,22.46,-5.15+s*25.5),(-51.51,24.13,-5.15),(-124,24.13,-5.15),R,.97)
  box(-87.75,22.14,-5.15+s*25.31,72.6,.4,.47,G)
 for j in range(29):
  a=-123.98+j*2.59
  for s in [-1,1]:beam((a,22.49,-5.15+s*25.51),(a,24.18,-5.15),.038,'#666575',4)
 passage(-47.5,-45.32,4.55,26,8,3)
 passage(-43.72,-57.67,4.32,9.95,8,1,'x')
 for x in [-111.5,-54]:passage(x,33.34,4.4,23.82,7.87,3)
 part('14 音乐艺术楼')
 box(-88,0,60.65,73.28,13.67,31.76,B,1.07)
 box(-88,.02,60.65,73.6,3.55,32,S)
 box(-83.29,3.56,60.65,52.82,14.72,31.82,B)
 for s in [-1,1]:
  baywall(-84.07,60.65+s*16,49.58,3.54,13.8,11,3,s)
  box(-51.84,0,60.65+s*13.51,5.75,20.29,4.04,B)
  box(-51.84,20.29,60.65+s*13.51,5.88,.23,4.16,S)
  box(-52.09,0,60.65+s*8.57,3.65,15.79,4.38,B)
 hip(-81.12,60.64,46.28,33.96,18.69,3.07)
 hip(-108.6,54.93,36.71,22.38,18.89,2.86)
 plane(-114,70.75,19.42,11.3,13.71,'concrete',1.21)
 box(-53.9,13.62,60.55,8.47,3.91,29.07,B)
 box(-49.66,2,60.55,2.33,12.29,15.84,S,.82)
 for j in range(9):
  box(-48.43,.0,60.55+(j-4)*1.36,.8,13.47,.49,S,.91)
 for j in range(11):
  box(-48.52+.42*j,.0,60.55,.45,2.18-j*.19,17.36,S,.96)
