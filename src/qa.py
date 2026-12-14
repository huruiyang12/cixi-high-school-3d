from check import *
from PIL import Image
from time import time
os.makedirs('work/qa',exist_ok=True)
def run(final=True):
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1] if final else opts)
  page=b.new_page(viewport={'width':1536,'height':864})
  page.on('pageerror',lambda msg:print('ERROR',msg,flush=True))
  page.on('console',lambda msg:print(msg.type,msg.text[:1000],flush=True) if msg.type in ['warning','error'] else None)
  page.goto(Path('慈中漫游/打开校园.html' if final else 'work/dev.html').resolve().as_uri(),wait_until='domcontentloaded')
  page.wait_for_function('window.ready',timeout=25000)
  def snap(name,d=970):
   page.wait_for_timeout(d)
   page.screenshot(path='work/qa/'+name+'.jpg',quality=91,timeout=12000)
   print(name,page.locator('#place').inner_text(),page.locator('#pins button:visible').all_text_contents(),flush=True)
  snap('main')
  page.locator('#pins button:visible').first.click()
  snap('click')
  page.locator('#compare').click();snap('compare')
  page.keyboard.press('Escape');page.locator('#mode').click();page.locator('[data-mode="2"]').click();page.locator('#home').click();snap('structure')
  page.locator('#mode').click();page.locator('[data-mode="1"]').click()
  snap('model')
  page.mouse.move(410,473);page.mouse.down();page.mouse.move(635,495,steps=10);page.mouse.up()
  page.mouse.wheel(0,-133);snap('drag')
  page.locator('#mode').click();page.locator('[data-mode="0"]').click()
  page.locator('#next').click();page.locator('#play').click()
  snap('movie',2300);page.keyboard.press('Space')
  assert '继续' in page.locator('#play').inner_text()
  page.locator('#labels').click()
  page.wait_for_timeout(190);assert page.locator('#pins button:visible').count()==0
  page.locator('#labels').click()
  for i in range(12):
   page.locator('.step').nth(i).click();snap('station%02d'%i)
  page.set_viewport_size({'width':393,'height':852})
  page.locator('#home').click();snap('mobile')
  page.locator('#mode').click();snap('mobilemode',200)
  page.locator('[data-mode="1"]').click();page.locator('#about').click();snap('about')
  b.close()
if __name__=='__main__':run('dev' not in sys.argv)
