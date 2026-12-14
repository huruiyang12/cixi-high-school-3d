"""Check each source pane and fragment link. Export the review contact sheet from the same finished views."""
from check import *
from PIL import Image
import json,re
out=Path('慈中漫游')
w=Path('work/r4')
def run():
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
  page=b.new_page(viewport={'width':1400,'height':930})
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:errors.append(r.url[:100]) if r.url.startswith('http') else None)
  page.goto((out/'2022影像考证.html').resolve().as_uri())
  page.wait_for_function("document.querySelector('#render').naturalWidth>0")
  page.screenshot(path=str(out/'影像考证预览.jpg'),quality=94)
  im=Image.open(out/'影像考证预览.jpg');im.thumbnail((970,700));im.save(w/'e.jpg',quality=91)
  page.locator('input').fill('26.4')
  assert '26.4%' in page.locator('#edge').get_attribute('style')
  n=page.evaluate('items.length');assert n==22
  for i in range(n):
   page.evaluate("async()=>{await document.querySelector('#render').decode();if(!document.querySelector('#view').classList.contains('single'))await document.querySelector('#original').decode()}")
   assert page.locator('#enter').get_attribute('href').endswith('#'+page.evaluate('items[i].key'))
   page.locator('#next').click()
  for width in [320,390,720,980,1366]:
   page.set_viewport_size({'width':width,'height':846})
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#groups button').nth(1).click();page.locator('#tabs button').nth(1).click()
  assert page.locator('#enter').get_attribute('href').endswith('#timeline')
  page.locator('#enter').click();page.wait_for_function('window.ready',timeout=43000);page.wait_for_timeout(1000)
  assert page.locator('#place').text_content()=='教学楼 · 走廊'
  assert page.locator('#subviews button[aria-pressed=true]').text_content()=='校区铭牌'
  for index in [2,3,4,5,7,12,15]:
   page.locator('.step').nth(index).click();page.wait_for_timeout(290)
   assert page.locator('#subviews button').count()>=2
  assert not errors,errors
  b.close()
  r=dict(items=n,calibratedSlider=True,detailLink=True,widths=[320,390,720,980,1366],errors=errors)
  print(r)
  (w/'evidence.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':run()
