"""Make fixed architectural materials from surveyed planes, not viewer-dependent camera overlays."""
from measure_v2 import *
from textures import save,tex
import math
def patch(name,src,box,h=None,gain=1):
 a,b,c,d=box
 if type(src)==str:src=cv2.imread('work/r2/'+src+'.jpg')
 if h is None:h=d-b
 x=cv2.resize(src[b:d,a:c],(round((c-a)*h/(d-b)),h),interpolation=cv2.INTER_LANCZOS4)
 save(name,x.astype('f')*gain,97)
def architecture():
 # metre-to-texel projection on north walls, selecting faces that are not occluded by eaves or foreground trees
 a=measure('154_059',41,-77,-41,-77,0,42,'rear3')
 b=measure('154_062',43,-78,-43,-78,0,44,'rear')
 g=measure('154_056',-45,-36,-128,-36,0,25,'rearGym')
 e=measure('154_065',153,-76,45,-76,0,25,'rearEdu')
 # Remove foreground pole tracks using same-bay samples from adjacent sections of the wall.
 for r in [546,581,615]:
  a[233:354,r-2:r+2]=a[233:354,r-48:r-44]
 patch('LibraryRear',a,(133,63,694,344),646,1.02)
 patch('LibEast',b,(40,180,205,364),425,1.03)
 patch('LibWest',b,(657,183,824,364),418)
 patch('NorthPlinth',b,(43,368,201,432),194)
 patch('GymNorth',g,(143,82,701,188),301)
 patch('GymMonolith',g,(197,61,650,156),274)
 patch('HallNorth',e,(258,95,536,212),316)
 patch('SideHall',e,(905,100,998,211),228)
 # Clean rear glazing, repeat only if a region was hidden by a second wing.
 patch('RearPane',a,(377,242,409,274),108)
 a=measure('143_063',-158,-310,165,-310,-3,45,'northB',1750)
 patch('CampusNorthBlock',a,(773,94,1170,236),311,1.01)
 patch('CampusNorthWest',a,(199,186,681,252),169)
 patch('CampusNorthEast',a,(1222,145,1693,214),159)
 w=measure('154_032',-285,-290,-285,-24,-1,50,'westB',1660)
 patch('RoundWest',w,(330,211,436,266),195)
 patch('WestHospital',w,(1184,73,1290,282),412)
 patch('WestWard',w,(1322,196,1612,280),183)
 patch('WestNorth',w,(203,115,308,277),383)
 patch('WestSmall',w,(663,214,772,282),184)
 w2=measure('154_026',-290,-309,-290,32,0,75,'west1',1350)
 patch('BandSouth',w2,(790,174,823,260),290,.97)
 d=measure('154_020',-288,-362,-288,-300,-1,52,'dome',520)
 patch('Classical',d,(395,248,503,325),203)
 patch('ClassicalCentre',d,(274,234,335,350),274)
 east=measure('143_010',193,34,253,34,0,39,'east3',540)
 patch('RiverFlat',east,(63,71,394,323),450,1.04)
 east2=measure('143_039',190,-8,253,-8,0,37,'east1',650)
 patch('RiverBay',east2,(99,41,510,313),439)
 patch('TowerShade',east,(215,83,258,297),448,.98)
 # Separate tiles for wall, aging concrete, hedge, stone, gates
 save('EastBrick',tex('150_008',[[1174,34],[1200,38],[1204,124],[1179,117]],80,174))
 save('HedgeBox',tex('145_058',[[77,503],[620,504],[620,535],[77,535]],1000,59))
 save('NorthGreen',tex('154_062',[[441,290],[484,289],[484,309],[441,312]],122,60))
 save('TeamPitch',tex('145_083',[[262,577],[1348,577],[1572,886],[20,886]],1920,660))
 save('Hway',tex('154_026',[[625,245],[786,246],[785,274],[625,273]],402,70))
 # paving and east canal. Use four seamless high-frequency bands from measured colours.
 N=1024
 rng=np.random.default_rng(121)
 from scipy.ndimage import gaussian_filter
 for name,base,amp in [('asphalt',[77,68,75],5.1),('mulch',[34,42,36],5.6),('pavingR',[144,152,159],5.2),('Verge',[47,101,72],9.8),('quayside',[128,136,141],5.6),('Bark',[66,80,87],14.7)]:
  n=sum(gaussian_filter(rng.normal(size=(N,N)),sig,mode='wrap')*np.sqrt(x*y)*2.8 for x,y in [(1,1),(3,1) if name=='Bark' else (4,4),(22,3) if name=='Bark' else (23,23)] for sig in [(x,y)])
  im=n[...,None]*amp*.72+np.array(base)
  if name=='quayside':
   for i in range(8):
    im[i*128:i*128+6]*=.72
    for j in range(4):im[i*128:(i+1)*128,(i%2)*128+j*256:(i%2)*128+j*256+4]*=.7
  save(name,im,91)
if __name__=='__main__':architecture()
