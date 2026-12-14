from check import *
import json,time
def test():
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
  page=b.new_page(viewport={'width':1366,'height':768})
  errors=[]
  page.on('pageerror',lambda msg:errors.append(str(msg)))
  page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
  page.on('request',lambda r:errors.append(r.url[:80]) if r.url.startswith('http') else None)
  page.goto(Path('慈中漫游/打开校园.html').resolve().as_uri(),wait_until='domcontentloaded')
  page.wait_for_function('window.ready',timeout=35000)
  page.wait_for_timeout(630)
  page.evaluate("""()=>{window.shots=[];window.lastPerf=performance.now();new MutationObserver(()=>{const name=document.querySelector('#place').textContent;if(name!==window.shots.at(-1)?.[0])window.shots.push([name,Math.round((performance.now()-window.lastPerf)/100)/10])}).observe(document.querySelector('#place'),{childList:true})}""")
  page.locator('#play').click()
  page.wait_for_function("document.querySelector('#play').textContent.includes('一键导览')&&window.shots.length>16",timeout=215000)
  route=page.evaluate("window.shots")
  print(route,flush=True)
  assert len(route)>=17 and len(set(x[0] for x in route))==17
  assert route[-1][0]=='文蔚路校园'
  page.wait_for_timeout(950)
  page.locator('#compare').click()
  page.locator('#range').fill('732')
  assert page.locator('#handle').get_attribute('style').startswith('left: 73.2%')
  page.locator('#compare').click()
  page.keyboard.press('i')
  assert not page.locator('header').is_visible()
  page.keyboard.press('Escape')
  assert page.locator('header').is_visible()
  for target in ['#plus','#minus','#home','#labels','#labels']:
   page.locator(target).click();page.wait_for_timeout(300)
  page.wait_for_timeout(950)
  page.mouse.move(750,400)
  page.screenshot(path='慈中漫游/导览预览.jpg',quality=96)
  print('errors',errors)
  json.dump({'route':route,'errors':errors},open('work/smoke.json','w'),ensure_ascii=False,indent=2)
  assert not errors
  b.close()
if __name__=='__main__':test()
