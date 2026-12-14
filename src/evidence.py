"""A self-contained, source-indexed review. No external photographs are requested by the viewer."""
import json,io,base64
from pathlib import Path
from PIL import Image
from html import escape
out=Path('慈中漫游');aux=out/'建模资料';w=Path('work/r4')
def jpg(path,wide=1280,top=0):
 a=Image.open(path).convert('RGB')
 if top:a=a.crop((0,round(a.height*top),a.width,a.height))
 a.thumbnail((wide,1100),Image.Resampling.LANCZOS)
 buf=io.BytesIO();a.save(buf,'JPEG',quality=90)
 return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
sources={
 '毕业典礼':'https://www.cxms.net/xysh/624.html',
 '数学组活动':'https://www.cxms.net/jyzfc/339.html',
 '学校简介':'https://www.cxms.net/xxjj/',
 '2023 年馆内照片':'https://www.cxms.net/czxw/1082.html',
 '2024 年馆内照片':'https://www.cxms.net/xysh/1435.html',
 '社会主义核心价值观':'https://slt.jl.gov.cn/ztzl/xxgcxjpxsdzgtsshzysx/xxyt/201807/t20180711_3402984.html',
 '校徽原图':'https://www.cxms.net/skin/images/logo.png',
 '课室地形图底图':'https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg'}
def link(k):return '<a target="_blank" rel="noopener" href="'+sources[k]+'">'+k+' ↗</a>'
seq=[
 ('普通教室','后墙','rear','立在桌上的木椅','随附照片 · 普通教室后墙','class','“博学笃志　切问近思”的八个字从照片分离，保留了书写的笔势。软木板右上角横排五张奖状，左侧是攀岩剪影。下方木柜、洗手液、校服、帆布袋按画面补出，纸上没有学生姓名。'),
 ('普通教室','课桌','desk','从座位上看讲台','竖屏视频 · 00:02.4 · 桌椅局部','B2.4','短片里有深色桌斗、笔槽和三根竖档的木椅。讲台前方是深绿黑板、左侧投影、右上圆钟和两侧地图。学科内容参考校方的教学照片，投影片、板书和地图为示意。'),
 ('普通教室','吊扇','ceiling','抬头看灯与扇','随附照片 · 教室顶面','class','三叶吊扇有浅色扇叶和金色轴盖。矩形灯板由两根细杆吊挂，窄灯另有斜吊线。六组风扇的位置为估计。侧窗配棕色束帘，窗外景色来自校内航拍取色。'),
 ('普通教室','公告栏','notes','黑板背后的公告栏','随附照片 · 公告栏','class','表格、便签、图钉和奖状都独立布置。照片中的班级装饰只代表这一间教室，未据此推定全校统一陈设。'),
 ('教学楼走廊','走廊','gallery','从走廊看向尽头','你好 2023 · 01:58.6','A118.6','窗洞外侧是红砖，内侧是浅色墙裙。靠墙摆放木桌，几把椅子暂时放在桌面。用镜像相机重算地砖里的窗框、灯具和桌脚。走廊长度及朝向为推定。'),
 ('教学楼走廊','铭牌','timeline','文蔚路校区　直达　明天','你好 2023 · 02:03.0','A123.0','铭牌中间标注“2016-至今”，校园标识两侧接红色横带。镜头没有拍到从走廊走到铭牌的连续过程，模型将二者放在同一展廊，便于查看。'),
 ('广场和庭院','体育馆','gymFront','大拱门后的玻璃门厅','你好 2023 · 01:11.4','A71.4','对照长片的正立面，重建了红砖拱和曲面拱底。白色折返楼梯分列两侧，透过拱门能看见玻璃门厅。上层凹廊、栏杆与坡顶按画面比例推定。'),
 ('广场和庭院','国旗广场','square','国旗广场的石栏','你好 2023 · 00:50.4','A50.4','按画面补上国旗广场镏金字、浅色石栏、柱帽与收分踏步。栏板纹饰和结构尺寸仍有简化。'),
 ('广场和庭院','长椅','chairs','林荫道上的双面长椅','你好 2023 · 01:05.4','A65.4','长椅背靠背摆放。拆分座面木条、倾斜椅背和两侧金属脚，保留路面分缝与草地边界。'),
 ('广场和庭院','露台','garden','树下的收伞与桌椅','你好 2023 · 00:59.4','A59.4','从弧形伞架、成束伞布和深色桌椅还原木露台。现有视频没有给出其精确位置，暂置于教学区庭院。'),
 ('广场和庭院','木廊','shadeGarden','教学楼间的廊架','你好 2023 · 01:42.9','A102.9','木格顶沿长边排开，下方有浅色石柱脚和连续坐凳。这是依据单一角度推定的庭院场景。'),
 ('广场和庭院','操场','sport','顽强拼搏　超越自我','你好 2023 · 00:32.4','A32.4','球门后方八块蓝框白底标语牌挂在绿色围网上，分为两组。画面中的人物没有复刻。'),
 ('广场和庭院','玻璃门','doors','红色防撞条','你好 2023 · 01:51.6','A111.6','玻璃门装有金属长拉手和带校徽的红条。原片无法确认门厅所属楼栋，模型用这组细节补充行政图书楼入口，玻璃反射是近似贴图。'),
 ('艺术馆','观众席','hall','回到毕业典礼','校方 · 2022 年 6 月 24 日','', '毕业典礼在校艺术馆举行，活动主题为“青春不负，未来可期”。依据活动照片重绘红金色带、校徽和舞台大屏，补出褶幕、灯架、花槽和讲台。记录空场的空间关系，画面没有复刻师生。'),
 ('艺术馆','讲台','lectern','站在讲台旁','校方 · 2022 年毕业典礼','', '从侧面能看到讲台的木饰面、圆形校徽、麦克风和台口的落差。舞台木地板对屏幕的反光随观看方向改变。'),
 ('艺术馆','舞台回望','stage','从舞台回望','校方 · 2023 与 2024 年馆内照片','', '红色座椅区由两条过道分隔。后侧为楼座和分段栏板，墙面按后续照片补入木色吸声板。座位数量和楼座坡度只描述本模型。'),
 ('数学学科教室','拼桌','math','有别于排排坐的课堂','校方 · 2022 年 5 月数学组活动','', '黑色格栅顶、方形灯、六边形拼桌、升降圆凳和窗边几何模型来自数学组活动照片。课桌数量与墙面图案为推定重绘。'),
 ('数学学科教室','教具','mathModel','窗边的几何模型','校方 · 数学组活动','', '立方体、圆锥和圆柱放在窗边，数学图案隔着一排窗格。画面用于展示空间和教具，不能据此确定当时某节课的内容。'),
 ('校训与水岸','校训','motto','爱国、求真、执著、创新','DJI_0145 · 00:52.02','', '在 00:52.02 的画面校正碑石正面，提取金字轮廓并按边缘加厚。保留石上的“愛國　求真　執著　創新”，导览采用校方简体表述。'),
 ('校训与水岸','西侧花箱','valuesL','富强、民主、文明、和谐、自由、平等','DJI_0145 · 00:28 至 00:56','', '面朝行政图书楼，十二组花箱从左至右排列。原片近景只能看到其中一部分，结合连续影像与规范词序补齐。'),
 ('校训与水岸','东侧花箱','valuesR','公正、法治、爱国、敬业、诚信、友善','DJI_0145 · 00:28 至 00:56','', '右半组始于“公正”。花箱竖边、底脚、横格栅与矮灌木分别建模，避免植被盖住文字。'),
 ('校训与水岸','荷塘','pledge','家国担当，世界责任','DJI_0157 · 荷塘东岸','', '按提供的原文更正。八块字牌分列校徽两侧，左侧“家国担当”，右侧“世界责任”。支架后的荷叶、芦苇和灌木按水际分布近似生成。')]
links={'艺术馆':['毕业典礼','2023 年馆内照片','2024 年馆内照片'],'普通教室':['数学组活动'],'教学楼走廊':[],'广场和庭院':[],'数学学科教室':['数学组活动'],'校训与水岸':['学校简介','社会主义核心价值观']}
refs={};pages=[]
for cat,label,k,name,src,ref,desc in seq:
 if ref and ref not in refs:
  pic=w/('new/'+ref+'.jpg')
  if ref=='class' and not pic.exists():pic=w/'new/class-preview.jpg'
  refs[ref]=jpg(pic,1200,.583 if ref.startswith('B') else 0)
 pages.append(dict(cat=cat,tab=label,key=k,name=name,src=src,ref=ref,desc=desc,links='　'.join(map(link,links[cat])),image=jpg(w/('final-'+k+'.jpg'),1440)))
data=dict(images=refs,items=pages)
tmpl=Path('src/evidence.html').read_text()
tmpl=tmpl.replace('@@DATA@@',json.dumps(data,ensure_ascii=False,separators=(',',':'))).replace('@@REAL@@',jpg('work/lens/145_042.jpg',1600)).replace('@@RENDER@@',jpg(w/'final-145_042.jpg',1440)).replace('@@LINKS@@',''.join(map(link,sources)))
(out/'2022影像考证.html').write_text(tmpl)
# Retain the entire camera bundle and add the measured 42 s pose without throwing away the other calibrated frames.
p=aux/'相机解算.json'
m=json.loads(p.read_text()) if p.exists() else {'poses':{}}
m['poses'].update(json.loads(Path('work/r2/poses.json').read_text()))
p.write_text(json.dumps(m,ensure_ascii=False,indent=1))
index=dict(sources=sources,indoor=json.loads(Path('src/room_views.json').read_text()),details=json.loads(Path('src/review_views.json').read_text()),evidence=[{z:a[z] for z in ('key','name','src','desc')} for a in pages])
(aux/'室内与补拍索引.json').write_text(json.dumps(index,ensure_ascii=False,indent=2))
