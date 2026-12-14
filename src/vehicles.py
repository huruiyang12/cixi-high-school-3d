"""Whole vehicles in lane coordinates. Translation and direction belong to the instance."""
from mesh import *
import mesh
def automobile(livery,style=0):
 length=2.19 if style==0 else 2.34
 roof=1.48 if style==0 else 1.72
 # A closed sill, glazing wedge and wheel hubs, in the vehicle's local basis.
 box(0,.218,0,1.82,.626,length*2,livery,.92,True,True)
 box(0,.25,0,1.86,.18,length*2.025,'#494b50')
 for s in [-1,1]:
  tail=1 if s>0 else -1
  z=tail*(1.46 if s>0 else (1.64 if not style else 2.07))
  roofz=tail*(.65 if s>0 else (1.2 if not style else 1.74))
  quad((-.753,roof,roofz),(.753,roof,roofz),(.898,.84,z),(-.898,.84,z),'#39444e')
  quad((s*.755,roof,.65),(s*.755,roof,-(1.2 if not style else 1.74)),(s*.898,.831,-(1.64 if not style else 2.07)),(s*.898,.831,1.46),'#242b33')
  box(s*.79,.84,-.27,.07,roof-.84,.054,'#494b4e')
  box(s*.60,.56,length+.026,.43,.16,.076,'#e8dec3')
  box(s*.60,.58,-length-.026,.44,.2,.072,'#9a3332')
  for d in [-1,1]:
   z=d*length*.635
   beam((s*.77,.31,z),(s*.952,.31,z),.304,'#23242a',8)
   for j in range(8):
    def at(i,r):return (s*.954,.31+r*cos(i*pi/4),z+r*sin(i*pi/4))
    quad(at(j,.302),at(j+1,.302),at(j+1,.17),at(j,.17),'#27272c')
    quad(at(j,.17),at(j+1,.17),at(j,0),at(j,0),'#a1a1a0')
 box(0,roof-.025,-(.275 if not style else .545),1.534,.066,1.905 if not style else 2.42,livery,1.08)
def traffic():
 rng=random.Random(544)
 palettes=['#c5c3bd','#d7d2c9','#42454a','#7b8389','#352e34','#924743','#58545a','#c8c8c0']
 for j,paint in enumerate(palettes):
  part('Traffic%02d'%j)
  automobile(paint,j in (2,3,7))
 for side in [-1,1]:
  for lane in range(3):
   x=-205+side*(4.7+lane*4.85)
   count=[19,23,22][lane];stride=1070/count
   for i in range(count):
    z=-617+(i+rng.uniform(.16,.81))*stride
    k=rng.choices(range(8),[4,5,4,2,4,1,2,3])[0]
    name='Traffic%02d'%k
    # The z sign of the local basis always follows driving direction.
    mesh.copies[name].append(([x,11.569,z],[0.,0.,0.,1.] if side>0 else [0.,1.,0.,0.],[1.,1.,1.]))
