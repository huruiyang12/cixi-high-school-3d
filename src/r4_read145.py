from pathlib import Path
import av,json,os
from PIL import Image,ImageDraw,ImageEnhance
def frames():
 out=Path("work/r4/ref");out.mkdir(parents=True,exist_ok=True)
 f=av.open("DJI_0145.MP4");v=f.streams.video[0];v.cctx.thread_count=5
 print(v.average_rate,v.cctx.width,v.cctx.height)
 # decode continuous segment, pick the first actual PTS >= requested time
 req=iter([28,30,31,32,33,34,35,36,37,38,39,39.5,40,40.5,41,41.5,42,42.5,43,43.5,44,45,46,47,48,50,52,56])
 t=next(req);f.seek(int(27/v.time_base),stream=v)
 sheet=Image.new('RGB',(1248,7*176));j=0;timing={}
 for fr in f.decode(v):
  if fr.time<t:continue
  im=fr.to_image()
  a=ImageEnhance.Contrast(im.resize((312,176))).enhance(1.6)
  ImageDraw.Draw(a).text((6,4),str(round(fr.time,2)),fill='white',stroke_fill='black',stroke_width=1,font_size=17)
  sheet.paste(a,(j%4*312,j//4*176));j+=1
  print(t,fr.time,flush=True);timing[str(t)]=fr.time
  im.save(out/f't{t}.jpg',quality=98,subsampling=0)
  t=next(req,None)
  if t is None:break
 sheet.save(out/'track.jpg',quality=91)
 (out/'times.json').write_text(json.dumps(timing))
if __name__=='__main__':frames()
