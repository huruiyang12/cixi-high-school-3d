from camera import *
cv2.setNumThreads(5)
def ortho(key,x1,z1,x2,z2,y,scale):
 X,Z=np.meshgrid(np.linspace(x1,x2,5),np.linspace(z1,z2,5))
 a=uvmap(np.stack([X,X*0+y,Z],-1),cams[key])
 w,h=int((x2-x1)*scale),int((z2-z1)*scale)
 grid=np.stack(np.meshgrid(np.linspace(x1,x2,65),np.linspace(z1,z2,65)),-1)
 X=grid[:,:,0];Z=grid[:,:,1]
 uv=uvmap(np.stack([X,X*0+y,Z],-1),cams[key])
 grid2=np.array(np.meshgrid((np.arange(w)+.5)/w*64,(np.arange(h)+.5)/h*64),np.float32).transpose(1,2,0)
 # cubic interpolation with scipy to retain straight lines
 from scipy.ndimage import map_coordinates
 uu=np.stack([map_coordinates(x,grid2[:,:,::-1].transpose(2,0,1),order=1) for x in uv.transpose(2,0,1)],2)
 return cv2.remap(photo(key),np.float32(uu*2.4-.5),None,cv2.INTER_LINEAR)
def readout(key,x1,z1,x2,z2,y,s=5):
 im=ortho(key,x1,z1,x2,z2,y,s)
 for x in range(x1,x2,10):
  u=(x-x1)*s
  for z in range(z1,z2,10):
   v=(z-z1)*s
   cv2.line(im,(u,v-6),(u,v+6),(255,228,44),1);cv2.line(im,(u-6,v),(u+6,v),(255,228,44),1)
   if (x-x1)%20==0 and (z-z1)%20==0:cv2.putText(im,f'{x},{z}',(u+2,v+12),cv2.FONT_HERSHEY_SIMPLEX,.32,(100,255,255),1,cv2.LINE_AA)
 cv2.imwrite(f'work/grid{key}.jpg',im)
if __name__=='__main__':
 readout('145_151',-150,-80,170,120,0)
 readout('145_183',-150,-310,170,-70,0)
 readout('145_157',-150,-100,170,100,21)
 readout('145_180',-150,-310,170,-70,20)
 readout('145_165',-60,-100,60,-30,34,10)
