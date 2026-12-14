from camera import *
cams=json.load(open('work/poses.json'))
from PIL import Image,ImageDraw
keys='149_000 156_010 157_012 143_035 143_039 143_045 143_057 143_075 145_000 145_010 145_018 145_058 145_083 145_115 145_119 146_000 146_020 146_028 148_000 148_014 143_000 143_010 145_173 145_180 145_183 152_008 153_005 154_002 154_017 154_026 154_038 154_050 154_062 162_016 162_038'.split()
os.makedirs('work/lens',exist_ok=True)
os.makedirs('work/ref',exist_ok=True)
im=Image.new('RGB',(1440,((len(keys)+3)//4)*204))
for i,k in enumerate(keys):
 a=photo(k)
 w,h=2560,1440
 c=cams[k]
 K=np.array([[c['f']*2.4,0,1920],[0,2.4*c['f'],1080],[0,0,1]])
 K2=K.copy();K2[:2]*=w/3840
 map1,map2=cv2.initUndistortRectifyMap(K,np.array([c['k'],0.,0.,0.]),None,K2,(w,h),cv2.CV_16SC2)
 rgb=cv2.remap(a,map1,map2,cv2.INTER_LINEAR)
 cv2.imwrite('work/lens/'+k+'.jpg',rgb,[cv2.IMWRITE_JPEG_QUALITY,90])
 a=Image.fromarray(cv2.cvtColor(cv2.resize(rgb,(360,203)),cv2.COLOR_BGR2RGB))
 ImageDraw.Draw(a).text((6,6),k,fill='white',stroke_width=2,stroke_fill='black',font_size=16)
 im.paste(a,(360*(i%4),204*(i//4)))
im.save('work/lens.jpg',quality=92)
