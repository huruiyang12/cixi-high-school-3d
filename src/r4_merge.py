"""Combine the edited GLBs without flattening room geometry or furniture instances."""
import json, struct, math
from pathlib import Path
work=Path('work/r4')
out=Path('慈中漫游')
def read(p):
 blob=p.read_bytes()
 assert blob[:4]==b'glTF'
 n=struct.unpack_from('<I',blob,12)[0]
 return json.loads(blob[20:20+n]),bytearray(blob[n+28:])
doc,data=read(work/'exterior.glb')
stats=json.loads((work/'exterior.json').read_text())
for key,title,xyz in [('hall','艺术馆',[-84,0,60.65]),('class','普通教室',[112,4.5,20]),('math','数学学科教室',[112,4.5,-23.8]),('gallery','教学楼走廊',[112,4.5,-69.0])]:
 m,b=read(out/('建模资料/室内/'+title+'.glb'))
 off={k:len(doc[k]) for k in ('nodes','accessors','meshes','bufferViews','materials','textures','images')}
 for view in m['bufferViews']: view['byteOffset']+=len(data)
 for a in m['accessors']+m['images']: a['bufferView']+=off['bufferViews']
 for a in m['textures']:a['source']+=off['images']
 for a in m['materials']:
  p=a['pbrMetallicRoughness']
  if 'baseColorTexture' in p:p['baseColorTexture']['index']+=off['textures']
 for me in m['meshes']:
  for p in me['primitives']:
   p['indices']+=off['accessors'];p['material']+=off['materials']
   for k in p['attributes']:p['attributes'][k]+=off['accessors']
 for n in m['nodes']:
  if 'children' in n:n['children']=[i+off['nodes'] for i in n['children']]
  if 'mesh' in n:n['mesh']+=off['meshes']
 for k in off:doc[k].extend(m[k])
 doc['scenes'][0]['nodes'].append(len(doc['nodes']))
 doc['nodes'].append(dict(name='Indoor_'+key,children=[i+off['nodes'] for i in m['scenes'][0]['nodes']],translation=xyz,rotation=[0.,math.sqrt(.5),0.,math.sqrt(.5)],extras={'title':title,'basis':'photo interpretation, approximate location'}))
 data.extend(b)
 s=json.loads((work/(key+'.json')).read_text())
 for k in ('meshes','materials','prototype_triangles','scene_triangles'):stats[k]+=s[k]
 for k,n in s['counts'].items():stats['counts'][k]=stats['counts'].get(k,0)+n
doc['buffers'][0]['byteLength']=len(data)
js=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
path=out/'慈溪中学.glb'
with path.with_suffix('.part').open('wb') as f:
 f.write(struct.pack('<4s4I',b'glTF',2,len(js)+len(data)+28,len(js),0x4e4f534a));f.write(js);f.write(struct.pack('<II',len(data),0x004e4942));f.write(data)
path.with_suffix('.part').replace(path)
Path('work/r2/geometry.json').write_text(json.dumps(stats,indent=2))
print(path,path.stat().st_size,stats['scene_triangles'])
