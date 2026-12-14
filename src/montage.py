"""Outdoor details visible in the supplementary photo montage, locations approximate."""
from mesh import *
def banner(x,y,z,w,h,k):
 quad((x,y+h,z-w/2),(x,y+h,z+w/2),(x,y,z+w/2),(x,y,z-w/2),k)
def study(trees):
 part('37 国旗广场 · 石栏与踏步')
 stone='#d8d9d6'
 for j in range(4):
  box(.22,.05,-7.79+(3-j)*.367,4.879,.192*(j+1),.394,'Gcourt',1.31)
  box(.22,.201+j*.192,-7.57+(3-j)*.367,4.91,.048,.088,stone)
  for i in range(4):box(.22+(i-1.5)*1.214,.249+j*.192,-7.79+(3-j)*.367,1.205,.006,.365,'Gcourt',1.29)
 for s in [-1,1]:
  for j in range(4):
   x=.22+s*2.63;z=-12.65+j*1.48
   rod(x,z,1.49,.201,.121,stone,8)
   beam((x,1.68,z),(x,1.921,z),.129,stone,8,r2=.027)
   if j<3:
    box(x,.825,z+.734,.133,.31,1.389,stone)
    box(x,1.138,z+.734,.168,.05,1.382,stone)
    for n in [-.36,0,.36]:rod(x,z+.734+n,1.15,.36,.056,stone,7)
  for j in range(5):
   z=-7.936+.298*j;h=1.31-.239*j
   box(.22+2.534*s,.06,z,.214,h,.319,stone)
   beam((.22+2.534*s,h+.17,z-.15),(.22+2.534*s,h-.069,z+.151),.12,stone,8)
 banner(-2.507,.858,-10.406,3.814,.345,'FlagSquare')
 banner(2.99,.858,-10.406,-3.814,.345,'FlagSquare')
 rod(.15,-10.33,.819,.083,.344,'#adabaa',18)
 rod(.15,-10.33,.902,.098,.25,'#b4b5b7',16)
 # Visible to players looking east towards the dormitory wall
 part('38 操场围网 · 顽强拼搏 超越自我')
 for j in range(25):
  z=-242.16+j*3.844
  rod(-20.932,z,.048,4.53,.049,'#375549')
 for y in [.17,1.26,2.37,3.48,4.416]:
  beam((-20.932,y,-242.16),(-20.932,y,-149.9),.025,'#345340')
 for i in range(8):
  z=-195.63+(i-3.5)*2.91+(-1.288 if i<4 else 1.288)
  box(-20.96,2.66,z,.064,1.599,1.409,'#3a737b')
  banner(-20.997,2.68,z,1.38,1.552,'FieldText%d'%i)
 # Garden between two red brick teaching blocks. Keep principal circulation clear.
 part('39 庭院花架 · 木格顶与石座')
 x=99.65;z=2.34;oak='SeatOak';pole='#4a4034'
 plane(x,z,17.8,10.84,.155,'Gway')
 for s in [-1,1]:
  zz=z+s*2.36
  for i in range(4):
   xx=x+(i-1.5)*3.91
   box(xx,.16,zz,.541,.612,.54,'Gcourt')
   box(xx,.725,zz,.62,.128,.62,'Bborder')
   box(xx,.819,zz,.263,2.382,.263,oak,.655)
   plane(xx,zz,1.56,1.89,.162,'shade')
  box(x,3.03,zz,13.2,.202,.211,pole)
  for j in range(3):
   xx=x+(j-1)*3.91
   box(xx,.155,zz,3.61,.419,.486,'Gcourt',.95)
   box(xx,.571,zz,3.44,.084,.549,oak,.72)
  box(x,3.223,z+s*1.3,13.3,.171,.152,pole)
 for j in range(35):
  box(x+(j-17)*.391,3.389,z,.131,.19,6.31,oak,.65)
 for j in [-1,1]:
  for i in [-1,0,1]:trees.append((x+i*4,z+j*6.652,1.893,1.941,3))
 # The 00:59 deck. Mesh back chairs and folded cantilever parasols.
 part('40 树荫露台 · 桌椅与收伞')
 x=81.45;z=-42.23
 plane(x,z,13.7,9.727,.164,'DeckOak')
 for sg in [-1,1]:
  cx=x+sg*3.336
  box(cx,.969,z,2.2,.082,1.366,'#383532')
  plane(cx,z,2.037,1.202,1.054,'#586263')
  for s in [-1,1]:
   for t in [-1,1]:
    rod(cx+s*.94,z+t*.573,.169,.8,.032,pole)
    a=cx+s*.564;b=z+t*1.098
    box(a,.607,b,.511,.058,.498,pole)
    for u in [-1,1]:
     for v in [-1,1]:rod(a+u*.22,b+v*.21,.167,.483,.027,pole)
     beam((a+u*.22,.641,b+.21*t),(a+u*.236,1.222,b+.31*t),.027,pole,5)
    for k in range(13):box(a,.687+k*.041,b+(.216+.007*k)*t,.467,.033,.046,'#483f3a')
    plane(a,b,1.073,1.13,.17,'shade')
  a=cx+sg*1.53;b=z-2.634
  box(a,.168,b,.825,.149,.882,'Bborder')
  for i in range(16):
   def arc(t):return a-1.56*sg*(1.-cos(1.62*t)),.314+2.93*sin(1.76*t),b+.875*t
   beam(arc(i/16),arc((i+1)/16),.052,'#60554b',8)
  x1,h,z1=arc(1.)
  for j in range(24):
   def pt(t,d):
    rad=[.031,.294,.191,.284][d]*(1.+.192*(t%2));phi=t*pi/12+.076*d
    return x1+rad*cos(phi),h-[0,.44,1.499,2.246][d],z1+rad*sin(phi)
   for k in range(3):quad(pt(j,k),pt(j+1,k),pt(j+1,k+1),pt(j,k+1),'#788676',.925 if j%2 else .638)
  rod(x1,z1,h-1.49,.109,.23,'#adab92',16)
 # Rings of red film, twin handles, jambs at the administrative portico.
 part('41 正门玻璃门与防撞条')
 for j in range(6):
  x=.414+(j-2.5)*1.015
  box(x,3.964,-50.175,.99,2.97,.061,'#252d32')
  face(x,3.975,-50.139,.975,2.929,'DoorGlass',.81,1,[(j/6,0),((j+1)/6,0),((j+1)/6,1),(j/6,1)])
  for a in [-1,1]:box(x+a*.487,3.964,-50.107,.038,3.011,.087,'#88877f')
  face(x,5.172,-50.128,.937,.166,'DoorRed',1.14)
  xx=x+(.321 if j%2==0 else -.321)
  rod(xx,-50.006,4.59,1.33,.019,'#cccbc6',9)
  for y in [4.702,5.825]:beam((xx,y,-50.136),(xx,y,-50.),.023,'#b4b4b4',7)
