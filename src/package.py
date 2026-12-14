from pathlib import Path
import re,base64,json,sys,shutil
from song import SONG
out=Path("慈中漫游")
def b64(p):return base64.b64encode(Path(p).read_bytes()).decode()
def image(p):return 'data:image/jpeg;base64,'+b64(p)
poses=json.load(open('work/r2/poses.json'))
keys=list(dict.fromkeys(re.findall("'(1[0-9]{2}_[0-9]{3})'",open('src/tour.js').read())))
c={k:poses[k] for k in keys}
print(len(keys),keys)
html=open('src/index.html').read()
src=open('work/site.js').read().replace('</script','<\\/script')
data='window.cams='+json.dumps(c)+';'
data+='window.flight='+Path('work/r2/flight.json').read_text()+';window.views='+Path('src/review_views.json').read_text()+';'
if not (out/'慈溪中学校歌.m4a').exists() or SONG.resolve()!=(out/'慈溪中学校歌.m4a').resolve():shutil.copy2(SONG,out/'慈溪中学校歌.m4a')
data+='window.anthemSource="data:audio/mp4;base64,'+b64(SONG)+'";'
if 'dev' in sys.argv:
 js='<script>'+data+'</script><script src="site.js"></script>'
 Path('work/dev.html').write_text(html.replace('POSTER_URL','lens/143_039.jpg').replace('<!--ASSETS-->',js))
else:
 from PIL import Image
 a=Image.open('work/lens/143_039.jpg');a.thumbnail((1280,720));a.save('work/poster.jpg',quality=78)
 data+='window.media='+json.dumps({k:image('work/'+('tex' if k in ('sky','skyline') else 'lens')+'/'+k+'.jpg')for k in keys+['sky','skyline']})+';'
 data+='window.asset="'+b64(out/'慈溪中学.glb')+'";'
 js='<script>'+data+'</script><script>'+src+'</script>'
 (out/'打开校园.html').write_text(html.replace('POSTER_URL',image('work/poster.jpg')).replace('<!--ASSETS-->',js))
