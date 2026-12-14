"""Grass-facing gym, reconstructed from 01:11.4. Metre scale from the calibrated footprint."""
from mesh import *
import cv2
from PIL import Image,ImageDraw
from room_maps import put,store
C=-5.67
def front(x,y,z,w,h,mat,sh=1.,uv=None):
 quad((x,y+h,z+w/2),(x,y+h,z-w/2),(x,y,z-w/2),(x,y,z+w/2),mat,sh,uv)
def maps():
 im=Image.new('RGBA',(260,1490),(253,249,230,0));p=ImageDraw.Draw(im)
 for i,g in enumerate('体育游泳馆'):put(p,131,146+294*i,g,212,'#eeeade','k')
 im.save('work/tex/GymGlyph.png')
 im=cv2.imread('work/r4/new/A71.4.jpg')
 # Only the unoccluded inner glass and its real reflections, no pavement or plants.
 q=im[384:434,297:462]
 q=cv2.resize(q,(1280,430),interpolation=cv2.INTER_CUBIC)
 cv2.imwrite('work/tex/GymPane.jpg',q,[1,96])
 q=im[331:353,352:418]
 cv2.imwrite('work/tex/GymSkyGlass.jpg',cv2.resize(q,(554,184),interpolation=cv2.INTER_CUBIC),[1,95])
def build():
 part('13a 体育游泳馆东门 · 陶砖拱与玻璃幕墙')
 maps()
 # The upper ribbon contains seven deep bays, steel soffits and a single continuous drip edge.
 x=-46.004
 box(-46.855,14.921,C,1.71,3.01,56.28,B,1.075)
 box(-45.976,17.813,C,.211,.226,56.616,'#94918f')
 for j in range(127):
  z=-5.15+(j-63)*.389
  box(-51.432,18.2,z,.062,4.19,.066,'#222130')
 box(x,14.832,C,.36,.132,43.17,'#555058')
 for i in range(8):box(-46.844,10.826,C+(i-3.5)*5.941,1.64,4.152,.587,B,1.09)
 for i in range(7):
  z=C+(i-3)*5.941
  front(-47.326,11.28,z,5.54,3.772,'#242531')
  box(-46.74,14.694,z,1.66,.123,5.692,'#382e2a',.89,True,True)
  for dz in (-1.96,1.96):
   box(-47.02,14.509,z+dz,.271,.164,.336,'#817769')
  for h in [11.257,11.771]:box(-46.08,h,z,.049,.053,5.363,'#4f4b4d')
  for j in range(11):rod(-46.081,z+(j-5)*.494,11.24,.58,.018,'#33393b',4)
 box(-46.822,10.619,C,1.913,.667,43.18,B,1.052)
 box(-46.775,11.274,C,2.03,.111,43.363,'#a59f94')
 for s in [-1,1]:
  z=C+s*24.214
  box(-46.974,.01,z,1.358,6.117,6.616,'stone',1.06)
  box(-46.974,6.126,z,1.358,9.13,6.616,B,1.079)
  box(-46.91,6.09,z,1.61,.148,6.72,'#aaa7a2')
  box(-46.73,12.76,C+s*27.41,1.69,5.244,1.388,B,.99)
 front(-46.272,9.376,C+24.181,.761,4.409,'GymGlyph',1.1)
 # The entrance wall stops at the deep arch. Windows sit behind it, with a transom above the doors.
 for i in range(3):
  z=C+(i-1)*14.01;cx=-47.235
  front(cx,.016,z,14.143,4.865,'GymPane',.848)
  front(cx,6.338,z,14.133,3.712,'GymSkyGlass',.847)
  box(-46.992,4.852,z,.852,1.489,14.06,'brick',1.16)
  for h in [.05,2.713,4.824,6.304,8.65,10.05]:box(-47.121,h,z,.209,.103,14.023,'#302f37')
  for j in range(-4,5):
   p=z+1.56*j
   for y,h in [(.02,4.873),(6.302,3.723)]:box(-47.102,y,p,.14,h,.073,'#292c32')
   if not i%2:continue
   for dz in [-.129,.129]:rod(-46.922,p+dz,.823,1.359,.027,'#a8a49c',7)
   front(-47.005,1.189,p,1.523,.238,'DoorRed',.67)
 for i in range(-5,6):box(-46.878,.0,C+i*3.748,.574,.40,.316,'#68645d')
 # Elliptical clear opening with real intrados, abutments and curved brick header course.
 xf=-41.483;xb=-43.346;ym=2.394;top=12.106;R=7.289;rise=7.086;W=10.226
 for s in [-1,1]:
  z=C+s*(R+W)*.5
  box((xf+xb)/2,2.076,z,xf-xb,top-2.076,W-R,'brick',1.085)
  box((xf+xb)/2,.031,z,xf-xb+.177,2.1,W-R+.223,'stone',1.103)
  box((xf+xb)/2,2.088,z,xf-xb+.274,.181,W-R+.386,'#cbc7bd')
  box((xf+xb)/2,.034,z,xf-xb+.329,.416,W-R+.468,'#938e83')
  box(-45.302,11.527,C+s*9.83,4.012,.547,.66,B)
 for j in range(60):
  a=j*pi/60;b=(j+1)*pi/60
  def p(t,x,d=0):return(x,ym+(rise+d)*sin(t),C+(R+d)*cos(t))
  def h(t,x):return(x,top,C+R*cos(t))
  for x in [xf,xb]:
   pts=[h(a,x),h(b,x),p(b,x),p(a,x)]
   quad(*pts,B,1.084,[(z/4.3,(top-y)/4.3)for _,y,z in pts])
  quad(p(a,xf),p(b,xf),p(b,xb),p(a,xb),B,.77)
  quad(p(a,xf+.017),p(b,xf+.017),p(b,xf+.017,.185),p(a,xf+.017,.185),B,.72+.084*cos(5*j))
  beam(p(a,xf+.026,.207),p(b,xf+.026,.207),.026,'#843d31',5)
 box((xf+xb)/2,top-.01,C,xf-xb+.263,.159,2*W+.147,'#8e8d8a',1.04)
 box(-45.3,11.68,C,4.09,.397,20.18,'#63574d',.95,True,True)
 for s in [-1,1]:
  for i in range(2):
   z=C+s*(12.14+1.31*i)
   rod(-45.66,z,0,10.664,.132,'#863d2c',6)
 # Open stairs in the two end pavilions, with actual flights, rails and landings.
 part('13b 体育游泳馆 · 折返楼梯')
 for s in [-1,1]:
  z=C+s*16.697
  for xx in [-45.996,-42.949]:
   for dz in [-4.737,4.737]:box(xx,0,z+dz,.435,11.213,.418,S,1.01)
  for j in range(5):
   y=j*2.619
   box(-44.52,y,z,3.48,.194,9.692,S,1,True,True)
   box(-42.886,y+.155,z,.397,1.021,9.791,S,1.048)
   box(-42.811,y+1.174,z,.459,.064,9.869,'#808285')
   if j==4:continue
   direction=s*(-1 if j%2 else 1)
   for t in [-1,1]:box(-44.51,y+.149,z+t*4.727,3.52,.988,.37,S)
   for k in range(16):
    q=z+(k-7.5)*.403*direction
    box(-44.346,y+.096+k*.16369,q,2.301,.187,.406,'#a4a29d',.889,True,True)
    if k%2==0:rod(-43.188,q,y+.245+k*.16369,1.036,.022,'#363637',5)
   p=(-43.188,y+1.226,z-3.1*direction);q=(-43.188,y+3.823,z+3.1*direction)
   beam(p,q,.043,'#252930')
   for dz in [-1,1]:beam((-43.188,y+1.196,z+3.17*dz),(-43.188,y+1.196,z+4.64*dz),.037,'#343738')
  for i in range(5):
   rod(-42.96,z+(i-2)*2.281,11.518,.717,.034,'#343439')
  box(-42.96,12.235,z,.047,.041,9.701,'#373739')
 # Connecting landing, flagstone joints, and interrupted hedge outside the doors.
 plane(-43.21,C,9.285,42.42,.098,'stone',.97,[(0,0),(1.32,0),(1.32,5.95),(0,5.95)])
 for i in range(13):
  box(-41.303,.104,C+(i-6)*1.478,.483,.482,1.477,'Verge',.721)
  if i in [4,5,6,7,8]:continue
  box(-40.86,.098,C+(i-6)*1.478,.095,.42,1.452,'#78716a')
 for s in [-1,1]:
  for i in range(9):
   z=C+s*(8.88+i*1.293)
   for t in [-1,1]:rod(-39.718,z+t*.576,.084,.639,.031,'#807f74',7)
   box(-39.718,.724,z,.068,.066,1.165,'#998d75')
