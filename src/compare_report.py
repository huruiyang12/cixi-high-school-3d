from pathlib import Path
import numpy as np,base64,json,shutil
from r2metrics import main,add
from metrics import compare
from PIL import Image
import io
d=Path('慈中漫游');aux=d/'建模资料';aux.mkdir(exist_ok=True)
p=Path('work/r2')
data={k:[compare('r2/opt',k),compare('r3/now',k)] for k in main+add}
combined=np.array(list(data.values())).mean(0)
stats=json.load(open(aux/'连续帧指标.json'))
(aux/'十九机位对照.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
names={'highway':'高架车流','nearpond':'荷塘近景','aerial':'荷塘俯拍横移','lakeside':'水亭与岸边树木','bank':'河道树冠','walk':'林荫步道','still':'荷塘固定机位'}
mrows=''
for k,title in names.items():
 u,v=[stats[key][k] for key in ('before','final')]
 a=u['meanJitter'];b=v['meanJitter']
 mrows+=f"<tr><td>{title}</td><td>{u['count']}</td><td>{a:.4f}</td><td>{b:.4f}</td><td>{100.*(1.-b/a):.1f}%</td></tr>"
def gray(frame):
 image=Image.open(frame).convert('RGB');buf=io.BytesIO();image.save(buf,'JPEG',quality=94);return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()

geom=json.load(open(p/'geometry.json'))
cams=json.load(open(p/'poses.json'));flight=json.load(open(p/'flight.json'))
for f,g in [('geometry.json','几何统计.json'),('orbit.csv','0154轨迹.csv'),('flight.json','0154复飞参数.json'),('subtitle_stats.json','字幕统计.json'),('subtitle_samples.csv','字幕采样.csv')]:shutil.copy2(p/f,aux/g)
shutil.copy2('work/validation.json',aux/'glTF校验.json')
def picture(path):return 'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()
entries=[
 ('silver','沿河低飞','河岸','河岸和对面住宅按不同结构重做。实时倒影来自镜像相机，波纹由程序生成。住宅内部与河道尽头缺乏近距画面。'),
 ('winglow','主楼北立面','背立面','用 0154 的北侧镜头校正窗带、门厅和两翼。树后首层与暗窗采用相邻开间推断。'),
 ('crown','林荫步道','树木','补入树坑、树撑、排水口、灯具与长椅木板和锚固脚。叶簇采用带透明轮廓的分枝面片，放大后仍可见重复。'),
 ('poolfront','门前叠水','水面','镜像相机跟随观察者。水面以视角控制反射强度，局部波纹扰动反射的采样方向。台阶水池共用一个近似反射平面。'),
 ('canal','河道上方','树木与水','补上两岸树列、砖墙、栏杆、草带与沿河小路。树高、树距和局部遮挡为推断。'),
 ('lotuspond','荷塘西岸','绿化','以垂柳和不规则石块替换旧岸线。水亭、曲桥和叶面都有立体结构。枝叶分布与岩石形状有估算。'),
 ('154_062','跑道北端','主楼背面','重做北侧窗列和体育馆北墙，并校正白色看台端面。远景来自校外几何和固定天际线，不含完整城市模型。'),
 ('154_056','体育馆北墙','高架','调出悬挑红墙、两侧深色玻璃带和嵌入式入口。路面车辆按程序移动，与拍摄当天的车流不一一对应。'),
 ('154_026','西看台与高架','校外建筑','把重复的箱形住宅换成有窗口、门厅、圆顶及裙楼的分栋建筑。白色膜顶补了支架和通行踏步。'),
 ('154_017','西侧街区','方位','按重建点云调整白色高楼、圆顶楼和高架相对关系。楼后远景只承担轮廓和明暗。'),
 ('154_038','西看台斜景','街区','调整道路的护栏与桥下通道。远处的楼间距与路面材质仍较概括。'),
 ('154_065','北弯道回望','背立面','核对教学楼背面、行政图书楼两翼和体育馆的连续天际线。'),
 ('143_010','校园东南角','周边','重建河对岸住宅，补出路口和在建楼的屋面、围护与升降架。校外远处部分地物仍使用平面影像。'),
 ('145_010','南门','门前树列','修整树池、树冠透空与树撑。门额和铁艺使用固定纹理。'),
 ('145_058','中央草坪与水池','反射','重新合成草坪与水池边缘，调整水色、倒影和镜面扰动。缺少实测水深和风场。'),
 ('143_039','校园全景','整体','提高俯视曝光，调整树冠遮蔽与远景雾。场地整体位置由摄影测量与 SRT 约束，不能用于工程放样。'),
 ('143_045','教学楼群','教学区','检查屋面、连廊和林带在斜俯视角下的透视。'),
 ('143_075','北侧边界','邻校','结合围栏、道路和主立面确定北侧街区层次。看不到的体块和区域做了概括。'),
 ('145_115','主楼近景','误差复查','首层墙面与树冠遮挡仍有偏差。广场依据俯拍定位，叠加了近看可见的砖缝和磨损。两项静态指标都略有退步。'),
 ('146_020','行政图书楼','正面','核对屋脊、红砖窗间墙和门廊层次。'),
 ('149_000','实验楼球顶','估算机位','加入瓦面角度高光和玻璃反射色。球顶旁屋檐仍有明显偏差。'),
 ('157_012','荷塘近景','估算机位','校正东岸低空通道的错误树位。近处荷叶与垂柳为近似分布。荷塘细节增加后灰度误差略升，结构相似度有所改善。'),
 ('145_180','露天剧场与食堂','误差复查','原片中剧场阶梯有明显风化，模型的阶梯仍较规整。此次同时检查水边的灌木、草丛与岸线。'),
 ('156_010','学生公寓','估算机位','阳台、连廊和集热板的深度有估算，窗格复用和原片有差异。'),
 ('162_016','体艺区','屋面','用俯视画面对位屋脊和内院，部分设备细节仍较简单。')]
rows=[];scores=[]
notes={'walk':'两次测试的起始镜头均在林荫步道上。树池、边石和长椅均有实际厚度，排水口按近景补出。','aerial':'平面水塘沿真实岸线裁出，水层和曲桥不再与多张叶片底图重合。曲桥与亭下平台相接。','nearpond':'用俯拍图取色生成荷叶，沿水际补上芦苇、地被与低灌木。每片叶的实际位置和花量并非逐株测量。','bank':'加入岸边草丛、遮蔽与多尺度水纹，控制叶簇移动幅度。','lakeside':'检查水亭附近的遮挡与栏杆转角。','highway':'每辆车使用单独的实例坐标，整车移动和回绕。早期存档逐顶点回绕会偶发贯穿道路的白线。','still':'同一相机静止，风、水与远处车流保持运行。'}
for k in ['aerial','walk','nearpond','bank','lakeside','highway','still']:
 rows.append(dict(title=names[k],type='连续帧',stamp='同一条测试序列 · 起始帧',old=gray(Path('work/r3/before')/(k+'.png')),new=gray(Path('work/r3/final')/(k+'.png')),ref=None,note=notes[k]))

for k,name,category,desc in entries:
 old,new=picture(p/f'opt-{k}.jpg'),picture(Path('work/r3')/f'now-{k}.jpg')
 ref=None;stamp='自由机位 · 无同角度实拍';score=''
 if k in data:
  cam=cams[k];t=cam['srt']['t'];a,c=data[k];ref=picture(Path('work/lens')/(k+'.jpg'))
  stamp=f'DJI_0{k[:3]}　{int(t//60):02d}:{t%60:06.3f}　/　SRT {cam["srt"]["altitude"]:.1f} m'
  scores.append(f'<tr><td>{name}</td><td>{stamp}</td><td>{a[0]:.2f} → {c[0]:.2f}</td><td>{a[1]:.4f} → {c[1]:.4f}</td></tr>')
 rows.append(dict(title=name,type=category,note=desc,stamp=stamp,old=old,new=new,ref=ref))
prefix='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>慈溪中学 · 校园模型复核</title><style>
:root{--accent:#175c51;--fg:#152d29;--line:#c8d3cd}*{box-sizing:border-box}body{color:var(--fg);font:15px/1.8 "PingFang SC",sans-serif;background:#f4f5f0;margin:0 auto;padding:36px 4vw 90px;max-width:1720px}header{display:flex;justify-content:space-between;flex-wrap:wrap;align-items:flex-end;border-bottom:2px solid var(--fg);padding-bottom:17px;margin-bottom:24px}h1,h2{font-family:"Songti SC",serif;line-height:1.24;letter-spacing:.06em;margin:4px 0 12px;font-weight:600}h1{font-size:clamp(28px,3.4vw,52px)}h2{font-size:27px;margin-top:34px}a,small{color:var(--accent)}a{font-size:14px;text-underline-offset:5px}small{letter-spacing:.14em;font-weight:600}header nav{display:flex;gap:18px;flex-wrap:wrap}button,select{font:inherit;cursor:pointer;border:1px solid var(--line);border-radius:8px;background:white;color:var(--fg);padding:6px 13px}button:hover,button.on{background:var(--accent);color:white}button:disabled{opacity:.4;cursor:default}main{display:grid;grid-template-columns:220px 1fr;gap:30px;align-items:start}aside{max-height:min(780px,62vw);overflow-y:auto;border-right:1px solid var(--line);padding-right:14px}aside button{width:100%;border:0;text-align:left;margin-bottom:3px;letter-spacing:.04em;background:none}aside button span{font:12px ui-monospace,monospace;opacity:.6;margin-right:16px}#stage{position:relative;aspect-ratio:16/9;overflow:hidden;background:#19282a;border-radius:7px}#stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}#stage #before{clip-path:inset(0 50% 0 0)}input{position:absolute;inset:0;width:100%;margin:0;height:100%;opacity:0;cursor:ew-resize}#line{position:absolute;top:0;bottom:0;left:50%;width:2px;background:white;box-shadow:0 0 5px #0007}#line:after{content:'↔';position:absolute;top:50%;left:50%;background:white;border-radius:50%;width:37px;height:37px;line-height:37px;text-align:center;transform:translate(-50%,-50%);font-size:22px}em{font-style:normal;background:#071e1ec7;color:white;position:absolute;top:14px;padding:4px 14px;border-radius:6px;font-size:13px;letter-spacing:.06em}#left{left:15px}#right{right:15px}#bar,#options{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}#bar{margin-bottom:11px}#bar h2{margin:0}#stamp{font:13px ui-monospace,monospace;color:#487068}#options{margin-top:15px}#select{display:none}p{max-width:980px;margin:11px 0}.text{border-top:1px solid var(--line);margin-top:28px}.numbers{display:flex;gap:42px;flex-wrap:wrap}.numbers b{display:block;font:28px/1.35 ui-monospace,monospace;color:var(--accent)}table{border-collapse:collapse;width:min(100%,1090px);font-variant-numeric:tabular-nums;text-align:left}td,th{padding:8px 12px;border-bottom:1px solid var(--line)}th{font-weight:600}#scroll{overflow:auto} #scroll table{white-space:nowrap}#note{font-size:15px} #small{font-size:13px;color:#49635a}
@media(max-width:880px){body{padding:22px 14px 60px}main{display:block}aside{display:none}#select{display:block;width:100%;margin-bottom:17px}#options button{font-size:13px;padding:5px 10px}#options{gap:4px}.numbers{gap:18px}#line:after{font-size:17px;height:28px;width:28px;line-height:28px}em{font-size:12px;padding:3px 8px}#bar h2{font-size:23px}}
</style>
<header><div><small>浙江省慈溪中学　/　2022.06.24</small><h1>步行与水岸 · 同机位复核</h1></div><nav><a href="2022影像考证.html">室内与校训考证</a><a href="打开校园.html">互动导览</a><a href="打开校园.html#orbit">沿航迹复飞</a><a href="航迹复飞对照.mp4">原片同步对照</a><a href="打开校园.html#walk">步行预览</a><a href="建模资料/连续帧对照.mp4">闪烁对照</a></nav></header>
<main><aside></aside><div><select id="select" aria-label="选择观察点"></select><div id="bar"><h2 id="title"></h2><span id="stamp"></span></div>
<div id="stage"><img id="after" alt="本次三维渲染"><img id="before" alt="对照图像"><em id="left">初版存档</em><em id="right">新版模型</em><div id="line"></div><input type="range" min="0" max="100" value="50" aria-label="左右滑动比较画面"></div>
<div id="options"><div><button id="prev">←</button> <button id="next">→</button></div><div><button id="former" class="on">对照存档</button> <button id="original">对照原片</button> <button id="only">只看新版</button></div></div>
<p id="note"></p><div id="small">所有模型图均关闭航拍融合。拖动竖线比较，方向键切换机位。自由机位只比较两版模型。</div></div></main>
<div class="text"><h2>连续帧复查</h2>
<p><a href="建模资料/连续帧对照.mp4">播放七组逐帧对照</a>。左边是改进闪烁前的存档，右边是本次渲染。关闭航拍融合，按相同的相机、路径和时间在本机 Chrome 渲染。原始采样为 960 × 540、每秒 24 帧，取灰度值后比较，片中两侧均等比缩小。</p>
<p>在高架区域，相邻帧灰度差超过 39 的像素经过 5 × 2 的膨胀后，连通区域横跨超过画面宽度三分之一的突变从 16 帧降至 0 帧。该片段总长 120 帧。这个判据专门检查横贯路面的错误亮线，不能排除细小的像素闪动。</p>
<p>下表给出各观察区域的平均灰度二阶差，计算方法是每个像素相隔一帧的两次灰度变化之差取绝对值，再除以二并求平均。车流、叶片摆动和相机位移也会影响结果，数值不代表所有变化都是缺陷。测试只说明这些固定片段的表现。</p>
<div style="overflow:auto"><table><thead><tr><th>区域</th><th>帧数</th><th>早期存档</th><th>本次</th><th>降幅</th></tr></thead><tbody>@@STATS@@</tbody></table></div>
<p>步行预览限定在林荫步道、主楼广场、荷塘东岸、曲桥水亭、沿河小径、南门外、校训石前、庭院木廊和国旗广场。眼高约 1.65 米，允许沿路线前后和小幅横移。台阶、植被以及近处构件基于画面估算。<a href="慈溪中学校歌.mp4">完整校歌影片</a>使用提供的录音和纯模型相机。</p>
<h2>字幕与飞行轨迹</h2>
<div class="numbers"><div><b>22,286</b>20 段 SRT 记录</div><div><b>22</b>0154 画面定位帧</div><div><b>约 365 m</b>局部坐标估算航程</div><div><b>63 s</b>原片第 2 至 65 秒</div></div>
<p>按视频帧实际时间在字幕序列中插值，读取经纬度、相对高度、快门和色温。字幕未给出云台朝向。用 106 个影像解算机位建立校园坐标系，再对 0154 单独配准，用 22 个光学机位约束平滑后的平移轨迹，用旋转样条补足姿态。此段水平拟合残差的中位数为 0.39 米，均方根为 0.63 米。它们只描述同一批控制帧的拟合情况，不能代表建筑的实测精度。高度基准也与模型地面有差异。</p>
<p>草坪树列、河岸、主楼北墙和周边楼群按多机位复核。远处城市用简化几何和固定的环形背景，后者主要用于天际线。网页水面由镜像相机实时渲染。GLB 保存固定材质与可复用网格，动态倒影、风和车流保留在网页中。树木和灌木为估算布置，可在<a href="2022影像考证.html">影像考证</a>中查看艺术馆、走廊和两种教室的模型及参考依据。</p>
<h2>19 个航拍机位的图像误差</h2>
<p>按 1440 × 810 输出，取中央宽高各 80% 做对比。灰度平均绝对误差的范围是 0 至 255。结构相似度 SSIM 使用 11 像素的高斯窗口。参考帧已去畸变并调色，部分也参与了建模，结果只用于同一套画面内复核。自由机位不计入。下表时间取抽帧时间，字幕高度相对于无人机起飞基准。</p>
<p>@@STATIC@@。静帧指标关注与原片的逐像素一致性，连续帧复查关注画面是否跳动。本次改善了连续帧表现，新增的地面和岸边细节与原片并非逐像素重合。</p>
<div id="scroll"><table><thead><tr><th>区域</th><th>素材、时间与相对高度</th><th>灰度误差 ↓</th><th>SSIM ↑</th></tr></thead><tbody>'''
suffix='''</tbody></table></div><h2>时间范围与资料</h2><p>按 2022 年 6 月 24 日航拍影像还原。另一天的 DJI_0163 不在本校区，已排除。校区年代与分区参考<a href="https://www.cxms.net/dsj/">校方大事记</a>和<a href="https://www.sohu.com/a/920950280_121123914">校区迁建设计介绍</a>。带有估算机位的球顶、荷塘和宿舍近景只作视觉参考。</p></div>
<script>const data=RECORDS;
const e=s=>document.querySelector(s),sel=e('#select');let ix=0,source='old';
const btn=data.map((o,i)=>{let b=document.createElement('button');b.innerHTML='<span>'+('0'+(i+1)).slice(-2)+'</span>'+o.title;b.onclick=()=>draw(i);e('aside').append(b);sel.add(new Option(o.title,i));return b});
function set(v){e('input').value=v;e('#line').style.left=v+'%';e('#line').hidden=v==0;e('#left').hidden=v<18;e('#right').hidden=v>82;e('#before').style.clipPath='inset(0 '+(100-v)+'% 0 0)'}
function draw(i){ix=(i+data.length)%data.length;const o=data[ix];sel.value=ix;btn.forEach((b,j)=>b.classList.toggle('on',j===ix));btn[ix].scrollIntoView({block:'nearest'});e('#original').disabled=!o.ref;if(source==='ref'&&!o.ref)source='old';e('#before').src=source==='ref'?o.ref:o.old;e('#after').src=o.new;e('#left').textContent=source==='ref'?'航拍原帧':'早期存档模型';e('#former').classList.toggle('on',source==='old');e('#original').classList.toggle('on',source==='ref');e('#only').classList.toggle('on',source==='new');e('#stamp').textContent=o.stamp;e('#title').textContent=o.title;e('#note').textContent=o.note;set(source==='new'?0:50)}
e('#prev').onclick=()=>draw(ix-1);e('#next').onclick=()=>draw(ix+1);sel.onchange=()=>draw(+sel.value);
for(const [id,n] of [['former','old'],['original','ref'],['only','new']])e('#'+id).onclick=()=>{source=n;draw(ix)}
e('input').oninput=ev=>{set(+ev.target.value)};
document.onkeydown=event=>{if(event.target.tagName==='INPUT')return;if(event.key==='ArrowLeft')draw(ix-1);if(event.key==='ArrowRight')draw(ix+1)};draw(0)</script></html>'''
prefix=prefix.replace('@@STATS@@',mrows).replace('@@STATIC@@',f'相较早期存档，灰度平均绝对误差从 {combined[0,0]:.2f} 变为 {combined[1,0]:.2f}，结构相似度均值从 {combined[0,1]:.4f} 变为 {combined[1,1]:.4f}')
(d/'还原审查.html').write_text(prefix+''.join(scores)+suffix.replace('RECORDS',json.dumps(rows,ensure_ascii=False)))
print('comparison page',len(rows),'view pairs,',len(scores),'references')
