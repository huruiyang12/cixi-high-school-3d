import json,base64,os
from pathlib import Path
import cv2,numpy as np
from PIL import Image
out=Path('慈中漫游');aux=out/'建模资料';aux.mkdir(exist_ok=True)
def embed(p,w=1200):
 im=cv2.imread(str(p));im=cv2.resize(im,(w,round(w*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA)
 return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,91])[1]).decode()
def img(p,label,w=1200):
 return '<figure><img alt="'+label+'" loading="lazy" src="'+embed(p,w)+'"><figcaption>'+label+'</figcaption></figure>'
data=json.load(open('work/metrics.json'));poses=json.load(open('work/poses.json'))
checks=[
 ('143_039','校园全景','入口草坪、屋脊与东侧院落','用不同高度的正俯拍重做屋面，保留局部色差。屋面、东侧住宅和植被仍有明显明度出入。'),
 ('145_010','南门','门额、折角与透空铁艺','从门柱材质中清除了重复人物，补上凹槽与树池。近景树枝和门边地砖仍与原片不同。'),
 ('145_058','叠水与草坪','水池边沿与中轴树列','移除反复出现的岸线，补入水唇与树撑。模型用程序化微波模拟水面，缺少原片中完整的反射。'),
 ('145_115','行政图书楼近景','窗间墙、腰线与门厅','分离旗杆、门廊、石阶、花池与墙面。门厅改用更高机位的画面，减少旗影残留。楼侧与开窗深度仍有估算。'),
 ('154_062','北侧回望','西看台、跑道与楼群背面','修复剧场被地面盖住和看台重影的问题，补入校外路网。远山、楼背及道路边界仍有差异，这一机位的结构相似度略降。')]
extra=[
 ('146_020','行政图书楼','校名牌、主屋脊与侧翼','主屋脊相对檐口的高度经过侧视图复核。左侧台阶与高架保留了轮廓，不含完整构造。'),
 ('162_016','校园南区','体艺区的屋顶与连廊','按航拍斜视和俯视轮廓定位两馆。内院景观、屋面设备与侧门位置为近似。'),
 ('143_045','教学楼群','不同屋面与两侧廊道','分段复原坡屋面、拱窗和连廊。镜头未覆盖的背立面，按可见窗格间距推测。'),
 ('149_000','实验楼球顶','估算机位','球面使用三角网格，周边屋顶及平台各自建模。近侧屋面遮住的球顶范围比原片大。'),
 ('157_012','荷塘','估算机位','曲桥、重檐亭、荷叶与花有独立几何。荷叶分布、杨柳和叠石按画面特征生成，没有逐株测量。'),
 ('145_180','露天剧场与食堂','阶梯、曲桥与屋面设备','剧场下挖，单独生成台阶与挡墙。器材、护栏和空调机组只还原可辨认的主体。'),
 ('156_010','学生公寓','估算机位','根据正面窗列与连廊恢复阳台和集热板。屋檐、设备数量、衣物及公寓入口局部存在误差。'),
 ('154_026','西看台','膜顶与支撑','依据平面轮廓放置看台，分段构建起伏顶棚。拉索接点、座位与临时器材简化。')]
def stamp(k):
 t=int(k[-3:]);return 'DJI_0'+k[:3]+'　%02d:%02d'%(t//60,t%60)
def pair(k,title,topic,comment):
 init=img('work/v1-'+k+'.jpg','初版模型') if k in data else ''
 return f'<section><small>{stamp(k)}</small><h3>{title}</h3><div class="row">'+img('work/lens/'+k+'.jpg','航拍参考帧')+init+img('work/final-'+k+'.jpg','定稿模型 · 已关闭航拍融合')+f'</div><p><b>{topic}</b>　{comment}</p></section>'
m=np.mean(list(data.values()),axis=0)
rows=''.join(f'<tr><td>{title}</td><td>{a[0]:.2f} → {b[0]:.2f}</td><td>{a[1]:.4f} → {b[1]:.4f}</td></tr>' for (k,title,_,_) in checks for a,b in [data[k]])
doc='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>慈溪中学 · 重建审查</title><style>
*{box-sizing:border-box}body{margin:0 auto;padding:48px 5vw 65px;max-width:1640px;background:#f4f4ef;color:#152a27;font:16px/1.8 "PingFang SC","Microsoft YaHei",sans-serif}h1,h2,h3{font-family:"Songti SC","STSong",serif;letter-spacing:.07em;margin:8px 0 18px;line-height:1.32}h1{font-size:clamp(30px,4vw,62px)}h2{font-size:32px;margin-top:62px}h3{font-size:25px}a,small{color:#387561}small{font-family:ui-monospace,monospace;letter-spacing:.13em}header{border-bottom:2px solid;padding:0 0 24px}p{max-width:960px;margin:13px 0}b{color:#244f44}section{margin:30px 0;border-top:1px solid #bccec4;padding-top:24px}.row{display:flex;gap:14px}figure{margin:0;flex:1}img{display:block;width:100%;cursor:zoom-in;border-radius:3px}figcaption{margin-top:5px;color:#48665e;font-size:13px}table{border-collapse:collapse;width:min(100%,820px);text-align:left;font-variant-numeric:tabular-nums}td,th{padding:8px 9px;border-bottom:1px solid #c2d3c9}th{color:#1d4a3e}dialog{padding:6px;background:#f8fbfa;border:none;max-width:98vw}dialog img{width:auto;max-width:94vw;max-height:90vh;cursor:zoom-out}dialog::backdrop{background:#031311c7}@media(max-width:780px){body{font-size:14px;padding-top:28px}.row{flex-direction:column}td,th{padding:5px 2px;font-size:12px}}@media print{section{break-inside:avoid}}</style>
<header><small>2022.06.24　／　浙江省慈溪中学</small><h1>文蔚路校园重建审查</h1>
<p>以自拍航片记录的六月校园为时间基准。<a href="https://www.cxms.net/dsj/">校方大事记</a>记载了迁入文蔚路新校区的过程，<a href="https://www.sohu.com/a/920950280_121123914">迁建设计资料</a>用于核对主轴、院落和功能分区。楼名优先使用镜头中可读的标牌。草坪前保留了当日还在现场的百年庆祝装置。</p>
<p><a href="打开校园.html">进入互动导览</a>　／　<a href="纯模型环游.mp4">看纯模型环游</a>　／　<a href="六月慈中.mp4">看航拍融合版</a></p></header>
<h2>先看模型本身</h2>
<p>本页模型图均关闭视角相关的航拍投影。左图为校正畸变和调色后的航拍帧，右图为相同视角的固定贴图模型。有中图时，它记录第一版结果。点击图片可以放大。</p>
<p>原始素材共 21 段，逐段抽样查看。0143 至 0162 记录 6 月 24 日的校园，0163 的日期和地点都不同，已排除。低空人物镜头没有用来建人物模型。现场可见的外观是还原范围，未建室内或隐蔽结构。</p>
<p>从 119 张候选帧中，有 106 张注册进同一个稀疏重建，包含 62,329 个特征点。按每帧 1600 × 900 像素计算，平均重投影误差为 0.543 像素。这个数值只描述同一批像点对相机解的吻合程度。整体尺度参考飞行字幕，局部坐标原点在草坪北沿，单位近似为米，没有测量控制点。</p>
<p>几何模型以 25 个分组保存，包含 282,018 个三角面和 42 种材质。对主体和构件进行约 1,274 万次遮蔽采样，阴影写入顶点色。网页另有水纹、叶片与旗面微动。晴天直射光和夜景没有对应素材，导览保持原片的日间光色。</p>
<p>航拍融合在参考机位附近主要依赖实拍纹理，镜头离开时逐渐过渡到固定贴图。三处估算机位用已知屋角、球顶和亭顶近似定位。构图相似不能证明立面或细件的测量精度。</p>
<h2>五个固定机位的变化</h2><table><thead><tr><th>机位</th><th>灰度平均绝对误差 ↓</th><th>结构相似度 ↑</th></tr></thead><tbody>''' + rows + f'''<tr><th>等权平均</th><th>{m[0,0]:.2f} → {m[1,0]:.2f}</th><th>{m[0,1]:.4f} → {m[1,1]:.4f}</th></tr></tbody></table>
<p>每格依次列出初版和定稿。将去畸变参考帧和模型输出统一为 1440 × 810，取中央宽高各 80%，按 8 位灰度计算。SSIM 使用 11 像素高斯窗，标准差 1.5。各版的几何、材质、色调和景深环境共同影响这些数值。全景的灰度误差略增，北侧回望的结构相似度略降。参考帧部分也用于建模，这组对照用于找问题，不能替代独立实测。</p>''' + ''.join(pair(*q) for q in checks)+ '<h2>其余导览视角</h2>'+''.join(pair(*q) for q in extra)+'''<dialog id="light"><img alt="大图"></dialog><script>const box=document.querySelector('dialog');for(const el of document.querySelectorAll('figure img'))el.onclick=()=>{box.querySelector('img').src=el.src;box.showModal()};box.onclick=()=>box.close()</script></html>'''
(out/'还原审查.html').write_text(doc.replace('自拍航片','原始航片'))
a=np.load('work/P.npz');p=a['P'];col=a['color'];mask=(p[:,0]>-156)&(p[:,0]<173)&(p[:,1]>-6)&(p[:,1]<52)&(p[:,2]>-302)&(p[:,2]<146)
p=p[mask];col=col[mask]
with (aux/'校园稀疏点云.ply').open('wb') as f:
 f.write(f'ply\nformat binary_little_endian 1.0\ncomment in local XYZ, y up, approximate metres\nelement vertex {len(p)}\nproperty float x\nproperty float y\nproperty float z\nproperty uchar red\nproperty uchar green\nproperty uchar blue\nend_header\n'.encode())
 x=np.zeros(len(p),dtype=np.dtype([('p','<f4',3),('rgb','u1',3)]));x['p']=p;x['rgb']=col;f.write(x.tobytes())
print('cropped cloud',len(p))
(aux/'相机解算.json').write_text(json.dumps(dict(axes='Local metres, Y up, +Z toward entrance, camera coordinates = R * (world - o). x right y down z forward.',calibration='1600x900, principal point (800,450), SIMPLE_RADIAL. f in pixels, k radial. estimated = true for manual fit.',campus_points=len(p),poses=poses),indent=1))
