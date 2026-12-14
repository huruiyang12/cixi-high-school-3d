import * as T from 'three';
const $=s=>document.querySelector(s),vec=new T.Vector3(),q=new T.Quaternion();
const two=x=>String(Math.floor(x)).padStart(2,'0');
const clock=x=>two(x/60)+':'+two(x%60);
export function pathCamera(cam,track,elapsed){
 const a=Math.min(track.length-1,Math.max(0,elapsed*10)),k=Math.floor(a),u=a-k;
 const v=track[k],w=track[Math.min(k+1,track.length-1)];
 cam.position.fromArray(v,1).lerp(vec.fromArray(w,1),u);
 cam.quaternion.fromArray(v,4).slerp(q.fromArray(w,4),u);
 cam.clearViewOffset();cam.aspect=innerWidth/innerHeight;
 cam.fov=2*Math.atan(450/1034.24)*180/Math.PI;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
 return v
}
export function createFlight(cam,effects){
 const flight=window.flight,track=flight?.track||[];
 let active=false,advancing=false,s=0;
 const button=$('#replay'),plate=$('#trackbar'),toggle=$('#ftoggle'),marker=$('#marker'),range=$('#ftime');
 if(!flight){button.hidden=true;return {get on(){return false},stop(){},step(){},pause(){}}}
 const end=flight.end-flight.start;
 const map=(x,z)=>[(x+143)*.511+8,(z+321)*.511+7];
 $('#trace').setAttribute('d',track.map(([t,x,y,z],i)=>(i?'L':'M')+map(x,z).map(k=>k.toFixed(2)).join(' ')).join(' '));
 function paint(){
  const v=pathCamera(cam,track,s),p=map(v[1],v[3]);marker.setAttribute('cx',p[0]);marker.setAttribute('cy',p[1]);
  range.value=Math.round(s*100);range.style.setProperty('--pct',100*s/end+'%');
  $('#tstamp').textContent=clock(flight.start+s)+' / '+clock(flight.end);
  $('#telem').textContent='SRT 相对高度 '+v[8].toFixed(1)+' m　·　'+Math.round(v[9])+' K';
  $('#tname').textContent=s<13?'跑道南弯道':s<32?'西看台与高架':s<48?'转过北弯道':'主楼北立面';
 }
 function play(v){advancing=v;toggle.innerHTML=effects.svg(v?'pause':'play');toggle.setAttribute('aria-label',v?'暂停复飞':'继续复飞')}
 function stop(restore=true){
  if(!active)return;
  active=false;play(false);plate.hidden=true;
  button.querySelector('span').textContent='航迹复飞';
  document.body.classList.remove('flying');button.setAttribute('aria-pressed','false');effects.finish(restore);
 }
 function start(){
  if(active){stop();return}
  effects.begin();s=0;active=true;plate.hidden=false;document.body.classList.add('flying');
  button.querySelector('span').textContent='退出复飞';button.setAttribute('aria-pressed','true');
  range.max=end*100;paint();play(true)
 }
 function pause(){if(active){if(s>=end)s=0;play(!advancing)}}
 function seek(t){s=Math.max(0,Math.min(end,t));if(s>=end)play(false);paint()}
 button.onclick=start;toggle.onclick=pause;
 $('#exitFly').onclick=()=>stop();
 range.oninput=()=>{play(false);seek(Number(range.value)/100)};
 $('#skipBack').onclick=()=>seek(s-5);$('#skipFwd').onclick=()=>seek(s+5);
 return {get on(){return active},get running(){return advancing},start,pause,seek,stop,step(dt){if(active&&advancing)seek(s+dt)}}
}
