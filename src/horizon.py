from camera import *
from textures import save
# A fixed cylindrical texture for the layer *behind* the surveyed block streets.
def make():
 W,H=8192,420
 # horizontal angles from -180 to +180, axis aligned with the campus, altitude -35..148, centre radius 985 m
 cols=np.arange(W); theta=(cols+.5)/W*2*np.pi-np.pi
 pieces=np.zeros((H,W,3),'f');y=np.linspace(148,-35,H)
 ang=np.rad2deg(theta)
 sources=[(-180,-170,'154_059'),(-170,-146,'154_053'),(-146,-120,'154_044'),(-120,-91,'154_035'),(-91,-70,'154_026'),(-70,-42,'154_017'),(-42,-18,'154_011'),(-18,31,'143_017'),(31,93,'143_000'),(93,138,'143_000'),(138,167,'154_065'),(167,180,'154_059')]
 for j,(low,high,key) in enumerate(sources):
  c=cams[key];ind=np.where((ang>=low-1)&(ang<high+1))[0]
  alpha=theta[ind]
  if low==31:alpha=np.deg2rad(40+(ang[ind]-31)*.79)
  if low==93:alpha=np.deg2rad(90-(ang[ind]-93)*.78)
  x,z=np.sin(alpha)*985,-110-np.cos(alpha)*985
  coords=np.stack(np.broadcast_arrays(x[None],y[:,None],z[None]),2)
  xy=uvmap(coords,c)*2.4
  im=photo(key)
  u=xy[:,:,0];v=xy[:,:,1]
  # high angle shots stop below the horizon, blend their last covered rows into sky
  local=cv2.remap(im,np.float32(xy),None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f')
  blend=np.clip((v-5)/68,0,1)*np.clip(np.minimum(u,3840-u)/64,0,1)
  local=local*blend[:,:,None]+np.array([225,224,219],np.float32)*(1-blend[:,:,None])
  ratio=np.ones((1,len(ind),1)) if j==0 else np.clip((ang[ind]-low+1)/2,0,1)[None,:,None]
  pieces[:,ind,:]=pieces[:,ind,:]*(1-ratio)+local*ratio
 save('skyline',pieces,92);cv2.imwrite('work/r2/pano.jpg',cv2.resize(pieces,(2030,150)))
if __name__=='__main__':make()
