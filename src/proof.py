"""Two supplementary source frames against corresponding rendered details, exported from the evidence viewer."""
from check import *
from PIL import Image
d=Path('慈中漫游')
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=opts[:-1]+['--mute-audio'])
 page=b.new_page(viewport={'width':1480,'height':1008})
 page.goto((d/'2022影像考证.html').resolve().as_uri())
 page.evaluate("""async()=>{
 document.body.innerHTML='<article><header><strong>慈溪中学</strong><span>文蔚路校区　/　校园影像复原</span><div>2022.06</div></header><div class="heads"><b>补充实拍</b><b>三维复原</b></div><div id="compare"></div></article>';
 const group=document.querySelector('#compare');
 for(const [id,source,caption] of [['rear','教室照片','普通教室 · 公告栏与吊扇'],['gymFront','你好 2023　/　01:11','体育游泳馆 · 东立面']]){
  const item=items.find(it=>it.key===id);
  const entry=document.createElement('div');entry.className='proof';
  for(const [url,n] of [[data.images[item.ref],source],[item.image,caption]]){
   const fig=document.createElement('figure'),img=new Image();img.src=url;await img.decode();fig.append(img);
   const c=document.createElement('figcaption');c.textContent=n;fig.append(c);entry.append(fig)
  }
  group.append(entry)
 }
}""")
 page.add_style_tag(content="""body{background:#f4f4ee;color:#19352d}article{inset:0;padding:0 34px}header{display:flex;width:100%;height:88px;padding:0;border-bottom:1px solid #bcbbb0;gap:24px;justify-content:flex-start}header div{margin-left:auto;letter-spacing:.1em;font-size:18px;color:#486057}header strong{font:700 34px 'Songti SC',serif}header span{color:#486057;font-size:18px;letter-spacing:.075em}.heads,.proof{display:grid;grid-template-columns:4fr 5fr;gap:14px}.heads{height:58px;align-items:center}.heads b{font:600 20px 'PingFang SC',sans-serif;letter-spacing:.14em;color:#894536}.proof{margin-bottom:14px}figure{height:409px;position:relative;overflow:hidden;border-radius:4px}figure img{width:100%;height:100%;object-fit:cover}figcaption{font:18px 'PingFang SC',sans-serif;bottom:15px;left:15px;padding:8px 14px;background:#101e1ec7}.proof:last-child figure:first-child img{object-position:50% 48%}""")
 page.screenshot(path=str(d/'实拍与模型.jpg'),quality=95)
 b.close()
a=Image.open(d/'实拍与模型.jpg');a.thumbnail((810,600));a.save('work/r4/proof.jpg',quality=91)
