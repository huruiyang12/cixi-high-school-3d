from textures import *
from scipy.ndimage import gaussian_filter
from scipy.ndimage import map_coordinates
def tiles():
 # Blend a bank-free ripple sample into a continuous water material.
 w=tex('150_008',[[944,494],[1041,494],[1151,611],[1054,611]],256,256)
 y,x=np.mgrid[:512,:512]
 ripples=gaussian_filter(rng.normal(size=(512,512)),(1.16,5.9),mode='wrap')
 ripples=ripples/np.std(ripples)*5
 save('water',np.array([146,157,162])+ripples[:,:,None]+(cv2.resize(w,(512,512)).astype('f')-w.mean((0,1)))*.073)
 # cut-outs for tree cards, including compact and sparse varieties
 for n,(key,x,y,r) in enumerate([('150_008',804,657,117),('150_008',208,759,102),('149_000',483,686,68),('149_000',802,749,61)]):
  W=384
  a=tex(key,[[x-r,y-r],[x+r,y-r],[x+r,y+r],[x-r,y+r]],W,W).astype(float)
  p,q=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,W))
  noise=sum(cv2.resize(rng.normal(size=(k,k)),(W,W),interpolation=2)*g for k,g in [(8,.070),(21,.054),(42,.046),(90,.037),(200,.035)])
  dist=np.hypot(p,q)
  green=a[:,:,1]-a[:,:,2]*.96
  m=np.clip((.83-dist+noise+np.clip((green-19)/240,-.30,.04))*20,0,1)*np.clip((green-2)/10,0,1)
  m=cv2.GaussianBlur(m,(3,3),.65)
  a=a*(.83-.16*q[:,:,None])*(.93-.22*dist[:,:,None])
  save('tree'+str(n),np.dstack([a,m*255]))
 # Isolate a clean complete course from the right pier.
 groove=tex('145_010',[[1045,449],[1090,449],[1090,677],[1045,677]],128,676)
 save('groove',groove*.99)
 cent=cv2.imread('work/tex/centennial.png',-1)
 col=cent[:,:,:3].astype('i')
 mask=(col[:,:,2]>col[:,:,1]*1.26)|(col[:,:,1]>col[:,:,0]*1.19)&(col[:,:,2]>col[:,:,0]*1.21)
 mask[:,:67]&=col[:,:67,2]>col[:,:67,1]*1.32
 cent[:,:,3]=np.uint8(mask)*255
 cent[:15,:,3]=0
 save('centennial',cent)
 # Avoid a repeated grey patch on the worn cloister roof.
 save('wear',tex('145_151',[[1084,215],[1262,215],[1263,321],[1084,321]],540,330))
 save('wear2',tex('145_151',[[1084,432],[1262,432],[1263,536],[1084,536]],540,330))
 save('ridges',tex('156_010',[[652,197],[1010,197],[1057,277],[609,277]],960,216)*.72)
 save('stairs',tex('145_106',[[760,324],[894,324],[904,379],[749,380]],448,195))
 save('sky',tex('145_010',[[386,4],[1190,4],[1190,214],[386,214]],1700,436))
 # Scrub projected gate / stain, adapt repeated marble
 save('paving',tex('145_106',[[244,405],[522,405],[362,518],[8,518]],540,384))
 save('crown',tex('145_106',[[953,319],[971,319],[971,338],[953,338]],96,96))
 # dense irregular tree belt for the far roadside
 im=photo('143_017')
 save('skyline',cv2.resize(im[:450],(3000,352)))
def city():
 # Additional orthorectified context imagery, with low confidence farther out.
 step=3;W=3600;H=3600
 Y,X=np.mgrid[:H:15,:W:15].astype('f')
 x=X/step-600;z=Y/step-680
 blend=np.zeros((H,W,3),np.uint8)
 for c in range(3):
  blend[:,:,c]=np.uint8(np.clip(sum(cv2.resize(rng.normal(0,v,(s,s)).astype('f'),(W,H)) for v,s in [(12,21),(12,178),(14,740)])+[76,105,99][c],0,255))
 for key in ['143_000','143_021','154_056','154_038','154_026','154_002','143_039','143_057','143_072','145_183','162_038','145_157']:
  a=cams[key]
  pts=np.stack([x,x*0,z],2);g=uvmap(pts,a);r=(pts-a['o'])@np.array(a['R']).T
  g[r[:,:,2]<3]=-1e4
  g=np.float32(np.clip(2.4*g,-4000,6400))
  im=photo(key)
  for i in range(0,H,300):
   grid=cv2.resize(g[i//15:i//15+21],(W,315),interpolation=cv2.INTER_LINEAR)[7:307]
   U,V=grid.transpose(2,0,1)
   f=np.clip(np.minimum.reduce([U,3840-U,V,2160-V])/148,0,1)
   if f.max()<=0:continue
   media=cv2.remap(im,grid,None,cv2.INTER_LINEAR)
   dst=blend[i:i+300];dst[:]=dst+(media.astype('f')-dst)*f[:,:,None]
 save('city',blend*.88,90)
 cv2.imwrite('work/city.jpg',cv2.resize(blend,(1000,1000)))
if __name__=='__main__':tiles();city()
def outskirts():
 im=cv2.imread('work/tex/city.jpg')
 # Discard oblique building streaks beyond campus. Insert a low-frequency distant belt.
 base=photo('143_017')
 patch=base[43:211,2295:2730]
 patch=np.concatenate([patch,patch[:,::-1]],1)
 patch=np.concatenate([patch,patch[::-1]],0)
 natural=np.tile(patch,(11,5,1))[:3600,:3600]
 Y,X=np.mgrid[:3600,:3600].astype('f')
 x=X/3-600; z=Y/3-680
 blend=np.clip(np.maximum.reduce([(-x-244)/85,(x-197)/49,(-z-412)/117,(z-160)/40]),0,1)[:,:,None]
 im=(im.astype(float)*(1-blend)+(natural*.78)*blend)
 # backdrop facade from actual west towers
 save('farblock',tex('143_017',[[271,75],[350,78],[369,146],[284,150]],283,245))
 save('city',im,89)
 # Vertical jamba, no people or planted branches
 clean=tex('145_010',[[548,529],[576,529],[576,613],[548,613]],116,174)
 save('groove',np.tile(clean,(3,1,1)))
 # scatter leaves
 im=photo('145_010')
 sam=im[550:1400,766:1216].astype('f')
 B,G,R=cv2.split(sam);a=np.clip((G-R*1.02-2)*.15,0,1)
 h,w=a.shape;v,u=np.mgrid[:h,:w]
 a*=np.clip((1-((u/w-.5)**2*4+(v/h-.5)**2*3.9))*5,0,1)
 save('leaves',cv2.resize(np.dstack([sam,a*255]),(256,448)))
if __name__=='__main__':outskirts()
