"""Render the same views and clocks in an offline browser. Neither JPEG nor UI overlays enter the measurement."""
import os,sys,json,subprocess,base64
from pathlib import Path
import numpy as np,cv2
from check import *
ROOT=Path('work/r3')
def build(tag):
 job=ROOT/tag;job.mkdir(exist_ok=True,parents=True)
 basedir=Path("src") if tag!='before' else ROOT/'previous/src'
 inp=(basedir/'testscene.js').read_text().replace("from './","from '"+str(basedir.resolve())+"/")
 src=Path('慈中漫游/慈溪中学.glb') if tag!='before' else ROOT/'previous/慈中漫游/慈溪中学.glb'
 inp=inp.replace("fetch('model.glb')","fetch('"+src.resolve().as_uri()+"')").replace(" window.ready=true", """ window.record=(key,t,shift)=>{
  flow.value=t;
  if(typeof key==='string') setCam(key);else{camera.position.set(...key.slice(0,3));camera.lookAt(...key.slice(3,6));camera.fov=key[6]||46;camera.updateProjectionMatrix()}
  camera.translateX(shift);
  film.render(0);
  return renderer.domElement.toDataURL('image/png').split(',')[1]
 };
 window.prepare=async()=>{for(const k of ['sky','skyline']){const x=film.preload(k);while(!x.image)await new Promise(r=>setTimeout(r,25))}};
 window.ready=true""")
 (job/'test.js').write_text(inp)
 subprocess.run(['work/node_modules/.bin/esbuild',str(job/'test.js'),'--target=es2020','--bundle','--minify','--outfile='+str(job/'test-b.js')],check=True,env={**os.environ,'NODE_PATH':str(Path('work/node_modules').resolve())})
 (job/'test.html').write_text('<meta charset=utf-8><base href="'+Path('work').resolve().as_uri()+'/"><body><script>window.cams='+Path("work/poses.json").read_text()+';</script><script src="'+(job/'test-b.js').resolve().as_uri()+'"></script>')
 return job
tests={
 'highway':('154_026',120,0,(0,97,960,191)),
 'nearpond':('157_012',60,0,(60,145,933,534)),
 'aerial':([20,73,-85,15,.6,-128,40],65,.012,(231,91,703,417)),
 'lakeside':([29,3.07,-125,0,3.57,-117,45],72,.004,(0,121,960,540)),
 'bank':([176,6.8,61,190,4.7,-18,55],65,0,(0,103,327,400)),
 'still':([34,11,-132,-1,2,-116,51],57,0,(140,170,835,500)),
 'walk':([-30.05,1.71,61,-30.4,1.52,-8,60],55,.004,(0,17,960,475))}
def stats(arr,crop):
 x,y,X,Y=crop; m=arr[:,y:Y,x:X].astype('i2')
 delta=np.diff(m,axis=0); e=np.abs(np.diff(delta,axis=0))*.5
 masks=(np.abs(delta)>39)
 # long connected components in the absolute-difference image
 bands=[]
 for a in masks:
  n,_,stats,_=cv2.connectedComponentsWithStats(cv2.dilate(np.uint8(a),np.ones((2,5),np.uint8)))
  bands.append(max(stats[1:,2],default=0))
 return {'count':len(m),'meanDelta':round(float(np.mean(np.abs(delta))),4),'meanJitter':round(float(e.mean()),4),'hotFraction':round(float(np.mean(e>16)),7),'largeFlashFrames':int(np.count_nonzero(np.array(bands)>m.shape[2]*.33)),'peakWidth':int(max(bands)),'peakFrame':int(np.argmax(bands)+1)}
def run(tag,ids):
 job=build(tag)
 log={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome',headless=True,args=opts)
  page=b.new_page(viewport={'width':960,'height':540})
  page.on('pageerror',lambda e:print('ERROR',e,flush=True))
  page.on('console',lambda m:print(m.type,m.text[:1200],flush=True) if m.type=='error' else None)
  page.goto((job/'test.html').resolve().as_uri());page.wait_for_function('window.ready',timeout=30000);page.evaluate('window.prepare()')
  for k in ids:
   view,n,inc,roi=tests[k]; l=[]
   for i in range(n):
    buf=base64.b64decode(page.evaluate('x=>window.record(...x)',[view,i/24,i*inc]))
    if not i:(job/(k+'.png')).write_bytes(buf)
    im=cv2.imdecode(np.frombuffer(buf,'u1'),cv2.IMREAD_GRAYSCALE)
    l.append(im)
   a=np.array(l);log[k]=stats(a,roi);print(k,log[k],flush=True)
   np.save(job/(k+'.npy'),a)
   (job/'motion.json').write_text(json.dumps(log,indent=2))
  b.close()
if __name__=='__main__':run(sys.argv[1],sys.argv[2:] or list(tests))
