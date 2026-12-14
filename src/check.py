import sys,base64,os
from playwright.sync_api import sync_playwright
from pathlib import Path
opts=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--allow-file-access-from-files']
if __name__=='__main__':
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True,args=opts)
  page=b.new_page(viewport={'width':1440,'height':810})
  page.on('pageerror',lambda msg:print('ERROR',msg))
  page.on('console',lambda msg:print(msg.type,msg.text[:900]) if msg.type in ['warning','error'] else None)
  page.goto(Path('work/look.html').resolve().as_uri())
  page.wait_for_function('window.ready')
  for key in sys.argv[2:]:
   vals={'site':[135,184,224,4,8,-50,48],'roof':[53,57,113,99,15,42,45],'dorm':[69,76,-110,93,8,-227],'pool':[38,28,-85,6,2,-129],'back':[-84,75,-275,2,8,-48,39],'plan':[0,558,-74,0,0,-75,47],'half':[-100,88,138,-14,9,-42,47]}
   import json;vals.update(json.load(open('src/review_views.json')))
   vals.update(json.load(open('src/eye_views.json')))
   vals.update(json.load(open("src/room_views.json")))
   u=page.evaluate('(k)=>window.snap(k)',vals.get(key,key))
   Path('work/'+sys.argv[1]+'-'+key+'.jpg').write_bytes(base64.b64decode(u.split(',')[-1]));print('done',key,flush=True)
  b.close()
