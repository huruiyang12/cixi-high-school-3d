import cv2,json,glob
import numpy as np
from pathlib import Path
def compare(base,name):
 a=cv2.resize(cv2.imread(f'work/lens/{name}.jpg'),(1440,810),interpolation=cv2.INTER_AREA)
 b=cv2.imread(f'work/{base}-{name}.jpg')
 # Constant central 80% crop to compare the area shared by all exports.
 A,B=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)[81:729,144:1296].astype('float64') for x in [a,b]]
 blur=lambda x:cv2.GaussianBlur(x,(11,11),1.5)
 m,n=blur(A),blur(B)
 v,w,t=blur(A*A)-m*m,blur(B*B)-n*n,blur(A*B)-m*n
 sim=((2*m*n+6.5025)*(2*t+58.5225))/((m*m+n*n+6.5025)*(v+w+58.5225))
 return [round(float(np.mean(abs(A-B))),2),round(float(sim.mean()),4)]
if __name__=='__main__':
 keys=['143_039','145_010','145_058','145_115','154_062']
 results={n:[compare(x,n) for x in ['v1','final']] for n in keys}
 print(results);print(np.mean(list(results.values()),axis=0))
 json.dump(results,open('work/metrics.json','w'))
