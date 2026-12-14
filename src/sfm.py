import pycolmap as p,os,json,itertools
os.chdir('work')
db='sfm.db'; frames='small'
files=[k for k in sorted(json.load(open('gps.json'))) if int(k[:3]) not in [155,157,158,159,160,161]]
opts=p.FeatureExtractionOptions(num_threads=5,max_image_size=1600)
opts.sift.max_num_features=6000
reader=p.ImageReaderOptions(camera_model='SIMPLE_RADIAL',camera_params='1100,800,450,0.0')
p.extract_features(db,frames,image_names=files,camera_mode=p.CameraMode.SINGLE,reader_options=reader,extraction_options=opts,device=p.Device.cpu)
def group(f):
 n,t=int(f[:3]),int(f[4:7])
 if n==143:return 'high'
 if n==145 and t>=121:return 'high2'
 if n in [144,145,146,147,148]:return 'front'
 if n in [152,153]:return 'sport'
 if n==154:return 'run'
 if n==162:return 'south'
 return 'other'
def pairs():
 for i,a in enumerate(files):
  for j,b in enumerate(files[:i]):
   if a[:3]==b[:3] and i-j<=5: yield a,b;continue
   x,y=group(a),group(b)
   if x==y and i-j<=4:yield a,b;continue
   if a[:3]==b[:3]:continue
   ga,gb=int(a[4:7]),int(b[4:7])
   if x==y=='front':
    if b.startswith('145') and gb<58:continue
    if b.startswith('144') and (not a.startswith('145') or ga>50):continue
    if (i+j)%2==0:yield a,b
   elif x=='front' and y=='high' and gb<=30 and gb%5==0 and (i%3==1 and not (a.startswith('145') and ga<60)):yield a,b
   elif x=='high2' and y=='high' and (abs(gb-max(0,ga-110))<27 and (i+j)%2==0):yield a,b
   elif x=='south' and (y=='high' and 12<=gb<=65 or y=='high2') and (i+j)%2==1:yield a,b
   elif x=='sport' and (y=='high' and gb>=35 or y=='high2' and ga>=0 and gb>=131) and (i+j)%2==1:yield a,b
   elif x=='run' and ((y=='sport' and (i+j)%3==0) or (y=='high' and gb in [42,54,66,75] and ga<26) or (y=='high2' and gb in [161,173,183] and ga<26)):yield a,b
   elif x=='other' and (y=='other' or y=='high' and gb in [6,25,39,51,63,75] or y=='high2' and gb in [145,161,177]):yield a,b
ls=list(pairs());print('Pairs',len(ls),flush=True)
open('pairs.txt','w').writelines(a+' '+b+'\n' for a,b in ls)
m=p.FeatureMatchingOptions(num_threads=7)
p.match_image_pairs(db,matching_options=m,pairing_options=p.ImportedPairingOptions(match_list_path='pairs.txt',block_size=65),device=p.Device.cpu)
os.makedirs('sfm',exist_ok=True)
opt=p.IncrementalPipelineOptions(num_threads=7,random_seed=3,ba_global_frames_ratio=1.23,ba_global_points_ratio=1.23,ba_global_max_num_iterations=30,ba_global_max_refinements=2,ba_local_max_num_iterations=15,min_model_size=5,ba_global_function_tolerance=.00005)
opt.mapper.init_min_tri_angle=8
mods=p.incremental_mapping(db,frames,'sfm',options=opt)
for ix,mod in mods.items():print(ix,mod.summary(),mod.cameras)
