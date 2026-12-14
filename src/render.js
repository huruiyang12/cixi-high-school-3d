import {floorMirror} from './rooms.js';
import {reflectWater} from './water.js';
// Calibrated, depth-tested texture projection plus a fixed-atlas route for free cameras.
import * as T from 'three';
const V=(x,y,z)=>new T.Vector3(x,y,z);
export function makeRenderer(renderer,scene,camera,flow,keys) {
 const water=reflectWater(renderer,scene,camera,flow);
 const image=k=>window.media?.[k]??(k==='sky'||k==='skyline'?'tex/':'lens/')+k+'.jpg';
 const cache=new Map(),loader=new T.TextureLoader();
 function load(k){
  if(!cache.has(k)){
   const r=loader.load(image(k));r.colorSpace=T.SRGBColorSpace;
   cache.set(k,r);
   if(cache.size>9)for(const [i,a] of cache){if(!['sky','skyline',current,k].includes(i)){a.dispose();cache.delete(i);break}}
  }
  return cache.get(k)
 }
 const post=new T.Scene(),screen=new T.OrthographicCamera(-1,1,1,-1,0,1);
 const buffer=(w,h,n=0)=>new T.WebGLRenderTarget(w,h,{depthTexture:new T.DepthTexture(w,h,T.UnsignedIntType),colorSpace:T.SRGBColorSpace,samples:n});
 // Topographic shadow field: includes the cut-outs of every twig and branches of the instance meshes.
 const zenith=new T.OrthographicCamera(-352,352,352,-352,1,401);
 zenith.position.set(-24,400,-83);zenith.up.set(0,0,-1);zenith.lookAt(-24,0,-83);
 const dome=buffer(3072,3072);
 dome.depthTexture.minFilter=T.NearestFilter;dome.depthTexture.magFilter=T.NearestFilter;
 let seeded=false;
 const target=buffer(2,2,4),ref=buffer(1728,972);
 // Reproject the previous colour buffer with camera-space depth. Never blend across cuts or comparison mode.
 const makeHistory=()=>new T.WebGLRenderTarget(2,2,{depthBuffer:false,colorSpace:T.SRGBColorSpace,minFilter:T.LinearFilter,magFilter:T.LinearFilter});
 let last=makeHistory(),out=makeHistory(),stable=false,lastAmount=0,lastClock=0,lastClay=-1;
 const present=new T.Scene(),display=new T.MeshBasicMaterial({map:out.texture,depthTest:false,depthWrite:false});
 present.add(new T.Mesh(new T.PlaneGeometry(2,2),display));
 const lastPosition=V(),lastRotation=new T.Quaternion();
 const origin=camera.clone();origin.aspect=16/9;
 let current='',dirty=false,force=true;
 const val=value=>({value});
 const U={inside:val(0),past:val(last.texture),reuse:val(0),priorProjection:val(new T.Matrix4()),heights:val(dome.depthTexture),base:val(target.texture),depthMap:val(target.depthTexture),photo:val(null),anchorZ:val(ref.depthTexture),clouds:val(load('sky')),skyline:val(load('skyline')),size:val(new T.Vector2()),pixelScale:val(new T.Vector2(1,1)),inv:val(new T.Matrix4()),vp:val(new T.Matrix4()),eye:val(V()),lens:val(.0),meter:val(.0),amount:val(.0),clock:flow,cut:val(-1.),clay:val(0),ao:val(1),aspect:val(innerWidth/innerHeight)};
 const mat=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,
 vertexShader:`varying vec2 tc; void main(){tc=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`
 varying vec2 tc;
 uniform sampler2D past,heights,base,depthMap,photo,anchorZ,clouds,skyline;
 uniform mat4 inv,vp,priorProjection;uniform float reuse;
 uniform vec3 eye;
 uniform vec2 size;
 uniform vec2 pixelScale;
 uniform float inside,amount,clock,lens,cut,aspect,clay,ao,meter;
 float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
 float linearZ(float z){return inside>.5?120./(2000.-z*1999.94):1200./(2000.-z*1999.4);}
 vec3 sky(vec3 ray){
  float u=atan(ray.x,-ray.z)/6.2831853+.5;
  vec2 uv=vec2(1.-abs(fract(u*3.0+clock*.00042)*2.-1.),clamp(.092+ray.y*1.82,0.,1.));
  vec3 s=texture2D(clouds,uv).rgb;
  vec2 t=normalize(ray.xz+vec2(.0000001));
  vec2 eye2=eye.xz-vec2(0.,-110.);
  float q=dot(eye2,t);
  float travel=-q+sqrt(max(0.,q*q+985.*985.-dot(eye2,eye2)));
  vec2 az=eye2+t*travel;
  float y=eye.y+ray.y/max(.001,length(ray.xz))*travel;
  float uu=atan(az.x,-az.y)/6.2831853+.5;
  vec3 town=texture2D(skyline,vec2(uu,clamp((y+35.)/183.,0.,1.))).rgb;
  float mask=(1.-smoothstep(69.,148.,y))*smoothstep(-36.,-7.,y);
  vec3 air=mix(vec3(.235,.299,.217),s,smoothstep(-.09,.040,ray.y));
  return mix(air,town,mask*.91);
 }
 void main(){
  float d=texture2D(depthMap,tc).x;
  float z=linearZ(d);
  vec4 p=inv*vec4(tc*2.-1.,d*2.-1.,1.);
  vec3 world=p.xyz/p.w;
  vec3 ray=normalize(world-eye);
  vec3 color=texture2D(base,tc).rgb;
  // A small optical footprint suppresses moire on the solar fins, rails and window grids.
  vec2 px=.91/size;
  vec3 nbr=texture2D(base,tc+vec2(px.x,0.)).rgb+texture2D(base,tc-vec2(px.x,0.)).rgb+
           texture2D(base,tc+vec2(0.,px.y)).rgb+texture2D(base,tc-vec2(0.,px.y)).rgb;
  color=mix(color,nbr*.25,.13+.21*smoothstep(75.,270.,z));
  vec3 horizon=sky(ray);
  if(z>1700.)color=clay>.5?vec3(.135,.224,.253)+max(0.,ray.y)*.15:horizon;
  else{
   float shadow=0.;
   if(ao>.5){
    float k=hash(gl_FragCoord.xy),ang=6.28318*k;
    vec2 v=vec2(cos(ang),sin(ang));
    float rad=clamp(size.y*(inside>.5?.36:3.3)/z,3.,46.);
    for(int i=0;i<16;i++){
     float s=(float(i)+k)*.0625;
     vec2 offset=v*(1.25+rad*s*s)/size;
     float other=linearZ(texture2D(depthMap,tc+offset).r);
     float dz=z-other;
     if(inside>.5)dz*=11.;
     shadow+=smoothstep(.04+z*.00035,.52,dz)*(1.-smoothstep(1.2,6.8,dz));
     v=mat2(-.73737,-.67549,.67549,-.73737)*v;
    }
   }
   color*=1.-(inside>.5?.055:.035)*shadow;
   if(inside<.5){
   vec2 puv=.5+(world.xz+vec2(24.,83.))*vec2(1.,-1.)/704.;
   if(clay<.5 && min(puv.x,puv.y)>.012 && max(puv.x,puv.y)<.988){
    // Soft sky visibility around a point. Low elevations respond to the actual crowns and eaves above.
    float occ=0.;
    float radius=clamp(4.85-.11*world.y,2.,4.85);
    vec2 q=vec2(.97,.2431);
    for(int i=0;i<16;i++){
     float r=.34+radius*float(i)/16.;
     vec2 p=puv+(q*r+vec2(.24,-.16))/704.;
     float dh=399.-texture2D(heights,p).x*400.-world.y;
     occ+=smoothstep(.48*r+.25,1.3*r+.68,dh);
     q=mat2(-.73737,-.67549,.67549,-.73737)*q;
    }
    color*=1.-(occ*.0325)*mix(1.,.24,smoothstep(.55,5.3,world.y));
   }
   color*=vec3(.975,.995,1.02);
   float haze=smoothstep(348.,870.,z);
   if(clay<.5)color=mix(color,horizon,smoothstep(503.,1000.,z)*mix(.97,.48,smoothstep(143.,240.,eye.y)));
   color=mix(color,vec3(.64,.70,.77),.019*haze);
   }
  }
  if(clay<.5 && inside<.5){
   // A single global exposure, continuously metered by the camera pitch and local height.
   // No per-pixel source samples are used for this correction.
   float oblique=smoothstep(.19,.64,meter);
   float overhead=smoothstep(.65,.92,meter);
   float high=smoothstep(80.,175.,eye.y);
   float bias=-.095+.35*smoothstep(.24,.4,meter)+.37*oblique-.55*overhead+.12*high;
   bias+=.26*smoothstep(.37,.56,meter)*(1.-high);
   float rad=max(color.r,max(color.g,color.b));
   float skyGuard=1.-.92*smoothstep(.34,.81,rad);
   vec3 correct=exp2(bias*skyGuard)*vec3(1.023,1.028,.979);
   color*=correct;
   float l=dot(color,vec3(.2126,.7152,.0722));
   color=mix(vec3(l),color,1.055);
   color*=.92+.106*smoothstep(.004,.25,l);
   color=max(color,vec3(.0001));
  }
  vec4 q=vp*vec4(world,1.);
  vec3 proj=q.xyz/q.w*.5+.5;
  vec2 uv=proj.xy;
  float dist=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
  if(amount>0. && q.w>0. && dist>.0 && cut<0.){
    float rz=linearZ(texture2D(anchorZ,uv).x);
    float delta=abs(q.w-rz);
    float threshold=max(.44,q.w*.024);
    float visible=1.-smoothstep(threshold,threshold*2.5,delta);
    float conf=mix(visible,1.,smoothstep(.63,.93,amount));
    float w=conf*amount*smoothstep(0.,.012,dist);
    vec3 tint=textureGrad(photo,uv,vec2(.89*pixelScale.x/size.x,0.),vec2(0.,.89*pixelScale.y/size.y)).rgb;
    color=mix(color,tint,w);
  }
  float vig=1.-.30*dot(tc-.5,tc-.5);
  color=max(vec3(0.),color*vig);
  color=pow(color,vec3(1.034,1.037,1.028));
  color+=vec3(.00033*hash(gl_FragCoord.xy));
  if(cut>=0. && tc.x<cut){color=texture2D(photo,uv).rgb;}
  float logDepth=log2(1.+z)/11.;
  if(reuse>.5){
   vec4 p0=priorProjection*vec4(world,1.);
   vec2 h=.5+.5*p0.xy/p0.w;
   vec4 history=texture2D(past,h);
   vec2 shift=(h-tc)*size;
   float dd=abs(history.a-log2(max(1.,1.+p0.w))/11.);
   float keep=1.-smoothstep(.005,.033,dd);
   float valid=step(.001,min(min(h.x,h.y),min(1.-h.x,1.-h.y)))*step(0.,p0.w);
   float luminance=abs(dot(history.rgb-color,vec3(.2126,.7152,.0722)));
   float reactive=1.-smoothstep(.051,.33,luminance);
   float motion=1.-smoothstep(4.,34.,length(shift));
   // Exclude the moving vehicles themselves; their transforms are intentionally independent of the camera.
   float deck=step(-226.,world.x)*step(world.x,-184.)*step(10.8,world.y)*step(world.y,15.6);
   float influence=valid*motion*reactive*(.39+.42*keep)*(1.-deck);
   vec3 diff=history.rgb-color;
   color+=influence*clamp(diff,vec3(-.155),vec3(.155));
  }
  gl_FragColor=vec4(color,logDepth);
  #include <colorspace_fragment>
 }`});
 const frame=new T.Mesh(new T.PlaneGeometry(2,2),mat);frame.frustumCulled=false;post.add(frame);
 function anchor(k){
  if(k===current)return;
  current=k;const d=keys[k],r=d.R;
  origin.position.fromArray(d.o);origin.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(V(...r[0]),V(...r[1]).negate(),V(...r[2]).negate()));
  origin.fov=2*Math.atan(450/d.f)*180/Math.PI;origin.updateProjectionMatrix();origin.updateMatrixWorld(true);
  U.vp.value.multiplyMatrices(origin.projectionMatrix,origin.matrixWorldInverse);
  U.photo.value=load(k);dirty=true;
 }
 function resize(){
  let size=renderer.getDrawingBufferSize(new T.Vector2());target.setSize(size.x,size.y);last.setSize(size.x,size.y);out.setSize(size.x,size.y);stable=false;U.size.value=size;U.aspect.value=innerWidth/innerHeight;
 }
 resize();
 let lastRoom;
 function render(amount=0,cut=-1){
  const room=scene.userData.rooms?.[camera.userData.room];
  if(lastRoom!==room){
   stable=false;lastRoom=room;
   camera.near=room?.06:.6;camera.updateProjectionMatrix()
  }
  U.inside.value=room?1:0;
  if(room){amount=0;cut=-1}

  if(!seeded && U.clay.value<.5){
   water.skip(true);renderer.setRenderTarget(dome);renderer.render(scene,zenith);
   water.skip(false);renderer.setRenderTarget(null);seeded=true;
  }
  if(!room)water.render();else floorMirror(renderer,room,camera);
  if(dirty){renderer.setRenderTarget(ref);renderer.render(scene,origin);dirty=false}
  renderer.setRenderTarget(target);renderer.render(room||scene,camera);
  U.inv.value.multiplyMatrices(camera.matrixWorld,camera.projectionMatrixInverse);
  U.eye.value.copy(camera.position);U.meter.value=camera.matrixWorld.elements[9];const v=camera.view;if(v?.enabled)U.pixelScale.value.set(v.width/v.fullWidth,v.height/v.fullHeight);else U.pixelScale.value.set(1,1);
  U.amount.value=U.photo.value?.image?amount:0;
  U.cut.value=U.photo.value?.image?cut:-1;
  U.past.value=last.texture;
  U.reuse.value=+(stable && cut<0 && lastClay===U.clay.value && Math.abs(lastAmount-amount)<.18 &&
     camera.position.distanceToSquared(lastPosition)<5.0 && camera.quaternion.angleTo(lastRotation)<.091 && Math.abs(flow.value-lastClock)<.26);
  renderer.setRenderTarget(out);renderer.render(post,screen);
  display.map=out.texture;renderer.setRenderTarget(null);renderer.render(present,screen);
  const used=last;last=out;out=used;
  U.priorProjection.value.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
  stable=cut<0;lastPosition.copy(camera.position);lastRotation.copy(camera.quaternion);lastAmount=amount;lastClock=flow.value;lastClay=U.clay.value;
 }
 return {water,render,anchor,resize,preload:load,uniforms:U,origin};
}
export function breathe(obj,mat,flow){
 let id=obj.parent.name+' '+obj.name,traffic=id.includes('Traffic'),flag=id.includes('旗面'),tree=/arbor|tree|leaves/.test(mat.name);
 // Smooth view-dependent response for tile glaze and dark glazing. The fixed atlas retains all masonry.
 if(/^(GymPane|GymSkyGlass|DoorGlass|TileSouth|TileCenter|TileNorth|pane|sash|RearPane|lily|lotus)$/.test(mat.name)){
  const leaf=/lily|lotus/.test(mat.name),glass=/GymPane|GymSkyGlass|DoorGlass|pane|sash|RearPane/.test(mat.name);
  mat.customProgramCacheKey=()=>leaf?'waxy':glass?'glazing':'tile-gloss';
  mat.onBeforeCompile=shader=>{
   shader.vertexShader='varying vec3 surfaceN; varying vec3 surfaceP;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   surfaceN=normalize(mat3(modelMatrix)*normal);surfaceP=position;`);
   shader.fragmentShader='varying vec3 surfaceN; varying vec3 surfaceP;\n'+shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec3 n=normalize(surfaceN);
   vec3 incident=normalize(surfaceP-cameraPosition);
   vec3 bounce=reflect(incident,n);
   float ci=abs(dot(n,incident));
   float gleam=pow(1.-ci,3.);
   float shininess=pow(max(dot(bounce,normalize(vec3(.85,.56,.06))),0.),8.);
   ${leaf?'diffuseColor.rgb=diffuseColor.rgb*vec3(1.08,1.31,1.04)+(.006+.034*gleam)*vec3(.91,1.,.94);':glass?'diffuseColor.rgb+=vec3(.018,.027,.034)*(.2+gleam)*(.55+.45*bounce.y);':'diffuseColor.rgb+=vec3(.93,.957,.98)*(.184*shininess+.046*gleam)*smoothstep(.02,.25,abs(n.y));'}
   `);
  };
  return
 }
 if(!flag&&!tree&&!traffic)return;
 mat.customProgramCacheKey=()=>traffic?'vehicles':flag?'fabric':tree?'leaves':'water';
 mat.onBeforeCompile=shader=>{
  shader.uniforms.clock=flow;
  if(traffic){
   shader.vertexShader='uniform float clock;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   // Calculate ONE offset from the instance origin. Local vertices never wrap independently.
   vec3 center=instanceMatrix[3].xyz;
   float dir=sign(center.x+205.);
   float lane=floor((abs(center.x+205.)-2.45)/4.85);
   float speed=16.25-1.28*lane;
   float pathZ=mod(center.z+617.+clock*dir*speed,1070.)-617.;
   transformed.z+=(pathZ-center.z)*dir;
   // Vehicle is entirely under the deck before the wrap, even in an aerial overview.
   transformed.y-=3.0*smoothstep(501.,531.,abs(pathZ+82.));
   `);return;
  }
  if(tree){
   shader.vertexShader='varying vec3 tint;\n'+shader.vertexShader.replace('#include <color_vertex>',`#include <color_vertex>
     vec2 seed=instanceMatrix[3].xz;
     float a=fract(sin(dot(seed,vec2(.781,9.183)))*8736.2);
     float b=fract(sin(dot(seed.yx,vec2(27.957,.5763)))*7316.8);
     tint=mix(vec3(.82,.86,.86),vec3(1.32,1.046,1.33),a)*(.78+b*.48);
     tint*=.58+.48*smoothstep(.24,.90,position.y);
     tint*=vec3(1.,.89,1.16);
   `);
   shader.fragmentShader='varying vec3 tint;\n'+shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   diffuseColor.rgb*=tint;
   `);
  }
  shader.vertexShader='uniform float clock;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  ${flag?'float amp=clamp(.16-position.x,0.,1.);transformed.z+=amp*.3*sin(3.6*clock+2.0*position.y+position.x*5.);transformed.x+=amp*.18*cos(3.1*clock+position.y);':tree?'vec3 origin=instanceMatrix[3].xyz;float arm=smoothstep(.25,1.,position.y);float phase=origin.x*.113+origin.z*.22;transformed.x+=arm*(.012*sin(.92*clock+phase+position.x*.36)+.0025*sin(clock*1.58+position.y*3.));transformed.z+=arm*.007*sin(.73*clock+position.y+phase);':''}
  `);

 }
}
