"""Register the 2022 subtitle clocks to the optical trajectory and sample a flight in campus space."""
import numpy as np, json,re,datetime as dt,csv,os
from pathlib import Path
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation,RotationSpline
os.makedirs('work/r2',exist_ok=True)
def parse(n):
 data=Path(f'DJI_{n:04}.SRT').read_text(encoding='utf-8-sig')
 rec=[]
 for b in data.split('\n\n'):
  if not b.strip():continue
  lines=b.strip().splitlines()
  t=lines[1].split(' --> ')[0]
  a,b,c=map(float,t.replace(',','.').split(':'));t=a*3600+b*60+c
  meta={k.strip():v.strip() for k,v in re.findall(r'\[([^:]+):([^\]]+)\]',lines[4])}
  rec.append([t,(float(meta['longitude'])-121.285)*96292.7,(float(meta['latitude'])-30.19)*110855.,float(meta['altitude']),float(meta['ct']),float(meta['ev']),float(meta['focal_len']),float(meta['iso']),float(meta['shutter'].split('/')[-1])])
 return np.array(rec),lines[3][:10],sorted(meta)
def interp(A,t):return np.stack([np.interp(t,A[:,0],col) for col in A[:,1:].T],axis=-1)
def arial(params,g):
 angle,k,tx,tz=params;c,s=np.cos(angle),np.sin(angle)
 return g[:,:2]@np.array([[c,-s],[-s,-c]])*k+[tx,tz]
def fitxy(A,P):
 return least_squares(lambda x:(arial(x,A)-P[:,::2]).ravel(),[.275,1.,17,-5],loss='soft_l1',f_scale=.8).x
def go():
 opt=json.load(open('work/cal.json')); pts=json.load(open('work/gps.json')); report={}; paths={}
 for n in range(143,164):
  if n==163 and not Path("DJI_0163.SRT").exists():continue
  rows,date,fields=parse(n)
  if n==163:print('exclude',date,n);continue
  paths[n]=rows
  report[n]={'date':date,'samples':len(rows),'heightRange':rows[:,3].max().item()-rows[:,3].min().item(),'columns':fields,'focal_len':np.unique(rows[:,6]).tolist()}
 keys=sorted(opt); ids=np.array([int(k[:3]) for k in keys]); P=np.array([opt[k]['o'] for k in keys]); times=np.array([pts[k+'.jpg'][3] for k in keys])
 def values(offset=0):return np.stack([interp(paths[i],t+offset) for i,t in zip(ids,times)])
 base=values();raw=fitxy(base,P)
 print('records',sum(a['samples'] for a in report.values()),report[154],raw)
 for n,A in paths.items():
  sel=ids==n
  if not sum(sel):continue
  p=P[sel];a=base[sel];d=arial(raw,a)-p[:,::2];dh=p[:,1]-a[:,2]
  print(n,len(a),'xz med',np.round(np.median(np.linalg.norm(d,axis=1)),3),'drift',d.mean(0).round(2),'y bias',np.percentile(dh,[0,50,100]).round(2))
 # Use a track with constant barometric altitude, substantial horizontal parallax and repeated viewpoints.
 n=154;sel=ids==n;t=times[sel];obs=P[sel];A=paths[n]
 samples=interp(A,t)
 xfit=fitxy(samples,obs)
 residual=obs[:,::2]-arial(xfit,samples)
 bias=np.median(obs[:,1]-samples[:,2])
 print('track fit',xfit,'baro bias',bias,'rms',np.sqrt(np.mean((residual**2).sum(1))))
 sub=np.arange(2,65.001,.10)
 m=interp(A,sub)
 X=arial(xfit,m)
 # Residuals between optical centres and GPS knots, interpolated along the trajectory.
 X+=PchipInterpolator(t,residual,axis=0)(sub)
 Y=m[:,2]+PchipInterpolator(t,obs[:,1]-samples[:,2])(sub)
 path=np.c_[X[:,0],Y,X[:,1]]
 # GNSS repeats positions across many consecutive subtitle records.
 # Suppress speed pulsing without displacing the measured optical knots.
 rough=gaussian_filter1d(path,3,axis=0,mode='nearest')
 smooth=gaussian_filter1d(path,7,axis=0,mode='nearest')
 path=smooth+CubicSpline(t,obs-CubicSpline(sub,smooth)(t))(sub)
 def a95(p):return float(np.percentile(np.abs(np.diff(np.linalg.norm(np.diff(p,axis=0),axis=1)))*100,95))
 rot=Rotation.from_matrix([np.asarray(opt[k]['R']).T@np.diag([1,-1,-1]) for k in keys if k.startswith('154_')])
 quats=RotationSpline(t,rot)(sub).as_quat()
 vals=np.c_[sub,path,quats,m[:,2],m[:,3],m[:,7]]
 np.savetxt('work/r2/orbit.csv',vals,header='time_s,X,Y,Z,qx,qy,qz,qw,SRT_altitude_m,ct,shutter_denominator',delimiter=',',fmt='%.7f')
 poses={};src=json.load(open('work/poses.json'))
 for k,c in src.items():
  n=int(k[:3]);sec=pts[k+'.jpg'][3];row=interp(paths[n],sec)
  poses[k]={**c,'srt':dict(t=sec,altitude=row[2],ct=row[3],ev=row[4],iso=row[6],shutter=row[7])}
 json.dump(poses,open('work/r2/poses.json','w'))
 out=dict(accel95Before=a95(rough),accel95After=a95(path),source='DJI_0154',srtCount=len(A),clipCount=len(paths),recordCount=sum(len(a) for a in paths.values()),fit=xfit.tolist(),numKnot=len(t),medianGPS=float(np.median(np.linalg.norm(residual,axis=1))),rmsGPS=float(np.sqrt(np.mean((residual**2).sum(1)))),verticalOffset=float(bias),pathM=float(np.linalg.norm(np.diff(path,axis=0),axis=1).sum()),start=2,end=65,track=vals.round(6).tolist())
 json.dump(out,open('work/r2/flight.json','w'));json.dump(report,open('work/r2/subtitle_stats.json','w'),indent=2);print({k:v for k,v in out.items() if k!='track'})
 with open('work/r2/subtitle_samples.csv','w') as f:
  f.write('clip,pts_s,east_m,north_m,relative_height,ct,EV,focal_len_raw,iso,shutter_denominator\n')
  for i,arr in paths.items():np.savetxt(f,np.column_stack([np.full(len(arr),i),arr]),fmt=['%d','%.3f','%.3f','%.3f','%.2f','%d','%.2f','%d','%d','%.1f'],delimiter=',')
if __name__=='__main__':go()
