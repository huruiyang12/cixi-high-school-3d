from buildings import *
import cv2
newtrees=[]
def grid(x1,z1,x2,z2,y=0):
 return [((x+162)/336,(z+304)/456) for x,z in [(x1,z1),(x2,z1),(x2,z2),(x1,z2)]]
def field():
 part('15 田径场 · 球门与步道')
 # ring and lanes sit on the measured racing surface
 for x,z,s in [(-68.72,-142,1),(-68.5,-243,-1)]:
  for a in [-3.64,3.64]:
   for b in [0,1.6]:rod(x+a,z+s*b,0,2.45-.63*b,.058,W)
   beam((x+a,2.45,z),(x+a,1.44,z+s*1.62),.059,W)
  beam((x-3.64,2.45,z),(x+3.64,2.45,z),.064,W)
  beam((x-3.64,1.45,z+s*1.6),(x+3.64,1.45,z+s*1.6),.054,W)
  for j in range(26):beam((x-3.54+j*.284,2.4,z),(x-3.54+j*.284,0,z+s*1.6),.008,'#bdbbb8',3)
 for z in [-168.5,-221]:
  for x in [-101.9,-35.9]:
   for r in [-2.8,2.8]:rod(x,z+r,0,2.12,.055,W)
   beam((x,2.12,z-2.8),(x,2.12,z+2.8),.055,W)
 for a,b,c,d in [(-21,-286,33,-192),(-105,-103,-54,-67)]:
  fence(a,b,c,b); fence(a,d,c,d);fence(a,b,a,d);fence(c,b,c,d)
 for x,ls in [(7.18,[-269.4,-239.84,-210.38]),(24.58,[-269.4,-239.84,-210.38]),(-64.75,[-76.56]),(-81.33,[-76.56])]:
  for z in ls:
   for s in [-1,1]:
    a=z+14.08*s
    rod(x,a,0,3.67,.096,'#395946')
    beam((x,3.49,a),(x,3.29,a-1.11*s),.093,'#386449')
    box(x,2.99,a-1.08*s,1.8,1.02,.057,'#c6cdc2')
    box(x-.02,3.03,a-1.22*s,.48,.09,.51,'#ae5543')
 for x,z in [(-79,-137.68),(-78.3,-137.6)]:
  box(x,0,z,7.47,1.02,4.88,'#84adbd')
 for z in [-283,-106]:
  box(-93 if z>-150 else -27,0,z,17.3,2.61,6.6,'#819193')
 part('16 西看台 · 张拉膜')
 for j in range(12):
  box(-115.1-j*.85,.02,-193.21,.87,.41+j*.39,133.9,'#adada7' if j%2 else '#c0c0bb')
 box(-125.34,0,-193.21,1.22,8.76,134.27,B,.98)
 for j in [0,49.54,82.8,133.4]:
  box(-120.43,0,-259.98+j,11.2,5.67,.49,B)
  box(-120.43,5.67,-259.98+j,11.21,.31,.59,S)
 for j in [3,6,10,13]:
  z=-260.08+8.36*j
  for k in range(12):
   box(-115.1-k*.85,.41+k*.39,z,.854,.041,1.33,'#7fa694')
 for k in [0,1,2]:
  z=-260.07+[24.2,66.4,108][k]
  w=47.3 if k!=1 else 24.17
  box(-113.64,0,z,.37,1.12,w,'stone')
  box(-113.56,1.06,z,.16,.058,w,'#4f514b')
  for b in range(int(w)):rod(-113.5,z-w/2+b,1.09,.82,.027,'#77736f',3)
  beam((-113.5,1.87,z-w/2),(-113.5,1.87,z+w/2),.046,'#666863',4)
 for i in range(16):
  z=-260.08+8.36*i
  rod(-124,z,4.48,6.91,.14,'#a7a8a6')
  if i in [0,6,10,15]:rod(-115.11,z,0,9.7,.101,'#c4c4bf')
  for k in [-1,1]:
   beam((-117,9.34,z),(-116.46,10.27,z+2.14*k),.073,'#d4d5c9',5)
  beam((-117,9.29,z),(-117,10.44,z),.07,'#bcbeb6',4)
  beam((-115.24,10.46,z),(-124,10.62,z),.054,'#d6d6d0',5)
  beam((-124,6.13,z),(-114.33,10.72,z),.136,'#deded3')
  def p(j,k):
   t=j/8.;u=k/4.
   return (-126.39+11.38*u+.92*(1-2*u)*sin(pi*t),11.17-.73*u-2.05*sin(pi*t)-.37*sin(u*pi),z+8.36*t)
  for j in range(8):
   for k in range(4):quad(p(j,k),p(j+1,k),p(j+1,k+1),p(j,k+1),'#fffef9',.91+.07*cos((j+.5)*pi/8))
   for k in [0,4]:beam(p(j,k),p(j+1,k),.039,'#d4d2cd',3)
 # rolled end-gable and cross bolts
 for z in [-259.96,-126.62]:
  quad((-125.33,8.48,z),(-115.09,7.04,z),(-115.09,4.92,z),(-125.33,5.02,z),B)
  beam((-125.46,8.54,z),(-115.09,7.09,z),.085,S)
 # stepped amphitheatre dipping below path level
 part('17 露天剧场')
 for j in range(13):
  r=10.14+j*.85;h=.35*(j+1)-4.48
  for k in range(52):
   def v(i,l,a):return (1.76+cos(i*pi/52)*l,a,-168.78-sin(i*pi/52)*l)
   quad(v(k,r,h),v(k+1,r,h),v(k+1,r+.86,h),v(k,r+.86,h),'concrete',1.33+random.uniform(-.06,.06))
   quad(v(k,r,h-.36),v(k+1,r,h-.36),v(k+1,r,h),v(k,r,h),'#a49f98',.85)
 for k in range(48):
  a=k*pi/24;b=a+pi/24;c=(1.76,-4.212,-168.78)
  quad(c,(1.76+11*cos(a),-4.212,-168.78-11*sin(a)),(1.76+11*cos(b),-4.212,-168.78-11*sin(b)),c,S)
 box(1.8,-4.58,-164.11,42, .36,9.43,S)
 box(1.8,-4.57,-159.5,42.81,4.73,.65,S)
 for s in [-1,1]:
  box(1.8+20.9*s,-4.58,-164.01,.71,4.62,9.04,S)
  for j in range(14):
   box(1.8+(7.13+j*.95)*s,-4.43,-164.2,.969,.37+j*.297,7.9,'#c7c1ba')
def fence(x,z,X,Z,h=4):
 n=round(math.hypot(x-X,z-Z)/3.6)
 for j in range(n+1):rod(x+(X-x)*j/n,z+(Z-z)*j/n,.0,h,.063,'#315847',4)
 for v in [.1,h*.58,h]:beam((x,v,z),(X,v,Z),.063,'#365646',4)
def base():
 part('18 地面 · 影像校正')
 # cut through the terrain for a sunken outdoor theatre
 def ground(x,z,a,b):
  plane((x+a)/2,(z+b)/2,a-x,b-z,0,'terrain',1,grid(x,z,a,b))
 ground(-162,-304,174,-190.0)
 ground(-162,-159.52,174,152)
 ground(-162,-190,-19.15,-159.52);ground(22.67,-190,174,-159.52)
 for i in range(70):
  p=1.76-20.91*cos(pi*i/70);q=1.76-20.91*cos(pi*(i+1)/70);a=-168.78-20.91*sin(pi*i/70);b=-168.78-20.91*sin(pi*(i+1)/70)
  opts=[(p,-190),(q,-190),(q,b),(p,a)]
  quad(*[(x,0,z) for x,z in opts],'terrain',1,[((x+162)/336,(z+304)/456) for x,z in opts])
 # campus forecourt, stepped pools and banks
 part('19 双桥 · 叠水')
 for s in [-1,1]:
  x=.22+s*33.48
  box(x,.01,78.13,10.32,.22,25.91,S,.86)
  for h in [-1,1]:
   for j in range(14):
    rod(x+h*5.08,65.56+j*1.91,.21,.60,.051,'#979893',5)
   box(x+h*5.08,.85,78.04,.123,.086,25.63,'#a7a7a3')
 box(.12,0,65.48,48.13,.60,1.31,'Verge')
 for z in [66.2,71.02,87.69]:
  box(.19,.02,z,48.12 if z<78 else 58.19,.52 if z<67 else .22,.37,'#45474b')
 face(.12,.045,66.16,48.13,.527,'hedgerow')
 face(.12,.05,71.22,48.12,.24,'cascade',.96,1,[(0,0),(6,0),(6,1),(0,1)])
 for i in range(28):rod(-21.68+i*1.62,69,.19,.23,.046,'#746b54')
 for x,z,w,d,y in [(.24,68.63,46.68,4.55,.31),(.24,79.54,56.35,16.24,.055),(94,86.32,109,11.11,.039),(-82,86.15,83,11.33,.046)]:
  plane(x,z,w,d,y,'water',.76)
 from wetland import pond;pond()
 for x,z in [(-7,-142),(-12,-119),(3,-142),(9,-143),(28,-144),(38,-142),(-14,-128),(-6,-136),(35,-99),(14,-99),(-9,-100),(24,-147)]:
  newtrees.append((x,z,random.uniform(7.8,11.2),random.uniform(3.26,4.68),2))

def surroundings():
 part('21 周边 · 河道与城市')
 # background roads, buffer lawn, canal
 plane(0,-74,2500,2500,-7.0,'#788d6d')
 # Four pieces keep the recessed theatre unobstructed
 def skirt(x,z,a,b):
  plane((x+a)/2,(z+b)/2,a-x,b-z,-.28,'city',1,[((u+600)/1200,(v+680)/1200) for u,v in [(x,z),(a,z),(a,b),(x,b)]])
 skirt(-600,-680,600,-300);skirt(-600,130,600,520)
 skirt(-600,-300,-160,130);skirt(171,-300,600,130)
 plane(0,-80,1200,1200,-5.6,'city')
 plane(183,-78,18,471,-.17,'water',.84)
 for x in [174,192]:box(x,-.58,-77,.61,1.05,483,'quayside')
 plane(284,-109,177,467,-.078,'Verge',.94)
 plane(0,-308,375,12.14,-.14,'#938d89')
 from borders import streets;streets()
 # viaduct
 for x in [-195,-215]:
  box(x,10,-82,19.5,1.53,1104,'#8c8a87')
  plane(x,-82,19.4,1103.9,11.555,'#64626a')
  for j in range(3):plane(x-4.6+j*4.6,-82,.11,1104,11.567,'#bbb9b0')
  for s in [-1,1]:box(x+s*9.52,11.51,-82,.39,.92,1104,'#c5c2bb')
  for i in range(28):box(x,-.42,-598+i*39,3.85,10.47,3.2,'#b0aeaa')
 import context as neighbourhood
 neighbourhood.north()
 neighbourhood.east()
 neighbourhood.west()
 neighbourhood.roadway()
 # Keep the planting layout seed stable across editions.
 for j in range(128):
  random.choice(range(2));random.choice(range(3));random.uniform(-529,259);random.choice(range(4))
def plants():
 part('24 香樟 · 河岸与院落')
 im=cv2.imread('work/tex/grounds.jpg')
 # Remove the roofs projected onto the ground before knitting the 3D volumes in.
 def pix(x,z):return round((x+162)*12),round((z+304)*12)
 def unpack(x,z,X,Z):
  u,v=pix(x,z);a,b=pix(X,Z);return im[v:b,u:a]
 adj=np.ones(im.shape[:2],np.float32)
 def dark(x,z,w,h,strength=.35):
  u,v=pix(x,z);a,b=int(w*6),int(h*6)
  if u+a<0 or u-a>=im.shape[1] or v+b<0 or v-b>=im.shape[0]:return
  X,Y=np.ogrid[max(0,v-b):min(len(im),v+b),max(0,u-a):min(im.shape[1],u+a)]
  adj[max(0,v-b):v+b,max(0,u-a):u+a]*=(1-strength*np.clip(1-((X-v)/b)**2-((Y-u)/a)**2,0,1)**2)
 def clean(x,z,X,Z,m=4):
  a,b=pix(x,z);c,d=pix(X,Z)
  patch=im[b:d,a:c]
  patch[:]=np.clip(np.array([64,74,62])+np.random.normal(0,9,patch.shape[:2])[:,:,None],0,255)
  for xx in [x+2.2,X-2.2]:
   for zz in np.arange(z,Z,5):dark(xx,zz,15,14,.32)
  for zz in [z+1.6,Z-1.6]:
   for xx in np.arange(x,X,5):dark(xx,zz,13,13,.34)
 np.random.seed(47)
 orig=cv2.resize(im,(672,912),interpolation=cv2.INTER_AREA)
 for bb in [(-43,-82,43,-51.6,8),(-139,-46,-47,26,15),(-139,44,-48,83,16),(47,-84,164,-56,15),(56,47,156,85,11),(82,-151,156,-106,12)]:
  clean(*bb)
 for z in [-21,22]:
  clean(53,z-12,161,z+6,14);clean(54,z+5,93,z+11,6)
 for z in [-184,-229,-275]:
  for x in [68,130]:
   clean(x-24,z-15,x+26,z+14,9)
 # replace residuals at the entrance
 p=unpack(-10,110.4,10,120);p[:]=cv2.resize(unpack(-10,95,10,103),(p.shape[1],p.shape[0]))
 # Seat canopy shadow instead of a second canopy and remove flat goal marks.
 stand=unpack(-134,-264,-117,-123);stand[:]=np.array([59,72,65])
 # Goal uprights and crossbars in the ortho mosaic must not remain as extra white silhouettes.
 for cx,cz,w,d,sx,sz in [(-67.13,-245,9.2,5.3,9.4,0),(-68.37,-143.3,9.7,3.5,12,0),
                        (-102.3,-213,2.54,8.8,2.14,0),(-102.45,-167.8,2.33,8.8,2.17,0),
                        (-33.85,-209,2.5,8.7,-2.45,0),(-34.18,-169.09,2.51,8.8,-2.8,0)]:
  win=unpack(cx-w/2,cz-d/2,cx+w/2,cz+d/2)
  src=unpack(cx-w/2+sx,cz-d/2+sz,cx+w/2+sx,cz+d/2+sz)
  patch=cv2.resize(src,(win.shape[1],win.shape[0]))
  mask=np.min(win,axis=-1)>133
  mask=cv2.dilate(mask.astype('uint8'),np.ones((7,7),np.uint8))
  win[:]=np.where(mask[:,:,None]>0,patch,win)
 for s in [-1,1]:
  dark(s*8.5,114.45,10,12,.65);dark(s*16.8,113.19,12,12,.59)
 loc=[]
 def tree(x,z,h,r,thin=False):
  if 33<x<54 and -144<z<-119:return
  if 91<z<135 and x>173:return
  kind=1 if thin else 0
  if x>194 or x<-168:kind=4
  if h<=3.45:kind=3
  newtrees.append((float(x),float(z),float(h),float(r),kind))
  dark(x+1.04,z+.48,5.48*r,4.76*r,.38);dark(x,z,2.44*r,1.92*r,.51)
  loc.append([x,z,r])
 for s in [-1,1]:
  for x in [27.61,34.36]:
   for z in [-32.5,-17.2,5.3,18.21,31.12,44.03,56.94]:
    if x<30 and z<0:continue
    tree(s*x+.33+random.uniform(-.16,.16),z,random.uniform(8.12,10.04),random.uniform(1.87,2.61),True)
  for z in [121.7,132,141]:tree(9.12*s,z,random.uniform(9.94,11.57),2.16,True)
  for j in range(8):
   tree(s*(12.97+3.54*j),-51+random.random(),random.uniform(4.28,6.19),2.72)
  for j in range(14):
   tree(s*(44.56+j*6.5),80.92+random.random(),random.uniform(4.53,6.91),3.51)
  for j in range(6):
   tree(s*(46+6.67*j),94+random.random(),random.uniform(5.3,7.43),2.87)
 def skip(x,z):
  if x>154 or -40<x<40 and z>-63:return True
  if -130<x<-23 and -288<z<-63:return True
  if -18<x<44 and -144<z<-95:return True
  if -43<x<42 and -85<z<-51:return True
  if 48<x<151 and -79<z<-61:return True
  if 56<x<150 and (55<z<78 or -31<z<-12 or 10<z<31):return True
  if 45<x<153 and min(abs(z+t) for t in [184,229,275])<10.5:return True
  if -130<x<-51 and (-39<z<21 or 42<z<77):return True
  if 83<x<149 and -150<z<-111:return True
  if -25<x<33 and -285<z<-155:return True
  return False
 for ix in range(5,658,9):
  for iz in range(9,884,9):
   x=ix/2-162+random.uniform(-1.19,1.19);z=iz/2-304+random.uniform(-1.22,1.22)
   b,g,r=orig[iz-2:iz+3,ix-2:ix+3].reshape(-1,3).mean(0)
   if g<r*1.09 or g<b*1.13 or g>121 or skip(x,z) or g<26 or x<-144:continue
   if any((x-a)**2+(z-b)**2<(rad+.9)**2 for a,b,rad in loc):continue
   R=random.uniform(2.17,3.98);tree(x,z,R+random.uniform(2.7,5.1),R)
 for i in range(47):
  for x in [255,317,-172,-241,-269,-382]:
   tree(x+random.uniform(-2.9,2.9),-323+i*9.78,random.uniform(5.15,10.26),4.55)
 for z in np.arange(-288,89,5.83):tree(166.21+random.uniform(-.51,.55),z+random.uniform(-.38,.39),random.uniform(6.84,9.19),random.uniform(3.06,4.01))
 for z in np.arange(-284,93,6.73):tree(193.31+random.uniform(-.23,.45),z,random.uniform(6.2,8.23),random.uniform(1.28,2.21),True)
 for z in np.arange(-284,90,4.72):tree(154.75+random.random(),z,random.uniform(1.41,2.37),random.uniform(1.28,2.04))
 for x in np.arange(-43,42,3.02):
  tree(x,-81.82+random.uniform(-1.1,1.1),random.uniform(3.25,6.95),random.uniform(2.24,3.72))
 for x in np.arange(-43,42,4.18):tree(x,-97.31+random.uniform(-1.41,1.34),random.uniform(4.61,8.42),random.uniform(2.23,4.31))
 for x in [-22,42]:
  for z in np.arange(-148,-104,4.98):tree(x+random.uniform(-1.42,.21),z,random.uniform(5.76,8.09),random.uniform(2.33,3.1))
 for x in np.arange(-126,157,4.15):tree(x,-291.7+random.uniform(-.48,1.68),random.uniform(4.8,7.39),random.uniform(2.26,3.17))
 for x in [-247,-264,-355,-378,-402,-424]:
  for z in np.arange(-426,116,10.76):
   tree(x+random.uniform(-8,8),z,random.uniform(6.7,12.67),random.uniform(3.2,6.74))
 for bank in range(2):
  for i in range(8):
   z=87.4-i*47.41+(13.2 if bank==1 else 0)
   for j in range(11):
    tree(221+bank*69.48+random.uniform(-23,23),z+random.uniform(-32,-12),random.uniform(4.32,9.58),random.uniform(2.04,4.34))
 for z in [-464,-453,191,258]:
  for i in range(52):
   tree(-185+7.28*i+random.uniform(-2.43,2.8),z+random.uniform(-3.4,4.1),random.uniform(6.11,12.7),random.uniform(4.07,6.21))
 for i in range(147):
  x=198+random.random()*124;z=142+random.random()*144
  if 211<x<268 and 151<z<265:continue
  tree(x,z,random.uniform(3.08,7.91),random.uniform(1.5,3.94))
 for j in range(88):
  x=random.uniform(-114,144);tree(x,random.choice([-339,-408])+random.uniform(-4,5),random.uniform(4.49,8.62),random.uniform(2.07,4.33))
 for i in range(74):tree(-142.6+random.random(),-286+i*5.28,random.uniform(4.47,6.37),2.58)
 # shade, ground scatter, perimeter continuity
 for z in [-276,-245,-145,-104]:
  for x in [-120,-114]:dark(x,z,17,17)
 for z in np.arange(-258,-125,5.5):dark(-120,z,22,18,.43)
 for s in [1,-1]:
  for j in range(7):
   x=.32+s*9.38;z=119.61+j*3.57
   dark(x,z,7,7,.37)
 for i in range(3):im[:,:,i]=np.uint8(im[:,:,i]*np.maximum(.34,adj))
 cv2.imwrite('work/tex/terrain.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,94])
 print(len(loc),'trees')
def build():
 gate();hall();west();teaching();residence();field();base();surroundings();plants()
 from ground import build as groundLayers
 from wetland import plants as riverbank
 from finish import natural,details
 newtrees[:]=[a for a in newtrees if not (43.4<a[0]<67.85 and -145<a[1]<-119) and not (-15<a[0]<46 and -135<a[1]<-99) and not (-42<a[0]<42 and -43<a[1]<.3)]
 natural()
 groundLayers(newtrees);riverbank(newtrees)
 from wetland import bridge,Point,LineString
 from ground import deck_detail
 deck_detail()
 cleared=bridge.buffer(4.05).union(LineString([(11.66,-94),(11.66,-90),(58,-90),(62.2,-129)]).buffer(3.23))
 newtrees[:]=[a for a in newtrees if not cleared.contains(Point(a[0],a[1]))]
 details(newtrees)
 newtrees[:]=[a for a in newtrees if not (-47.51<a[0]<-37.74 and -25.91<a[1]<15.2 or 90<a[0]<109 and -3.9<a[1]<8.36 or 74<a[0]<89 and -48<a[1]<-36)]
 from montage import study
 study(newtrees)
 from roofs import remap; remap()
 from bake import bake; bake()
 from foliage import generate;generate(newtrees)
 from vehicles import traffic;traffic()
 export('慈中漫游/慈溪中学.glb')
if __name__=='__main__':build()
