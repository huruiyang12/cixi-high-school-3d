import av,os,concurrent.futures,re,json
from PIL import Image, ImageEnhance
import numpy as np
times={
143:[0,6,10,17,21,25,30,35]+list(range(39,80,3)),144:[0,9],145:[0,10,18,26,32,40,45,50,58,66,76,83,89,94,106,112,115,117,119,121,124,127,131,135,140,145,151,157,161,165,169,173,177,180,183],
146:[0,9,15,20,24,28],147:[6,11],148:[0,9,14],149:[0,18,25,33],150:[0,8],151:[5],152:[0,8,11,14],153:[0,5,7],154:list(range(2,66,3)),155:[0,5],156:[0,10,14,17,21,25],157:[0,12,24],158:[1,5],159:[1],160:[126],161:[0],162:[0,4,9,16,23,31,38]}
for d in ('frames','small'):os.makedirs('work/'+d,exist_ok=True)
def grab(n):
 f=av.open(f'DJI_{n:04}.MP4');s=f.streams.video[0];s.cctx.thread_count=2
 a=np.array(re.findall(r'latitude: (.*?)\] \[longitude: (.*?)\] \[altitude: (.*?)\]',open(f'DJI_0{n}.SRT').read()),float);a=(a-[30.19,121.285,0])*[110860,96280,1]
 d={}
 for t in times[n]:
  k=f'{n}_{t:03}.jpg'
  f.seek(int((t+.1)/float(s.time_base)),stream=s)
  v=next(f.decode(s))
  N,E,H=a[min(len(a)-1,round(v.time*float(s.average_rate)))]
  d[k]=[E,N,H,v.time]
  if os.path.exists('work/small/'+k):continue
  im=v.to_image()
  im.save(f'work/frames/{k}',quality=97,subsampling=0)
  sm=im.resize((1600,900),Image.Resampling.LANCZOS)
  ImageEnhance.Contrast(sm).enhance(1.65).save('work/small/'+k,quality=96)
 f.close()
 print(n,len(d),flush=True)
 return d
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 poses={k:v for a in pool.map(grab,times.keys()) for k,v in a.items()};json.dump(poses,open('work/gps.json','w'),indent=2)
