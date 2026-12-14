"""A camera edit rendered from the same GLB as the interactive tour. All times in seconds."""
from check import *
from song import SONG
import json,os,subprocess,time,cv2,numpy as np,imageio_ffmpeg
from PIL import Image, ImageDraw,ImageFont
from collections import deque
# Source time for measurement-driven flight sections. Otherwise use a continuous 3D dolly.
cuts=[
(0,[-16,221,222],[3,187,181],[1,2,-47],[3,8,-55],46),
(11,[.126,4.367,12.177],[.023,4.037,10.343],[0,3.67,-9.71],[0,4.05,-10.3],48,'hall'),
(20,[5,8.15,151],[-.3,7.12,141],[0,7.5,115],[0,7.8,114],48),
(30,[.331,6.98,112.44],[.023,6.691,107.67],[.05,9.06,-18.45],[.14,9.047,-21.21],48.4),
(35,[.09,1.79,98.428],[.34,1.72,96.942],[.1,1.388,88.06],[.37,1.356,88.01],48),
(39,[-30.16,1.74,60.4],[-30.23,1.74,50.26],[-29.9,2.93,21],[-26.83,3.29,15.54],56),
(48,[-8.49,2.53,-4.483],[-6.9,2.18,-5.25],[.332,2.27,-11.18],[.29,2.17,-11.76],53),
(52.5,[-3.74,2.06,-6.983],[-8.729,2.264,-6.296],[-46.95,9.493,-6.32],[-46.39,9.13,-5.92],46.9),
(57,[-27.5,33.6,38.71],[-3.1,31.91,42.52],[2.71,20,-58],[0,19.25,-58],45),
(66,[40,68,93],[55,57.9,81],[105,15.7,-5],[104,17.14,-1],45),
(74,[-.48,1.64,11.22],[-.44,1.53,6.096],[-.53,1.58,-9.08],[-.51,1.41,-9.33],51,'gallery'),
(80,[.17,1.637,4.75],[-.19,1.391,2.321],[0,1.40,-4.74],[.234,1.41,-5.711],56,'class'),
(87,[1.319,1.288,-.234],[.339,1.538,.799],[-.28,2.319,5.818],[-.139,2.184,5.817],60,'class'),
(93,[3.993,1.65,4.711],[3.393,1.743,4.34],[-2.338,1.282,-2.367],[-1.291,1.356,-3.41],58,'math'),
(100,[61.95,4.33,-130.71],[59.86,4.819,-129.81],[45.689,.64,-129.913],[45.96,.94,-129.904],47.8),
(109,[40.31,1.73,-128.25],[29.4,1.67,-127.46],[.7,2.86,-113.96],[.68,2.34,-113.6],45),
(118,[10.44,38.31,-89.66],[20.92,55.23,-89.81],[4,0,-145],[15,.3,-157],52),
(126,[-44.222,2.081,-198.452],[-42.32,1.941,-194.932],[-20.96,2.9,-195.919],[-20.96,3.047,-195.88],45.32),
(135,1.1),
(145,[11.61,3.02,-100.4],[7.04,2.59,-107.1],[.3,2.29,-113.41],[.3,2.93,-113.78],58),
(154,[76.37,1.97,-37.784],[77.451,1.872,-37.794],[81.532,1.584,-42.475],[82.535,1.624,-43.021],57),
(158,[105.835,1.83,4.494],[102.89,1.81,3.97],[97.428,1.784,1.215],[95.221,1.726,2.64],63),
(163,53.6),
(172,[-1.87,2.67,-6.475],[.712,2.836,-6.994],[.21,4.11,9.58],[.713,4.334,11.77],58,'hall'),
(181,[-7.86,2.81,-3.623],[-7.309,2.53,-3.426],[-3.658,3.455,-10.291],[-3.59,3.741,-10.46],61,'hall'),
(190,[.166,6.772,111.018],[.308,7.479,104.433],[.3,8.92,-16.68],[.3,11.426,-19.201],47.55),
(198,[1.72,122,135],[3,214,219],[1,14,-40],[1,7,-43],46)
]
F=24;count=5041;out=Path('work/r4');still=out/'master2';still.mkdir(exist_ok=True)
def setup():
 src=Path('src/testscene.js').read_text().replace("from './","from '../src/")
 src="import {pathCamera} from '../src/flight.js';\n"+src
 src=src.replace(" window.ready=true",""" window.musicFrame=(id,v,t)=>{
  const y=window.cuts[id], lerp=(a,b,f)=>V(...a).lerp(V(...b),f);
  camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;
  camera.userData.room=y[6]||'';
  if(y.length===2)pathCamera(camera,window.flight.track,Math.min(63,y[1]+t-y[0]))
  else{
   const f=v*.78+.22*v*v*(3.-2.*v);
   camera.position.copy(lerp(y[1],y[2],f));
   camera.lookAt(lerp(y[3],y[4],f));camera.fov=y[5]-v*.85;
   camera.updateProjectionMatrix();camera.updateMatrixWorld(true)
  }
  flow.value=t;film.render(0,-1);return renderer.domElement.toDataURL('image/jpeg',.955).split(',')[1]};
 window.ready=true""")
 Path('work/anthem.js').write_text(src)
 subprocess.run(['work/node_modules/.bin/esbuild','work/anthem.js','--target=es2020','--bundle','--minify','--outfile=work/anthemBundle.js'],check=True,env={**os.environ,'NODE_PATH':str(Path('work/node_modules').resolve())})
 Path('work/anthem.html').write_text('<meta charset=utf-8><body><script>window.cams='+Path('work/r2/poses.json').read_text()+';window.cuts='+json.dumps(cuts)+';window.flight='+Path('work/r2/flight.json').read_text()+';</script><script src=anthemBundle.js></script>')
def title_card():
 img=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(img)
 f=lambda n:ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc',n)
 for x in range(0,540):d.line((0,1079-x,1920,1079-x),fill=(4,23,24,int(196*(1-x/540)**2)))
 d.text((122,821),'慈溪中学校歌',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Songti.ttc',81),fill='#fcfcf4',stroke_width=1,stroke_fill='#fcfcf4')
 d.text((125,943),'2022 届毕业典礼/2022 年 6 月',font=f(30),fill='#cee7d7')
 d.line((126,808,220,808),fill='#c3e2d0',width=3)
 return np.array(img)
def render(quick=False):
 setup()
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 movie=Path('work/r4/anthem-part.mp4')
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome',headless=True,args=opts)
  page=b.new_page(viewport={'width':960 if quick else 1920,'height':540 if quick else 1080})
  page.on('pageerror',lambda e:print('ERROR',e,flush=True))
  page.on('console',lambda m:print(m.text[:600]) if m.type=='error' else None)
  page.goto(Path('work/anthem.html').resolve().as_uri());page.wait_for_function('window.ready')
  if not quick:
   proc=subprocess.Popen([ff,'-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-','-i',str(SONG),'-map','0:v','-map','1:a','-c:a','copy','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,fade=in:0:34,fade=out:4980:61','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-threads','5','-preset','veryfast','-crf','17.5','-metadata','title=慈溪中学校歌，2022 届毕业典礼/2022 年 6 月','-metadata','comment=慈溪中学文蔚路校区 · 三维场景重建与校歌原声','-movflags','+faststart',str(movie)],stdin=subprocess.PIPE)
  started=time.perf_counter();banner=title_card();blend={i for i,c in enumerate(cuts) if c[0] in (11,20,30,48,66,74,80,87,100,118,135,154,163,172,190,198)}
  for idx,shot in enumerate(cuts):
   n0=round(shot[0]*F);n1=round(cuts[idx+1][0]*F) if idx+1<len(cuts) else count
   for n in ([n0,(n0+n1)//2,n1-1] if quick else range(n0,n1)):
    v=(n-n0)/(n1-n0)
    blob=base64.b64decode(page.evaluate('p=>window.musicFrame(...p)',[idx,v,n/F]))
    if n-n0 in [0,(n1-n0)//2,(n1-n0-1)]: (still/f'{idx:02}_{n:04}.jpg').write_bytes(blob)
    if quick:continue
    if 33<n<226 or idx in blend and n-n0<11:
     im=cv2.imdecode(np.frombuffer(blob,'u1'),1)
     if 33<n<226:
      w=min(1,(n-33)/27,(226-n)/44);p=banner[540:];a=p[:,:,3:4].astype('f')*w/255
      im[540:]=np.uint8(p[:,:,:3][:,:,::-1]*a+im[540:]*(1-a))
     else:
      # Short editorial dissolve at the start of a new section.
      w=(n-n0+1)/12
      im=cv2.addWeighted(prior,1-w,im,w,0)
     blob=cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,96])[1].tobytes()
    if n==n1-1:prior=cv2.imdecode(np.frombuffer(blob,'u1'),1)
    proc.stdin.write(blob)
   print(idx,n1,round(time.perf_counter()-started,2),flush=True)
  if not quick:
   proc.stdin.close();assert proc.wait()==0
   movie.replace("慈中漫游/慈溪中学校歌.mp4")
  b.close()
def contact():
 pictures=sorted(still.glob('*.jpg'))
 for j in range(0,len(pictures),24):
  img=Image.new('RGB',(1080,8*203))
  for i,p in enumerate(pictures[j:j+24]):
   a=Image.open(p).resize((360,203)); ImageDraw.Draw(a).text((5,5),p.stem,font_size=14,fill='white',stroke_width=1,stroke_fill='black');img.paste(a,(360*(i%3),203*(i//3)))
  img.save(out/f'takes{j//24}.jpg',quality=88)
if __name__=='__main__':
 render('quick' in sys.argv);contact()
