"""Rectify the southeast corner including Wenwei Road, and lay it independently of the campus."""
from camera import *
from mesh import quad,box,rod,hip,plane
from textures import save
def streets():
 # remove phantom roadway and replace the adjacent park, crossing and the other playing field with fixed terrain
 w,h=2448,1440
 z,x=np.mgrid[0:1:121j,0:1:205j];X=-55+x*680;Z=94+400*z
 target=np.array([80,106,87],np.float32)+np.random.default_rng(4).normal(0,11,(h,w,1))
 for key in ['162_038','143_000','143_010']:
  uv=uvmap(np.stack([X,Z*0+.03,Z],axis=-1),cams[key])
  g=np.float32(cv2.resize(uv*2.4,(w+12,h+12),interpolation=cv2.INTER_LINEAR)[6:-6,6:-6])
  uv0,uv1=g.transpose(2,0,1)
  f=np.clip(np.minimum.reduce([uv0,3840-uv0,uv1,2160-uv1])/115,0,1)
  if key.startswith('143'):
   f*=np.clip((np.arange(w)[None,:]/3.6-39)/29,0,1)
  f*=np.clip((cv2.resize(np.float32(X),(w,h))-43.)/12.,0,1) if key.startswith('143') else 1
  pix=cv2.remap(photo(key),g,None,cv2.INTER_CUBIC)
  target=target+f[:,:,None]*(pix.astype('f')-target)
 save('Crossing',target*.97,91)
 cv2.imwrite('work/r2/park.jpg',cv2.resize(target.astype('uint8'),(1088,640)))
 def patch(x,z,X,Z,y):
  pts=[(x,z),(X,z),(X,Z),(x,Z)]
  quad(*[(a,y,b)for a,b in pts],'Crossing',1,[((a+55)/680,(b-94)/400)for a,b in pts])
 patch(33,104,625,494,.181)
 for j in range(12):
  box(375.6,.181,166.6+10.8*j,18.12,7.35,10.86,'#723d40')
  box(375.7,7.484,166.6+10.8*j,24.72,.63,10.84,'#ddd9d7')
  rod(388.23,166.7+10.8*j,.1,9.32,.13,'#cfcbc3')
 construction()
 patch(-55,146,33,494,.127)
 patch(174,94,415,104,.157)
 # Approximate the western segment with reduced asphalt, bicycle strips and raised kerbs
 plane(-117,161,276,27,.127,'asphalt',.93)
 for j in range(36):
  x=-247+7.42*j
  for z in [154,162,169]:plane(x,z,3.86,.161,.148,'#eee8d6')
 for z in [147.6,174.33]:box(-111,.13,z,271,.15,.27,'#cdcbc2')
 # Distant development south of the avenue
 for i in range(7):
  x=-151+i*43.27;z=273+(i%3)*20.5
  box(x,.06,z,31.45,19.3,32.61,'#69736a')
  for y in range(6):
   box(x,y*3.21+.46,z-16.42,31.78,.222,.33,'#9b9b92')
  for m in range(9):box(x-15+m*3.74,.03,z-16.51,.16,20.4,.17,'#515e55')
  box(x,19.29,z,30.68,.29,31.76,'concrete')
 for x,z,w,d in [(444,56,97,37),(474,-97,66,72),(555,176,75,49),(521,260,62,65),(394,312,77,41)]:
  box(x,.21,z,w,20.78,d,'brick',1.05)
  hip(x,z,w+2.8,d+2.91,21.09,3.03,depth=5.2)
  for k in range(round(d/5)):
   a=z-d/2+2.52+k*5
   quad((x-w/2-.04,18.2,a-1.75),(x-w/2-.04,18.2,a+1.75),(x-w/2-.04,2.8,a+1.75),(x-w/2-.04,2.8,a-1.75),'sash',.94,[(0,0),(1,0),(1,4),(0,4)])
if __name__=='__main__':streets()
def construction():
 from textures import tex
 from mesh import face,beam,part,batches,quad
 part('29 文蔚路 · 施工中的楼群')
 def sample(name,points,w,h):
  save(name,tex('143_010',np.array(points)*695/1030+[905,535],w,h))
 sample('SiteRoof',[[319,380],[488,405],[412,13],[293,13]],234,687)
 sample('LowRoof',[[2,454],[130,472],[157,157],[15,112]],261,526)
 sample('SiteBanner',[[320,393],[492,423],[464,539],[301,531]],369,283)
 sample('Wrap',[[272,232],[290,179],[298,305],[273,407]],80,306)
 def structure(cx,cz,w,d,h,theta,upper):
  group='29 文蔚路 · 施工中的楼群'
  starts={m:len(a) for m,a in batches[group].items()}
  box(0,.2,0,w,h-.24,d,'concrete',.82)
  for sg in [-1,1]:
   for k in range(int(h/3.2)):
    box(0,.32+3.15*k,d/2*sg,w,.25,.49,'#a9a39c')
    face(0,.73+3.15*k,d/2*sg+sg*.06,w-.33,2.59,'sash',.69,sg,[(0,0),(11,0),(11,1),(0,1)])
   for i in range(17):box((i-8)*w/16,.24,sg*d/2,.43,h-.27,.64,'#bbb4aa')
   if upper:
    face(0,.36,sg*(d/2+.55),w+.11,h+.81,'Wrap',1.04,sg,[(0,0),(13,0),(13,3),(0,3)])
    for j in range(int(h/1.6)):box(0,j*1.6+.41,sg*(d/2+.63),w+.93,.075,.11,'#818674')
    for j in range(28):box((j-13.5)*w/27,0,sg*(d/2+.72),.071,h+.91,.09,'#758471')
   box(0,h,sg*d/2,w,.93,.29,'#97af9c' if upper else '#cccece')
  quad((-w/2,h+.033,-d/2),(-w/2,h+.033,d/2),(w/2,h+.033,d/2),(w/2,h+.033,-d/2),'SiteRoof' if upper else 'LowRoof')
  for u in [-w*.27,w*.24]:
   box(u,h,.2,3.81,2.26,3.12,'concrete',1.12)
   box(u,h+2.2,.2,4.28,.26,3.56,'#c1b6aa')
   for j in [1,-1]:box(u+1.94*j,h+.56,.31,.14,.92,1.33,'#514e49')
  if upper:
   quad((-w/2-.24,h+.88,-d/2),(-w/2-.24,h+.88,d/2),(-w/2-.24,h-8.7,d/2),(-w/2-.24,h-8.7,-d/2),'SiteBanner',.92)
  c,s=math.cos(theta),math.sin(theta)
  for m,items in batches[group].items():
   for i in range(starts.get(m,0),len(items)):
    pts,uv,col=items[i]
    items[i]=([(cx+c*x-s*z,y,cz+s*x+c*z)for x,y,z in pts],uv,col)
 import math
 structure(94.1,200,54.11,10.85,32.37,-.18,True)
 structure(96.1,230.43,48.2,10.91,17.25,-.14,True)
 structure(96.0,169.5,57,19.75,7.83,-.17,False)
 # Two red temporary hoists on the unfinished blocks, kept below the roofline.
 for x,z,h in [(104,205.7,33.77),(94.9,236.23,18.06)]:
  for sx in [-1,1]:
   for sz in [-1,1]:rod(x+.68*sx,z+.66*sz,.0,h,.073,'#944e4d',5)
   for k in range(int(h/2.4)):
    beam((x-.68,k*2.4,z+.66*sx),(x+.68,k*2.4+2.4,z+.66*sx),.046,'#875052',4)
  for k in range(int(h/2.4)):box(x,k*2.4,z,1.52,.067,1.46,'#8a444a')
  box(x,h-3.22,z,2.36,2.3,2.22,'#d7ccc5')
  box(x,h-2.93,z+1.11,1.74,1.31,.11,'#913c46')
