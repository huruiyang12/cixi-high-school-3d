import * as T from 'three';
// Shared glTF meshes, divided by neighbourhood for the small viewing distances along paths.
export function grove(root){
 for(const n of root.children.slice()){
  if(!/^(Canopy|Traffic|Plants|Turf|Rush|Pad|Lotus|Petal)/.test(n.name)||!n.children.length)continue;
  const t=n.children[0],batch=new Map(),vehicles=n.name.startsWith('Traffic');
  for(const a of n.children){
   const X=a.position.x,Z=a.position.z;
   const zone=vehicles?0:n.name.startsWith('Canopy')?((X<-156||X>195)?Math.floor(X/205)*100+Math.floor(Z/221):Math.floor((X+172)/130)*100+Math.floor((Z+300)/130)):Math.floor((X+173)/110)*100+Math.floor((Z+305)/110);
   if(!batch.has(zone))batch.set(zone,[]);
   batch.get(zone).push(a);
  }
  for(const [i,items] of batch){
   const o=new T.InstancedMesh(t.geometry,t.material,items.length);
   o.name=n.name+'_'+i;
   items.forEach((a,i)=>{a.updateMatrix();o.setMatrixAt(i,a.matrix)});
   o.instanceMatrix.needsUpdate=true;o.computeBoundingSphere();
   o.boundingSphere.radius+=.8;
   if(vehicles)o.frustumCulled=false;
   root.add(o);
  }
  root.remove(n)
 }
}
