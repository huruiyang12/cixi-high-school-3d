from check import *
from pathlib import Path
from time import perf_counter
import subprocess,imageio_ffmpeg,os,json
from PIL import Image
def build():
 src=Path('src/tour.js').read_text()
 src=src.replace('frame(performance.now());window.ready=true;',"""window.makeShot=async function(i,n,total,raw=false){
 let k=stops[i][2];
 if(i!==current||!n){select(i,false,false);const a=keys[k]?film.preload(k):null;while(a&&!a.image)await new Promise(r=>setTimeout(r,25))}
 flow.value=(n+i*total)/24;t=duration*n/total;motion();
 let m=n/total;
 if(raw){
  camera.userData.room="";
  const shots=[
  [[-3,204,217],[7,182,185],[6,5,-46]],
  [[-2,7.85,149],[.53,7.45,142],[0,7.8,115]],
  [[.218,6.88,112.22],[.13,6.99,109.28],[.11,9.08,-17.4]],
  [[-30.16,1.72,60],[-30.06,1.72,54],[-22,4,-9]],
  [[-28,31,47],[2,32,48],[0,19,-56]],
  [[-2.207,2.51,-7.331],[-5.83,2.34,-5.862],[-46.31,9.84,-6.178]],
  [[156.98,24.8,66.2],[158.2,21.7,45.3],[170.7,3.2,-11]],
  [[176.31,5.67,68.4],[177.31,5.23,45.41],[188.62,4.11,-19.1]],
  [[29,5.1,-129],[21,4.1,-128],[1.2,3.7,-116.5]],
  [[26,22,-169],[-3,19,-161],[0.1,16,-72]],
  [[24,52,-133],[24,55,-176],[-156,12,-204]],
  [[-130,80,-292],[-107,72,-277],[-20,9,-69]]
  ];
  const [from,to,aim]=shots[i];
  camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;camera.fov=43-1.65*m;
  camera.position.fromArray(from).lerp(V(...to),m);camera.lookAt(...aim);
  camera.updateProjectionMatrix();
 }
 film.render(raw||!keys[k]?0:(i===0?.89:.935));
 return canvas.toDataURL('image/jpeg',.948).split(',')[1];
};window.ready=true;""")
 Path('work/motion.js').write_text(src.replace("from './","from '../src/"))
 Path('work/film.js').write_text(Path('src/scene.js').read_text().replace("from './tour.js'","from './motion.js'").replace("from './render.js'","from '../src/render.js'").replace("from './rooms.js'","from '../src/rooms.js'").replace("from './trees.js'","from '../src/trees.js'"))
 subprocess.run(['work/node_modules/.bin/esbuild','work/film.js','--target=es2020','--bundle','--minify','--outfile=work/filmBundle.js'],check=True,env={**os.environ,'NODE_PATH':str(Path('work/node_modules').resolve())})
 data=Path('work/r2/poses.json').read_text()
 s=Path('src/index.html').read_text().replace('POSTER_URL','poster.jpg').replace('<!--ASSETS-->','<script>window.cams='+data+'</script><script src=filmBundle.js></script>')
 Path('work/film.html').write_text(s)
if __name__=='__main__':
 build()
 raw='raw' in sys.argv
 quick='quick' in sys.argv
 fn='纯模型环游' if raw else '六月慈中'
 out=Path('work/r4')/(fn+'.mp4')
 total=12 if raw else 17
 frames=1 if quick else (96 if raw else 112)
 Path('work/stills').mkdir(exist_ok=True)
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts)
  page=b.new_page(viewport={'width':1920,'height':1080})
  page.on('pageerror',lambda msg:print('ERROR',msg,flush=True))
  page.goto(Path('work/film.html').resolve().as_uri());page.wait_for_function('window.ready',timeout=25000)
  if not quick:proc=subprocess.Popen([ff,'-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-','-vf',f'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,fade=in:0:12,fade=out:{total*frames-16}:16','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-threads','5','-preset','veryfast','-crf','18','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
  start=perf_counter()
  for i in range(total):
   for j in range(frames):
    resp=page.evaluate('v=>window.makeShot(...v)',[i,j,frames,raw])
    blob=base64.b64decode(resp)
    if j==0:(Path('work/stills')/(fn+str(i)+'.jpg')).write_bytes(blob)
    if j==frames-1 and not quick:(Path('work/stills')/(fn+str(i)+'z.jpg')).write_bytes(blob)
    if not quick:proc.stdin.write(blob)
   print(i,round(perf_counter()-start,2),flush=True)
  if not quick:
   proc.stdin.close();assert proc.wait()==0
   out.replace(Path("慈中漫游")/out.name)
  b.close()
