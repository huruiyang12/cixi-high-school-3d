import * as T from 'three';
// One mirrored camera for the shallow pools and the two parallel canal banks.
// World-space projective coordinates keep reflections attached to their sources.
export function reflectWater(renderer,scene,camera,flow){
 const rt=new T.WebGLRenderTarget(1024,576,{colorSpace:T.SRGBColorSpace,minFilter:T.LinearMipmapLinearFilter,generateMipmaps:true});
 const mirror=camera.clone(),eyes=new T.Matrix4(),flip=new T.Matrix4().makeScale(1,-1,1),vp=new T.Matrix4();
 const clips=[new T.Plane(new T.Vector3(0,1,0),-.067)];
 const surfaces=[],frustum=new T.Frustum(),m=new T.Matrix4(),eye=new T.Vector3();
 const uniforms={shine:{value:rt.texture},mirrorPV:{value:vp},time:flow};
 const sample=new T.ShaderMaterial({side:T.DoubleSide,uniforms,name:'water',
 vertexShader:`varying vec3 pos;
 void main(){pos=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(pos,1.);}`,
 fragmentShader:`
 uniform sampler2D shine;
 uniform mat4 mirrorPV;
 uniform float time;
 varying vec3 pos;
 float rand2(vec2 p){
  vec3 p3=fract(p.xyx*vec3(.1031,.1030,.0973));
  p3+=dot(p3,p3.yzx+33.33);
  return fract((p3.x+p3.y)*p3.z);
 }
 float noise2(vec2 v){
  vec2 i=floor(v),f=fract(v); f=f*f*(3.-2.*f);
  return mix(mix(rand2(i),rand2(i+vec2(1,0)),f.x),mix(rand2(i+vec2(0,1)),rand2(i+1.),f.x),f.y);
 }
 float waves(vec2 p){
  float s=time;
  vec2 a=mat2(.843,.537,-.537,.843)*p;
  float big=noise2(a*vec2(.59,1.88)+s*vec2(-.34,.49));
  float mid=noise2(a*vec2(2.7,7.4)+vec2(.42,-1.76)*s+big);
  float small=noise2(p*vec2(7.,14.6)+vec2(-.92,-2.04)*s+mid*.8);
  return big*.45+mid*.41+small*.14;
 }
 void main(){
  vec3 v=normalize(cameraPosition-pos);
  float dist=length(pos-cameraPosition);
  vec2 u=pos.xz;
  float canal=step(173.,pos.x);
  // Fade ripples whose wavelengths no longer fit a pixel; keep a quiet current on the pond.
  float waveScale=(1.-smoothstep(.09,.34,max(length(dFdx(u)),length(dFdy(u)))))*mix(.53,1.,canal);
  if(pos.z< -90.&&canal<.5)waveScale*=.23;
  float h=waves(u),f=waves(u+vec2(.0,.037));
  vec2 slope=waveScale*vec2(h-waves(u+vec2(.038,0)),h-f);
  vec3 n=normalize(vec3(slope.x,.97,slope.y));
  float facing=max(dot(n,v),.01);
  vec4 proj=mirrorPV*vec4(pos,1.);
  vec2 r=proj.xy/proj.w*.5+.5;
  float gain=.17*clamp(25./dist,.14,1.);
  vec2 off=(slope+vec2(h-.5,f-.5)*.15*waveScale)*gain;
  vec2 rc=clamp(r+off,.002,.998);
  float rough=1.30+.76*abs(h-.5)+.63*smoothstep(40.,150.,dist);
  vec3 ref=textureLod(shine,rc,rough).rgb;
  ref=.63*ref+.22*textureLod(shine,clamp(r+off*.56,.002,.998),rough+.66).rgb+.15*textureLod(shine,clamp(r+off*1.42,.002,.998),rough+.4).rgb;
  float fres=.125+.63*pow(1.-facing,3.1);
  float margin=mix(abs(pos.z-79.5)-6.2,abs(pos.x-183.)-7.5,canal);
  float shade=1.-.34*smoothstep(-.72,1.8,margin);
  if(pos.z<71.1&&canal<.5)shade=.36;
  vec3 bed=mix(vec3(.189,.178,.118),vec3(.217,.220,.126),canal)*shade;
  bed*=.92+.14*noise2(.34*u)+.15*waveScale*(h-.5);
  bool pond=pos.z< -90.&&canal<.5;
  if(pond){bed=vec3(.029,.050,.031)*(.8+h*.4);fres*=.61;}
  vec3 result=mix(bed,ref*vec3(.94,.97,.93),fres);
  float glint=pow(max(dot(reflect(-v,n),normalize(vec3(-.4,.76,.31))),0.),72.);
  result+=glint*.13;
  result=mix(result,vec3(.65,.734,.79),1.-exp(-.00000051*dist*dist));
  gl_FragColor=vec4(result,1.);
  #include <colorspace_fragment>
 }`});
 function attach(obj){obj.material=sample;surfaces.push(obj);obj.geometry.computeBoundingBox()}
 function render(){
  if(!surfaces.length||surfaces[0].material!==sample)return;
  camera.updateMatrixWorld(true);
  frustum.setFromProjectionMatrix(m.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse));
  if(!surfaces.some(o=>o.visible&&frustum.intersectsBox(o.geometry.boundingBox)))return;
  const y=.06-.23*T.MathUtils.smoothstep(camera.position.x,125,165);
  mirror.projectionMatrix.copy(camera.projectionMatrix);
  mirror.projectionMatrixInverse.copy(camera.projectionMatrixInverse);
  eyes.makeScale(1,-1,1).setPosition(0,2*y,0);
  m.multiplyMatrices(eyes,camera.matrixWorld).multiply(flip);
  m.decompose(mirror.position,mirror.quaternion,mirror.scale);
  mirror.updateMatrixWorld(true);
  vp.multiplyMatrices(mirror.projectionMatrix,mirror.matrixWorldInverse);
  const oldTarget=renderer.getRenderTarget(),oldClip=renderer.clippingPlanes;
  const vis=surfaces.map(o=>o.visible);
  surfaces.forEach(o=>o.visible=false);
  renderer.clippingPlanes=clips;
  renderer.setRenderTarget(rt);renderer.render(scene,mirror);
  renderer.setRenderTarget(oldTarget);renderer.clippingPlanes=oldClip;
  surfaces.forEach((o,i)=>o.visible=vis[i])
 }
 return {attach,render,skip:s=>surfaces.forEach(o=>o.visible=!s)};
}
