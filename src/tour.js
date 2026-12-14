import roomViews from './room_views.json';
import {makeWalk} from './walk.js';
import {sound} from './sound.js';
import {createFlight} from './flight.js';
import * as T from 'three';
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],V=(...a)=>new T.Vector3(...a);
const icons={indoor:'M4 21V4h16v17M2 21h20M8 21V3l9-1v20M14 12v1',walk:'M16 4a2 2 0 1 1-4 0 2 2 0 0 1 4 0M7 22l4-7 1-7-4 1-3 4m7-5 4 5 4 1m-9 0 5 3 1 5',music:'M9 18V5l12-3v14M9 9l12-3M9 18a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0M21 16a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0',volume:'M3 9h4l5-5v16l-5-5H3zM16 8a6 6 0 0 1 0 8M19 5a11 11 0 0 1 0 14',restart:'M4 5v14M20 5 7 12l13 7z',loop:'M5 7h14l-3-3m3 3-3 3M3 13V9a2 2 0 0 1 2-2m14 10H5l3-3m-3 3 3 3m13-9v4a2 2 0 0 1-2 2',orient:'M21 3 14 21l-3-8-8-3Z',flight:'M4 16a3 3 0 1 0 0 6 3 3 0 1 0 0-6M7 19h10a3.5 3.5 0 0 0 0-7H7a3.5 3.5 0 0 1 0-7h10M16 2l6 3-6 3Z',camera:'M3 7h4l2-3h6l2 3h4v13H3zM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0',layers:'M2 7 12 2 22 7 12 12Z M2 12l10 5 10-5M2 17l10 5 10-5',chevron:'m6 9 6 6 6-6',pin:'M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',split:'M12 2v20M8 5H4a1 1 0 0 0-1 1v12a1 1 0 0 0 1 1h4M16 5h4a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1h-4',help:'M22 12A10 10 0 1 1 2 12a10 10 0 0 1 20 0M9 9a3 3 0 0 1 6 0c0 2-3 2-3 5m0 3h.01',full:'M3 9V3h6m6 0h6v6m0 6v6h-6M9 21H3v-6',home:'m2 11 10-9 10 9M5 9v12h5v-7h4v7h5V9',plus:'M4 12h16M12 4v16',minus:'M4 12h16',eye:'M2 12s3-7 10-7 10 7 10 7-3 7-10 7S2 12 2 12M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',arrows:'m8 7-5 5 5 5m8-10 5 5-5 5',prev:'m15 5-7 7 7 7',next:'m9 5 7 7-7 7',play:'M6 3 21 12 6 21Z',pause:'M5 4h4v16H5zM15 4h4v16h-4z',close:'m6 6 12 12m0-12L6 18'};
const svg=k=>'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+icons[k]+'"/></svg>';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),pad=n=>('0'+n).slice(-2),smooth=v=>v*v*(3-2*v);
// The normalized image centre and optical zoom preserve registration even on wide screens.
const original=[
 ['全景','文蔚路校园','143_039',330,1.05,.50,.50,'从南面望进校园。沿草坪向北是行政图书楼，田径场在它的左后方。',8.8],
 ['南门','慈溪中学南门','145_010',28,1.055,.51,.50,'校名嵌在浅色石材上。隔着弧顶铁门，能看见中轴尽头的门廊。',.59],
 ['叠水','叠水与草坪','145_058',126,1.06,.50,.493,'两座桥从草坪两侧跨过水面，树列把视线引向旗台。',3.1],
 ['主楼','行政图书楼','146_020',95,1.105,.50,.50,'中央屋脊高出两翼，白石台阶从广场升到拱形入口。',4.8],
 ['体艺区','体育游泳馆与艺术楼','162_016',243,1.93,.292,.66,'体育馆的大跨度屋顶与南侧艺术楼的折角屋面，围出一方小院。',5.2],
 ['教学区','教学楼群','143_045',241,2.1,.747,.635,'三排教学楼之间，砖拱连廊串起庭院。几处屋顶保留着当年的斑驳。',6.3],
 ['球顶','实验楼球顶','149_000',37,1.075,.525,.508,'两片坡屋顶之间，三角网格包覆着银灰色球顶。',.50],
 ['荷塘','荷塘与曲桥','157_012',39,1.082,.496,.494,'“家国担当，世界责任”。东岸木栏上的字牌分列在校徽两侧，水亭隐在荷叶之后。',.082],
 ['剧场','露天剧场与食堂','145_180',275,1.86,.544,.63,'半圆形阶梯向下收拢。沿荷塘往东，可以看到食堂的回字形屋顶。',6.5],
 ['公寓','学生公寓','156_010',48,1.092,.514,.51,'屋檐上方露出一排排集热板。阳台、挑檐和连廊围合成生活区。',1.46],
 ['看台','田径场西看台','154_026',156,1.135,.50,.505,'白色膜顶沿直道起伏，后方是与操场大致平行的高架路。',4.6],
 ['回望','从北侧回望','154_062',222,1.093,.486,.50,'从跑道北端回望，行政图书楼、体育馆和远山在同一条视线上。',5.8]
];
const motto=['校训石','校训石与花箱','145_042',92,1.006,.5,.5,'爱国、求真、执著、创新。校训石两侧的十二组花箱，依次写着社会主义核心价值观。',.69];
const hall=['艺术馆','艺术馆 · 毕业典礼','hall',21,1,.5,.5,'2022 年 6 月 24 日，毕业生在这里唱起校歌。舞台上是“青春不负，未来可期”。',.78];
const gallery=['走廊','教学楼 · 走廊','gallery',18,1,.5,.5,'红砖窗洞映在地砖上。循墙上的红线，找到“文蔚路校区　直达　明天”。',1.96];
const classroom=['教室','普通教室','class',10,1,.5,.5,'从后排看讲台，木桌上还摆着课本。回头看，五张奖状上方写着“博学笃志，切问近思”。',.59];
const math=['数学','数学学科教室','math',8,1,.5,.5,'六边形拼桌围成小组，蓝色圆凳收在桌边。沿窗陈列几何模型和数学图案。',.52];
export const stops=[...original.slice(0,2),motto,...original.slice(2,5),hall,original[5],gallery,classroom,math,...original.slice(6)];
const indexOfOld=i=>stops.indexOf(original[i]);
const roomMenus={
 hall:{hall:'观众席',hallWing:'侧廊',balcony:'楼座',lectern:'讲台',stage:'舞台回望'},
 gallery:{gallery:'窗边',timeline:'校区铭牌',after:'走廊尽头'},
 class:{class:'后排',desk:'课桌',study:'侧看',board:'板书',front:'讲台',rear:'后墙',notes:'公告栏',ceiling:'吊扇'},
 math:{math:'后排',mathDesk:'分组桌',mathModel:'窗边教具',mathFront:'讲台回望'}
};
const marks=[
 [3,'行政图书楼',.4,41,-65],[6,'实验楼球顶',102.7,23.5,67],[10,'田径场',-70,1.1,-192],
 [5,'教学楼',109,23,-21],[4,'体育游泳馆',-89,24,-5],[7,'荷塘',18,1.4,-124],[9,'学生公寓',96,24,-239],
 [1,'南门',0,13.84,115],[2,'中央草坪',0,.1,36],[8,'露天剧场',3,.01,-164],
 [8,'食堂',117,20,-131],[4,'艺术馆内',-94,22,60],[10,'西看台',-121,12,-185]
].map(([n,title,...a])=>[title==='艺术馆内'?stops.indexOf(hall):indexOfOld(n),title,...a]);
marks.splice(4,0,[2,'校训石',.32,1.8,88.1],[9,'教室内',101.9,22,21.2]);
export async function install(ui){
 const {renderer,scene,camera,controls,film,keys,model,flow}=ui;
 const canvas=renderer.domElement;let current=0,mode=0,labels=true,clean=false,comparing=false,playing=false,paused=false,t=0,free=false,basePose,pass=0,last=performance.now(),pulse=0,zoomTween=0,fadeStart=-900,wasPlaying=false,activeCut=-1;
 const duration=7.4,fadeMs=730;
 const tmp=V(),v=V(),white=new T.MeshStandardMaterial({color:0xf4efe2,roughness:.92,side:T.DoubleSide}),pale=new T.MeshStandardMaterial({color:0x9bafae,side:T.DoubleSide}),lamp=new T.DirectionalLight(0xfff2d3,2.25);
 lamp.position.set(-130,282,146);scene.add(lamp,new T.HemisphereLight(0xf5fbff,0x908d85,1.77));
 const objects=[];model.traverse(o=>{if(o.isMesh){o.userData.original=o.material;objects.push(o)}});
 const intro=$('#splash'),menu=$('#modeMenu'),compareBar=$('#compareBar'),route=$('#route'),pins=$('#pins');
 all('[data-i]').forEach(n=>n.outerHTML=svg(n.dataset.i));
 const music=sound(svg);
 const roomMenu=$('#roomMenu'),subviews=$('#subviews'),indoorBtn=$('#indoor');
 let detail='',drag=null;
 function closeRooms(){roomMenu.hidden=true;indoorBtn.setAttribute('aria-expanded','false')}
 function roomMode(name=''){
  camera.userData.room=name;detail=name;drag=null;
  document.body.classList.toggle('indoors',!!name);
  indoorBtn.setAttribute('aria-pressed',!!name);controls.enabled=!name&&!comparing;
  closeRooms();hideViews();subviews.hidden=true
 }
 for(const [key,txt] of Object.entries({hall:'舞台、观众席与楼座',gallery:'窗边与校区铭牌',class:'课桌、板书与公告栏',math:'分组桌与几何模型'})){
  const n=stops.findIndex(s=>s[2]===key),b=document.createElement('button');
  b.innerHTML=stops[n][1]+'<span>'+txt+'</span>';b.dataset.room=key;
  b.onclick=()=>{if(comparing)compare();select(n)};roomMenu.append(b)
 }
 indoorBtn.onclick=()=>{roomMenu.hidden=!roomMenu.hidden;indoorBtn.setAttribute('aria-expanded',!roomMenu.hidden)};
 document.addEventListener('click',e=>{if(!e.target.closest('#interiors'))closeRooms()});
 const room=()=>camera.userData.room;
 function fixIndoorFov(f=1){
  camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;
  const keep=detail==='rear'||detail==='notes';
  camera.fov=(keep&&camera.aspect<.76?Math.min(108,2*Math.atan(.476/camera.aspect)*180/Math.PI):Math.min(86,roomViews[detail][6]+Math.max(0,1.27-camera.aspect)*20))/f;
  camera.updateProjectionMatrix()
 }
 function localPose(id){
  const a=roomViews[id];detail=id;
  camera.position.fromArray(a);controls.target.fromArray(a,3);
  if(innerWidth/innerHeight<.76&&['rear','notes'].includes(id)){
   camera.position.set(.123,1.694,id==='rear'?-1.992:-1.253);
   controls.target.set(0,2.428,5.77)
  }
  camera.lookAt(controls.target);fixIndoorFov();camera.updateMatrixWorld(true);
  const fwd=camera.getWorldDirection(V());
  basePose={pos:camera.position.clone(),q:camera.quaternion.clone(),focus:controls.target.clone(),radius:camera.position.distanceTo(controls.target),right:V(1,0,0).applyQuaternion(camera.quaternion),fwd,tr:stops[current][8]}
 }
 function look(id){
  fade();playing=paused=free=false;t=0;localPose(id);update()
 }
 function haltRoom(){
  if(playing||paused){playing=paused=false;t=0;update()}
 }
 canvas.addEventListener('pointerdown',e=>{
  if(!room())return;
  haltRoom();drag=[e.pointerId,e.clientX,e.clientY,new T.Euler().setFromQuaternion(camera.quaternion,'YXZ')];canvas.setPointerCapture(e.pointerId)
 });
 canvas.addEventListener('pointermove',e=>{
  if(!drag||drag[0]!==e.pointerId||!room())return;
  const [,x,y,a]=drag;let speed=camera.fov*.019/innerHeight;
  camera.rotation.set(clamp(a.x+(e.clientY-y)*speed,-1.44,1.44),a.y+(e.clientX-x)*speed,0,'YXZ');
  camera.updateMatrixWorld(true)
 });
 for(const evt of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(evt,()=>drag=null);
 function roomZoom(delta){haltRoom();camera.fov=clamp(camera.fov+delta,24,94);camera.updateProjectionMatrix()}
 canvas.addEventListener('wheel',e=>{if(room()){e.preventDefault();roomZoom(clamp(e.deltaY*.037,-6,6))}},{passive:false});

 let priorWalk=1,keepWalking=false;
 const walk=makeWalk({camera,canvas,svg,start(){
  if(comparing)compare();if(replay.on)replay.stop(false);
  roomMode();priorWalk=mode;playing=false;paused=false;free=false;inspect='';zoomTween=0;
  controls.enabled=false;setMode(1);hideViews();fade();update()
 },finish(restore){controls.enabled=true;setMode(priorWalk);if(restore)select(current,false,true)}});
 let modeBefore=1,inspect='',savedPlay=false;
 const replay=createFlight(camera,{svg,begin(){
   if(comparing)compare();if(walk.on)walk.quit(false);
   roomMode();modeBefore=mode;playing=false;paused=false;inspect='';free=false;zoomTween=0;
   controls.enabled=false;setMode(1);fade();update()
 },finish(restore){controls.enabled=true;if(restore){setMode(modeBefore);select(current,false,true)}}});
 const visits=[
  ['校训近看','motto',1,'校训石保留原片的繁体笔迹“愛國　求真　執著　創新”。'],
  ['西侧花箱','valuesL',1,'富强、民主、文明、和谐、自由、平等。'],
  ['东侧花箱','valuesR',1,'公正、法治、爱国、敬业、诚信、友善。'],
  ['荷塘题字','pledge',7,'家国担当，世界责任。木栏中央的校徽分开两组字牌。'],
  ['国旗广场','square',3,'浅色石栏上刻着“国旗广场”，踏步向中央草坪展开。'],
  ['双面长椅','chairs',2,'两排木条长椅背靠背置于行道树间。'],
  ['树荫露台','garden',5,'露台的桌椅旁收着折伞，砖墙的阴影落在木板上。'],
  ['庭院木廊','shadeGarden',5,'木格顶、石柱脚和坐凳围出一段庭院长廊。'],
  ['操场围网','sport',10,'顽强拼搏，超越自我。八个字沿绿色围网排开。'],
  ['门廊玻璃','doors',3,'金属长拉手与印有校徽的红色防撞条。'],
  ['主楼北面','winglow',3,'隔荷塘看北墙的窗列和两翼。'],
  ['河岸树影','silver',6,'沿东侧河道向北，隔岸是红砖住宅。'],
  ['林荫步道','crown',2,'从草坪边观察行道树和树池。'],
  ['门前叠水','poolfront',2,'拖动镜头观察水面倒影随观察方向变化。'],
  ['体育馆正面','gymFront',4,'从草坪看向砖拱。拱后是玻璃门厅，两端的浅色楼梯沿立面折返。'],
  ['体育馆侧看','gymSide',4,'从林荫步道看拱底、开敞平台和两侧楼梯。'],
  ['高架西侧','westside',10,'沿看台向西观察高架、圆顶和城市天际线。'],
  ['东南路口','143_010',1,'从南校门外向东望，校内的球顶与坡屋面位于近处。']
 ];
 const listing=$('#vmenu'),details={};
 for(const [title,id,idx,caption] of visits){
  let b=document.createElement('button');b.textContent=title;b.onclick=()=>{
   if(comparing)compare();if(replay.on)replay.stop(false);if(walk.on)walk.quit(false);roomMode();
   fade();free=true;playing=false;paused=false;zoomTween=0;current=['motto','valuesL','valuesR'].includes(id)?2:indexOfOld(idx);inspect=title;setMode(1);
   const v=window.views?.[id];
   camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;camera.fov=v?.[6]||47;
   if(v){camera.position.fromArray(v);controls.target.fromArray(v,3);
    if(['motto','valuesL','valuesR','pledge','sport'].includes(id)&&camera.aspect<1.66){
     const ray=camera.position.clone().sub(controls.target);
     const scale=1.68/camera.aspect;
     const fov=clamp(2*Math.atan(Math.tan(camera.fov*Math.PI/360)*scale)*180/Math.PI,44,96);
     const fac=scale*Math.tan(camera.fov*Math.PI/360)/Math.tan(fov*Math.PI/360);
     if(id==='pledge')ray.y+=.85*(fac-1);
     camera.position.copy(controls.target).addScaledVector(ray,fac);camera.fov=fov
    }
    camera.lookAt(controls.target)}
   else {const d=keys[id];camera.position.fromArray(d.o);controls.target.copy(camera.position).addScaledVector(V(...d.R[2]),198);camera.lookAt(controls.target)}
   camera.updateProjectionMatrix();camera.updateMatrixWorld(true);update();$('#caption').textContent=caption;
  };details[id]=b;listing.append(b)
 }
 function detailBar(){
  const k=stops[current][2],inside=room(),extra=inside?roomMenus[inside]:({
   '145_042':{home:'中轴',motto:'校训',valuesL:'西侧花箱',valuesR:'东侧花箱'},
   '157_012':{home:'曲桥',pledge:'荷塘题字'},
   '162_016':{home:'体艺区',gymFront:'体育馆正面',gymSide:'侧看楼梯'},
   '146_020':{home:'主楼',square:'国旗广场',doors:'玻璃门'},
   '143_045':{home:'教学楼',shadeGarden:'庭院木廊',garden:'树荫露台'},
   '145_058':{home:'叠水',chairs:'双面长椅'},
   '154_026':{home:'看台',sport:'操场围网'}
  })[k];
  subviews.replaceChildren();subviews.hidden=!extra||playing||comparing||replay.on||walk.on;
  if(subviews.hidden)return;
  for(const [id,label] of Object.entries(extra)){
   const b=document.createElement('button');b.textContent=label;
   const active=inside?detail===id:id==='home'?!inspect:details[id]?.textContent===inspect;
   b.setAttribute('aria-pressed',active);b.onclick=()=>inside?look(id):id==='home'?select(current):details[id].click();
   subviews.append(b)
  }
 }
 function hideViews(){listing.hidden=true;$('#views').setAttribute('aria-expanded','false')}
 $('#views').onclick=()=>{listing.hidden=!listing.hidden;$('#views').setAttribute('aria-expanded',!listing.hidden)};
 document.addEventListener('click',e=>{if(!e.target.closest('#visitor'))hideViews()});
 const entries=stops.map(([name],i)=>{
  const btn=document.createElement('button');btn.className='step';btn.title=stops[i][1];btn.setAttribute('aria-label',btn.title);btn.innerHTML='<i></i><span>'+name+'</span>';
  btn.onclick=()=>select(i);route.append(btn);return btn
 });
 const shields=[[-29,-78.6,29,-56,37],[-40,-77,40,-54,26],[-126,-36,-48,22,21],[-125,44,-48,77,17],[52,55,151,77,19],[53,13,153,29,20],[53,-30,153,-15,20],[52,-76,152,-61,20],[82,-150,148,-112,16],[46,-194,90,-174,21],[107,-194,153,-174,21],[46,-239,90,-219,21],[107,-239,153,-219,21],[47,-284,153,-264,21],[-10.3,113,10.3,116,13.8],[-129,-260,-115,-126,10]].map(([x,z,u,w,h])=>new T.Box3(V(x,-1,z),V(u,h,w)));
 const sight=new T.Ray();
 function clearView(pos){
  let eye=camera.position;
  sight.set(eye,tmp.copy(pos).sub(eye).normalize());
  for(const box of shields){
   let hit=sight.intersectBox(box,test);
   if(hit&&hit.distanceTo(eye)<eye.distanceTo(pos)-1.44)return false
  }
  return true
 }
 const test=V();
 const flags=marks.map(([id,name,x,y,z])=>{
  const b=document.createElement('button');b.className='pin';b.innerHTML='<em>'+name+'</em><i></i><b></b>';b.onclick=()=>select(id);b.title='前往'+name;b.hidden=true;pins.append(b);
  return {b,id,pos:V(x,y,z),name,w:27+name.length*14}
 });
 function layoutPins(){
  pins.hidden=!!room()||replay.on||!!inspect||!labels||comparing||clean||fadeStart+420>performance.now();
  if(pins.hidden)return;
  const shown=[],small=innerWidth<700;
  let max=small?3:innerWidth>1260?8:6;
  if(current!==0&&!free)max=playing||[1,2,3,11,12,14].includes(current)?0:2;
  for(const {b,id,pos,w,name} of flags){
   v.copy(pos).project(camera);
   let x=(v.x+1)*innerWidth*.5,y=(1-v.y)*innerHeight*.5;
   const ok=shown.length<max && (free||current!==id) && v.z<1 && v.z>0 && x>w/2+18 && x<innerWidth-w/2-65 && y>(small?113:143) && y<innerHeight-(small?216:157) && !(y>innerHeight-254 && x<innerWidth*.36) && !(y>innerHeight-201 && x>innerWidth*.7) && clearView(pos)
   && !shown.some(p=>Math.abs(x-p[0])<(w+p[2])*.5+15 && Math.abs(y-p[1])<63);
   b.hidden=!ok;
   if(ok){b.style.left=x+'px';b.style.top=y+'px';shown.push([x,y,w])}
  }
 }
 function progress(){
  const left=entries[0].getBoundingClientRect(),a=entries[current].getBoundingClientRect();
  $('#played').style.width=(a.left+a.width*.5-left.left)+'px';
  $('#pbar').style.width=playing||paused?(t/duration*100)+'%':'0%'
 }
 function update(){
  const [short,title,key,dist,zoom,cx,cy,caption]=stops[current];
  document.body.classList.toggle('onaxis',key==='145_042'&&!free&&!comparing&&!inspect);
  $('#count').textContent=pad(current+1)+'  /  '+pad(stops.length)+(free?'　自由视角':'');
  $('#place').textContent=inspect||title;$('#caption').textContent=comparing?'拖动分界线比较同机位画面。右侧已关闭航拍投影。':caption;
  let sec=Math.floor(keys[key]?.srt?.t??+key.slice(-3));$('#source').textContent=room()?'室内推定复原　/　'+roomMenus[room()][detail]+'　·　拖动环视':free||!keys[key]?'':('DJI_0'+key.slice(0,3)+'  ·  '+pad(Math.floor(sec/60))+':'+pad(sec%60)+(keys[key].srt?'  ·  SRT '+keys[key].srt.altitude.toFixed(1)+' m':'')+(keys[key].estimated?'  ·  估算机位':''));
  $('#play').innerHTML=svg(playing?'pause':'play')+(playing?'暂停导览':paused?'继续导览':'一键导览');
  $('#labels').setAttribute('aria-pressed',labels);
  $('#compare').setAttribute('aria-pressed',comparing);$('#compare span').textContent=comparing?'退出对照':'原片对照';
  $('#compare').setAttribute('aria-label',comparing?'退出对照':'原片对照');
  compareBar.hidden=!comparing;document.body.classList.toggle('compare',comparing);
  entries.forEach((n,j)=>{n.classList.toggle('on',current===j);if(j===current)n.setAttribute('aria-current','step');else n.removeAttribute('aria-current')});
  detailBar();progress()
 }
 function setMode(i){
  film.uniforms.clay.value=+(i===2);mode=i;menu.hidden=true;$('#mode').setAttribute('aria-expanded','false');
  $('#mode span').textContent=['航拍融合','三维模型','建筑白模'][i];
  all('[data-mode]').forEach((b,j)=>b.setAttribute('aria-pressed',j===mode));
  for(const o of objects){
   const id=(o.parent.name+' '+o.name),m=o.userData.original;
   o.visible=i!==2||(!/Traffic|Petal|Lotus|Turf|Rush/.test(id)&&!id.includes('香樟')&&!id.includes('北邻')&&!id.includes('高架')&&!id.includes('河东')&&!id.includes('周边')&&!id.includes('座椅')&&!id.includes('灯具')&&!/tree|centennial|leaves|arbor/.test(m.name));
   o.material=i===2?(/terrain|water|lotus|lily/.test(m.name)?pale:white):m;
  }
 }
 function setPose(){
  const [,title,k,dist,zoom,cx,cy,caption,tr]=stops[current],d=keys[k];
  roomMode(roomViews[k]?k:'');
  if(room()){inspect='';free=false;zoomTween=0;localPose(k);return}
  const r=d.R;
  camera.position.fromArray(d.o);camera.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(V(...r[0]),V(...r[1]).negate(),V(...r[2]).negate()));
  controls.target.copy(camera.position).addScaledVector(V(...r[2]),dist);
  camera.fov=2*Math.atan(450/d.f)*180/Math.PI;
  basePose={pos:camera.position.clone(),q:camera.quaternion.clone(),focus:controls.target.clone(),radius:dist,right:V(...r[0]),fwd:V(...r[2]),tr};
  inspect='';free=false;zoomTween=0;film.anchor(k);setFrame();camera.updateMatrixWorld(true)
 }
 function setFrame(mag=1){
  if(free)return;
  if(room()){fixIndoorFov(mag);return}
  const w=innerWidth,h=innerHeight,[,,,,zoom,cx,cy]=stops[current];
  let bias=[.48,.51,.5,.51,.335,.715,.779,.373,.48,.509,.49,.39][original.indexOf(stops[current])]??.5;
  const portrait=clamp((1.08-w/h)/.43);
  const cxWide=cx*(1-portrait)+bias*portrait;
  const fw=Math.max(w,h*16/9)*((zoom-1)*(1-.44*portrait)+1)*mag,fh=fw*9/16;
  camera.setViewOffset(fw,fh,clamp(fw*cxWide-w/2,0,fw-w),clamp(fh*cy-h/2,0,fh-h),w,h);
  camera.updateProjectionMatrix()
 }
 const fader=$('#fader');
 function fade(){if(document.hidden)return;fader.style.backgroundImage='url('+canvas.toDataURL('image/jpeg',.90)+')';fader.style.opacity=1;fadeStart=performance.now()}
 function select(i,fromTour=false,transition=true){
  if(replay.on)replay.stop(false);if(walk.on)walk.quit(false);
  if(comparing&&roomViews[stops[(i+stops.length)%stops.length][2]])compare();
  if(transition)fade();
  if(!fromTour){playing=false;paused=false;pass=0}
  t=0;current=(i+stops.length)%stops.length;
  setPose();update();const next=stops[(current+1)%stops.length][2];if(keys[next])film.preload(next);
 }
 function togglePlay(){
  if(walk.on){walk.flip();return}
  if(replay.on){replay.pause(); return}
  if(comparing)compare();
  if(playing){playing=false;paused=true}
  else{
   if(!paused){pass=0;t=0;select(current,true,free)}
   paused=false;playing=true;
  }
  music.guide(playing);update()
 }
 function compare(){
  if(!comparing){playing=false;paused=false;setMode(1);setPose();activeCut=.5;$('#range').value=500;$('#handle').style.left='50%'}
  else{activeCut=-1;setMode(lastMode)}
  comparing=!comparing;controls.enabled=!comparing;update();
 }
 let lastMode=0;
 function openCompare(){if(room()||replay.on||walk.on)return;if(!comparing)lastMode=mode;compare()}
 function roam(){
  if(room()||comparing||walk.on||replay.on||!basePose)return;
  if(!free){
   const dist=controls.target.distanceTo(camera.position);
   const heading=V(0,0,.5).unproject(camera).sub(camera.position).normalize();
   if(camera.view?.enabled){
    camera.fov=360/Math.PI*Math.atan(Math.tan(camera.fov*Math.PI/360)*camera.view.height/camera.view.fullHeight);
    camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();
   }
   if(heading.y<-.997)heading.set(.0,-1,-.028).normalize();
   controls.target.copy(camera.position).addScaledVector(heading,dist);
   camera.lookAt(controls.target);camera.updateMatrixWorld(true);
   playing=false;paused=false;free=true;t=0;update()
  }
 }
 function motion(){
  let u=clamp(t/duration),m=u*(.78+.22*smooth(u));
  let dir=current%2?1:-1;if([1,2,11,12,14].includes(current))dir*=.13;
  const a=basePose;
  camera.position.copy(a.pos).addScaledVector(a.right,dir*Math.sin(m*1.77)*a.tr*.49).addScaledVector(a.fwd,a.tr*.67*m);
  camera.position.y+=a.tr*.1*Math.sin(m*Math.PI);
  // Rotate relative to the measured camera frame. A world-up lookAt is singular over a nadir pass.
  const q=new T.Quaternion().setFromUnitVectors(a.fwd,tmp.copy(a.focus).sub(camera.position).normalize());
  camera.quaternion.copy(a.q).premultiply(q).slerp(a.q,.45);
  setFrame(1+.051*m);
 }
 function frame(now){
  let dt=clamp((now-last)*.001,0,.15);last=now;
  if(!document.hidden){
   if((!paused&&!comparing)||free)flow.value+=dt;
   if(replay.on)replay.step(dt);if(walk.on)walk.step(dt);
   if(playing){
    t+=dt;
    if(t>=duration){
     pass++;
     if(pass>=stops.length){playing=false;paused=false;select(0,false)}
     else select(current+1,true)
    }
    if(playing)motion();
    $('#pbar').style.width=t/duration*100+'%'
   }
   if(free && Math.abs(zoomTween)>.0007){
    let step=zoomTween*Math.min(.45,dt*12);zoomTween-=step;
    camera.position.sub(controls.target).multiplyScalar(Math.exp(step)).add(controls.target);controls.update()
   }
   if(free){
    controls.target.y=clamp(controls.target.y,-1,75);
    controls.target.x=clamp(controls.target.x,-184,200);controls.target.z=clamp(controls.target.z,-349,185);
    camera.position.y=Math.max(1.55,camera.position.y);
    camera.lookAt(controls.target);
   }
   if(fadeStart>=0){
    let f=smooth(clamp((now-fadeStart)/fadeMs));fader.style.opacity=1-f;if(f>=1){fadeStart=-900;fader.style.backgroundImage='none'}
   }
   const disp=camera.position.distanceTo(basePose.pos)/basePose.radius;
   const rot=camera.quaternion.angleTo(basePose.q);
   const w=(!room()&&mode===0&&!comparing&&!replay.on&&!walk.on&&!inspect)?((current===0?.89:.942)*(1-smooth(clamp(Math.max(disp/.16,rot/.226))))):0;
   film.render(w,activeCut);layoutPins()
  }
  requestAnimationFrame(frame)
 }
 controls.maxPolarAngle=Math.PI*.508;controls.minPolarAngle=.012;controls.maxDistance=665;controls.minDistance=3.1;controls.rotateSpeed=.62;controls.zoomSpeed=.82;controls.panSpeed=.83;
 controls.addEventListener('start',roam);
 canvas.addEventListener('dblclick',()=>{if(!comparing&&!replay.on&&!walk.on)select(current)});
 $('#mode').onclick=()=>{menu.hidden=!menu.hidden;$('#mode').setAttribute('aria-expanded',!menu.hidden)};
 document.addEventListener('click',e=>{if(!$('#typeSelect').contains(e.target)){menu.hidden=true;$('#mode').setAttribute('aria-expanded','false')}});
 all('[data-mode]').forEach(b=>b.onclick=()=>setMode(+b.dataset.mode));
 $('#labels').onclick=()=>{labels=!labels;update();layoutPins()};
 $('#compare').onclick=openCompare;
 $('#range').oninput=e=>{activeCut=e.target.value/1000;$('#handle').style.left=activeCut*100+'%'};
 $('#play').onclick=togglePlay;$('#prev').onclick=()=>select(current-1);$('#next').onclick=()=>select(current+1);
 $('#brand').onclick=$('#home').onclick=()=>select(0);
 $('#plus').onclick=()=>{if(room())return roomZoom(-6);roam();zoomTween-=.24};$('#minus').onclick=()=>{if(room())return roomZoom(6);roam();zoomTween+=.24};
 $('#about').onclick=()=>{keepWalking=walk.playing;if(keepWalking)walk.roll(false);savedPlay=replay.running;if(savedPlay)replay.pause();wasPlaying=playing;if(playing)togglePlay();$('#help').showModal()};
 $('#close').onclick=()=>$('#help').close();
 $('#help').addEventListener('close',()=>{if(keepWalking&&walk.on)walk.roll(true);else if(savedPlay&&replay.on)replay.pause();else if(wasPlaying&&!playing)togglePlay()});
 $('#full').onclick=async()=>{if(!document.fullscreenElement)await document.documentElement.requestFullscreen?.();else await document.exitFullscreen?.()};
 if(!document.fullscreenEnabled)$('#full').hidden=true;
 $('#clean').onclick=$('#quit').onclick=()=>{clean=!clean;document.body.classList.toggle('clean',clean)};
 window.addEventListener('pointermove',()=>{if(clean){document.body.classList.add('cursor');clearTimeout(pulse);pulse=setTimeout(()=>document.body.classList.remove('cursor'),1500)}});
 window.addEventListener('keydown',e=>{
  if(e.metaKey||e.altKey||e.ctrlKey||$('#help').open)return;
  let k=e.key.toLowerCase();if(e.target.type==='range'&&k.startsWith('arrow'))return;
  if(k==='escape'&&!roomMenu.hidden){closeRooms();return}
  if(k==='escape'&&!listing.hidden){hideViews();return}
  if(k==='escape'&&!$('#soundPanel').hidden){music.close();return}
  if(k==='escape'&&clean){$('#quit').click();return}
  if(k!=='escape'&&((e.target.closest?.('#soundPanel')&&!$('#soundPanel').hidden)||e.target.tagName==='SELECT'))return;
  if(k==='g'&&!comparing&&!replay.on){if(walk.on)walk.quit();else walk.open();return}
  if(walk.on&&k!=='f'&&k!=='i'){e.preventDefault();walk.handle(k);return}
  if(k==='r'&&!comparing){replay.start();return}
  if(replay.on&&['arrowleft','arrowright','escape'].includes(k)){if(k==='escape')replay.stop();else if(k==='arrowleft')$('#skipBack').click();else $('#skipFwd').click();return}
  if(k==='escape'){if(comparing)compare();else if(clean)$('#quit').click();else if(playing)togglePlay();else if(room())select(current===6?5:7);else menu.hidden=true;return}
  if(k===' '){e.preventDefault();togglePlay();return}
  if(k==='c')openCompare();
  if(k==='arrowright')select(current+1);if(k==='arrowleft')select(current-1);
  if(k==='h')select(0);if(k==='l')$('#labels').click();if(k==='f')$('#full').click();
  if(k==='i'&&!comparing)$('#clean').click();
 });
 window.addEventListener('resize',()=>{
  camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();if(walk.on)walk.draw();else if(room()&&['rear','notes'].includes(detail)&&!playing)localPose(detail);else if(!replay.on)setFrame();progress();
  renderer.setPixelRatio(Math.min(2,devicePixelRatio,Math.sqrt(4200000/(innerWidth*innerHeight))));renderer.setSize(innerWidth,innerHeight);film.resize()
 });
 await Promise.all(['sky','skyline',stops[0][2]].map(async k=>{let tx=film.preload(k);while(!tx.image)await new Promise(r=>setTimeout(r,20))}));
 setMode(1);select(0,false,false);frame(performance.now());window.ready=true;
 intro.style.opacity=0;intro.style.pointerEvents='none';setTimeout(()=>intro.hidden=true,560);
 if(location.hash==='#tour')togglePlay();else if(location.hash==='#orbit')replay.start();else if(location.hash==='#walk')walk.open();
 else {
  const id=location.hash.slice(1),a=roomViews[id];
  if(a){select(stops.findIndex(s=>s[2]===a[7]),false,false);localPose(id);update()}
  else if(id==='stone')select(2,false,false);else if(details[id])details[id].click()
 }
}
