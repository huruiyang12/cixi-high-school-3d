from metrics import *
import glob
main=['143_039','145_010','145_058','146_020','162_016','143_045','149_000','157_012','145_180','156_010','154_026','154_062']
add=['143_010','143_075','145_115','154_017','154_038','154_056','154_065']
def compare_views(which='grade'):
 from camera import cams,photo
 for k in add:
  if not Path('work/lens/'+k+'.jpg').exists():
   c=cams[k];K=np.array([[c['f']*2.4,0,1920],[0,2.4*c['f'],1080],[0,0,1]])
   K2=K.copy();K2[:2]*=2560/3840
   u,v=cv2.initUndistortRectifyMap(K,np.array([c['k'],0.,0.,0.]),None,K2,(2560,1440),cv2.CV_16SC2)
   rgb=cv2.remap(photo(k),u,v,cv2.INTER_LINEAR)
   cv2.imwrite('work/lens/'+k+'.jpg',rgb,[cv2.IMWRITE_JPEG_QUALITY,90])
 a={}
 for k in main+add:
  d=[compare('r2/'+n,k) for n in ['old','res',which]]
  a[k]=d;print(k,d,flush=True)
 for name,keys in [('Tour',main),('Second',add),('All',main+add),('154',[k for k in main+add if k.startswith('154')])]:
  l=np.array([a[k] for k in keys]); print(name,len(keys),np.round(l.mean(0),4), 'improved',(l[:,2,0]<l[:,0,0]).sum())
 json.dump(a,open('work/r2/stats.json','w'),indent=2)
if __name__=='__main__':compare_views()
