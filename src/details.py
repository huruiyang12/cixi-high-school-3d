from math import pi
from textures import *
# Oblique view above the flag for a clean doorway.
save('portico',tex('145_119',[[635,673],[920,672],[908,779],[646,777]],700,272)*1.14)
# Preserve the silhouette of the temporary installation in front of the lawn.
sc=tex('145_106',[[586,421],[1103,421],[1103,622],[586,622]],1180,468)
h,s,v=cv2.split(cv2.cvtColor(sc,cv2.COLOR_BGR2HSV))
m=np.uint8((((h<=36)|(h>=165))&(s>60)&(v>66))|((s<51)&(v>166)))*255
m[:44,522:568]=0
save('centennial',np.dstack([sc,cv2.medianBlur(m,3)]))
# Tileable, irregularly lit masonry and solar strips.
a=tex('156_010',[[532,160],[703,160],[693,193],[518,193]],448,90)
save('collector',a*.87)
save('artglass',tex('149_000',[[92,589],[296,462],[323,676],[152,799]],480,552))
# Ironwork. Keep openings transparent to the square behind it.
im=tex('145_010',[[607,543],[1025,543],[1025,717],[607,717]],1280,534)
mask=np.zeros((534,1280),np.uint8)
def path(xy,w=4,close=False):
 cv2.polylines(mask,[np.rint(xy).astype(np.int32)],close,255,w,cv2.LINE_AA)
def top(x):return 185-172*np.exp(-((x-640)/236)**2)
for j in range(2):
 for x in np.linspace(0,640,33):
  a=x+640*j;path([(a,top(a)),(a,264)],3);path([(a,344),(a,435)],3)
 for x in np.linspace(0,640,7):
  a=x+640*j;path([(a,top(a)),(a,534)],6)
 for i in range(12):
  for y in [269,441]:
   x=i*53.33+j*640
   for k in [-1,1]:
    t=np.linspace(0,2*pi*1.34,32);r=np.linspace(25,3,32)
    path(np.column_stack((x+26+r*np.cos(t),y+36+k*15+18*k*np.sin(t)*r/25)),3)
for t in [0,15,27]:path([(x,top(x)+t) for x in range(1280)],5)
for y in [195,256,265,339,348,429,438,512,525]:path([(0,y),(1280,y)],6)
for x in [7,632,648,1273]:path([(x,top(x)),(x,534)],8)
save('iron',np.dstack([im*.11+11,mask]))
# baked light fall-off
x,y=np.meshgrid(np.linspace(-1,1,256),np.linspace(-1,1,256))
a=np.exp(-(x*x+y*y)*3.8)
save('shade',np.dstack([x*0+12,y*0+13,x*0+14,a*120]))
