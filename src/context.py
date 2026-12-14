from mesh import *
from buildings import baywall
def side(x,z,w,y,h,mat,sg=1,shade=1):
 a=z+w*.5*sg;b=z-w*.5*sg
 quad((x,y+h,a),(x,y+h,b),(x,y,b),(x,y,a),mat,shade)
def north():
 part('22 北邻 · 主楼及两院')
 # First row seen beyond the track fence in 0143 / 0154. Each block has its own elevation.
 for x,w,h,z,mat in [(-76,96,17.75,-321,'CampusNorthWest'),(21,76,33.23,-321,'CampusNorthBlock'),(112.5,90.5,19.0,-325,'CampusNorthEast'),(-57,60,19.23,-373,'CampusNorthWest'),(108,91,19.0,-371,'CampusNorthEast'),(90,62,19.0,-408,'CampusNorthEast')]:
  box(x,-.23,z,w,h+.23,16.2,B)
  f=z+8.14
  face(x,.03,f,w,h-.1,mat,1.05)
  for i in range(1,round(w/4)):
   u=x+(i/round(w/4)-.5)*w
   if mat=='CampusNorthBlock' and abs(u-x)<10:continue
   box(u,3.72,f+.146,.46,h-4.62,.32,B,.93)
  box(x,3.56,f,w+.34,.23,.68,'#cdc7bb')
  baywall(x,z-8.12,w,.01,h-2,round(w/4),round(h/4),-1)
  if x==21:
   hip(x,z,w+3.21,21.72,h+.1,3.22)
   box(x,0,f+.22,16.81,25.65,1.67,'#434449')
   face(x,.12,f+1.11,16.41,25.40,'CampusNorthBlock',1.02,1,[(.395,.23),(.618,.23),(.618,1),(.395,1)])
   for k in range(11):box(x-8+k*1.6,.13,f+1.18,.094,25.36,.13,'#57555b')
  elif x<-25:hip(x,z,w+3.49,19.53,h+.06,2.73)
  else:hip(x,z,w+2.79,18.83,h+.06,2.34,depth=6.36)
  for sx in [-1,1]:
   side(x+sx*(w/2+.01),z,12.46,1.1,h-2.7,'CampusNorthWest',sx,.9)
 for x in [-22,63,-122,146]:
  box(x,-.23,-348,8.01,10.44,47.8,B)
  plane(x,-348,8,47.8,10.23,'concrete',1.19)
 for j in range(87):
  x=-128+j*3.18
  box(x,.0,-301,.34,2.4,.34,B)
  face(x+1.52,.29,-300.95,2.86,1.97,'iron',1)
 # roof parapets and utility strip
 for i in range(10):box(114+3.15*i,19.86,-372,2.69,1.5,2.2,'#aaa9a1')
def east():
 part('23 河东 · 住宅与庭院')
 for col in range(2):
  x=221.05+col*69.48
  for j in range(8):
   z=87.4-j*47.41+(13.2 if col==1 else 0)
   if j==0 and col>0:continue
   # roughly forty-two metres wide per building, two bays about a recessed circulation core.
   w=41.7 if j else 37.2;h=31.45+(.8 if j%3==0 else 0)
   box(x,-.42,z,w,h+.42,12.4,'#964f55',.94)
   box(x,0,z,w+.16,8.73,12.56,S,.92)
   for s in [-1,1]:
    f=z+6.35*s;tex='RiverFlat' if (j+col)%2 else 'RiverBay'
    if col>0 or s<0:
     face(x,.26,f,w,h-.32,tex,.96 if s>0 else .81,s)
    else:
     # Window and balcony rhythm from the 0143 east bank rectification.
     # Seven rendered split bays per paired section with recessed common corridors.
     for half in [-1,1]:
      ax=x+half*w*.239
      box(ax,.13,f+.03,w*.392,h-.16,.96,'#9e5055',1.04)
      box(ax,.0,f+.04,w*.395,8.82,.98,S,.95)
      for u in [-.086,.086]:
       box(ax+u*w,8.77,f+.56,.57,h-8.77,.31,'#9e4e53')
       box(ax+u*w,0,f+.56,.57,8.77,.31,S)
      for floor in range(9):
       base=.91+3.44*floor
       stone=floor<3
       for side1 in [-1,1]:
        cx=ax+w*side1*.124
        face(cx,base,f+.531,w*.064,1.81,'pane',.81+.22*math.cos(floor*5.9+j*4+cx))
        box(cx,base-.1,f+.68,w*.068,.16,.42,'#bbb0ac' if stone else '#93454c')
        box(cx,base+1.82,f+.64,w*.067,.11,.30,'#77615e' if not stone else '#d3c5b9')
       face(ax,base-.69,f+.522,w*.143,2.84,'#3d292e')
       face(ax+.95,base-.6,f+.543,1.8,2.45,'RearPane',.82)
       box(ax,base-.91,f+.857,w*.145,.31,.97,'#a2998c' if stone else '#813942')
       box(ax,base-.68,f+1.21,w*.142,.39,.12,'#4d4546')
       box(ax,base+.104,f+1.21,w*.142,.06,.071,'#605658')
       for q in [-1,0,1]:box(ax+q*1.85,base-.32,f+1.21,.07,.451,.06,'#564548')
     for q in [-1,0,1]:
      center=x+q*w*.459
      for floor in range(9):
       t=.16+floor*3.45
       face(center,t,f+.094,w*.068,2.98,'RearPane',.72)
       box(center,t,f+.39,w*.068,.38,.89,'#3b2f34')
     box(x,8.71,f+.11,w,.18,1.4,'#d2c3b7')
    for k in [-1,1]:
     a=x+10.53*k
     for fl in range(8):
      box(a,2.91+fl*3.41,f+s*.16,4.1,.10,.43,'#423237',.9)
     box(a,31.39,z,7.62,1.72,6.26,'#8e6061')
     box(a,33.05,z,7.94,.26,6.56,'#af9995')
    # narrow end wall, floor bands and services
    a=x+s*(w/2+.14)
    box(a,.01,z-.32,.87,31.35,8.41,'#994f56',.92)
    box(a,.0,z-.32,.91,8.71,8.8,S,.92)
    for q in [8.67,14.61,20.65,26.82]:
     box(a+s*.4,q,z,.315,.17,10.16,'#7e444b')
    for q in [1,2,3,4,5,6,7,8]:
     side(a+s*.46,z-5.15,.81,3.32*q,1.77,'RearPane',s,.92)
    # metal pergola atop the two stair towers
    for q in [-8,8]:
     box(x+q,32.58,z+3.1*s,.35,1.67,.37,'#7c686c')
    for q in range(6):box(x-16.5+q*6.6,31.25,z+5.63*s,.19,2.97,.29,'#745b60')
    box(x,34.11,z+s*5.62,34.48,.27,.5,'#6a5058')
   box(x,h,z,w+.57,.32,13.12,'#9b8783')
   plane(x,z,w-.68,11.61,h+.36,'concrete',.8)
   for sx in [-1,1]:
    box(x+sx*9.11,34.21,z,16.52,.38,10.07,'#918284')
    for m in range(4):
     plane(x+sx*9.11,z+(m-1.5)*2.18,13.41,1.67,34.414,'collector',.76)
    for m in range(4):
     box(x+sx*9.11,34.417,z+(m-1.5)*2.24,14.71,.16,.16,'#70666b')
   plane(x,z+12.95,52.86,4.77,.02,'pavingR',1.15)
   plane(x,z+24,37.39,1.45,.02,'pavingR',1.02)
   if j==0:
    box(x,-.2,z+7.64,41.67,5.48,6.72,S)
    for u in range(11):box(x-17.4+3.48*u,0,z+11.14,2.87,4.09,.09,'#3a3032')
   for sx in [-1,1]:plane(x+sx*24.25,z,3.92,47.3,.005,'pavingR',.97)
 # far bank walk and retaining blocks
 for x in [193.19,256.82,323]:plane(x,-121.35,5.71,457.39,.053,'pavingR')
 plane(251.22,-116.61,8.92,452.35,.043,'asphalt',1.04)
 for i in range(12):
  x=361.76+(i%2)*66;z=-364+i*39.2
  box(x,-1,z,65,28.2,21,'#aa6864')
  face(x,0.3,z+10.61,64.89,26.7,'CampusNorthWest')
  side(x-32.51,z,19.99,.11,26.94,'RiverBay',-1)
  plane(x,z,61,19,27.22,'concrete')
def westblock(x,z,w,d,h,f,s,shade=.94):
 box(x,-.52,z,w,h+.52,d,'#c3bdb2',shade)
 for sg in [-1,1]:
  side(x+sg*(w*.5+.03),z,d,.11,h-.29,f,sg,shade)
  face(x,.08,z+sg*(d*.5+.04),w,h-.24,s,shade,sg)
  box(x,h-.44,z+sg*d*.5,w+.64,.43,.44,'#d0d0cc')
  box(x+sg*w*.5,h-.44,z,.46,.43,d+.51,'#cfcbca')
 plane(x,z,w-.44,d-.44,h+.025,'concrete',1.07)
 box(x-2.44,h,z,w*.55,1.57,d*.22,'#a9a59d')
 for i in range(max(1,round(w/12))):box(x-w*.3+i*7.43,h,z+d*.31,2.38,1.37,1.81,'#ddd9d1')
def west():
 part('27 高架以西 · 城市轮廓')
 westblock(-319,-244.9,64.4,17.04,34.7,'WestNorth','BandSouth')
 westblock(-309,-211.8,29,49.22,11.3,'RoundWest','WestSmall')
 westblock(-310,-279,36,51.7,11.88,'WestWard','BandSouth')
 for i in range(22):
  a,b=pi*i/22,pi*(i+1)/22
  def arc(t,h,r=20):return (-318+r*cos(t),h,-211+r*sin(t))
  for k in range(3):
   y=1.2+k*3.42
   quad(arc(a,y+2.69),arc(b,y+2.69),arc(b,y),arc(a,y),K,.81)
   quad(arc(a,y+3.45,20.4),arc(b,y+3.45,20.4),arc(b,y+2.71,20.4),arc(a,y+2.71,20.4),S)
   beam(arc(a,y),arc(a,y+2.78),.095,S,4)
  quad(arc(a,11.56),arc(b,11.56),(-318,11.56,-211),(-318,11.56,-211),'#545462')
 westblock(-309.8,-179.11,40,17.45,14.72,'WestSmall','WestWard')
 westblock(-339.21,-112.11,64,51.62,13.43,'WestWard','BandSouth')
 westblock(-337.8,-87.4,66.6,20.06,37.73,'WestHospital','BandSouth')
 westblock(-335.88,-46,49.72,53.14,18.59,'WestWard','WestWard')
 westblock(-335,119,67.9,21.6,39.62,'WestNorth','BandSouth')
 westblock(-311.5,-354.6,56.7,17.72,19.61,'Classical','Classical')
 westblock(-331.51,-356.1,18.73,23.65,25.49,'ClassicalCentre','ClassicalCentre')
 x=-331.4;z=-356.11
 for i in range(28):
  a=2*pi*i/28;b=2*pi*(i+1)/28
  def pt(a,t):
   r=7.4*cos(t)
   return (x+r*cos(a),27.03+9.8*sin(t),z+r*sin(a))
  for j in range(8):
   t=j*pi/16;u=(j+1)*pi/16
   quad(pt(a,t),pt(b,t),pt(b,u),pt(a,u),'#b6b4ac',.77+.12*sin(a)+.14*sin(u))
   if i%2==0:beam(pt(a,t),pt(a,u),.08,'#76757a',4)
 rod(x,z,25.02,2.15,7.57,'#ede9e0',28);rod(x,z,36.68,3.51,.21,'#8e8982')
 for j in range(6):
  z=-513+j*99.7
  for k in range(2):
   westblock(-435-k*79,z-12*k,42.21,24.28,38+11*math.cos(j*.82+k),'BandSouth','WestNorth',.9)
 # high-rise estate seen behind the north campus
 for j in range(9):
  x=-514+40.73*j;z=-534-26.48*sin(j*.74)
  westblock(x,z,36.98,20.11,57.78+7.04*cos(j),'residential','residential',.91)
 for j,x in enumerate([205,244]):
  box(x,-1,-372,27.38,52,31.12,'#444451' if j else '#a5a6a3')
  for i in range(12):
   box(x+i*2.19-12.17,0,-356.13,1.62,50.87,.58,'#393d4c')
   box(x+i*2.19-12.17,0,-355.87,.57,51.1,.53,'#676477' if j else W)
   box(x-13.74,0,-359.1-i*2.38,.61,51.02,1.23,'#3b3c45')
  for j1 in range(13):
   box(x,3.87*j1,-355.51,27.19,.15,.16,'#575c67' if j else '#ccccbd')
  box(x,51,-372,14,2.02,14,'#88858a')
def roadway():
 part('28 高架 · 路面与隔音屏')
 # parapet panels, expansion gaps, ramp piers
 for x in [-186.62,-224.03]:
  for j in range(44):
   z=-533+j*24
   side(x,z,24.1,11.8,3.06,'Hway',1,.91)
   for i in range(5):box(x+0.035,11.74,z+4.8*i-12,.12,3.25,.16,'#babdb7')
   box(x,14.9,z,.22,.15,24,'#b9b8b5')
   box(x,10.06,z,.18,.35,23.98,'#a6a59c')
   box(x+(-7.89 if x>-200 else 8),9.13,z,15.81,1.31,2.64,'#8a8683')
 for x in [-178.32,-232.14]:
  plane(x,-98,14.61,1001,.05,'asphalt',.92)
  for j in range(3):plane(x-5.46+j*5.39,-98,.19,1001,.077,'#ccccc1')
  for j in range(44):
   z=-531+j*23.61
   rod(x, z,.0,8,.084,'#727977',5);beam((x,7.98,z),(x+2.36,8.7,z),.059,'#808782',4)
   box(x+2.1,8.61,z,1.26,.127,.43,W)
   xx=x+(3.8 if j%2 else -2.3)
   box(xx,.15,z,1.86,.94,4.4,W if j%3 else '#202732')
   box(xx,1.09,z,1.61,.46,2.65,'#404449')
