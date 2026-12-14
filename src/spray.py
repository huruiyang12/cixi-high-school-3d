"""Alpha cut-outs of branching shoots. Luminance variation comes from the flight's crown samples."""
import numpy as np,cv2,math,random
from math import sin,cos,pi
def spray(i,img):
 r=random.Random(197*i+872)
 N=img.shape[0];rand=r.uniform
 leaf=8<=i<12;willow=i in (12,13)
 field=cv2.GaussianBlur(img.astype('f'),(11,11),4)[:,:,1]
 q=np.percentile(field,[15,80]);field=np.clip((field-q[0])/(q[1]-q[0]+.1),0,1)
 out=np.zeros((N,N,4),'uint8')
 green=r.choice([(42,91,60),(40,87,58),(34,89,57),(46,85,53),(44,100,70),(30,82,45)]) if not leaf else (31,97,62)
 out[:,:,:3]=green
 def line(x,y,a,b,th):
  cv2.line(out,(int(x),int(y)),(int(a),int(b)),(43,61,61,255),th,cv2.LINE_AA)
 def foliage(x,y,l,w,theta,shade):
  if min(x,y,N-x,N-y)<l+4:return
  u=l*cos(theta);v=l*sin(theta);b=-w*sin(theta);c=w*cos(theta)
  m=.68+.38*field[int(y),int(x)]+.16*(.6-y/N)
  tone=shade*m*rand(.68,1.34)
  C=tuple(int(min(255,max(3,d*tone))) for d in green)+(255,)
  pts=np.int32([[x-u*.83,y-v*.83],[x-u*.36+b*.75,y-v*.36+c*.75],[x+u*.28+b,y+v*.28+c],[x+u,y+v],[x+.19*u-.71*b,y+.19*v-.71*c],[x-.51*u-.54*b,y-.51*v-.54*c]])
  cv2.fillConvexPoly(out,pts,C,cv2.LINE_AA)
  if l>5.7:cv2.line(out,(int(x-u*.71),int(y-v*.71)),(int(x+u*.74),int(y+v*.74)),tuple(int(d*.69) for d in C[:3])+(255,),1,cv2.LINE_AA)
 if willow:
  for j in range(31):
   x0=rand(56,N-56);y0=rand(25,89)
   a=x0;b=y0
   for k in range(r.randint(22,39)):
    xx=x0+sin(k*.19+j)*14+rand(-3,3);yy=y0+8.5*k
    line(a,b,xx,yy,1);a=xx;b=yy
    for d in [-1,1]:foliage(a+rand(1,7)*d,b+5,rand(8,16),rand(1.3,3.4),pi/2+d*rand(.24,.67),rand(.67,1.34))
 else:
  shoots=[]
  def sprig(x,y,theta,L,d):
   a=x+L*cos(theta);b=y+L*sin(theta)
   if d>=2:line(x,y,a,b,1 if d<4 else 2)
   if d<3:shoots.append((a,b,theta,L,d))
   if d==0:return
   for j in range(3 if d>=2 else 2):
    t=theta+(j-1)*rand(.51,.94)+rand(-.25,.25)
    sprig(a,b,t,L*rand(.55,.75),d-1)
  if leaf:
   for k in [-1,0,1]:sprig(N*.5,N*.82,-pi*.5+.57*k,rand(83,127),4)
   for k in [-1,1]:sprig(N*.5,N*.82,-pi*.5+.74*k,rand(49,66),3)
  else:
   for j in range(8):sprig(N*.5,N*.5,2*pi*j/8,rand(35,72),4)
   for j in range(6):sprig(N*.5,N*.5,2*pi*j/6,rand(8,32),3)
  r.shuffle(shoots)
  for idx,(x,y,t,L,d) in enumerate(shoots):
   luma=.82+.40*idx/len(shoots)+rand(-.14,.12)
   for k in range(6 if leaf else 11):
    a=x+r.gauss(0,8+4*d);b=y+r.gauss(0,8+d*5)
    foliage(a,b,rand(4.3,9.6) if leaf else rand(3.1,7.7),rand(1.9,4.1) if leaf else rand(1.8,3.58),t+rand(-1.34,1.34),luma)
 return out
