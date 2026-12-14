from song import SONG
from pathlib import Path
import base64,hashlib,av,numpy as np,json
def audit():
 d=Path('慈中漫游');html=(d/'打开校园.html').read_bytes()
 def examine(path):
  with av.open(str(path)) as f:
   stream=f.streams.audio[0];h=hashlib.sha256();count=0
   for a in f.demux(stream):
    if not a.size:continue
    h.update(bytes(a));count+=1
   return dict(seconds=float(stream.duration*stream.time_base),packets=count,sha=h.hexdigest(),rate=stream.cctx.sample_rate)
 song=SONG.read_bytes()
 res=dict(original=examine(SONG),film=examine(d/'慈溪中学校歌.mp4'),bytes=len(song),sourceSHA256=hashlib.sha256(song).hexdigest(),separate=(d/'慈溪中学校歌.m4a').read_bytes()==song,embedded=base64.b64encode(song) in html,glbSync=base64.b64encode((d/'慈溪中学.glb').read_bytes())in html)
 with av.open(str(d/'慈溪中学校歌.mp4')) as f:
  frames=0;peak=0;energy=0
  for a in f.decode(audio=0):
   x=a.to_ndarray().astype('f');peak=max(float(np.max(np.abs(x))),peak);energy+=np.sum(x.astype(float)**2);frames+=a.samples
  res.update(samples=frames,peak=peak,rms_dbfs=float(10*np.log10(energy/(frames*2))))
 print(json.dumps(res,indent=1))
 assert res['original']['sha']==res['film']['sha'] and all([res['separate'],res['embedded'],res['glbSync']])
 Path('慈中漫游/建模资料/校歌验收.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':audit()
