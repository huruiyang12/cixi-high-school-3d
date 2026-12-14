"""Detail set for the accessible walking routes. Slab and step elevations in metres."""
from mesh import *
from textures import save,tex,cv2
from wetland import add,rim,surface,deck
from shapely.geometry import box as rect
from shapely.ops import unary_union
import mesh
rng=np.random.default_rng(7168)
R=random.Random(921)
rand=R.uniform
def detailmaps():
 def noise(n,l):
  b=rng.normal(size=(l,l)).astype('f')
  # wrap a periodic grid to avoid contour lines at material seams
  return cv2.resize(np.pad(b,2,'wrap'),(n+4*(n//l),n+4*(n//l)),interpolation=cv2.INTER_CUBIC)[2*(n//l):2*(n//l)+n,2*(n//l):2*(n//l)+n]
 def granite(n,name,color,rows,cols,step=0):
  h=n//rows;w=n//cols
  field=7*noise(n,16)+3.8*noise(n,4)+2.2*noise(n,128)+rng.normal(0,6.47,(n,n)).astype('f')
  v,u=np.indices((n,n),dtype='i')
  xx=(u+((v//h)%2)*int(step*w))%n
  jitter=rng.normal(0,6.9,(rows,cols));tints=rng.normal(0,3.3,(rows,cols))
  d=np.minimum(np.minimum(xx%w,w-xx%w),np.minimum(v%h,h-v%h)).astype('f')
  d+=noise(n,128)*.29+rng.normal(0,.236,(n,n))
  a=field+jitter[v//h,xx//w]-np.exp(-np.maximum(0,d)*.177)*11
  scuff=noise(n,64)
  a+=np.clip(scuff-1.11,0,1)*11
  a+=np.where((v%h<h/2)^(xx%w<w/2),1.,-1.)*np.exp(-((d-2.4)/.94)**2)*7
  pepper=rng.uniform(size=(n,n));a[pepper>.993]-=43;a[pepper<.006]+=27
  m=a[:,:,None]+np.float32(color)+tints[v//h,xx//w][:,:,None]*np.float32([.6,.0,-.9])
  m*=np.clip(.51+.29*d,.53,1)[:,:,None]
  save(name,m,94)
 granite(2048,'Gway',[144,151,156],16,8,.50)
 granite(2048,'Gcourt',[155,163,170],16,16)
 granite(1024,'Bborder',[89,92,92],16,8)
 granite(1024,'Retaining',[92,97,144],8,4,.5)
 granite(1024,'Mosaic',[80,86,92],32,32,.5)
 # Timber bands and fitting heads in a nonrepeating sample
 n=1536;Y,X=np.indices((n,n),dtype='f')
 a=cv2.resize(rng.normal(0,7,(96,1365)),(n,n))
 a+=cv2.resize(rng.normal(0,8,(22,116)),(n,n))
 a+=rng.normal(0,5,(n,n));a+=np.sin(X*.96+6*noise(n,16))*2.5
 a+=rng.normal(0,8,16)[(X//96).astype('i')]
 m=np.float32([90,128,163])+a[:,:,None];m[X%96<3]*=.48;m[(X%96>3)&(X%96<=5)]+=13;m[Y%768<3]*=.61
 for i in range(16):
  for u in [i*96+15,i*96+82]:
   for v in range(15,n,384):cv2.circle(m,(u,v),3,(68,74,87),-1)
 save('DeckOak',m,94)
 save('SeatOak',m[:355,5:91]*[.81,.78,.86],94)
 # Reproduce wet fine aggregate and granite speckles from a pavement crop
 a=tex('155_005',[[411,713],[1037,698],[1148,862],[240,880]],768,512)
 cv2.imwrite('work/r3/paving_crop.jpg',a)
 a=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('f')
 a-=cv2.GaussianBlur(a,(0,0),5.5)
 grit=(noise(1024,256)*8+noise(1024,16)*4+cv2.resize(a,(1024,1024))*.62+rng.normal(0,8,(1024,1024)))[:,:,None]
 save('PathGrit',np.array([71,66,76])+grit,93)
 save('TreePit',np.float32([39,51,60])+(noise(512,128)*13+noise(512,16)*5+rng.normal(0,13,(512,512)))[:,:,None],94)
 # Grating tile
 a=np.zeros((256,512,3))+[87,89,89]
 for i in range(17):
  for j in [0,1]:cv2.rectangle(a,(10+i*29,11+124*j),(25+i*29,111+124*j),(28,27,24),-1)
 a+=rng.normal(0,6,(256,512,1));save('Grates',a)
 tile.update({'Gway':5.76,'Gcourt':9.6,'Bborder':3.6,'Retaining':3.2,'Mosaic':3.2,'DeckOak':2.74,'PathGrit':4.,'TreePit':1.3})
def seat(x,z,side=1,y=.054):
 # timber seat, tilted back, metal frame and anchor plates
 for k in [-1,1]:
  Z=z+k*.803
  for u in [-1,1]:
   xx=x+u*.204
   box(xx,y,Z,.119,.025,.12,'#343137')
   box(xx,y+.025,Z,.052,.357,.059,'#393539')
   for dx in [-.044,.044]:rod(xx+dx,Z,y+.026,.009,.008,'#a7a39f',5)
  box(x,y+.347,Z,.59,.072,.066,'#353537')
  beam((x+.21*side,y+.316,Z),(x+.327*side,y+.917,Z),.042,'#353234',5)
  beam((x-.19*side,y+.402,Z),(x-.18*side,y+.61,Z),.02,'#302f35')
  beam((x-.18*side,y+.615,Z),(x+.249*side,y+.612,Z),.024,'#302f35')
 for j in range(6):
  a=x+side*(j-2.5)*.088
  box(a,y+.406,z,.079,.044,2.02,'SeatOak',.94+rand(-.052,.075))
  for dz in [.801,-.801]:rod(a,z+dz,y+.451,.005,.009,'#8a7971',5)
 for i in range(3):
  a=x+side*(.224+.022*i)
  box(a,y+.545+i*.117,z,.047,.103,2.021,'SeatOak',.93+rand(-.08,.08))
  for dz in [.801,-.801]:beam((a-.026,y+.597+i*.117,z+dz),(a+.026,y+.597+i*.117,z+dz),.009,'#6c5446',5)
 plane(x,z,1.64,3.17,y+.006,'shade')
def light(x,z,H=3.77,y=.067):
 m='#374045'
 box(x,y,z,.34,.12,.34,'Bborder')
 rod(x,z,y+.121,.40,.114,m,9)
 rod(x,z,y+.47,H-.48,.058,m,9)
 for d in [0,.10,.49,H-.28,H-.05]:rod(x,z,y+d,.046,.11,m,9)
 a=y+H
 box(x,a,z,.324,.385,.324,'#dddacc')
 for u in [-1,1]:
  for v in [-1,1]:box(x+u*.16,a,z+v*.16,.022,.39,.021,m)
 box(x,a-.018,z,.472,.072,.471,m)
 hip(x,z,.56,.56,a+.439,.246,.056,'slate',.63)
 rod(x,z,a+.66,.108,.045,m)
def planter(x,z,w,d,y,trees):
 box(x,y,z,w,.39,d,'Retaining')
 box(x,y+.39,z,w+.13,.071,d+.13,'#494343')
 plane(x,z,w-.37,d-.37,y+.468,'TreePit')
 trees.append((x,z,rand(7.4,9.21),2.9,0))
 for a in [-1,1]:
  for b in [-1,1]:
   trees.append((x+a*(w*.29),z+b*(d*.29),rand(1.33,1.67),.82,3))
 for k in range(11):
  a=pi*2*k/11;add('Rush00',x+w*.31*cos(a),y+.47,z+d*.29*sin(a),a,(.47,.44,.47))
def gutter(x,z,length,along=True,y=.07):
 n=max(1,round(length/.61))
 if along:plane(x,z,.295,length,y,'Grates',.91,[(0,0),(0,1),(n,1),(n,0)])
 else:plane(x,z,length,.293,y,'Grates',1.,[(0,0),(n,0),(n,1),(0,1)])
def manhole(x,z,r,y=.07):
 for j in range(28):
  a=j*pi/14;b=a+pi/14
  def p(t,l):return (x+cos(t)*l,y,z+sin(t)*l)
  quad(p(a,r),p(b,r),p(b,r-.047),p(a,r-.047),'#474848')
  quad(p(a,r-.047),p(b,r-.047),p(a,0),p(a,0),'#5c5c5c')
  beam(p(a,r-.064),p(b,r-.064),.008,'#323535',4)
 for i in [-2,-1,0,1,2]:box(x+i*.064,y+.003,z,.015,.006,2*(r-.13)-abs(i)*.055,'#4b4949')
def front(trees):
 part('31 南门 · 花岗岩与边石')
 # Roadside arrival and the inside of the stepped gate.
 plane(0,129.06,15.41,28.2,.102,'Gway',.91)
 for s in [-1,1]:
  plane(s*7.68,129.06,.285,28.24,.109,'Bborder')
  plane(s*10.13,129.06,4.48,23.76,.089,'Mosaic',1.10)
  for z in [121.7,132.08,141.03]:
   x=s*9.12
   plane(x,z,2.74,2.41,.125,'TreePit')
   for j in range(28):
    add('Turf0',x+rand(-1.13,1.12),.13,z+rand(-1.15,1.16),rand(-3.1,3.1),(.41,.48,.41))
  for z in [129.41,137.44]:
   light(s*11.61,z,3.26)
 for z in [118.47,126.78,137.54]:plane(0,z,15.53,.26,.117,'Bborder')
 plane(.21,99.89,77.9,21.04,.048,'Gcourt',1.11)
 for s in [-1,1]:
  plane(.21+s*8.46,99.88,2.12,20.97,.064,'Retaining')
  gutter(s*28.4,99.6,12.62,y=.071)
  # Chamfered bridge abutments
  for z,dh in [(65.51,.059),(90.99,.176)]:
   for j in range(3):
    zz=z-.77+j*.51;hh=(dh+.05+(.04*j if z<68 else -.04*j))
    box(s*33.48+.22,.038,zz,10.33,hh,.506,'Gway',1.01)
  plane(s*33.48+.22,78.13,9.96,25.82,.243,'Gway')
  for dx in [-4.65,4.65]:
   plane(s*33.48+.22+dx,78.13,.225,25.81,.255,'Bborder')
   for j in range(7):
    xx=s*33.48+.22+dx;zz=66.08+3.86*j
    box(xx,.234,zz,.209,.77,.213,'Gcourt')
    box(xx,.995,zz,.255,.065,.247,'#999591')
   box(s*33.48+.22+dx,.725,78.10,.091,.093,24.6,'#9f9e98')
def avenue(trees):
 part('32 草坪 · 街具与排水')
 for s in [-1,1]:
  for x in [26.99,39.66]:
   plane(.26+x*s,32.18,.308,65.14,.073,'Bborder')
  for j in range(5):
   z=5.3+12.91*j
   for cx in [s*27.59+.28,s*34.24+.29]:
    # Longer planting cuts like the ones visible from the approach
    ln=6.47 if abs(cx)>31 else 5.79
    box(cx,.054,z,2.28,.056,ln,'sod',.87)
    for u in [-1,1]:
     box(cx+1.189*u,.057,z,.118,.083,ln+.12,'Bborder',1.31)
     box(cx,.057,z+u*ln*.5,2.34,.081,.108,'Bborder',1.18)
    for k in range(35):add('Turf0',cx+rand(-.93,.93),.107,z+rand(-ln*.41,ln*.41),rand(-3.11,3.11),(.43,.46,.43))
   plane(.26+s*33.5,z+4.92,12.45,.166,.065,'Bborder',1.28)
   gutter(.26+38.88*s,z+5.48,.73,y=.067)
   rod(37.62*s,z,.055,.72,.034,'#62676a')
   box(37.62*s,.78,z,.16,.18,.16,'#c1c1ba')
  for z in [9.45,28,49,57.7,-22]:
   seat(s*31.74,z,s,.067)
   seat(s*32.453,z,-s,.067)
   for dz in [-.803,.803]:beam((s*31.98,.937,z+dz),(s*32.214,.937,z+dz),.036,'#383634',6)
  for z in [-39.4,-9.3,11,27,49,68]:
   if s>0 or z!=-9.3:light(s*38.41,z)
  for z in [1.1,25.53,47.3,62.39]:manhole(s*37.12,z,.293,.062)
  for x,z in [(26.38,40.43),(35.7,-23.45)]:
   a=x*s;rod(a,z,.064,.57,.113,'#953334',9)
   for h in [.091,.483,.571]:rod(a,z,h,.059,.134,'#922e28',8)
   beam((a-.22,.398,z),(a+.22,.398,z),.078,'#a34239',8)
  for j in range(70):
   trees.append((s*40.12+rand(-.22,.45),-37+j*1.455,rand(.88,1.45),rand(.89,1.31),3))
  for j in range(186):
   z=-43+j*.63
   xx=s*40.51+rand(-.42,.31);ang=rand(-3.1,3.1)
   if s>0 or not -25.6<z<14.6:add('Rush01',xx,.07,z,ang,(.68,.47,.68))
  for j in range(345):
   add('Turf1',s*(26.28-rand(.0,.46)),.022,rand(.62,63.02),rand(0,6.29),(.52,.43,.52))
  for z in [-31.61,-16.74]:
   x=s*33.93+.28
   box(x,.083,z,2.32,.038,9.92,'sod',.89)
   for sx in [-1,1]:
    box(x+sx*1.18,.074,z,.096,.07,10.02,'Bborder',1.20)
    box(x,.074,z+sx*4.99,2.42,.07,.095,'Bborder',1.25)
   for dz in [-2.73,2.73]:
    trees.append((x+rand(-.068,.068),z+dz,rand(7.01,8.1),rand(1.71,1.96),1))
 # One surveyed material, not superimposed red strips and coplanar squares.
 # The photograph supplies large-scale colour. Recreate grain, seams and shallow bevels at walking distance.
 plaza=cv2.imread('work/tex/grounds.jpg')[3118:3650,1470:2410].astype('f')
 # Do not double-project the 3D flag plinth, benches or saplings.
 for x in [0,798]:
  plaza[:,x:x+132]=cv2.resize(plaza[:,116:158] if x==0 else plaza[:,810:852],(132,532))
 # Strip the old aerial tree and lawn imprint from the paved gym approach.
 near=plaza[:,:237]
 stamp=((near[:,:,1]>near[:,:,2]*1.035)&(near[:,:,1]>near[:,:,0]*1.047)).astype('uint8')
 stamp=cv2.dilate(stamp,np.ones((7,7),np.uint8))
 near[:]=cv2.inpaint(np.uint8(near),stamp,6,cv2.INPAINT_TELEA)
 plaza[326:453,416:533]=plaza[91:218,416:533][::-1]
 P=cv2.resize(plaza,(3384,1915),interpolation=cv2.INTER_CUBIC)
 d=cv2.imread('work/tex/Gcourt.jpg').astype('f')
 d=cv2.resize(d,(420,420),interpolation=cv2.INTER_AREA)
 d=d-cv2.GaussianBlur(d,(0,0),7)
 # continuous stone aggregate across the surveyed tiled grid
 P=P*.962+np.float32([4.,7.,11.])+np.tile(d,(5,9,1))[:1915,:3384]*.83+rng.normal(0,4,(1915,3384,1))
 save('SquareNorth',P,92)
 plane(.28,-22.01,78.28,44.3,.077,'SquareNorth')
 gutter(.24,-.40,53.36,False,.112)
def landing(trees):
 part('33 荷塘东岸 · 木平台')
 surface(deck,.196,'DeckOak',2.74)
 rim(deck,.057,.139,'Retaining')
 # bench edge and the slightly raised approach
 for j in range(12):
  box(45.65,.16,-139.57+j*1.761,.12,.69,.135,'SeatOak')
 box(45.65,.74,-129.85,.198,.131,19.73,'SeatOak')
 plane(61.86,-123.36,13.37,61.62,.088,'Gway',.95)
 for s in [-1,1]:
  z=-130.51+7.64*s
  planter(55.28,z,3.26,3.57,.098,trees)
  seat(48.29,-130.31+s*7.79,1,.198)
  box(55.04,.08,-130.51+5.67*s,3.24,.09,.148,'Bborder')
  light(59.17,-131.11+s*6.37,3.61)
  for j in range(14):
   z0=-146+j*3.12
   if s>0 or abs(z0+131)>7:
    trees.append((62.42+6.6*s,z0,rand(.92,1.47),rand(1.12,1.52),3))
 gutter(57.02,-131.1,5.19,y=.103)
 plane(56.35,-131.06,1.43,5.24,.143,'Gway')
 for j in range(17):
  z=-149+3.06*j;plane(62.26,z,11.94,.149,.103,'Bborder',1.13)
 plane(17.25,-90.31,98.41,8.78,.089,'Gcourt',1.08)
 for s in [-1,1]:
  plane(17.25,-90.31+s*3.67,98.41,.27,.104,'PlumGranite')
 for j in range(9):
  box(11.66,.08,-94.2+(j+.5)*.324,2.32,.635-(j+1)*.068,.325,'Gway')
 for j in range(6):light(2.28+j*9.25,-86.77,3.84)
def cover():
 # Inset saplings and grass tufts use repeated glTF primitives.
 for k in range(3):
  part('Turf'+str(k))
  for j in range(11):
   a=rand(0,6.28);u=cos(a);v=sin(a)
   x=rand(-.16,.16);z=rand(-.16,.16)
   h=rand(.11,.26);w=rand(.012,.027)
   quad((x-u*w,0,z-v*w),(x+v*.087,h,z-u*.082),(x+u*w,0,z+v*w),(x-u*w,0,z-v*w),R.choice(['#536c32','#788449','#426232','#8e9452']),.94)
def build(trees):
 detailmaps();tile['PlumGranite']=4.8
 a=cv2.imread('work/tex/Gcourt.jpg')
 save('PlumGranite',a.astype('f')*[.825,.79,.94],91)
 front(trees);avenue(trees);landing(trees);cover()
 from inscriptions import stone,planters
 stone();planters(trees)
 for z in np.arange(-267,76,1.3):
  add('Turf2',173+rand(-.45,.12),.055,z,rand(.0,6.28),(1.43,.91,1.43))
 for z in range(-268,85,17):
  light(162.63,z,3.55)
  gutter(161.64,z,1.24,y=.069)
 for z in range(-274,75,5):
  add('Rush02',169.52+rand(-.25,1.11),.075,z+rand(.05,2.6),rand(.0,6.28),(1.63,.76,1.06))
def deck_detail():
 # Documented details at 0157, near t=0, and the pavilion at t=24. Preserve the lettering in the source.
 part('34 东岸与亭下 · 近景')
 from scipy.interpolate import PchipInterpolator
 from inscriptions import pond_words;pond_words()
 for j,(a,b,c,d) in enumerate([(192,41,325,76),(7,63,25,222),(475,63,490,222)]):
  k='Pavilion'+str(j)
  src=np.float32([[a,b],[c,b],[c,d],[a,d]])*(377/900)+[0,372]
  save(k,tex('157_024',src,270 if j==0 else 47,78 if j==0 else 286).astype(float)*1.58,95)
  if not j:quad((2.812,3.51,-113.18),(2.812,3.51,-114.49),(2.812,3.09,-114.49),(2.812,3.09,-113.18),k)
  else:
   z=-111.92 if j==1 else -115.76
   quad((2.826,3.23,z+.094),(2.826,3.23,z-.094),(2.826,1.79,z-.094),(2.826,1.79,z+.094),k)
 for z in [-112.08,-115.55]:
  for j in range(5):box(.65,1.122,z+(j-2)*.091,3.12,.049,.078,'#7f4f3c')
  for x in [-.54,1.86]:box(x,.694,z,.129,.439,.444,'#422824')
 # small pump and green hose as seen in the east-bank shot
 x,z=47.65,-126.72
 box(x,.264,z,.431,.326,.312,'#453d3a')
 box(x,.55,z,.362,.123,.291,'#a63332')
 beam((x+.189,.407,z),(x+.281,.407,z),.139,'#85827c',14)
 for a in [-1,1]:
  for b in [-1,1]:rod(x+.29*a,z+.24*b,.20,.52,.021,'#282520',5)
  for y in [.226,.717]:
   box(x+.29*a,y,z,.04,.04,.49,'#372e26');box(x,y,z+.24*a,.61,.04,.04,'#372e26')
 hose=np.array([[47.41,.56,-126.88],[48.28,.31,-127.84],[49.06,.239,-129.04],[49.86,.238,-128.62],[52.32,.24,-128.36],[55.91,.238,-129.41],[56.84,.178,-129.68],[57.25,.141,-129.65],[59.43,.135,-128.75],[61.32,.137,-126.66]])
 curve=PchipInterpolator(np.arange(len(hose)),hose);p=curve(np.linspace(0,len(hose)-1,77))
 for a,b in zip(p,p[1:]):beam(a,b,.041,'#389a64',7)
