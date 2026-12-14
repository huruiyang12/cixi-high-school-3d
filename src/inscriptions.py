"""Site lettering. The eight historic characters are traced from the original 4K frame."""
from mesh import *
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import glob,cv2,mapbox_earcut as ear
from textures import save
import mesh
root=Path('work/r4/ref')
motto='愛國求真執著創新'
pond='家国担当，世界责任'
values='富强 民主 文明 和谐 自由 平等 公正 法治 爱国 敬业 诚信 友善'.split()
kai=(glob.glob('/System/Library/AssetsV2/*/*/AssetData/Kai.ttf')+['/System/Library/Fonts/Supplemental/Songti.ttc'])[0]
sans='/System/Library/Fonts/STHeiti Medium.ttc'
def inscription(k,word,kind='square'):
 seed=np.random.default_rng(sum(map(ord,word)))
 if kind=='square':
  w,h=320,320
  back=np.array([58,46,63]);s=236;face='#fff9ec';f=sans
  bg=np.zeros((h,w,3))+back
 else:
  w,h=512,193
  back=np.array([83,53,39]);s=150;face='#ed9a60';f=kai
  bg=np.zeros((h,w,3))+back+cv2.resize(seed.normal(0,9,(141,14)),(w,h))[:,:,None]
 bg+=seed.normal(0,4,(h,w,1))
 im=Image.fromarray(np.clip(bg,0,255).astype('uint8'));d=ImageDraw.Draw(im)
 d.rectangle((3,3,w-4,h-4),outline='#956654' if kind!='square' else '#93818a',width=3)
 f=ImageFont.truetype(f,s);box0=d.textbbox((0,0),word,font=f)
 xy=((w-box0[2]-box0[0])/2,(h-box0[3]-box0[1])/2)
 d.text((xy[0]+2,xy[1]+3),word,font=f,fill='#342722',stroke_width=3)
 d.text(xy,word,font=f,fill=face,stroke_width=2 if kind=='square' else 1)
 im.save('work/tex/'+k+'.jpg',quality=98,subsampling=0)
def logo():
 im=Image.open(root/'badge.png').convert('RGBA').crop((0,12,96,108))
 bg=Image.new('RGB',im.size,'#fffefa');bg.paste(im,mask=im.getchannel('A'))
 return bg
def pond_words():
 # Eight separate boards with a round school mark in the central gap, as at the dock.
 for i,word in enumerate(pond):
  name='Waterside%02d'%i
  if i==4:
   a=cv2.imread('work/frames/157_000.jpg')
   xy=(np.float32([[1071,68],[1131,68],[1131,128],[1071,128]])*(1070/2100)+[290,541])*2.4
   save(name,cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32(xy),np.float32([[0,0],[256,0],[256,256],[0,256]])),(256,256),flags=cv2.INTER_CUBIC),97)
  else:inscription(name,word)
  z=-129.88+(4-i)*2.19
  quad((45.68,.914,z+.386),(45.68,.914,z-.386),(45.988,.209,z-.386),(45.988,.209,z+.386),name)
  for s in [-1,1]:beam((45.68,.914,z+.39*s),(45.988,.207,z+.39*s),.017,'#593b37',4)
  box(45.635,.194,z,.084,.665,.765,'#462f32')
  plane(45.78,z,.85,1.1,.203,'shade')
def stone():
 part('35 校训石 · 愛國 求真 執著 創新')
 # Facing south. Position fitted across the tracked approach and calibrated 00:42 frame.
 x=.32;z=88.064;y=.394;w=12.54;h=1.148
 im=cv2.imread(str(root/'t52.jpg'));a=im[1672:1864,840:3200].copy()
 base=np.uint8(np.clip((a.astype('f')-130)*1.43+149,0,255))
 gold=a[:,:,2].astype('f')-a[:,:,0]
 mask=np.uint8((gold>16)&(a[:,:,1].astype('f')-a[:,:,0]>5))*255
 mask[:7]=0;mask[-6:]=0
 mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
 save('StoneFace',base,98)
 # Pink speckled granite body, bevel and 14 mm relief.
 box(x,.025,z-.463,w,y+h-.031,.906,'Gcourt',.886)
 face(x,y,z,w,h,'StoneFace')
 box(x,.048,z-.02,w,.38,.035,'#9e938b')
 beam((x-w*.5,1.53,z),(x+w*.5,1.53,z),.014,'#d4cbc1',5)
 cs,tree=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
 def loop(index):
  c=cs[index];return cv2.approxPolyDP(c,.89,True).reshape(-1,2)
 glyphcount=0
 for ix,outline in enumerate(cs):
  if tree[0,ix,3]!=-1 or cv2.contourArea(outline)<29:continue
  rects=[loop(ix)];sub=tree[0,ix,2]
  while sub!=-1:
   if cv2.contourArea(cs[sub])>8:rects.append(loop(sub))
   sub=tree[0,sub,0]
  rects=[v for v in rects if len(v)>2]
  if not rects:continue
  glyphcount+=1
  points=np.vstack(rects).astype('f')/[2360.,192.]
  tris=ear.triangulate_float64(points,np.cumsum(list(map(len,rects)),dtype=np.uint32)).reshape(-1,3)
  def uv2p(v,d):return (x-w/2+w*v[0],y+h*(1-v[1]),z+d)
  for tri in tris:
   tri=points[tri];aa,bb,cc=tri;quad(uv2p(aa,.014),uv2p(bb,.014),uv2p(cc,.014),uv2p(cc,.014),'StoneFace',1.17,[aa,bb,cc,cc])
  for ring in rects:
   v=ring/[2360.,192.]
   for a1,a2 in zip(v,np.roll(v,-1,axis=0)):
    quad(uv2p(a1,.014),uv2p(a2,.014),uv2p(a2,0),uv2p(a1,0),'#967344',.96 if a2[0]>a1[0] else .72)
 print('Stone mask',glyphcount,'outlines')
 box(.32,.038,87.82,20.1,.205,2.19,'TreePit')
 box(.32,.165,88.599,20.1,.253,.87,'Verge',.78)
 for j in range(48):
  from wetland import add
  add('Rush01',-9.36+.41*j,.27,88.51,j*.95,(.518,.185,.41))
 for s in [-1,1]:
  box(.32+s*7.74,.193,87.67,3.05,.76,1.17,'Verge',.84)
  face(.32+s*7.74,.205,88.278,3.04,.732,'hedgerow',.83)
def planters(trees):
 part('36 社会主义核心价值观 · 十二组花箱')
 for i,word in enumerate(values):
  j=i-6 if i>=6 else 5-i
  x=.32+(1 if i>=6 else -1)*(10.95+j*2.69);z=89.28
  name=f'Value{i:02}';inscription(name,word,'wood')
  box(x,.061,z,1.51,.721,1.13,'#432f27')
  face(x,.14,z+.578,1.376,.559,name,1.09)
  for s in [-1,1]:
   for m in [-1,1]:
    box(x+s*.736,.03,z+m*.567,.098,.785,.103,'#2a2022')
   box(x,.72,z+s*.576,1.57,.103,.098,'#2a2022')
   box(x,.056,z+s*.57,1.58,.089,.102,'#261c1e')
  if j%2==0:
   trees.append((x,z-.25,1.53,.52,3))
  for k in range(6):
   from wetland import add
   add('Rush00',x+(k-2.5)*.215,.751,z+.11*cos(k),i+k,(.36,.41 if j%2==0 else .26,.49))
  if j<5:
   u=x+(1 if i>=6 else -1)*1.345
   for yy in [.138,.694]:
    box(u,yy,z+.046,1.21,.081,.067,'#322522')
    for n in range(5):
     px=u+(n-2)*.241
     for sg in [-1,1]:beam((px-.126*sg,yy-.092,z+.035),(px+.126*sg,yy+.115,z+.035),.029,'#382b29',4)
  plane(x,z,2.12,2.39,.061,'shade')
