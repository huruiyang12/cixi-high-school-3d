from PIL import Image,ImageEnhance,ImageDraw
import av,os,concurrent.futures,glob
def film(n):
 f=av.open(f'DJI_{n:04}.MP4');s=f.streams.video[0];s.thread_count=2
 d=s.duration*float(s.time_base)
 print(n, s.width,s.height,d,s.average_rate,flush=True)
 items=[]
 for i in range(4):
  t=d*(.04+i*.30); f.seek(int(t/float(s.time_base)),stream=s)
  a=next(f.decode(s)); im=a.to_image(width=416,height=234)
  im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.65)).enhance(1.4)
  ImageDraw.Draw(im).text((6,8),f'{n}  {a.time:.1f}',fill='white',stroke_fill='black',stroke_width=2,font_size=17);items.append(im)
 f.close()
 return items
with concurrent.futures.ThreadPoolExecutor(4) as p:
 for j in range(3):
  sheet=Image.new('RGB',(416*4,234*7))
  for i,row in enumerate(p.map(film,range(143+7*j,150+7*j))):
   for k,img in enumerate(row):sheet.paste(img,(416*k,234*i))
  sheet.save(f'work/sh{j}.jpg',quality=91)
