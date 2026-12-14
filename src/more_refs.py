from pathlib import Path
import av,cv2,json,numpy as np
import os
defaultA=Path.home()/'Downloads'/'非官方宣传片之慈溪中学你好2023_非官方宣传片之慈溪中学你好2023_暑假拍的照片现在才整出来哭惹.mp4'
inputs=[Path(os.environ.get('CIXI_MONTAGE',defaultA)),Path(os.environ.get('CIXI_PORTRAIT','b36f3f868b826cd3b1946da360a7d44a.mp4'))]
photo=Path(os.environ.get('CIXI_PHOTO','classroom-original.jpg'))
base=Path('work/r4/new');base.mkdir(exist_ok=True,parents=True)
def sheet(imgs,name,w=200,h=114,col=5):
 dst=np.zeros((h*((len(imgs)+col-1)//col),w*col,3),'uint8')
 for i,(t,img) in enumerate(imgs):
  sh=min(w/img.shape[1],h/img.shape[0]);a=cv2.resize(img,None,fx=sh,fy=sh,interpolation=cv2.INTER_AREA)
  cv2.putText(a,str(t),(3,h-7),cv2.FONT_HERSHEY_SIMPLEX,.43,(0,0,0),3)
  cv2.putText(a,str(t),(3,h-7),cv2.FONT_HERSHEY_SIMPLEX,.43,(255,255,255),1)
  v=i//col*h;u=i%col*w
  dst[v:v+a.shape[0],u:u+a.shape[1]]=a
 cv2.imwrite(str(base/(name+'.jpg')),dst)
if __name__=='__main__':
 if photo.exists():
  pic=cv2.imread(str(photo));print(pic.shape);cv2.imwrite(str(base/'class.jpg'),pic,[1,96])
 for path,lab in zip(inputs,'AB'):
  print(lab,path.exists(),flush=True)
  if not path.exists():continue
  v=av.open(str(path));s=v.streams.video[0];s.cctx.thread_type='AUTO';d=float(v.duration/1e6);print(lab,d,s.cctx.width,s.cctx.height,s.average_rate,flush=True)
  imgs=[];hist=None;prev=-3
  for f in v.decode(s):
   t=f.time
   if t-prev<.41:continue
   img=f.reformat(width=144,height=90,format='bgr24').to_ndarray()
   change=99 if hist is None else cv2.absdiff(img,hist).mean()
   if change>25 or t-prev>3.3:
    hist=img;prev=t;k=round(t,1)
    small=f.reformat(width=840,height=int(s.cctx.height*840/s.cctx.width),format='bgr24').to_ndarray()
    cv2.imwrite(str(base/f'{lab}{k}.jpg'),small,[1,90]);imgs.append((k,small))
  for n in range(0,len(imgs),45):sheet(imgs[n:n+45],lab+'-sheet'+str(n//45))
  print(lab,len(imgs),flush=True)
