import * as T from 'three';
// Each room remains an ordinary editable GLB subtree. Keep only the active scene in the render pass.
export function extractRooms(model,scene){
 const rooms=scene.userData.rooms={};
 for(const root of [...model.children]){
  if(!root.name.startsWith('Indoor_'))continue;
  const id=root.name.slice(7), room=rooms[id]=new T.Scene();
  room.background=new T.Color(id==='hall'?0x251e1c:0xe9edf1);
  root.position.set(0,0,0);root.quaternion.identity();root.updateMatrix();room.add(root);
  let screen;
  root.traverse(o=>{if(o.isMesh&&o.material.name==='Gala')screen=o.material.map});
  for(const n of [...root.children]){
   if(!/^(SeatRed|DeskSet|DeskChair|PolySeat|PolyDesk)/.test(n.name))continue;
   n.children[0].traverse(child=>{
    if(!child.isMesh)return;
    const im=new T.InstancedMesh(child.geometry,child.material,n.children.length);
    im.name=n.name+'_'+child.material.name;
    n.children.forEach((copy,i)=>{copy.updateMatrix();im.setMatrixAt(i,copy.matrix)});
    root.add(im)
   });root.remove(n)
  }
  const reflection=room.userData.mirror=new T.WebGLRenderTarget(832,468,{colorSpace:T.SRGBColorSpace,minFilter:T.LinearFilter});
  room.userData.floors=[];
  const mats=new Map();
  root.traverse(o=>{
   if(!o.isMesh)return;
   let old=o.material;
   if(!mats.has(old)){
    const mat=new T.MeshBasicMaterial({map:old.map,vertexColors:true,side:T.DoubleSide,alphaTest:old.alphaTest});
    mat.name=old.name;
    if(mat.map){mat.map.colorSpace=T.SRGBColorSpace;mat.map.anisotropy=8}
    interiorLight(mat,id,screen,reflection);mats.set(old,mat)
   }
   o.material=mats.get(old);
   if(matIsFloor(old.name,id))room.userData.floors.push(o)
  })
 }
}
function matIsFloor(tex,id){return tex==='LectureFloor'||id==='math'&&tex==='Porcelain'}
export function floorMirror(renderer,room,camera){
 const {floors,mirror}=room.userData;if(!floors.length)return;
 const copy=camera.clone();camera.updateMatrixWorld(true);
 copy.matrixAutoUpdate=false;
 const reflect=new T.Matrix4().makeScale(1,-1,1);
 copy.matrix.copy(reflect).multiply(camera.matrixWorld).multiply(new T.Matrix4().makeScale(-1,1,1));
 copy.matrixWorld.copy(copy.matrix);copy.matrixWorldInverse.copy(copy.matrix).invert();
 floors.forEach(o=>o.visible=false);
 renderer.setRenderTarget(mirror);renderer.render(room,copy);
 floors.forEach(o=>o.visible=true);
}
function interiorLight(mat,id,screen,reflection){
 const tex=mat.name, theatre=id==='hall',mirror=matIsFloor(tex,id);
 mat.customProgramCacheKey=()=>id+'_'+tex;
 mat.onBeforeCompile=s=>{
  const vary='varying vec3 indoorP,indoorN;varying vec4 clipPos;\n';
  s.vertexShader=vary+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   mat4 trans=modelMatrix;
   #ifdef USE_INSTANCING
    trans=trans*instanceMatrix;
   #endif
   indoorP=(trans*vec4(position,1.)).xyz;clipPos=projectionMatrix*viewMatrix*vec4(indoorP,1.);indoorN=mat3(trans)*normal;
  `);
  const lit=theatre?`
   float rake=max(0.,.176*(p.z+1.02));
   float zLight=mod(p.z+5.+1.223,2.447)-1.223;
   float band=mod(p.x+1.058,2.117)-1.058;
   float low=clamp(1.-(p.y-rake)*.225,0.,1.);
   float pool=exp(-.34*(band*band+zLight*zLight));
   float stage=1.-smoothstep(-6.7,-3.2,p.z);
   float bounce=exp(-.027*pow(abs(p.z+6.),2.));
   float down=.78+.24*n.y+.082*abs(n.z);
   vec3 lamp=vec3(1.06,.897,.757)*(.71+.23*pool+.13*abs(sin(.3*p.z)));
   lamp*=1.-.51*low;
   lamp+=vec3(.22,.073,.051)*bounce;
   lamp+=vec3(.44,.397,.36)*stage;
   lamp+=vec3(.62,.41,.216)*smoothstep(9.,12.4,abs(p.x))*exp(-.41*zLight*zLight)*smoothstep(2.,8.,p.y);
   lamp+=vec3(.4,.29,.177)*smoothstep(9.6,11.5,p.y)*exp(-6.*abs(zLight+1.07));
   ${tex==='Colour'?'if(p.y>9.9 && base.r>.7)lamp+=vec3(1.7);':''}
   if(p.z<-4.9 && p.y>8.6 && base.b>.6)lamp+=vec3(1.3);
   col*=lamp*down;
   col+=vec3(.024,.016,.013)*pow(1.-abs(dot(n,v)),3.)*smoothstep(.06,.31,base.r);
   ${tex==='Fabric'?'col*=1.56+.62*smoothstep(.15,.91,p.y-rake);':''}
   ${tex==='Gala'?'col=base*1.05+vec3(.014,.002,.002);':''}
   ${tex==='StageBoards'?`
    vec3 r=reflect(-v,vec3(0.,1.,0.));
    vec3 hit=p+r*(-15.657-p.z)/min(-.001,r.z);
    vec2 uvR=vec2(hit.x/14.69+.5,1.-(hit.y-1.346)/7.58);
    float border=min(min(uvR.x,1.-uvR.x),min(uvR.y,1.-uvR.y));
    uvR+=vec2(.013,.024)*(base.r-.16);
    vec3 led=texture2D(stageCard,uvR,3.7).rgb;
    col=mix(col,led,smoothstep(-.05,.074,border)*(.14+.16*pow(1.-abs(v.y),3.))*step(.9,n.y));
   `:''}
  `:`
   // Soft light from the left-hand ribbon of windows and the chalkboard fixtures.
   float left=exp(-.255*(p.x+5.));
   float winZ=abs(mod(p.z+.33*p.x,3.01)-1.505);
   float sunlight=(1.-smoothstep(.59,1.56,winZ))*left;
   float top=smoothstep(2.9,3.7,p.y);
   float front=exp(-.86*abs(p.z+5.7))*smoothstep(1.,2.26,p.y);
   float contact=smoothstep(.0,.66,p.y);
   vec3 ambient=vec3(.823,.783,.72)*(.802+.198*contact+.128*top+.13*front);
   vec3 daylight=vec3(.839,.989,1.15)*(.152+.366*left+.374*sunlight);
   daylight*=.82+.41*max(0.,-n.x)+.47*n.y;
   vec3 illumination=ambient*(.89+.16*n.y+.063*n.z)+daylight;
   if(p.y<.03){
    ${id==='math'?`
    float dt=length(vec2(abs(p.x+.1)-2.58,mod(p.z+.765,2.85)-1.425));
    float shade=(1.-smoothstep(.7,1.75,dt))*step(-3.78,p.z);
    `:`
    vec2 dt=vec2(mod(abs(p.x)-.364,.974)-.487,mod(p.z+3.63,1.426)-.713);
    float shade=exp(-5.4*dot(dt*vec2(1.2,.71),dt*vec2(1.2,.71)))*step(-3.65,p.z)*step(abs(p.x),3.965)*step(p.z,5.);
    `}
    illumination*=1.-.42*shade;
    illumination+=.26*sunlight;
   }
   col*=illumination;
   float wall=min(5.12-abs(p.x),5.99-abs(p.z));
   col*=.863+.137*smoothstep(0.,.68,min(3.77-p.y,wall));
   col*=1.-.197*exp(-11.*abs(wall))*exp(-4.*abs(p.y));
   ${id==='class'?`
    if(p.y<.05){
     vec2 localD=vec2(mod(abs(p.x)-.364,.974)-.487,mod(p.z+3.813,1.426)-.713);
     vec2 leg=abs(localD)-vec2(.298,.164);
     col*=1.-.57*exp(-90.*dot(leg,leg))*step(abs(p.x),3.49)*step(-3.575,p.z)*step(p.z,4.92);
    }
    col*=.863+.155*(1.-smoothstep(-4.,4.,p.x));
   `:''}
   col+=vec3(.044,.046,.05)*left*pow(1.-abs(dot(v,n)),3.);
   ${tex==='Colour'?'if(p.y>3.113 && base.g>.888)col=base*1.36;':''}
   ${tex==='Beech'?`
    vec3 refl=reflect(-v,n);
    vec3 light=p+refl*(3.122-p.y)/max(refl.y,.0001);
    vec2 d=abs(mod(light.xz+vec2(1.7075,1.6465),vec2(3.415,3.293))-vec2(1.7075,1.6465));
    float spec=exp(-5.*d.x*d.x-1.63*d.y*d.y)*smoothstep(.0,.68,refl.y);
    col+=vec3(.168,.141,.1)*(spec+.17*smoothstep(.7,1.,n.y));
   `:''}
   ${tex==='LectureFloor'?`
    vec3 refl=reflect(-v,n);
    vec3 light=p+refl*3.122/max(refl.y,.0001);
    vec2 d=abs(mod(light.xz+vec2(1.7075,1.6465),vec2(3.415,3.293))-vec2(1.7075,1.6465));
    col+=.083*exp(-8.*d.x*d.x-1.94*d.y*d.y)*smoothstep(.15,.68,refl.y);
   `:''}
   ${tex.startsWith('WindowGarden')?'col=base*.86+vec3(.138,.182,.224);':''}
   ${tex==='Projector'?'col=base*1.03+.037;':''}
  `;
  if(mirror)s.uniforms.polish={value:reflection.texture};
  if(tex==='StageBoards')s.uniforms.stageCard={value:screen};
  s.fragmentShader=vary+(mirror?'uniform sampler2D polish;\n':'')+(tex==='StageBoards'?'uniform sampler2D stageCard;\n':'')+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   {
    vec3 p=indoorP,v=normalize(cameraPosition-p),n=normalize(indoorN);
    if(dot(v,n)<0.)n=-n;
    vec3 base=diffuseColor.rgb,col=base;
    ${lit}
    ${id==='gallery'?`
     float bay=abs(mod(p.z,3.98)-1.99);
     float sun=exp(-.35*bay*bay)*smoothstep(-1.8,1.91,p.x);
     col*=vec3(.81,.89,1.05)*(.41+.72*sun);
     if(abs(p.z)>13.987&&p.y>.93)col*=1.83;
    `:''}
    ${mirror?`
     if(p.y<.008){
      vec2 uv=(clipPos.xy/clipPos.w)*.5+.5;uv.x=1.-uv.x;
      vec3 gloss=texture2D(polish,uv).rgb*2.;
      for(int i=0;i<8;i++){
       float a=6.283185*float(i)*.125;
       gloss+=texture2D(polish,uv+vec2(.0022,.0041)*vec2(cos(a),sin(a))).rgb;
      }
      float strength=${id==='gallery'?'.25+.37':'.052+.132'}*pow(1.-abs(v.y),2.);
      col=mix(col,gloss*.1,strength);
     }
    `:''}
    diffuseColor.rgb=col;
   }
  `)
 }
}
