"""Synchronised comparison. The right image is rendered from scene geometry only."""
from check import *
from camera import grade,cv2,np,json
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg,subprocess,time
def compile_scene():
 src=Path('src/testscene.js').read_text().replace("from './","from '../src/")
 src="import {pathCamera} from '../src/flight.js';\n"+src
 src=src.replace(" window.ready=true",""" window.capture=(t)=>{flow.value=t;pathCamera(camera,window.flight.track,t);film.render(0,-1);return renderer.domElement.toDataURL('image/jpeg',.963).split(',')[1]};
 window.ready=true""")
 Path('work/compare.js').write_text(src)
 subprocess.run(['work/node_modules/.bin/esbuild','work/compare.js','--target=es2020','--bundle','--minify','--outfile=work/comp.js'],check=True,env={**os.environ,'NODE_PATH':str(Path('work/node_modules').resolve())})
 Path('work/parallel.html').write_text('<meta charset=utf-8><body><script>window.cams='+Path('work/r2/poses.json').read_text()+';window.flight='+Path('work/r2/flight.json').read_text()+';</script><script src=comp.js></script></body>')
def textfont(size):return ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc',size)
def init():
 u=Image.new('RGB',(1920,720),'#0f2023');d=ImageDraw.Draw(u)
 for x,title,sub in [(24,'航拍原片','DJI_0154    /    2022.06.24'),(968,'三维复飞','固定贴图    /    已关闭原帧投影')]:
  d.text((x+2,25),title,font=textfont(35),fill='#f7f8f4')
  d.text((x+186,38),sub,font=textfont(19),fill='#b7cdca')
 d.text((1879,28),'慈溪中学',font=textfont(31),fill='#c4f5df',anchor='rt')
 d.rectangle((24,690,1895,692),fill='#395659')
 return u
def run():
 flight=json.load(open('work/r2/flight.json'));ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
 compile_scene()
 still=init();font=textfont(21);accent='#b4f3d6'
 rate=24;frames=63*rate;quick='quick' in sys.argv
 cam=json.load(open('work/cal.json'))['154_002']
 k=np.diag([cam['f'],cam['f'],1.]);k[:2,2]=[800,450]
 ks=k.copy();ks[:2]*=1152/1600;ko=k.copy();ko[:2]*=928/1600
 M,N=cv2.initUndistortRectifyMap(ks,np.array([cam['k'],0,0,0]),None,ko,(928,522),cv2.CV_16SC2)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome',headless=True,args=opts)
  page=b.new_page(viewport={'width':1280,'height':720})
  page.on('pageerror',lambda msg:print('ERROR',msg,flush=True))
  page.goto(Path('work/parallel.html').resolve().as_uri());page.wait_for_function('window.ready',timeout=35000)
  out=Path('work/r4/航迹复飞对照.mp4')
  reader=subprocess.Popen([ffmpeg,'-loglevel','error','-ss','2','-threads','4','-i','DJI_0154.MP4','-an','-vf','fps=24,scale=1152:648:flags=lanczos','-pix_fmt','bgr24','-vcodec','rawvideo','-frames:v',str(1 if quick else frames),'-f','rawvideo','-'],stdout=subprocess.PIPE)
  if not quick:
   proc=subprocess.Popen([ffmpeg,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x720','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
  start=time.perf_counter()
  for i in range(1 if quick else frames):
   t=i/rate
   raw=reader.stdout.read(1152*648*3)
   left=grade(cv2.remap(np.frombuffer(raw,np.uint8).reshape((648,1152,3)),M,N,cv2.INTER_CUBIC))
   blob=base64.b64decode(page.evaluate('elapsed=>window.capture(elapsed)',t))
   right=cv2.resize(cv2.imdecode(np.frombuffer(blob,np.uint8),cv2.IMREAD_COLOR),(928,522),interpolation=cv2.INTER_AREA)
   if i%24==0:print('t',int(t)+2,'wall',round(time.perf_counter()-start,1),flush=True)
   im=still.copy();im.paste(Image.fromarray(left[:,:,::-1]),(24,88));im.paste(Image.fromarray(right[:,:,::-1]),(968,88))
   track=flight['track'][round(t*10)];sec=2+t;dr=ImageDraw.Draw(im)
   dr.text((25,639),f'{int(sec//60):02d}:{int(sec%60):02d}.{int((sec%1)*10)}   /   01:05.0',font=font,fill=accent)
   dr.text((957,639),'跑道南弯道' if t<13 else '西看台与高架' if t<32 else '转过北弯道' if t<48 else '主楼北立面',font=font,fill='#e1ece8',anchor='mt')
   dr.text((1890,640),f'SRT 相对高度  {track[8]:.1f} m      /      {track[9]:.0f} K',font=font,fill='#d2e9e3',anchor='rt')
   dr.rectangle((24,690,24+round(i/(frames-1)*1871),693),fill=accent)
   if i%240==0:im.save('work/r2/orbit'+str(i//24)+'.jpg',quality=94)
   if not quick:proc.stdin.write(im.tobytes())
  reader.stdout.close();assert reader.wait()==0
  if not quick:proc.stdin.close();assert proc.wait()==0;out.replace(Path("慈中漫游")/out.name)
  b.close()
if __name__=='__main__':run()
