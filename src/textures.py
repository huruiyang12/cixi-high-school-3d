from camera import *
from PIL import Image
cv2.setNumThreads(4)
rng=np.random.default_rng(71)
def save(name,arr,Q=94):
 arr=np.clip(arr,0,255).astype('uint8')
 cv2.imwrite('work/tex/'+name+('.png' if arr.shape[2]==4 else '.jpg'),arr,[cv2.IMWRITE_JPEG_QUALITY,Q])
def tex(key,uv,w,h):
 im=photo(key)
 src=np.float32(uv)*2.4-.5
 return cv2.warpPerspective(im,cv2.getPerspectiveTransform(src,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def facade(key,x1,x2,ylo,yhi,z,w,h,name):
 uv=uvmap(np.float32([[x1,yhi,z],[x2,yhi,z],[x2,ylo,z],[x1,ylo,z]]),cams[key])
 a=tex(key,uv,w,h);save(name,a)
def detail():
 facade('145_010',-7.55,7.50,10.70,13.83,115.85,1320,270,'gate')
 facade('145_010',-7.51,-6.19,.38,8.52,115.86,128,768,'groove')
 # Remove the foreground flag and pole from masonry by matching bays.
 im=photo('145_115').copy()
 for x1,x2,y1,y2,shift in [(791,843,342,399,66),(784,820,399,531,0)]:
  if shift:im[round(y1*2.4):round(y2*2.4),round(x1*2.4):round(x2*2.4)]=im[round(y1*2.4):round(y2*2.4),round(x1*2.4)+158:round(x2*2.4)+158]
 mask=np.zeros(im.shape[:2],'uint8');cv2.rectangle(mask,(int(814*2.4),int(397*2.4)),(int(822*2.4),int(530*2.4)),255,-1)
 cv2.fillPoly(mask,[np.int32(np.array([[809,398],[794,434],[823,453],[822,398]])*2.4)],255)
 im=cv2.inpaint(im,mask,4,cv2.INPAINT_TELEA)
 def cut(n,u,w,h):
  save(n,cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32(u)*2.4,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC))
 cut('hall',[[411,48],[1233,48],[1206,465],[433,463]],1840,948)
 cut('west',[[246,191],[507,191],[510,467],[260,465]],600,659)
 cut('east',[[1136,191],[1396,191],[1378,467],[1134,467]],604,659)
 cut('portico',[[670,404],[968,404],[961,517],[677,517]],710,271)
 cut('base',[[269,470],[504,470],[505,553],[272,553]],572,200)
 cut('pane',[[637,257],[677,257],[677,299],[637,299]],112,112)
 cut('sash',[[499,61],[563,61],[563,110],[499,110]],165,128)
 save('dorm',tex('156_010',[[438,285],[1221,285],[1159,629],[470,629]],1760,806))
 save('brickphoto',tex('150_008',[[249,344],[291,404],[358,583],[312,552]],190,416))
 save('field',tex('160_126',[[0,0],[120,0],[120,80],[0,80]],128,128))
 save('lotus',tex('158_001',[[342,56],[1116,56],[1116,830],[342,830]],1536,1536))
 save('water',tex('150_008',[[1020,530],[1220,530],[1220,742],[1020,742]],512,512))
 save('plaque',tex('145_058',[[768,362],[844,362],[844,394],[768,394]],208,85))
 for n,base,mortar,shift,cols,rows in [('brick',(57,61,129),(99,100,144),True,16,48),('stone',(200,211,218),(131,142,145),False,10,12),('slate',(85,74,71),(50,41,40),True,28,30),('concrete',(139,141,143),(100,104,106),False,15,14)]:
  W=1024;H=1024; a=np.full((H,W,3),mortar,np.float32)
  for y in range(rows):
   for x in range(-1,cols):
    dy=int(y/rows*H);dx=int((x+(.5 if shift and y%2 else 0))/cols*W)
    cv2.rectangle(a,(dx+1,dy+1),(dx+W//cols-1,dy+H//rows-1),tuple(np.array(base,dtype=float)+rng.normal()*np.array([4,4,5])),-1)
    if n=='slate':cv2.line(a,(dx,dy+2),(dx+W//cols-1,dy+2),(112,105,99),2)
  a+=rng.normal(0,5,(H,W,1))+cv2.resize(rng.normal(0,4,(22,22)),(W,H),interpolation=cv2.INTER_CUBIC)[:,:,None]
  save(n,a,90)
 # Four different real canopies, projected on layered crossed branches. Alpha follows the lobes.
 for n,(key,x,y,r) in enumerate([('150_008',831,711,149),('150_008',228,766,128),('149_000',478,692,92),('149_000',801,739,79)]):
  W=384
  a=tex(key,[[x-r,y-r],[x+r,y-r],[x+r,y+r],[x-r,y+r]],W,W).astype(float)
  p,q=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,W))
  noise=sum(cv2.resize(rng.normal(size=(k,k)),(W,W),interpolation=2)*g for k,g in [(8,.055),(21,.032),(42,.033),(90,.028),(200,.018)])
  dist=np.hypot(p,q)
  green=a[:,:,1]-a[:,:,2]*.92
  m=np.clip((.87-dist+noise+np.clip((green-19)/130,-.3,.10))*26,0,1)*np.clip((green+1)/8,0,1)
  m=cv2.GaussianBlur(m,(3,3),.65)
  a=a*(.92-.18*q[:,:,None])
  if n==3:a*=.82
  save('tree'+str(n),np.dstack([a,m*255]))
def ground():
 # Overlapping plane-induced homographies, radial distortion included.
 W,H=4032,5472
 media=['143_060','143_078','162_038','145_157','145_165','145_173','145_180','145_183','145_145','145_135','145_127','153_005']
 mats=np.full((H,W,3),[66,94,72],np.uint8)
 for key in media:
  im=photo(key);c=cams[key];X,Z=np.meshgrid(np.arange(0,W+1,24)/12-162,np.arange(0,H+1,24)/12-304)
  u=uvmap(np.stack([X,X*0,Z],-1),c)*2.4
  # Correct for half-pixel centres on grid expansion
  for j in range(0,H,288):
   g=cv2.resize(np.float32(u[j//24:j//24+13]),(W+24,312),interpolation=cv2.INTER_LINEAR)[12:300,12:-12]
   p,q=g.transpose(2,0,1)
   mask=np.minimum.reduce([p,3840-p,q,2160-q])
   if mask.max()<0:continue
   f=np.clip((mask-10)/110,0,1)
   if key=='153_005':
    x=np.arange(W)/12-162;z=(np.arange(288)+j)/12-304
    f*=np.clip((x+117)/5,0,1)*np.clip((-x-25)/5,0,1)*np.clip((z[:,None]+288)/4,0,1)*np.clip((-z[:,None]-105)/4,0,1)
   if not np.any(f): continue
   a=cv2.remap(im,g,None,cv2.INTER_LINEAR)
   if key=='162_038':a=np.uint8(a*.88)
   part=mats[j:j+288]
   part[:]=part+((a.astype('float32')-part)*f[:,:,None])
  print(key,flush=True)
 save('grounds',mats,95)
 cv2.imwrite('work/grounds.jpg',cv2.resize(mats,(1344,1824),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
 import sys
 if len(sys.argv)==1 or 'detail' in sys.argv:detail()
 if len(sys.argv)==1 or 'ground' in sys.argv:ground()
