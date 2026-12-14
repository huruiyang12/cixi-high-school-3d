"""Materials and geometry traced from the supplied classroom, 3.1s portrait clip and the 2023 photo montage."""
from room_maps import Image,ImageDraw,store,mark,put,np,cv2,base,pi,cos,sin
from mesh import part,quad,beam,box,face,rod,plane
from math import sqrt
from random import Random
def ink_from_photo():
 if not (base.parent/'r4/new/class.jpg').exists() and (base/'RearInk.png').exists() and (base/'Climb.png').exists():return
 photo=cv2.imread('work/r4/new/class.jpg').astype('f')[:,:,::-1]
 glyph=photo[1934:2120,666:1908]
 red=glyph[:,:,0]-glyph[:,:,1]
 mask=np.uint8(np.clip((red-30)*6,0,255))
 mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
 im=Image.new('RGBA',(mask.shape[1],mask.shape[0]),(151,22,25,0));im.putalpha(Image.fromarray(mask));im.save(base/'RearInk.png')
 v=photo[2038:2550,219:499]
 m=np.float32([[16,0],[278,0],[236,498],[0,498]])
 im=cv2.warpPerspective(v,cv2.getPerspectiveTransform(m,np.float32([[0,0],[270,0],[270,510],[0,510]])),(270,510),borderMode=cv2.BORDER_REPLICATE)
 mask=np.uint8(np.clip((103-im.mean(2))*3,0,255))
 mask[:177,:51]=0; mask[:,259:]=0
 im=Image.new('RGBA',(270,510),(32,36,43,0));im.putalpha(Image.fromarray(mask));im.save(base/'Climb.png')
def equipment():
 rng=Random(123)
 t=cv2.imread('work/r4/ref/t42.jpg')
 t=cv2.GaussianBlur(cv2.resize(t[:,:,::-1],(1408,688)),(11,11),2.74)
 store('DoorGlass',np.array(t[:,::-1,:])*.287+np.array([7,12,16]))

 # Noticeboard papers are redrawn so the photo's individual names and scores do not appear.
 im=Image.new('RGB',(468,355),'#fbea88');d=ImageDraw.Draw(im)
 for i,c in enumerate(['#9a2720','#ce3a21','#ec5b35','#fae6aa','#d86a33']):d.rectangle((4+7*i,4+7*i,463-7*i,350-7*i),outline=c,width=7)
 for sx in (1,-1):
  for sy in (1,-1):
   for k in range(8):
    x=234+sx*(199-1.35*k);y=177+sy*(141-1.88*k);d.ellipse((x-11,y-12,x+11,y+12),outline='#a0321d',width=2)
 put(d,234,79,'奖　状',58,'#9c2425','k')
 for j in range(3):
  for i in range(22 if j!=2 else 14):
   x=79+i*14;y=148+32*j
   if rng.random()<.89:d.rectangle((x,y,x+9,y+rng.randrange(4,12)),fill='#aa6939')
 d.ellipse((321,229,392,300),outline='#af3522',width=4)
 put(d,357,265,'★',26,'#c2261e');store('Certificate',im)
 for k,title in enumerate(['值日安排','课程表','班级公约','阅读计划']):
  im=Image.new('RGB',(296,420),['#f2f7fc','#e0edd7','#f8f4f5','#f2ceb9'][k]);d=ImageDraw.Draw(im)
  put(d,148,33,title,19,'#33455c')
  for i in range(15):
   y=68+i*21;d.line((18,y,278,y),fill='#8a9aa9',width=1)
   if i!=14:
    for j in range(6):
     x=20+43*j;d.line((x,y,x,y+21),fill='#b1ada0')
     for c in range(rng.randrange(1,5)):d.rectangle((x+4+c*7,y+7,x+8+c*7,y+rng.randrange(10,15)),fill='#8c96a2')
  store('Roster'+str(k),im)
 for k,title in enumerate(['中小学生守则','社会主义核心价值观','志存高远','向上吧　青年']):
  im=Image.new('RGB',(395,650),['#f1d6dc','#f9eeee','#f7f7f1','#f5f4ef'][k]);d=ImageDraw.Draw(im)
  put(d,197,88,title,38 if k!=1 else 33,'#9d2027','k')
  if k==1:
   for i,t in enumerate(['富强　民主　文明　和谐','自由　平等　公正　法治','爱国　敬业　诚信　友善']):
    for j,a in enumerate(t.replace('　','')):put(d,269-i*78,151+j*47+(j//2)*12,a,37,'#982232','serif')
   mark(im,161,554,70)
  elif k==0:
   for j,c in enumerate(['爱党爱国爱人民','好学多问肯钻研','勤劳笃行乐奉献','明礼守法讲美德','孝亲尊师善待人','诚实守信有担当','自强自律健身心','珍爱生命保安全','勤俭节约护家园']):
    put(d,198,152+j*51,c,27,'#363f45','serif')
  elif k==3:
   put(d,198,189,'不忘初心　方得始终',27,'#2f353d','k')
   d.rectangle((52,304,343,483),outline='#22272b',width=4)
   put(d,197,354,'距 高 考',30,'#292f34');put(d,197,425,'倒计时',42,'#22272b')
  else:
   put(d,198,151,'THE AMBITIOUS',25,'#4e464a')
   d.polygon([(69,377),(170,395),(205,383),(309,292),(243,400),(179,431)],fill='#20232a')
  store('Rules'+str(k),im)
 # Geography classroom charts. Relief shown without political boundaries.
 raw=np.array(Image.open('work/r4/ref/earth.jpg').convert('RGB'))
 for j,title in enumerate(['世界地形','亚洲地形']):
  a=raw[80:930,:] if not j else raw[55:573,1210:1986]
  scene=Image.fromarray(np.uint8(a*.72+[52,60,66])).resize((844,588))
  for x in range(0,844,70):ImageDraw.Draw(scene).line((x,0,x,588),fill='#b3bdbc')
  for y in range(0,588,59):ImageDraw.Draw(scene).line((0,y,844,y),fill='#b3bdbc')
  im=Image.new('RGB',(884,686),'#eee9d6');im.paste(scene,(20,78));put(ImageDraw.Draw(im),442,36,title,43,'#2f3843','serif')
  store('Atlas'+str(j),im)
 # Reverse view of a real place name strip in the photo montage at 02:03
 im=Image.new('RGB',(1392,302),'#eeecea');d=ImageDraw.Draw(im);mark(im,584,16,214)
 for x,zh,en in [(284,'文蔚路校区','WEN WEI LU XIAO QU'),(1108,'明　天','MING TIAN')]:
  d.rectangle((x-284,141,x+284,266),fill='#534d52')
  put(d,x,73,zh,71,'#3a343a','serif');put(d,x,203,en,39,'#fffffd','serif')
 put(d,695,263,'2016-至今',41,'#494241');put(d,544,77,'直',39,'#3e3335','serif');put(d,849,77,'达',39,'#3e3335','serif');store('CampusTime',im)
 im=Image.new('RGB',(936,157),'#a12924');mark(im,74,18,116)
 put(ImageDraw.Draw(im),544,77,'浙江省慈溪中学',86,'#fcf2e3','k');store('DoorRed',im)
 for i,txt in enumerate('顽强拼搏超越自我'):
  im=Image.new('RGB',(342,408),'#47b3d1');d=ImageDraw.Draw(im);d.rectangle((33,30,309,377),fill='#f1eee2')
  put(d,171,212,txt,243,'#b52424');store('FieldText%d'%i,im)
 im=Image.new('RGB',(1012,168),'#dbd8ce');d=ImageDraw.Draw(im)
 put(d,506,85,'国 旗 广 场',106,'#906934','k');store('FlagSquare',im)
def classroom_back():
 rng=Random(69)
 part('CorkBoard')
 box(0,1.016,5.853,5.993,1.789,.116,'Silver')
 box(0,1.061,5.783,5.91,1.69,.057,'Cork',1.14)
 face(-.03,2.816,5.937,5.42,.791,'RearInk',1.,-1)
 for i in range(5):
  x=-2.686+i*.478
  face(x,2.326,5.738,.463,.382,'Certificate',1,-1)
  for sg in [-1,1]:beam((x+sg*.163,2.686,5.73),(x+sg*.163,2.686,5.717),.011,'#931e1d',5)
 for j,(x,y,k,w) in enumerate([(2.71,2.449,0,.46),(2.43,2.21,2,.513),(1.98,2.228,0,.45),(1.723,1.68,2,.494),(1.83,2.268,0,.36),(1.303,1.92,2,.521),(1.396,1.383,3,.361),(2.83,1.418,0,.294),(-.247,2.46,0,.282),(-.192,2.049,1,.477),(-.036,1.48,2,.304),(-1.11,1.96,2,.338),(-1.86,2.01,1,.216),(-2.723,1.91,0,.324),(-2.81,1.33,0,.311)]):
  h=w*(.82 if j in [5,9,12] else 1.31);z=5.736-.002*j
  face(x,y-h/2,z,w,h,'Roster'+str(k),1.,-1)
  beam((x,y+h/2-.036,z),(x,y+h/2-.036,z-.021),.014,rng.choice(['#902d45','#d79932','#293656']))
 for j in range(104):
  x=rng.uniform(-2.79,2.74);y=rng.uniform(1.215,2.31)
  if x>1.15 or x<-.51 and y>1.79:continue
  beam((x,y,5.756),(x,y,5.73),.0065,rng.choice(['#902d45','#d79932','#293656']),4)
 face(3.645,1.061,5.927,1.016,1.94,'Climb',1,-1)
 for x,k in [(-3.395,1),(-4.182,0),(4.52,2)]:face(x,1.222,5.933,.758,1.549,'Rules'+str(k),1,-1)
 for j in [-1,1]:
  x=j*1.932
  box(x,0,5.542,2.019,1.025,.648,'Beech')
  for k in range(4):
   for row in range(2):
    xx=x-.748+.499*k;yy=.041+row*.485
    box(xx,yy,5.205,.484,.469,.049,'Beech',1.062)
    box(xx+.115,yy+.264,5.177,.021,.106,.011,'Walnut')
  box(x,1.015,5.544,2.071,.033,.715,'Beech')
 for i in range(3):
  x=1.88+i*.14
  rod(x,5.387,1.05,.18,.041,'#e7e5d7' if i else '#86a0b2',9)
  rod(x,5.387,1.22,.058,.019,'#ededf2',6)
  box(x+.02,1.28,5.387,.068,.015,.024,'#d8dad8')
 for i in range(4):box(4.179+i*.167,1.105,5.899,.16,.159,.066,'#e4e2d7')
 for i in range(2):
  x=(2*i-1)*3.998
  face(x,1.353,-5.81,2.061,1.495,'Atlas'+str(i))
  for y in [1.321,2.856]:box(x,y,-5.805,2.09,.039,.037,'Silver')
  box(x+.477,3.13,-5.82,.235,.401,.22,'#202428')
def ceiling(cap,torus):
 part('SuspendedLighting')
 plane(0,0,10.53,12.2,3.729,'#f3eedf')
 for k in [-1,0,1]:
  x=3.415*k
  for j in [-1,0,1]:
   z=j*3.293
   for sg in (-1,1):
    u=z+.53*sg
    rod(x,u,3.149,.561,.009,'#a6a69d',6)
    box(x,3.661,u,.117,.065,.088,'#c9c6be')
    rod(x+.127,u,3.686,.048,.049,'#cfcbc0',9)
    beam((x,u*0+3.686,u),(x+.127,3.672,u),.004,'#737066',4)
   box(x,3.129,z,.399,.051,1.47,'Silver',1.11)
   plane(x,z,.367,1.433,3.122,'#fffcf3')
 for x in [-1.736,1.736]:
  for j in [-1,0,1]:
   z=j*3.692+.193
   rod(x,z,3.034,.68,.017,'#847052',9)
   for y,h,rad,col in [(3.573,.155,.084,'#d4ccb5'),(2.972,.145,.065,'#c7b994'),(2.919,.09,.173,'#cfc6b2'),(2.896,.036,.155,'#f6edd8'),(2.881,.046,.11,'#5e503a')]:
    rod(x,z,y,h,rad,col,18);cap(x,y,z,rad,col)
   cap(x,2.878,z,.093,'#d0a02f',24)
   torus(x,2.889,z,.153,.006,'#9a896d')
   for blade in range(3):
    a=blade*2.094395+j*.571+x*.91
    def pt(u,v):return x+u*cos(a)-v*sin(a),2.958+v*.23,z+v*cos(a)+u*sin(a)
    for v,V,col in [(-.069,-.049,'#a89977'),(-.049,.051,'#ede1c9'),(.051,.069,'#d1c7a1')]:
     quad(pt(.13,v),pt(.841,v),pt(.841,V),pt(.13,V),col)
    for u in [.196,.239]:
     X,Y,Z=pt(u,0);cap(X,Y-.0014,Z,.008,'#6c6560',6)
 for x in [-.733,.731]:
  for z in [-1.653,1.652]:
   box(x,3.033,z,.066,.078,1.41,'#cbc6b7')
   box(x,3.022,z,.057,.016,1.398,'#f0ebdb')
   for sg in [-1,1]:
    beam((x,3.103,z+sg*.603),(x,3.725,z+sg*.772),.0035,'#57514c',4)
   box(x,3.111,z,.07,.049,.143,'#b1a190')
 for j in [-1,1]:
  for n in range(25):
   def point(k):
    t=k/25
    return (-1.733+t*3.466,3.702-.081*4*t*(1-t),j*3.692+.193)
   beam(point(n),point(n+1),.0034,'#918880',4)
if __name__=='__main__':ink_from_photo();equipment()
