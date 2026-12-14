from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import numpy as np,cv2,subprocess,json,imageio_ffmpeg
d=Path('慈中漫游/建模资料')
data=Path('work/r3')
names={'highway':'高架车流','nearpond':'荷塘近景','aerial':'荷塘俯拍横移','lakeside':'水亭与岸边树木','bank':'河道树冠','walk':'林荫步道','still':'荷塘固定机位'}
stats={k:json.load(open(data/k/'motion.json')) for k in ['before','final']}
def font(n):return ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc',n)
def frames(g,k):
 path=data/g/(k+'.npy')
 if path.exists():return np.load(path,mmap_mode='r')
 with np.load(path.with_suffix('.npz')) as payload:return np.cumsum(payload['d'],axis=0,dtype=np.uint8)
def run():
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 proc=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x720','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-movflags','+faststart',str(d/'连续帧对照.mp4')],stdin=subprocess.PIPE)
 for k in names:
  old,new=[frames(g,k) for g in ['before','final']]
  im=Image.new('RGB',(1920,720),'#101f24');draw=ImageDraw.Draw(im)
  for x,txt,info in [(25,'上版','before'),(985,'新版','final')]:
   group=stats[info][k];draw.text((x,27),txt,font=font(32),fill='#f0f2e9')
   label=('超过画宽三分之一的突变　%d / 120 帧'%group['largeFlashFrames']) if k=='highway' else ('区域灰度二阶差　%.3f'%group['meanJitter'])
   draw.text((x+129,38),label,font=font(19),fill='#a3cfc0')
  draw.text((28,648),names[k],font=font(25),fill='#d1e5df')
  draw.text((1891,648),'相同机位与时间轴　 /　 24 帧每秒　 /　 灰度检查',font=font(20),anchor='rt',fill='#c1d8cc')
  for j in range(len(old)):
   a=im.copy()
   for x,z in [(20,old),(977,new)]:
    a.paste(Image.fromarray(z[j]).resize((923,519)),(x,94))
   draw=ImageDraw.Draw(a)
   draw.line((20,694,1900,694),fill='#496456',width=2)
   draw.line((20,694,20+1880*(j+1)/len(old),694),fill='#bdebd4',width=4)
   draw.text((960,650),f'{j+1:03} / {len(old):03}',fill='#bdebd4',font=font(19),anchor='mt')
   proc.stdin.write(a.tobytes())
 proc.stdin.close();assert proc.wait()==0
 (d/'连续帧指标.json').write_text(json.dumps(stats,indent=2))
if __name__=='__main__':run()
