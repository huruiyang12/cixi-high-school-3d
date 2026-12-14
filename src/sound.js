// The original AAC recording is embedded, never fetched from an external player.
const $=q=>document.querySelector(q);
const mmss=n=>{n=Math.max(0,Math.round(n||0));return String(Math.floor(n/60)).padStart(2,'0')+':'+String(n%60).padStart(2,'0')};
export function sound(svg){
 const media=$('#anthem'),panel=$('#soundPanel'),btn=$('#music'),pp=$('#songPlay'),seek=$('#songSeek');
 const notice=$('#notice');
 let auto=true,linked=false,pending=true;
 media.autoplay=true;media.playsInline=true;
 if(!window.anthemSource){btn.hidden=true;return {guide(){},close(){}}}
 media.src=window.anthemSource;window.anthemSource=null;media.volume=.54;
 function sync(){
  const on=!media.paused&&!media.ended;
  btn.classList.toggle('singing',on);btn.setAttribute('aria-pressed',String(on));
  $('#songDur').textContent=mmss(media.duration);
  $('#songNow').textContent=mmss(media.currentTime);
  seek.max=String(media.duration||210);seek.value=media.currentTime;
  pp.setAttribute('aria-label',on?'暂停校歌':'播放校歌');pp.innerHTML=svg(on?'pause':'play');
  $('#songLoop').setAttribute('aria-pressed',media.loop);
 }
 async function play(){
  try{
   if(media.ended)media.currentTime=0;
   await media.play();pending=false;notice.hidden=true;
   $('#songState').textContent='2022 届毕业典礼 / 2022 年 6 月'
  }
  catch(err){
   if(err.name==='NotAllowedError'&&auto&&media.paused){pending=true;notice.hidden=false;$('#songState').textContent='轻触开启校歌'}
   else if(err.name!=='AbortError')$('#songState').textContent='请点击播放'
  }
  sync();
 }
 function open(){panel.hidden=false;btn.setAttribute('aria-expanded','true')}
 function close(){if(panel.contains(document.activeElement))btn.focus({preventScroll:true});panel.hidden=true;btn.setAttribute('aria-expanded','false')}
 btn.onclick=()=>{if(panel.hidden){open();if(media.paused){linked=false;play()}}else close()};
 $('#soundClose').onclick=close;
 pp.onclick=()=>{auto=false;pending=false;notice.hidden=true;linked=false;if(media.paused)play();else media.pause()};
 $('#songLoop').onclick=()=>{media.loop=!media.loop;sync()};
 seek.oninput=()=>{media.currentTime=Number(seek.value);sync()};
 $('#gain').oninput=e=>media.volume=+e.target.value/100;
 $('#songHome').onclick=()=>{media.currentTime=0;play()};
 for(const k of ['timeupdate','loadedmetadata','pause','play','ended','durationchange'])media.addEventListener(k,sync);
 media.addEventListener('error',()=>{$('#songState').textContent='当前浏览器无法播放 AAC'});
 document.addEventListener('click',e=>{if(!btn.contains(e.target)&&!panel.contains(e.target))close()});
 function unlock(e){
  if(!pending||!auto||!e.isTrusted||panel.contains(e.target)||btn.contains(e.target)||e.target===notice)return;
  if(e.type==='keydown'&&(e.metaKey||e.ctrlKey||e.altKey||e.repeat))return;
  play()
 }
 notice.onclick=()=>play();
 for(const action of ['pointerdown','touchend','keydown','click'])document.addEventListener(action,unlock,{capture:true,passive:true});
 media.addEventListener('playing',()=>{pending=false;notice.hidden=true});
 media.addEventListener('ended',()=>{pending=false;auto=false});
 sync();play();
 return {close,guide(on){
   if(on&&auto&&media.paused){linked=true;play()}
   else if(!on&&linked&&!media.paused)media.pause()
 }}
}
