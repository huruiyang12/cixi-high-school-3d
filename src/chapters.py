"""Editorial cue sheet, exact frame offsets and container QA."""
from score import F,cuts,count
from pathlib import Path
import csv,av
labels='文蔚路校园 艺术馆观众席 南门 校训石中轴 校训石近景 林荫步道 国旗广场 体育游泳馆 行政图书楼 教学区 教学楼走廊 普通教室 教室后墙 数学学科教室 荷塘题字 荷花与水亭 荷塘全景 田径场标语 西看台 曲桥 折伞露台 庭院木廊 航迹回望 舞台回望 毕业典礼讲台 校训石上空 校园远景'.split()
assert len(labels)==len(cuts)==27
d=Path('慈中漫游')
with av.open(str(d/'慈溪中学校歌.mp4')) as movie:
 assert movie.metadata['title']=='慈溪中学校歌，2022 届毕业典礼/2022 年 6 月'
 assert movie.streams.video[0].frames==count
with (d/'建模资料/校歌分镜.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['序号','画面','起点 mm:ss.s','起始帧（从 0 计）','末帧（含）','时长（秒）','机位类型'])
 for i,(k,c) in enumerate(zip(labels,cuts)):
  start=c[0];n0=round(start*F);n1=round(cuts[i+1][0]*F) if i+1<len(cuts) else count
  w.writerow([i+1,k,f'{int(start//60):02}:{start%60:04.1f}',n0,n1-1,round((n1-n0)/F,4),'SRT 与画面配准' if len(c)==2 else '室内机位' if len(c)>6 else '室外机位'])
