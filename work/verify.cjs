const v=require("gltf-validator"),fs=require('fs');let buf=fs.readFileSync('慈中漫游/慈溪中学.glb');
v.validateBytes(new Uint8Array(buf),{maxIssues:100}).then(s=>{fs.writeFileSync("work/validation.json",JSON.stringify(s,null,2));console.log(s.issues.numErrors,s.issues.numWarnings,s.issues.messages.slice(0,3),s.info.totalTriangleCount)})
