from check import *
from pathlib import Path
from PIL import Image
import numpy as np, av,json,hashlib
d=Path('慈中漫游');aux=d/'建模资料';f=Path('work/r3')
def page_test():
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
  page=b.new_page(viewport={'width':1440,'height':920});errors=[]
  page.on('pageerror',lambda msg:errors.append(str(msg)))
  page.goto((d/'还原审查.html').resolve().as_uri())
  page.wait_for_function('document.querySelector("#after").naturalWidth>0')
  page.screenshot(path=str(f/'gallery.jpg'),quality=92)
  assert page.locator('aside button').count()==32
  assert page.locator('tbody tr').count()==26
  page.locator('aside button').nth(13).click()
  page.locator('#original').click()
  page.locator('input').fill('62')
  page.wait_for_timeout(400)
  assert page.locator('#left').inner_text()=='航拍原帧'
  page.locator('#only').click()
  assert page.locator('#line').is_hidden()
  page.set_viewport_size({'width':412,'height':860})
  page.locator('#select').select_option('12')
  assert page.locator('#title').inner_text()=='荷塘西岸'
  page.locator('#former').click()
  page.evaluate("""async ()=>{for(const r of data){for(const entry of [r.old,r.new,r.ref]){if(!entry)continue;const im=new Image();im.src=entry;await im.decode();if(!im.naturalWidth)throw Error('empty image')}}}""")
  assert page.evaluate('data.filter(x=>x.ref).length')==19
  print('32 pairs + 19 references checked',flush=True)
  page.goto((d/'打开校园.html').resolve().as_uri()+'#walk',wait_until='domcontentloaded')
  page.wait_for_function('window.ready',timeout=45000)
  page.wait_for_timeout(1450)
  assert page.locator('#onfoot').is_visible()
  page.locator('#wselect').select_option('3')
  page.locator('#wpath').fill('1390')
  page.wait_for_timeout(1000)
  page.mouse.move(2,390)
  page.screenshot(path=str(d/'步行预览.jpg'),quality=94)
  page.locator('#music').click();page.wait_for_timeout(500)
  page.locator('#songSeek').fill('208.9')
  page.wait_for_function('document.querySelector("#anthem").ended',timeout=18000)
  page.locator('#songHome').click();page.wait_for_timeout(800)
  assert page.evaluate('!document.querySelector("#anthem").paused&&document.querySelector("#anthem").currentTime<3')
  page.locator('#songPlay').click()
  page.locator('#soundClose').click()
  page.keyboard.press('Escape')
  page.wait_for_timeout(600);assert page.locator('#route').is_visible()
  b.close();assert not errors,errors
  info=dict(pairs=32,references=19,deep_link_walk=True,end_and_restart_audio=True,errors=errors)
  (f/'reviewcheck.json').write_text(json.dumps(info,indent=2))
def verifyfile(file):
 mov=av.open(str(file));s=mov.streams.video[0];s.cctx.thread_count=6
 meta=dict(width=s.cctx.width,height=s.cctx.height,rate=float(s.average_rate),frames=s.frames,duration=mov.duration/1.e6)
 n=0;last=-1;step=s.frames//12
 h=round(448*s.cctx.height/s.cctx.width)
 sheet=Image.new("RGB",(1344,4*h))
 for j,frame in enumerate(mov.decode(video=0)):
  assert frame.pts>last;last=frame.pts
  if j%step==step//2:
   im=frame.to_image(width=448,height=h);sheet.paste(im,(448*((j//step)%3),h*((j//step)//3)))
   assert np.std(np.array(im))>7
  n+=1
 assert n==s.frames
 assert n=={'六月慈中':1904,'纯模型环游':1152,'航迹复飞对照':1512,'慈溪中学校歌':5041,'连续帧对照':494}[file.stem]
 print(file,n,meta,flush=True)
 sheet.save(f/('decode-'+file.stem+'.jpg'),quality=92)
 mov.close();meta['decoded']=n;meta['bytes']=file.stat().st_size
 (f/('checked-'+file.stem+'.json')).write_text(json.dumps(meta))
def finish():
 info={}
 for file in list(d.glob('*.mp4'))+[aux/'连续帧对照.mp4']:
  rec=json.loads((f/('checked-'+file.stem+'.json')).read_text())
  assert rec['bytes']==file.stat().st_size
  info[file.name]=rec
 gltf=(d/'慈溪中学.glb').read_bytes()
 assert base64.b64encode(gltf) in (d/'打开校园.html').read_bytes()
 info['model_sha256']=hashlib.sha256(gltf).hexdigest()
 info['geometry']=json.load(open('work/r2/geometry.json'))
 info['tour']=json.load(open('work/smoke.json'))
 info['replay']=(f/'replay3.log').read_text()
 info['walk']=json.loads((f/'patrol/results.json').read_text())
 info['interiorUI']=json.loads(Path('work/r4/ui.json').read_text())
 info['evidence']=json.loads(Path('work/r4/evidence.json').read_text())
 assert info['evidence']['items']==22 and not info['evidence']['errors']
 assert info['interiorUI']['walks']==9 and info['interiorUI']['details']==18
 assert len(set(t[0] for t in info['tour']['route']))==17
 info['audioFallback']=json.loads(Path('work/r4/unlock.json').read_text())
 assert info['interiorUI']['views']==20 and not info['interiorUI']['errors']
 info['comparison']=json.loads((f/'reviewcheck.json').read_text())
 info['recording']=json.loads((aux/'校歌验收.json').read_text())
 info['movement']=json.loads((aux/'连续帧指标.json').read_text())
 r=json.load(open('work/validation.json'))
 assert r['issues']['numErrors']==0 and r['issues']['numWarnings']==0
 info['gltfIssues']=[r['issues']['numErrors'],r['issues']['numWarnings']]
 assert r['info']['totalTriangleCount']==info['geometry']['prototype_triangles']
 assert info['geometry']['vehicles']==128 and not info['walk']['errors'] and not info['tour']['errors']
 (aux/'验证结果.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
 print('All validation passed')
if __name__=='__main__':
 for k in sys.argv[1:]:
  if k=='page':page_test()
  elif k=='finish':finish()
  elif k=='all':
   for file in list(d.glob('*.mp4'))+[aux/'连续帧对照.mp4']:verifyfile(file)
  else:verifyfile(Path(k))
