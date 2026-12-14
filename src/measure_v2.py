from camera import *
from pathlib import Path
p=np.load('work/P.npz')['P']
def profile(bounds,axis='z',miny=7):
 x1,z1,x2,z2=bounds
 a=p[(p[:,0]>=x1)&(p[:,2]>=z1)&(p[:,0]<x2)&(p[:,2]<z2)&(p[:,1]>miny)]
 print(bounds,len(a))
 for i in [0,2]:
  h,e=np.histogram(a[:,i],np.arange(int(a[:,i].min())-2,int(a[:,i].max())+3))
  print('xz'[i//2],sorted([(int(e[j]),int(h[j])) for j in np.argsort(-h)[:15]]))
 print('y',np.round(np.percentile(a[:,1],[25,50,90,98]),2))
def draw(x,z,w,h,scale,name,y1):
 q=p[(p[:,0]>x)&(p[:,0]<x+w)&(p[:,2]>z)&(p[:,2]<z+h)&(p[:,1]>y1)]
 im=np.zeros((round(h*scale),round(w*scale),3),np.uint8)+28
 for i in range(x,x+w,10):
  for j in range(z,z+h,10):
   u=(i-x)*scale;v=(j-z)*scale
   cv2.line(im,(u,v),(u+7,v),(93,93,93),1)
   cv2.line(im,(u,v),(u,v+7),(93,93,93),1)
   if i%40==0 and j%40==0:cv2.putText(im,f'{i}/{j}',(u,v-4),cv2.FONT_HERSHEY_SIMPLEX,.33,(150,170,190),1,cv2.LINE_AA)
 for X,Y,Z in q:
  cv2.circle(im,(round((X-x)*scale),round((Z-z)*scale)),2 if Y>24 else 1,(80,min(255,Y*9),min(255,480-Y*11)),-1)
 cv2.imwrite('work/r2/'+name+'.jpg',im)
def measure(key,x,z,X,Z,y0,y1,f,w=0):
 u=np.array([[x,y1,z],[X,y1,Z],[X,y0,Z],[x,y0,z]])
 grid=uvmap(u,cams[key]);print(f,np.round(grid,1).tolist())
 d=np.hypot(X-x,Z-z)
 if not w:w=round(d*10)
 h=round((y1-y0)/d*w)
 gx,gy=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h));pos=u[0]+(u[1]-u[0])*gx[:,:,None]+(u[3]-u[0])*gy[:,:,None]
 res=cv2.remap(photo(key),np.float32(uvmap(pos,cams[key])*2.4-.5),None,cv2.INTER_LANCZOS4)
 cv2.imwrite('work/r2/'+f+'.jpg',res,[cv2.IMWRITE_JPEG_QUALITY,95])
 return res
if __name__=='__main__':
 for bb in [(-41,-87,41,-68),(-142,-48,-50,-25),(45,-92,154,-66),(195,-260,254,-224),(-310,-262,-280,-215),(-335,-121,-261,-56),(-315,-366,-244,-315)]:profile(bb)
 draw(160,-320,190,460,3,'east',8);draw(-400,-410,180,610,2,'west',9)
 draw(-180,-475,400,175,3,'north',8)
 measure('154_062',43,-78,-43,-78,0,44,'rear')
 measure('154_056',-45,-36,-128,-36,0,25,'rearGym')
 measure('154_065',153,-76,45,-76,0,25,'rearEdu')
 measure('143_039',190,-8,253,-8,0,37,'east1',650)
 measure('154_026',-290,-309,-290,32,0,75,'west1',1350)
