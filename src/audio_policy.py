"""Exercise the first-interaction fallback deterministically in Chrome, even when autoplay is allowed."""
from check import *
import json
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
 page=b.new_page(viewport={'width':1280,'height':720})
 page.add_init_script('''(()=>{
  const proto=HTMLMediaElement.prototype, native=proto.play;
  const prop=Object.getOwnPropertyDescriptor(proto,'autoplay');
  Object.defineProperty(proto,'autoplay',{...prop,set(){this.removeAttribute('autoplay')}});
  let gate=true;
  window.addEventListener('pointerdown',ev=>{if(ev.isTrusted)gate=false},{capture:true});
  proto.play=function(){if(gate)return Promise.reject(new DOMException('Test automatic playback rejection','NotAllowedError'));return native.call(this)};
 })()''')
 page.goto(Path('慈中漫游/打开校园.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=42000)
 page.wait_for_function('window.ready',timeout=40000);page.wait_for_timeout(800)
 def status():return page.evaluate('''()=>{let a=document.querySelector('#anthem');return [a.paused,a.currentTime,!document.querySelector('#notice').hidden]}''')
 info={'test':'Simulated NotAllowedError before the first trusted pointer event','before':status()}
 page.mouse.click(681,381);page.wait_for_timeout(680)
 info['after']=status()
 print(info,flush=True)
 assert info['before']==[True,0,True] and not info['after'][0] and info['after'][1]>.21 and not info['after'][2]
 Path('work/r4/unlock.json').write_text(json.dumps(info,indent=2))
 b.close()
