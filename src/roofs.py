from mesh import *
from camera import photo,cams,uvmap,cv2
from textures import tex,save
# Tiled ridge and exposure variation inherited from an appropriate overhead frame.
# Each quad retains its actual hip geometry. The atlas does not move with the observer.
def remap():
 flag=np.full((400,600,3),[37,20,210],np.uint8)
 for x,y,r,rot in [(5,5,3,-pi/2),(10,2,1,math.atan2(3,-5)),(12,4,1,math.atan2(1,-7)),(12,7,1,math.atan2(-2,-7)),(10,9,1,math.atan2(-4,-5))]:
  angles=rot+np.arange(10)*pi/5
  lengths=20*r*np.tile([1,.382],5)
  cv2.fillPoly(flag,[np.int32(np.c_[20*x+lengths*np.cos(angles),20*y+lengths*np.sin(angles)])],(16,205,252),cv2.LINE_AA)
 save('ensign',flag)
 frames={'145_151':'South','145_165':'Center','145_183':'North'}
 for key,area in frames.items():
  im=photo(key)
  save('Tile'+area,im,94)
 for k,group in batches.items():
  if not k[:2].isdigit():continue
  id=int(k[:2])
  if id not in [2,6,7,8,9,11,12,13,14]:continue
  processed=[]
  for v,uv,color in group.get(R,[]):
   pts=np.array(v,float)
   x,y,z=pts.mean(axis=0)
   if id==11 and (y<19 or z>-169):processed.append((v,uv,color));continue
   key='145_165' if id in (2,6) else '145_183' if id in (11,12) else '145_151'
   scale=.97; bright=1.01
   if id==2:ax,az=(.36,-66.9);scale=.961;bright=.97
   if id==6:ax,az=101.5,-69.24;scale=.975
   if id in [7,8]:
    ax=72.96 if x<91.6 else 122.13
    az=(-20.8 if id==7 else 23.0)-(3.08 if ax>100 else 0)
    scale=.967
   if id==9:ax,az=(74.79 if x<102 else 129.38),66.9;scale=.938
   if id==11:
    az=min([-183.66,-228.78,-274.74],key=lambda v:abs(v-z));ax=98.72+(1 if x>98 else -1)*(29.4 if az<-250 else 31.04)
    scale=.947
   if id==12:ax,az=115,-130.77;scale=.961
   if id==13:ax,az=-87.78,-5.15;scale=.966
   if id==14:ax,az=-89.52,59.0;scale=.937
   for j,o in [(0,ax),(2,az)]:pts[:,j]=o+(pts[:,j]-o)*scale
   u=uvmap(pts,cams[key])/[1600,900]
   if np.any(u<0) or np.any(u>1):
    processed.append((v,uv,color));continue
   shade=(np.array(color).mean()/255-.91)*.47+bright
   group['Tile'+frames[key]].append((v,u,((shade*255,)*3,)*4))
  if processed:group[R]=processed
  elif R in group:del group[R]
 # centre of northern dormitory, with setback entrance
 save('passage',tex('156_010',[[120,330],[432,330],[467,678],[201,685]],650,758))
 save('rooftile',tex('156_010',[[623,198],[962,199],[969,279],[604,275]],740,185))
