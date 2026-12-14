"""Relief-mapped elevations. Split bays, pier returns and soffits are independent surfaces."""
from mesh import *
def band(x,y,z,w,h,mat,offsets,side=-1,tone=1.):
 # normalized widths, horizontal slices and offsets preserve the real crop on the projecting piers
 def u(d):return x+side*w*(d-.5)
 last=0
 for a,b,r in offsets:
  xx=u(a);X=u(b);q=z+side*r
  if abs(last-r)>.001:
   quad((xx,y+h,z+side*last),(xx,y+h,q),(xx,y,q),(xx,y,z+side*last),B,.74)
  quad((xx,y+h,q),(X,y+h,q),(X,y,q),(xx,y,q),mat,(tone,tone,tone*.98,tone*.98),[(a,0),(b,0),(b,1),(a,1)])
  if r>.05:
   quad((xx,y+h,z),(X,y+h,z),(X,y+h,q),(xx,y+h,q),B,.94)
   quad((xx,y,z),(X,y,z),(X,y,q),(xx,y,q),B,.58)
  last=r
def library(x,z,w,h,j):
 mat='LibEast' if j==1 else 'LibWest' if j==-1 else 'LibraryRear'
 # These positions are picked on the rectified 154-059/062 crops.
 if not j:
  piv=[.123+i*.08318 for i in range(10)];rw=.0295;H=32.93
 else:piv=[.169+i*.206 for i in range(4)];rw=.074;H=23.73
 spans=[];u=0
 for cx in piv:
  t=cx-(.074 if j else .0315);k=cx+(.074 if j else .0315)
  spans.extend([(u,t,.43),(t,k,.036)])
  u=k
  box(x+w*(.5-cx),H-1.68,z-.27,(k-t)*w+.11,.167,.815,W,.91)
  for i in range(4 if j else 6):
   a=8.1+i*3.90
   box(x+w*(.5-cx),a,z-.153,(k-t)*w,.094,.36,'#5a5960')
 spans.append((u,1,.43))
 band(x,7.83,z,w,h-7.83,mat,spans,-1,1.01)
 count=4 if j else 12
 for i in range(count+1):box(x+w*(i/count-.5),H,z-.48,.27,h-H,.23,'#2d2b32')
 box(x,H-.15,z-.32,w+.40,.27,.94,'#4d4a55')
 box(x,h-.21,z-.42,w+.69,.21,.92,K)
 cols=1 if j else 3
 for i in range(cols):
  a=x+(i-(cols-1)*.5)*w/cols
  face(a,.11,z-.01,w/cols,7.6,'NorthPlinth',.88,-1)
  for j1 in range(4):box(a+(j1-1.5)*(w/cols)*.208,.0,z-.15,.46,7.58,.31,'stone',.8)
 box(x,7.15,z-.22,w+.29,.52,.72,S,.88)
def gym():
 # north wall is set back behind a suspended screen with narrow graduated slots
 face(-87.06,5.37,-36.29,56.25,12.7,'GymNorth',1,-1)
 box(-87.06,9.44,-37.46,45.57,9.86,2.54,B)
 face(-87.06,9.46,-38.77,45.52,9.89,'GymMonolith',1.04,-1)
 for i in range(-7,8):
  H=5.44-.69*abs(i)
  box(-87.06+i*2.81,9.44,-38.806,.261,H,.15,'#29212a')
 for s in [-1,1]:
  x=-87.06+s*25.28
  for i in range(3):box(x+1.4*(i-1),5.3,-36.43,.079,12.48,.151,'#252426')
  for i in range(6):box(x,5.6+2.24*i,-36.43,4.98,.086,.167,'#38333b')
 box(-87.04,19.31,-36.46,45.89,.19,4.97,'#989093')
 for i in range(18):
  box(-87.09,0,-38.89-i*.36,9.72,5.24-i*.28,.38,'#99827d',.95+.049*(i%2))
  for s in [-1,1]:box(-87.09+5.12*s,0,-38.89-i*.36,.67,5.68-i*.28,.37,S)
 for i in range(10):
  x=-108.66+4.8*i
  if abs(x+87.06)<5:continue
  box(x,0,-38.66,.77,5.1,.77,S,.80)
 box(-87.06,4.92,-37.85,55.63,.5,3.33,S,.84)
def hall_rear(x,z,w,H,n):
 # 3 rows of tall windows above the low stone course
 for i in range(n):
  u=x-w/2+w/n*(.5+i);b=w/n
  face(u,.44,z-.067,b*.693,3.27,'RearPane',.74,-1)
  for f in range(3):
   y=4.84+3.96*f
   face(u,y,z-.054,b*.685,2.87,'RearPane',.87+.085*math.sin(i*7.79+f*4.87),-1)
   box(u,y+.09,z-.13,b*.715,.162,.31,'#48434c')
   for s in [-1,1]:box(u+s*.16*b,y,z-.095,.043,2.87,.10,'#2e2b32')
  if i:box(u-b/2,.46,z-.261,b*.22,H-.61,.59,B,.96)
  box(u,H-.84,z-.26,b*.78,.205,.661,'#e5e4df')
 box(x,4.05,z-.35,w+.013,.347,.64,S,.89)
 for s in [-1,1]:
  box(x+(w/2-1.24)*s,0,z-.4,1.44,H,.91,B)
