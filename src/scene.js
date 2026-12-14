import {extractRooms} from './rooms.js';
import {grove} from './trees.js';
import {install} from './tour.js';
import {makeRenderer,breathe} from './render.js';
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=s=>document.querySelector(s);
const scene=new T.Scene(),camera=new T.PerspectiveCamera(47.03,innerWidth/innerHeight,.6,2000);
let renderer=new T.WebGLRenderer({antialias:true,alpha:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});renderer.setSize(innerWidth,innerHeight);renderer.setPixelRatio(Math.min(2,devicePixelRatio,Math.sqrt(4200000/(innerWidth*innerHeight))));document.body.prepend(renderer.domElement);
scene.background=new T.Color(0xcdd6df);
scene.fog=new T.FogExp2(0xd4d9de,.00057);
let controls=new OrbitControls(camera,renderer.domElement);controls.enableDamping=false;controls.screenSpacePanning=false;
const V=(x,y,z)=>new T.Vector3(x,y,z),clock=new T.Clock();
const keys=window.cams;
let model,main,flow={value:0};
const film=makeRenderer(renderer,scene,camera,flow,keys);
const draw=()=>film.render();
async function setup(){
 let bytes;if(window.asset){const a=atob(window.asset);bytes=new Uint8Array(a.length);for(let i=0;i<a.length;i++)bytes[i]=a.charCodeAt(i);window.asset=null}
 else bytes=new Uint8Array(await (await fetch('model.glb')).arrayBuffer());
 let gltf=await new GLTFLoader().parseAsync(bytes.buffer,'');
 model=gltf.scene;extractRooms(model,scene);grove(model);
 model.traverse(obj=>{
 if(!obj.isMesh)return;
 let old=obj.material,mat=new T.MeshBasicMaterial({map:old.map,vertexColors:true,side:T.DoubleSide,alphaTest:old.alphaTest});mat.name=old.name;
 if(mat.name==='shade'){mat.transparent=true;mat.depthWrite=false;mat.alphaTest=0;mat.opacity=.72}
 if(mat.map){mat.map.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy());mat.map.colorSpace=T.SRGBColorSpace}
 if(mat.name==='arbor'){mat.alphaToCoverage=true;mat.alphaTest=.335}
 breathe(obj,mat,flow);obj.material=mat;if(mat.name==='water')film.water.attach(obj);old.dispose()
 });
 scene.add(model);
 await install({renderer,scene,camera,controls,film,keys,model,flow})
}
setup().catch(e=>{console.error(e);document.querySelector('#splash p').textContent='模型未能载入 · '+e.message});
