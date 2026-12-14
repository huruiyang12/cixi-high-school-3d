const fs=require('fs'),crypto=require('crypto'),v=require('gltf-validator');
async function main(){
 const root='慈中漫游/',base=root+'建模资料/室内/',summary={};
 for(const path of [root+'慈溪中学.glb',...fs.readdirSync(base).filter(n=>n.endsWith('.glb')).map(n=>base+n)]){
  const data=fs.readFileSync(path);
  const s=await v.validateBytes(new Uint8Array(data),{maxIssues:0});
  const m=summary[path.slice(root.length)]={sha256:crypto.createHash('sha256').update(data).digest('hex'),bytes:data.length,errors:s.issues.numErrors,warnings:s.issues.numWarnings,meshTriangles:s.info.totalTriangleCount};
  console.log(path,m.errors,m.warnings,m.meshTriangles);
  if(m.errors||m.warnings)throw Error('glTF issues '+path)
 }
 fs.writeFileSync(root+'建模资料/模型文件校验.json',JSON.stringify(summary,null,2))
}
main().catch(e=>{console.error(e);process.exitCode=1});
