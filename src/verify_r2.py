from check import *
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np, av,json,hashlib
d=Path("慈中漫游");aux=d/'建模资料'
info={}; f=Path("work/r2")
caps=[]
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1])
 page=b.new_page(viewport={'width':1440,'height':920});errors=[]
 page.on('pageerror',lambda msg:errors.append(str(msg)))
 page.goto((d/"还原审查.html").resolve().as_uri())
 page.wait_for_function('document.querySelector("#after").naturalWidth>0')
 page.screenshot(path="work/r2/page.jpg",quality=93)
 assert page.locator('aside button').count()==25
 assert page.locator('tbody tr').count()==19
 page.locator("aside button").nth(7).click()
 page.locator("#original").click()
 page.locator('input').fill('62')
 page.wait_for_timeout(420);page.screenshot(path="work/r2/testsplit.jpg",quality=94)
 assert page.locator('#left').inner_text()=='航拍原帧'
 page.locator('#only').click()
 assert page.locator('#line').is_hidden()
 page.set_viewport_size({'width':412,'height':860})
 page.locator('#select').select_option('5')
 assert page.locator('#title').inner_text()=='荷塘西岸'
 page.locator('#former').click()
 page.screenshot(path="work/r2/testmobile.jpg",quality=91)
 page.evaluate("""async ()=>{for(const r of data){for(const entry of [r.old,r.new,r.ref]){if(!entry)continue;
 const im=new Image();im.src=entry;await im.decode();if(!im.naturalWidth)throw Error('empty image')}}}""")
 b.close();assert not errors
 print('25 pairs + 19 frames loaded',flush=True)
 info['review']={'pairs':25,'references':19,'errors':errors}
for file in sorted(d.glob('*.mp4')):
 mov=av.open(str(file));s=mov.streams.video[0];s.cctx.thread_count=5
 meta=dict(width=s.cctx.width,height=s.cctx.height,rate=float(s.average_rate),frames=s.frames,duration=mov.duration/1.e6)
 n=0;last=-1;step=s.frames//12
 h=round(480*s.cctx.height/s.cctx.width)
 sheet=Image.new("RGB",(1440,4*h))
 for j,frame in enumerate(mov.decode(video=0)):
  assert frame.pts>last;last=frame.pts
  if j%step==step//2:
   im=frame.to_image(width=480,height=h);sheet.paste(im,(480*((j//step)%3),h*((j//step)//3)))
   assert np.std(np.array(im))>7
  n+=1
 assert n==s.frames
 assert n=={'六月慈中':1344,'纯模型环游':1152,'航迹复飞对照':1512}[file.stem]
 print(file,n,meta,flush=True)
 sheet.save('work/r2/encoded-'+file.stem+'.jpg',quality=93)
 mov.close();meta['decoded']=n;info[file.name]=meta
gltf=(d/'慈溪中学.glb').read_bytes()
assert base64.b64encode(gltf) in (d/'打开校园.html').read_bytes()
info['model_sha256']=hashlib.sha256(gltf).hexdigest()
info['geometry']=json.load(open('work/r2/geometry.json'))
info['tour']=json.load(open('work/smoke.json'))
info['replay']=Path('work/r2/checkfly.log').read_text()
r=json.load(open('work/validation.json'))
assert r['issues']['numErrors']==0 and r['issues']['numWarnings']==0
info['gltfIssues']=[r['issues']['numErrors'],r['issues']['numWarnings']]
assert r['info']['totalTriangleCount']==info['geometry']['prototype_triangles']
(aux/'验证结果.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
print('all pass')
