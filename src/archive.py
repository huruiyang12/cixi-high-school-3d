from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import numpy as np,io,re
from PIL import Image
from pathlib import Path
aux=Path('慈中漫游/建模资料')
with ZipFile(aux/'制作工程.zip','w',compression=ZIP_DEFLATED) as z:
 for p in Path('src').glob('*'):
  if p.is_file() and p.name not in ['verify_r2.py','validate.py','report.py']:z.write(p)
 for name in ['verify.cjs','package-lock.json','package.json','cal.json','P.npz','poses.json']:z.write('work/'+name)
 for path in Path('work/r2').glob('opt-*.jpg'):z.write(path)
 # The cached texture sources make a model rebuild possible without the original collection.
 for f in ['work/r4/mottoCam.json','work/r4/ref/t42.jpg','work/r4/ref/t52.jpg','work/r4/ref/times.json','work/r4/ref/badge.png','work/r4/ref/earth.jpg']:
  z.write(f)
 for f in ['geometry.json','poses.json','flight.json','orbit.csv','subtitle_samples.csv','subtitle_stats.json']:z.write('work/r2/'+f)
 for f in sorted(Path('work/tex').glob('*')):
  if f.suffix in ('.jpg','.png'):z.write(f,compress_type=ZIP_STORED)
 for f in sorted(Path('work/lens').glob('*.jpg')):z.write(f,compress_type=ZIP_STORED)
 frame_set=set()
 for script in ['borders','ground','finish','foliage','inscriptions','wetland','roofs','context','landscape','buildings','spray','envelope','vehicles']:
  frame_set.update(re.findall(r'1[4-6]\d_\d{3}',Path('src/'+script+'.py').read_text()))
 for f in sorted(frame_set):
  path=Path('work/frames/'+f+'.jpg')
  if path.exists():z.write(path,compress_type=ZIP_STORED)
 for name in ('A32.4','A50.4','A59.4','A65.4','A71.4','A102.9','A111.6','A118.6','A123.0'):
  z.write('work/r4/new/'+name+'.jpg',compress_type=ZIP_STORED)
 for name in ['class','B2.4']:
  f=Path('work/r4/new/'+name+'.jpg')
  if name=='class' and not f.exists():f=f.with_name('class-preview.jpg')
  img=Image.open(f).convert('RGB')
  if name=='B2.4':
   # Keep just the materials and furniture in a source image of the same proportions.
   img.paste((23,28,31),(0,0,img.width,round(img.height*.583)))
  img.thumbnail((1200,1500));buf=io.BytesIO();img.save(buf,'JPEG',quality=94)
  z.writestr('work/r4/new/'+('class-preview' if name=='class' else name)+'.jpg',buf.getvalue(),compress_type=ZIP_STORED)
 z.write('慈中漫游/慈溪中学校歌.m4a',compress_type=ZIP_STORED)
 b=Path('work/r3/before')
 z.write(b/'motion.json')
 for path in b.glob('*.png'):z.write(path)
 for path in b.glob('*.npy'):
  raw=np.load(path,mmap_mode='r')
  diff=np.empty_like(raw);diff[0]=raw[0];diff[1:]=np.diff(raw,axis=0)
  assert np.array_equal(raw,np.cumsum(diff,0,dtype=np.uint8))
  buf=io.BytesIO();np.savez_compressed(buf,d=diff)
  z.writestr(str(path.with_suffix('.npz')),buf.getvalue(),compress_type=ZIP_STORED)
 z.write(aux/'Three-LICENSE.txt','Three-LICENSE.txt')
with ZipFile(aux/'制作工程.zip') as z:
 assert z.testzip() is None
 print('verified',len(z.namelist()),'entries')
