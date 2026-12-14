"""QA of the packaged, local-only document and its flight timeline."""
from check import *
import json
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
 page=b.new_page(viewport={'width':1440,'height':810})
 problems=[]
 page.on('pageerror',lambda e:problems.append(str(e)))
 page.on('console',lambda c:problems.append(c.text) if c.type=='error' else None)
 page.goto(Path('慈中漫游/打开校园.html').resolve().as_uri(),wait_until='domcontentloaded')
 page.wait_for_function('window.ready',timeout=35000)
 def snap(key):
  page.wait_for_timeout(950);page.screenshot(path=f'work/r2/ui-{key}.jpg',quality=94)
 snap('start')
 page.locator('#replay').click();snap('begin')
 page.keyboard.press('Space')
 assert page.locator('#ftoggle').get_attribute('aria-label')=='继续复飞'
 for t in [14,24,41,58,62.7]:
  page.locator('#ftime').fill(str(int(t*100)));snap(str(t))
  print(t,page.locator('#tstamp').inner_text(),page.locator('#telem').inner_text(),flush=True)
 page.locator('#ftoggle').click();page.wait_for_timeout(1500)
 assert page.locator('#ftime').input_value()=='6300'
 page.keyboard.press('Escape');assert not page.locator('#trackbar').is_visible()
 for i in range(18):
  page.locator('#views').click();page.locator('#vmenu button').nth(i).click();snap('inspect'+str(i))
  print(page.locator('#place').inner_text(),flush=True)
 page.set_viewport_size({'width':390,'height':844});page.locator('#replay').click();snap('narrow')
 page.locator('#exitFly').click();assert page.locator('#route').is_visible()
 page.wait_for_timeout(440)
 b.close();print('issues',problems)
 assert not problems
