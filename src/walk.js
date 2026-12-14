import * as T from 'three';
const $=q=>document.querySelector(q);
const vec=(x,y,z)=>new T.Vector3(x,y,z),pt=(x,z,h=.054)=>vec(x,h+1.65,z),clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const paths=[
 ['林荫步道',1.28,.52,[pt(-33,94,.05),pt(-33,91.8,.05),pt(-33,90,.245),pt(-33,69,.245),pt(-32.6,65.4,.224),pt(-31.4,64.3),pt(-29.93,61.5),pt(-29.92,53),pt(-29.94,26.8),pt(-29.95,1),pt(-29.8,-12,.091),pt(-29.8,-31,.085)]],
 ['主楼广场',1.13,1.1,[pt(-26.4,-12.4,.084),pt(-25.1,-23,.086),pt(-22.7,-31.13,.071),pt(-16.3,-35,.084),pt(-6.27,-36.3,.07),pt(0,-39.32,.071)]],
 ['荷塘东岸',.88,.72,[pt(65,-131.06,.093),pt(60,-131.06,.093),pt(57.16,-131.06,.11),pt(55.61,-131.06,.195),pt(50.21,-131.06,.196),pt(47.12,-131.07,.196)]],
 ['曲桥水亭',.80,.39,[pt(11.66,-89.33,.089),pt(11.66,-91.31,.092),pt(11.66,-94.34,.716),pt(11.66,-102.67,.716),pt(11.47,-103.2,.716),pt(9.37,-103.4,.716),pt(7.2,-105.98,.716),pt(7.07,-110.5,.716),pt(6.72,-111,.716),pt(4.16,-111,.716),pt(3.76,-111.24,.716),pt(3.62,-112.97,.716),pt(3.30,-113.62,.716),pt(2.22,-113.88,.716),pt(.67,-113.88,.716)]],
 ['沿河小径',1.4,1.2,[pt(158.78,72),pt(158.78,43),pt(158.66,11.7),pt(158.8,-28),pt(158.8,-70)]],
 ['南门外',.99,2.28,[pt(1.6,139.1,.105),pt(.96,130.56,.105),pt(.1,119,.102)]],
 ['校训石前',.97,.53,[pt(-23.6,94.78),pt(-15.3,94.83),pt(-9.6,95.32),pt(-2.73,96.37),pt(.27,96.56),pt(9.74,95.46),pt(16.22,94.8),pt(24.66,94.51)]],
 ['庭院木廊',.86,.76,[pt(106.717,2.296,.155),pt(103.76,2.28,.155),pt(99.83,2.292,.155),pt(93.22,2.3,.155)]],
 ['国旗广场',1.06,.61,[pt(-12.63,-7.437,.08),pt(-7.492,-7.612,.08),pt(-6.34,-10.36,.08),pt(-6.29,-13.53,.08),pt(-4.566,-16.58,.08),pt(.29,-17.16,.08)]]
];
export function makeWalk({camera,canvas,start,finish,svg}){
 const btn=$('#walk'),panel=$('#onfoot'),auto=$('#walkGo'),bar=$('#wpath'),which=$('#wselect');
 const tracks=paths.map(([name,speed,width,p],i)=>{
  which.add(new Option(name,i));
  const curve=new T.CatmullRomCurve3(p,false,'centripetal');curve.arcLengthDivisions=1200;return {curve,speed,width,length:curve.getLength()};
 });
 let i=0,d=0,yaw=0,pitch=0,offset=0,ease=0,looking=null,running=false,moving=false;
 const held=new Set(),look=vec(),right=vec(),v=vec();
 const curr=()=>tracks[i];
 const load=j=>{
  i=j;d=0;offset=0;yaw=0;pitch=0;ease=0;held.clear();which.value=String(j);
  const t=curr();bar.max=String(Math.round(t.length*100));$('#wlen').textContent=Math.round(t.length)+' m';draw();
 };
 function roll(on){
  moving=on;auto.innerHTML=svg(on?'pause':'play');auto.setAttribute('aria-label',on?'暂停步行':'自动步行');auto.title=on?'暂停步行':'自动步行';
 }
 function draw(){
  const a=curr(),u=clamp(d/a.length,0,1);
  const position=a.curve.getPointAt(u),t=a.curve.getTangentAt(u);t.y=0;t.normalize();
  right.set(-t.z,0,t.x);
  position.addScaledVector(right,offset);
  let ahead=a.curve.getPointAt(Math.min(1,(d+2.7)/a.length));
  if(i===0)ahead=vec(-4,5,-49);
  if(i===1)ahead=vec(.2,8.2,-52.4);
  if(i===2)ahead=vec(.6,1.08,-114.21);
  if(i===3){
   // Look into bends first, then across the pond from under the roof.
   ahead.lerp(vec(.65,2.51,-113.61),.30);
   if(a.length-d<3.1)ahead.lerp(vec(-5.21,2.11,-116.52),T.MathUtils.smoothstep(3.1-(a.length-d),0,3.1))
  }
  if(i===4)ahead=vec(169.52,1.57,position.z-42);
  if(i===5)ahead=vec(0,6.88,103.97);
  if(i===6)ahead=vec(position.x*.924,.899,88.617);
  if(i===7)ahead=vec(85.1,1.671,1.465);
  if(i===8)ahead=vec(.24,1.627,-10.295);
  const a0=Math.atan2(ahead.x-position.x,position.z-ahead.z);
  const theta=a0+yaw;
  let vertical=i===3?-.112:Math.atan2(ahead.y-position.y,Math.hypot(ahead.x-position.x,ahead.z-position.z));
  vertical=clamp(vertical+pitch,-1.26,1.17);
  camera.clearViewOffset();camera.aspect=innerWidth/innerHeight;camera.fov=innerWidth<innerHeight?75:61;camera.updateProjectionMatrix();
  camera.position.copy(position);camera.position.y+=ease*.0082*Math.sin(d*2*Math.PI/.71);
  look.set(Math.sin(theta)*Math.cos(vertical),Math.sin(vertical),-Math.cos(theta)*Math.cos(vertical));
  camera.lookAt(v.copy(camera.position).add(look));camera.updateMatrixWorld(true);
  bar.value=Math.round(d*100);$('#wpos').textContent=d.toFixed(1)+' m';
 }
 function open(j=0){
  start();running=true;panel.hidden=false;document.body.classList.add('walking');btn.setAttribute('aria-pressed','true');btn.querySelector('span').textContent='退出步行';
  load(j);roll(true)
 }
 function quit(restore=true){
  if(!running)return;
  running=false;roll(false);held.clear();looking=null;panel.hidden=true;document.body.classList.remove('walking');
  btn.setAttribute('aria-pressed','false');btn.querySelector('span').textContent='步行预览';finish(restore)
 }
 function flip(){if(d>=curr().length-.01)d=0;roll(!moving)}
 function advance(delta,t){
  const a=curr();const next=clamp(d+delta,0,a.length);
  ease=T.MathUtils.damp(ease,Math.abs(next-d)>.0001?1:0,9,t);
  d=next;if(d>=a.length&&moving)roll(false)
 }
 function step(dt){
  let ds=(+(held.has('w')||held.has('arrowup'))-+(held.has('s')||held.has('arrowdown')))||+moving;
  advance(ds*curr().speed*dt,dt);
  offset=clamp(offset+(+held.has('d')-Number(held.has('a')))*dt*.89,-curr().width,curr().width);
  yaw+=dt*1.31*(+held.has('arrowright')-Number(held.has('arrowleft')));
  draw()
 }
 const drag=e=>{if(!running||!looking||looking.id!==e.pointerId)return;
  yaw-=(e.clientX-looking.x)*.0040;pitch=clamp(pitch+(e.clientY-looking.y)*.0034,-1,1);
  looking.x=e.clientX;looking.y=e.clientY;draw()};
 canvas.addEventListener('pointerdown',e=>{if(!running)return;canvas.setPointerCapture(e.pointerId);looking={x:e.clientX,y:e.clientY,id:e.pointerId}});
 canvas.addEventListener('pointermove',drag);
 for(const a of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(a,()=>looking=null);
 canvas.addEventListener('wheel',e=>{if(!running)return;e.preventDefault();roll(false);advance(-clamp(e.deltaY*.005,-1,1),1/60);draw()},{passive:false});
 window.addEventListener('blur',()=>held.clear());
 window.addEventListener('keyup',e=>held.delete(e.key.toLowerCase()));
 btn.onclick=()=>running?quit():open();
 $('#leaveWalk').onclick=()=>quit();
 which.onchange=()=>{load(+which.value);which.blur();roll(true)};
 auto.onclick=flip;
 $('#facePath').onclick=()=>{yaw=pitch=offset=0;draw()};
 bar.oninput=()=>{roll(false);d=clamp(+bar.value/100,0,curr().length);draw()};
 return {get on(){return running},get playing(){return moving},open,quit,step,flip,roll,draw,handle(k){
  if(k==='escape'){quit();return}
  if(k===' '){flip();return}
  if(['w','s','a','d','arrowleft','arrowright','arrowup','arrowdown'].includes(k)){held.add(k);if(['w','s','arrowup','arrowdown'].includes(k))roll(false)}
  if(k==='h'){yaw=pitch=offset=0;draw()}
 }}
}
