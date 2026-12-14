"""Packaged-page tests on a cold file:// origin. Mute the QA browser process, leave host audio untouched."""
from check import *
import json
from PIL import Image
D=Path('work/r4')
R=json.loads(Path('src/room_views.json').read_text())
S=Path('慈中漫游/打开校园.html').resolve().as_uri()
report={};errors=[]
with sync_playwright() as p:
 for free in [False,True]:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio','--autoplay-policy='+('no-user-gesture-required' if free else 'document-user-activation-required')])
  page=b.new_page(viewport={'width':1366,'height':768})
  page.on('pageerror',lambda e:(errors.append(str(e)[:230]),print('ERROR',str(e)[:230],flush=True)))
  page.on('console',lambda m:errors.append(m.text[:360]) if m.type=='error' else None)
  page.on('request',lambda r:errors.append(r.url[:78]) if r.url.startswith('http') else None)
  page.set_default_timeout(7500)
  def shot(k,dt=910):
   page.wait_for_timeout(dt)
   page.screenshot(path=str(D/('ui-'+k+'.jpg')),quality=91)
   a=Image.open(D/('ui-'+k+'.jpg'));a.thumbnail((910,570));a.save(D/('sm-'+k+'.jpg'),quality=90)
  def go(k=''):
   page.goto(S+k,wait_until='domcontentloaded',timeout=42000);page.wait_for_function('window.ready',timeout=44000)
  def state():return page.evaluate("()=>{let a=document.querySelector('#anthem');return [a.paused,a.currentTime,document.querySelector('#notice').hidden]}")
  L=page.locator
  def click(k):L('#'+k).click()
  go('#rear' if free else '')
  shot('rear' if free else 'start')
  a=state()
  print('before interaction',free,a,errors,flush=True)
  if free:
   assert not a[0] and a[1]>.45 and a[2]
   report['allowed']=a
   assert L('#place').inner_text()=='普通教室'
   b.close();continue
  report['normalFile']=a
  page.mouse.click(366,268);page.wait_for_timeout(650)
  report['afterTap']=state()
  assert not state()[0] and state()[1]>.37 and state()[2]
  click('music');click('songPlay');assert state()[0]
  click('soundClose')
  stops=L('.step');report['stops']=stops.count();assert stops.count()==17
  stops.nth(2).click();shot('stone')
  click('compare');shot('compare');click('compare')
  for i in [1,2,3]:
   L('#subviews button').nth(i).click();page.wait_for_timeout(390)
  assert L('#place').inner_text()=='东侧花箱'
  shots=0
  for k in ['hall','gallery','class','math']:
   click('indoor');L('[data-room="'+k+'"]').click();shot(k)
   vv=L('#subviews button')
   assert vv.count()==sum(1 for x in R.values() if x[7]==k)
   for j in range(vv.count()):
    vv.nth(j).click();page.wait_for_timeout(120)
    assert vv.nth(j).get_attribute('aria-pressed')=='true'
    shots+=1
   page.mouse.move(643,329);page.mouse.down();page.mouse.move(743,362,steps=3);page.mouse.up();click('plus');click('minus')
   print('room',k,vv.count(),errors,flush=True)
  assert state()[0]
  report.update(views=shots,manualPause=True)
  click('walk');page.wait_for_timeout(450);assert L('#onfoot').is_visible()
  page.keyboard.press('Escape');assert L('#subviews').is_visible()
  click('replay');page.wait_for_timeout(430);assert L('#trackbar').is_visible()
  click('exitFly');assert L('#subviews').is_visible()
  page.keyboard.press('Escape');assert not L('body').evaluate('b=>b.classList.contains("indoors")')
  stops.nth(12).click();L('#subviews button').nth(1).click();shot('pledge')
  assert L('#caption').inner_text().startswith('家国担当，世界责任')
  page.set_viewport_size({'width':390,'height':844});click('brand');shot('phone')
  click('indoor');shot('roommenu',235)
  L('[data-room="class"]').click();shot('phoneclass')
  L('#subviews button').nth(5).click();shot('phonerear')
  for w in [320,360,375,390,412,768,800,960,1024,1280]:
   page.set_viewport_size({'width':w,'height':780})
   page.wait_for_timeout(150)
   res=page.evaluate('''()=>{let a=document.querySelector('header .pill').getBoundingClientRect(),r=document.querySelector('#brand').getBoundingClientRect(),s=document.querySelector('#subviews');return [a.right-innerWidth,r.right-a.left,s.scrollWidth-s.clientWidth]}''')
   print('overflow',w,res,flush=True)
  report['walks']=L('#wselect option').count();report['details']=L('#vmenu button').count()
  b.close()
report['errors']=errors
print(report);assert not errors,errors
(D/'ui.json').write_text(json.dumps(report,indent=2))
