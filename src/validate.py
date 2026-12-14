from check import *
from PIL import Image,ImageStat
import av,json
result={}
for f in sorted(Path('慈中漫游').glob('*.mp4')):
 mov=av.open(str(f));s=mov.streams.video[0];s.cctx.thread_count=4
 info=dict(width=s.cctx.width,height=s.cctx.height,rate=float(s.average_rate),frames=s.frames,duration=mov.duration/1.e6)
 n=0
 sheet=Image.new("RGB",(1440,4*270))
 for i,frame in enumerate(mov.decode(video=0)):
  step=s.frames//12
  if i%step==step-8:
   im=frame.to_image(width=480,height=270);sheet.paste(im,(i//step%3*480,i//step//3*270))
  n+=1
 assert n==s.frames
 info['decoded']=n;print(f,info,flush=True)
 sheet.save('work/'+f.stem+'-check.jpg',quality=92)
 mov.close();result[f.name]=info
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1])
 page=b.new_page(viewport={'width':1400,'height':960});errors=[]
 page.on('pageerror',lambda msg:errors.append(str(msg)))
 page.goto(Path("慈中漫游/还原审查.html").resolve().as_uri())
 page.screenshot(path='work/rep.jpg',quality=87)
 page.locator('section').nth(0).scroll_into_view_if_needed()
 page.locator('section').first.locator('img').first.click()
 assert page.locator('dialog').is_visible()
 page.keyboard.press("Escape")
 page.evaluate("async ()=>{for(let i of document.querySelectorAll('figure img')){i.loading='eager'; await i.decode()}}")
 assert page.locator('figure img').count()==31
 print('Comparison gallery loaded',errors,flush=True)
 b.close()
result['comparisonImages']=31
result['glTF validation']=json.load(open('work/validation.json'))['issues']['numErrors']
result['tour']=json.load(open('work/smoke.json'))
Path("慈中漫游/建模资料/验证结果.json").write_text(json.dumps(result,ensure_ascii=False,indent=2))
