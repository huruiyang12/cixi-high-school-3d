"""Readable materials for the three interiors. All artwork except the school mark is composed here."""
from inscriptions import kai,sans,logo
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,cv2,math,random
from math import cos,sin,pi
from functools import lru_cache
base=Path('work/tex')
@lru_cache(None)
def font(n,face='sans'):
 return ImageFont.truetype(dict(k=kai,serif='/System/Library/Fonts/Supplemental/Songti.ttc',sans=sans,mono='/System/Library/Fonts/Menlo.ttc')[face],n)
def put(d,x,y,text,size,col,face='sans',anchor='mm'):
 d.text((x,y),text,fill=col,font=font(size,face),anchor=anchor)
def store(name,im):
 if not isinstance(im,Image.Image):im=Image.fromarray(np.uint8(np.clip(im,0,255)))
 im.save(base/(name+'.jpg'),quality=94,subsampling=0)
def mark(im,j,k,w):
 icon=logo().resize((w,w),Image.Resampling.LANCZOS)
 mask=Image.new('L',icon.size);ImageDraw.Draw(mask).ellipse((0,0,w-1,w-1),255);im.paste(icon,(j,k),mask)
def cloth():
 rng=np.random.default_rng(401);N=1024
 x,y=np.meshgrid(np.linspace(0,1,N),np.linspace(0,1,N))
 def noise(a,b):return cv2.resize(rng.normal(size=(a,b)).astype('f'),(N,N),interpolation=cv2.INTER_CUBIC)
 for nm,col in [('Beech',[198,149,91]),('Sapele',[100,44,26]),('Acoustic',[205,147,89]),('Walnut',[127,79,45])]:
  grain=4.25*noise(13,183)+2.2*noise(70,610)+2.7*noise(700,950)+5.3*noise(3,23)
  grain+=np.sin(282*x+5*noise(4,15)+1.7*noise(7,26))*2.9
  store(nm,np.array(col)+grain[:,:,None])
 for nm,col in [('CurtainRed',[112,12,27]),('Emerald',[14,49,40]),('Rose',[198,167,116])]:
  t=x+.006*noise(3,13)*np.sin(pi*x)
  vals=.82+.20*np.cos(t*16*pi)+.10*np.cos(t*32*pi+.8)+.03*np.cos(96*pi*t)+.018*noise(128,512)
  store(nm,np.array(col)*vals[:,:,None])
 for name,col in [('Porcelain',[207,202,184]),('LectureFloor',[173,170,159]),('Fabric',[184,23,30]),('Velvet',[23,33,41]),('Cork',[170,125,79]),('Paint',[241,238,224]),('Silver',[151,158,170])]:
  val=np.array(col)+3.1*noise(900,900)[:,:,None]+(2.8 if name!='Fabric' else 4.1)*noise(21,21)[:,:,None]+noise(4,4)[:,:,None]*3.81
  if name in ('Porcelain','LectureFloor'):
   val[np.logical_or((x*8)%1<.011,(y*8)%1<.011)]*=.72
  if name=='Fabric':val+=(np.sin(2012*x)+np.cos(2012*y))[:,:,None]*3.5
  store(name,val)
 a=np.array([67,53,57])+noise(640,750)[:,:,None]*2+noise(23,219)[:,:,None]*3+noise(24,4)[:,:,None]*2
 a+=(y*0.5-.3)[:,:,None]*28
 a[(x*27)%1<.026]*=.68
 a[(x*27)%1>.959]*=1.23
 a[(y*3+np.floor(x*27)*.737)%1<.006]*=.74
 store('StageBoards',a)
 # Stage slide based on the palette, lettering and lower ribbons of the 2022 event.
 W,H=2280,1216;X,Y=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H))
 a=np.array([245,244,235])+np.array([-41,-12,13])*(1.-Y[:,:,None])*(.57+.35*np.cos(8*X[:,:,None]))
 for j in range(10):
  top=.80+.113*np.sin(X*5.73-.26+j*.212)+.029*j
  colors=[[247,193,132],[242,114,67],[250,177,67],[233,68,36],[189,31,29],[201,30,25],[237,88,36],[169,22,28],[230,46,27],[244,134,42]]
  a[Y>=top]=np.array(colors[j])
 a+=(np.sin(4.6*X+7*Y)*5+np.cos(7.5*X+5*Y)*4)[:,:,None]
 im=Image.fromarray(np.uint8(np.clip(a,0,255)));d=ImageDraw.Draw(im)
 mark(im,92,75,124);put(d,258,135,'慈溪中学2022届毕业典礼',58,'#872033','sans','lm')
 put(d,W/2,448,'青春不负   未来可期',166,'#233559','k')
 put(d,W/2,627,'慈 溪 中 学  2 0 2 2  届 毕 业 典 礼',50,'#902124','sans')
 put(d,W/2,736,'二〇二二年六月二十四日',38,'#794330','serif')
 for x1,y1,r in [(1680,842,1),(1800,798,.67),(1918,742,.86),(2020,685,.62)]:
  d.polygon([(x1+r*x,y1+r*y) for x,y in [(-52,-13),(-20,-12),(1,4),(24,-22),(51,-31),(24,-10),(4,12),(-21,-5)]],fill='#aa3a2c')
 for x1,y1 in [(262,812),(388,893),(509,794)]:
  d.polygon([(x1-43,y1+10),(x1+4,y1-22),(x1+54,y1+1),(x1+9,y1+31)],fill='#c04430')
  d.line((x1+35,y1+7,x1+55,y1+52),fill='#ac3e2c',width=4)
 store('Gala',im)
 im=Image.new('RGB',(384,384),'#fbf2de');mark(im,0,0,384);store('SchoolSeal',im)
 # Brass plates and lamps
 for i,txt in enumerate(['出口 EXIT','艺术馆','数学学科教室','教室','爱国　求真　执著　创新','家国担当　世界责任','2022 届毕业典礼']):
  w=1100 if i>=4 else 640;im=Image.new('RGB',(w,160),('#027a57' if not i else '#90392c' if i>=4 else '#254035'));d=ImageDraw.Draw(im)
  d.rectangle((5,5,w-6,154),outline='#e6d2aa',width=2)
  put(d,w/2,80,txt,83 if i>=4 else 74,'#fff5da','k' if i>=4 else 'sans');store('Letter'+str(i),im)
def materials():
 rng=np.random.default_rng(100)
 for k,sub in enumerate(['直线与平面平行','相似三角形','圆锥曲线','空间中的几何体','正多面体','黄金分割','数与形','数学之美']):
  im=Image.new('RGB',(536,770),['#eeeed7','#e5eddf','#f3e4cc','#dfeaf2'][k%4]);d=ImageDraw.Draw(im);ink=['#367081','#457457','#944d32','#36516c'][k%4]
  d.rectangle((14,14,522,756),outline=ink,width=3);d.rectangle((15,19,520,116),fill=ink)
  put(d,262,66,sub,43,'#fbf5e8','serif')
  if k%2:
   for j in range(78):
    a=j*2.4;r=21*np.sqrt(j)
    u=268+cos(a)*r;v=365+sin(a)*r
    d.ellipse((u-8,v-8,u+8,v+8),outline=ink,width=3)
  else:
   for j in range(14):
    n=3+k%6;pts=[(269+205*.935**j*cos(i*2*pi/n+j*.1),361+205*.935**j*sin(i*2*pi/n+j*.1)) for i in range(n)]
    d.polygon(pts,outline=ink,width=3)
  put(d,270,628,['a² + b² = c²','1   1   2   3   5   8   13','x² / a² + y² / b² = 1','V = 4πr³ / 3'][k%4],31,ink,'serif')
  put(d,268,706,'慈 溪 中 学    /    数 学',22,ink);store(f'Maths{k}',im)
 for j in range(3):
  w=2048;h=658
  noise=cv2.resize(rng.normal(0,4,(22,68)),(w,h))+rng.normal(0,3,(h,w))
  a=np.array([36,70,61] if not j else [41,47,50])+noise[:,:,None]
  im=Image.fromarray(np.uint8(np.clip(a,0,255)));d=ImageDraw.Draw(im)
  for _ in range(325):
   x,y=rng.integers(0,w),rng.integers(0,h)
   d.arc((x,y,x+int(rng.integers(60,500)),y+int(rng.integers(10,80))),195,305,fill='#36534a' if not j else '#33383a',width=1)
  chalk='#dee4d6';yellow='#f2de97';blue='#9fced1'
  put(d,123,78,'直线与平面平行的判定',55,chalk,'k','lm')
  d.line((90,128,755,128),fill=blue,width=3)
  for n,t in enumerate(['已知   P 为平面外一点','ABCD 是平行四边形','E、F 分别为 PA、PB 的中点','求证   EF ∥ 平面 ABCD']):
   put(d,105,218+n*106,t,42,yellow if n==3 else chalk,'k','lm')
  for x,y,scale in [(1040,109,.98),(1547,227,.77)]:
   pts=[(x+int(q*scale),y+int(r*scale)) for q,r in [(72,0),(30,380),(315,380),(451,246),(165,246)]]
   for a,b in [(0,1),(0,2),(0,3),(0,4),(1,2),(2,3),(3,4),(4,1)]:d.line([pts[a],pts[b]],fill=chalk,width=3)
   for p,n in zip(pts,'PABCD'):put(d,p[0]-14,p[1]-15,n,30,chalk,'serif')
   d.line(((pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2,(pts[0][0]+pts[2][0])/2,(pts[0][1]+pts[2][1])/2),fill=yellow,width=4)
   put(d,x+int(135*scale),y+int(433*scale),'EF ∥ AB',29,blue,'serif')
  put(d,1879,61,'6 月 24 日',34,chalk,'k')
  store('Blackboard'+str(j),im)
 im=Image.new('RGB',(1136,747),'#e4f3e7');d=ImageDraw.Draw(im)
 d.rectangle((0,0,1136,100),fill='#216383');put(d,70,54,'空间几何   /   平行关系',41,'#ffffed','sans','lm')
 put(d,68,220,'观察与思考',56,'#136b70','k','lm')
 for k in range(19):
  d.ellipse((570-k*9,230+k*17,727+k*9,279+k*17),outline='#49738d',width=4)
 d.polygon([(646,158),(433,595),(858,595)],outline='#ba6224',width=6)
 put(d,90,620,'圆锥与截面',29,'#ab5524','k','lm')
 store('Projector',im)
 for i,col in enumerate(['#7dafa9','#b04d43','#86a9d2','#ecd89b','#b7cdc7','#fdedd6']):
  im=Image.new('RGB',(316,440),col);d=ImageDraw.Draw(im)
  d.rectangle((14,17,302,421),outline='#fffbe3',width=2)
  put(d,159,100,['数 学','语 文','英 语','物 理','笔 记','毕业纪念'][i],42,'#25353d','k')
  for j in range(9):d.arc((37+j*9,185+j*4,273-j*3,348-j*3),45,289,fill='#fff7de',width=3)
  put(d,156,385,'慈  溪  中  学',19,'#284342','serif')
  store('Textbook'+str(i),im)
 im=Image.new('RGB',(351,468),'#f4edda');d=ImageDraw.Draw(im)
 for i in range(14):d.line((24,76+i*26,327,76+i*26),fill='#91aeac',width=2)
 for i in range(6):put(d,27,60+i*26,['日期     六月二十四日','向量与空间几何','A (1, 0, 0)    B (0, 1, 0)','C (0, 0, 1)','a · b = |a||b| cos θ','a · b = 0'][i],17,'#364169','k','lm')
 store('Notepaper',im)
 im=Image.new('RGB',(512,512),'#faf7e8');d=ImageDraw.Draw(im);d.ellipse((5,5,507,507),width=20,outline='#263633')
 for j in range(60):
  t=pi*j/30;v=216 if j%5 else 207
  d.line((256+227*sin(t),256-227*cos(t),256+v*sin(t),256-v*cos(t)),fill='#263633',width=5)
  if j%5==0:put(d,256+174*sin(t),256-174*cos(t),str(j//5 or 12),42,'#263633')
 for n,L,w in [(46,122,13),(13,172,8)]:d.line((256,256,256+L*sin(n*pi/30),256-L*cos(n*pi/30)),width=w,fill='#24343b')
 d.ellipse((245,245,267,267),fill='#b64a2a');store('Clock',im)
if __name__=='__main__':cloth();materials()
