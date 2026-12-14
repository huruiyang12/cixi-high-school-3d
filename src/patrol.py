from check import *
import time,json
from PIL import Image
d=Path('work/r3/patrol');d.mkdir(exist_ok=True)
errors=[];r={}
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
 page=b.new_page(viewport={'width':1440,'height':810})
 page.on('pageerror',lambda e:(errors.append(str(e)[:400]),print('ERROR',str(e)[:300],flush=True)))
 page.on('console',lambda m:print(m.type,m.text[:412],flush=True) if m.type=='error' else None)
 page.on('request',lambda req:errors.append('network') if req.url.startswith('http') else None)
 page.goto(Path('慈中漫游/打开校园.html').resolve().as_uri(),wait_until='domcontentloaded')
 page.wait_for_function('window.ready',timeout=35000)
 def snap(key,dt=380):
  page.wait_for_timeout(dt);page.screenshot(path=str(d/(key+'.jpg')),quality=90,timeout=15000)
 def state():return page.evaluate('()=>{let a=document.querySelector("#anthem");return [a.currentTime,a.duration,a.paused,a.volume,a.loop,a.readyState]}')
 def act(n):page.locator('#'+n).click(timeout=8000)
 snap('first',1080)
 r['initial_or_tour_paused']=state()[2]
 act('play');page.wait_for_timeout(1100);r['guide_sound']=state();print('guide',r['guide_sound'],flush=True)
 assert not state()[2] and state()[0]>.25
 act('play');page.wait_for_timeout(500)
 r['initial_or_tour_paused']=state()[2]
 act('music');snap('sound',1120)
 if state()[2]:act('songPlay')
 assert not state()[2]
 page.locator('#songSeek').fill('58');page.locator('#gain').fill('28');act('songLoop')
 page.wait_for_timeout(800);r['seek']=state();print('seek',r['seek'],flush=True)
 assert state()[0]>=58 and state()[3]==.28 and state()[4]
 act('songPlay');assert state()[2]
 act('soundClose')
 act('walk');snap('walk1',1300)
 print(page.locator('#wpos').inner_text(),flush=True)
 assert page.locator('#onfoot').is_visible()
 act('walkGo')
 before=float(page.locator('#wpath').input_value())
 page.keyboard.down('w');page.wait_for_timeout(580);page.keyboard.up('w')
 now=float(page.locator('#wpath').input_value());assert now>before
 page.mouse.move(900,450);page.mouse.down();page.mouse.move(662,379,steps=5);page.mouse.up()
 snap('turn',300);act('facePath')
 for ix in range(9):
  page.locator('#wselect').select_option(str(ix));page.wait_for_timeout(240)
  mm=page.locator('#wpath');mx=float(mm.get_attribute('max'))
  for j,f in enumerate([.025,.28,.5,.69,.88,.985]):
   mm.fill(str(round(f*mx)));snap(f'route-{ix}-{j}',168)
  title=page.locator('#wselect option:checked').inner_text()
  r['route'+str(ix)]=[title,mx/100]
  print('path',ix,title,mx/100,flush=True)
 page.keyboard.press('Escape');page.wait_for_timeout(720)
 assert page.locator('#route').is_visible()
 page.set_viewport_size({'width':393,'height':852});snap('mobile',900)
 act('music');snap('msong',520)
 act('soundClose');act('walk');snap('mwalk',880)
 page.locator('#wselect').select_option('3');page.wait_for_timeout(330);page.locator('#wpath').fill('1520');snap('mbridge')
 act('leaveWalk');act('replay');snap('mflight',1050);act('exitFly');snap('mback')
 page.set_viewport_size({'width':1280,'height':720})
 page.wait_for_timeout(780)
 r['fps']=page.evaluate('''async()=>{const now=performance.now(); for(let j=0;j<45;j++)await new Promise(requestAnimationFrame);return 45000/(performance.now()-now)}''')
 print('FPS',r['fps'],'errors',errors,flush=True);r['errors']=errors
 (d/'results.json').write_text(json.dumps(r,indent=2,ensure_ascii=False));b.close()
