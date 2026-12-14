from pathlib import Path
import sys
from PIL import Image,ImageDraw
def make(v,names,f,w=530,n=2):
 h=round(w*9/16);dst=Image.new('RGB',(w*n,h*((len(names)+n-1)//n)))
 for i,k in enumerate(names):
  p=Path('work/r2')/(v+'-'+k+'.jpg')
  if not p.exists():print(p);continue
  a=Image.open(p).resize((w,h),Image.Resampling.LANCZOS); ImageDraw.Draw(a).text((5,6),k,fill='white',stroke_width=1,stroke_fill='black',font_size=14);dst.paste(a,(i%n*w,i//n*h))
 dst.save('work/r2/'+f+'.jpg',quality=93)
if __name__=='__main__':make(sys.argv[1],sys.argv[3:],sys.argv[2],620)
