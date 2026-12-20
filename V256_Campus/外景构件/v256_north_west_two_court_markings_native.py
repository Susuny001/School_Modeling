"""Reversible localized repaint on the original the track-side second western full basketball court."""
from pathlib import Path
import hashlib,json,re,struct,bpy
ROOT=Path(__file__).resolve().parent
ASSET='北排西二全场白线_原位.blend'
STATE='v256_north_west_two_court_markings'
GROUP='安装 · 北排西二全场白线'
MAT='V256 · 北排西二全场线漆'
SPEC={'old': {'GroundSurface_000423__bf113ec3': {'geo': '09fb5ae48e7a93e9c40e8eb0b5a7e8ba742f2091c3e7933fd809e8c71bbfd589', 'hide': False, 'support': True}, 'GroundSurface_000481__f1af0edd': {'geo': '275de72b5f165e5b6142f9be54b236022e68399ac1a2928477c929180315d392', 'hide': False, 'support': False}, 'GroundSurface_000482__6242f4bd': {'geo': '1ba35edac62b64f3b566b49633912a0866f9b0a2409a5f483947c832a6d28869', 'hide': False, 'support': False}, 'GroundSurface_000483__26bf4d6b': {'geo': 'ab34b36fbf2c58d7038984cd2c03d57b15deb7e5e6af555ebe88347575632ae4', 'hide': False, 'support': False}, 'GroundSurface_000484__ed9a3d71': {'geo': '8182fc2732a5afa10e0a9af9d603ecf4f34efacb4066266ec5e03d740d91d9ca', 'hide': False, 'support': False}, 'GroundSurface_000485__7b6aaa4c': {'geo': '6e7ba687049aa34e7b2e65b587d7ab8cadb0f0bb1f704f90d327e8b6508c2f2f', 'hide': False, 'support': False}, 'GroundSurface_000486__3bb3a4eb': {'geo': 'b8046bad139344ab67b2ab28e3bca7e21d9668523f22cf4f2399c4e809c1ec19', 'hide': False, 'support': False}, 'GroundSurface_000487__5ad2b528': {'geo': '9beb9a0aae00893fb670ecf0e72f53b508191205dae8bc680b80352c1c98d498', 'hide': True, 'support': False}, 'GroundSurface_000488__7fe0584f': {'geo': 'bdca1167d0e27a1a391c7b068783341547c6cc6246a8e329e1fb50f39bec8de3', 'hide': True, 'support': False}, 'GroundSurface_000489__fd430605': {'geo': '3700980446f869d4cc4c52c10d11ee86010e1686adde08b292ff88f59a301a6b', 'hide': True, 'support': False}, 'GroundSurface_000490__36f506ce': {'geo': 'bc66bc63d41892c665c82d0dd27f50dc05001322fa9251f48a5200b4bc2ddc50', 'hide': True, 'support': False}, 'GroundSurface_000491__c08ddab1': {'geo': '84a21e38095f35ffe69feb191f0919be8c1ee1e57949e67e3bc42446f0a48f38', 'hide': True, 'support': False}, 'GroundSurface_000492__5782aa51': {'geo': '74623f607dcb3784a3b8bb67762e2628de55ed464c23336c9c47908790e73245', 'hide': True, 'support': False}, 'GroundSurface_000493__1a75d5d8': {'geo': '19f635dfc7a43a5a737cde40a64e112c9a7316e9c9f6e8ecf71fc2202d159e95', 'hide': True, 'support': False}, 'GroundSurface_000494__c09daa2b': {'geo': '1321537c0dd72d3c9255b44ef14c8d68dd60f467b476b6bb5d391a92cdf929e5', 'hide': True, 'support': False}}, 'new': {'V256 · 西端外弧与两条直尾': ('d0a743a0f77974496caf080c0dcdec29605e10d3ceaf4f167b29121109a14e07', 244), 'V256 · 西端罚球区三边接原底线': ('ed5f13087ab2eff929a1cd22a66a1dce03dcce0e11cc10613e54e577f91620eb', 6), 'V256 · 西端罚球半弧': ('1ca97554f182f3493d57b4c2146c1d337b5ed036b6a36ed17e0340b0fcf51b46', 132), 'V256 · 西端篮下短半弧': ('c058a27d72ccdd6a073c011120e5f4b7a241b07334b42c33ba36e0f64b4694d7', 120), 'V256 · 东端外弧与两条直尾': ('1d945888d8db6a93bb23b4d5f854013d3740cc7f7c3fb49edf061d1f5ba9dbe6', 244), 'V256 · 东端罚球区三边接原底线': ('a97c55d1b2e78f42be18623167afa141636975f69be5c459b20dd3fc3b09352a', 6), 'V256 · 东端罚球半弧': ('e400121d6676a0fda011cf8782e6fc50ebba373aaed2b5c938fcde0c2845c052', 132), 'V256 · 东端篮下短半弧': ('0f81b79034307cf4be0c7a79ed564fd590c9305e8390495f83b54a6828be5728', 120)}, 'priorMat': 'd2191783e4af5b832f9752077beca785b48da7748fc657d71d6df6791a29a147', 'newMat': '5c1b02e9731bd3de5c8dd8e33bad6405f6cfaed08e5d1cfea7d7d30931e013ee'}

def matrix(o):
 if not o.parent:return o.matrix_basis.copy()
 if o.parent_type!='OBJECT':raise ValueError('Unsupported source parent')
 return matrix(o.parent) @ o.matrix_parent_inverse @ o.matrix_basis

def geometry(o):
 a=o.data;M=matrix(o);h=hashlib.sha256()
 h.update(struct.pack('<2I',len(a.vertices),len(a.polygons)))
 for v in a.vertices:h.update(struct.pack('<3f',*(M@v.co)))
 for p in a.polygons:h.update(struct.pack('<'+'I'*(len(p.vertices)+1),len(p.vertices),*p.vertices))
 return h.hexdigest()

def value(v):
 if isinstance(v,(str,int,bool)):return v
 if isinstance(v,float):return round(v,6)
 return tuple(value(x)for x in v)
def material(a):
 if not a or not a.use_nodes:return None
 t=a.node_tree
 props=lambda s:value(s.default_value)if hasattr(s,'default_value')else None
 nodes=[(n.name,n.bl_idname,[(s.identifier,props(s))for s in n.inputs])for n in t.nodes]
 links=sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier)for l in t.links)
 name=re.sub(r'\.\d{3}$','',a.name) if a.name.startswith('court_line')else a.name
 return hashlib.sha256(json.dumps((name,value(a.diffuse_color),value(a.roughness),value(a.metallic),nodes,links),separators=(',',':')).encode()).hexdigest()

def check(scene,installed):
 if scene.get(STATE,0)!=int(installed):raise ValueError('Unexpected court marking state')
 bpy.context.view_layer.update()
 targets=[]
 for name,row in SPEC['old'].items():
  o=scene.objects.get(name)
  if not o or o.type!='MESH' or o.modifiers or o.constraints or geometry(o)!=row['geo']:raise ValueError('Court source shape changed: '+name)
  if not row['support']:
   if len(o.data.materials)!=1 or material(o.data.materials[0])!=SPEC['priorMat'] or any(p.material_index!=0 for p in o.data.polygons):
    raise ValueError('Court old original paint changed: '+name)
  hide=installed and row['hide']
  if (o.hide_viewport,o.hide_render)!=(hide,hide) or (not hide and o.hide_get()):raise ValueError('Court old visibility changed: '+name)
  if row['hide']:targets.append(o)
 return targets

def ready(g):
 if not g or g.name!=GROUP or len(g.children) or set(g.objects.keys())!=set(SPEC['new']):return False
 for o in g.objects:
  shape,count=SPEC['new'][o.name]
  if o.type!='MESH' or o.parent or o.modifiers or o.constraints or len(o.data.polygons)!=count or geometry(o)!=shape or o.hide_viewport or o.hide_render or o.visible_shadow:
   return False
  if len(o.data.materials)!=1 or material(o.data.materials[0])!=SPEC['newMat'] or any(p.material_index!=0 for p in o.data.polygons):return False
 return True

def clear(g):
 if not g:return
 oo=list(g.objects); mm={o.data for o in oo if o.type=='MESH'}; mat={x for d in mm for x in d.materials if x}
 bpy.data.collections.remove(g)
 for o in oo:
  if o.users==0:bpy.data.objects.remove(o)
 for d in mm:
  if d.users==0:bpy.data.meshes.remove(d)
 for m in mat:
  if m.users==0:bpy.data.materials.remove(m)

def add_v256_north_west_two_court_markings(scene,asset_dir=None):
 g=None;done=[]
 try:
  old=check(scene,False)
  if len(old)!=8 or bpy.data.collections.get(GROUP) or bpy.data.materials.get(MAT):return False
  with bpy.data.libraries.load(str(Path(asset_dir or ROOT)/ASSET),link=False)as(a,b):
   if GROUP not in a.collections:return False
   b.collections=[GROUP]
  g,=b.collections
  if not ready(g):raise ValueError('Edited or incomplete new court paint fixture')
  scene.collection.children.link(g)
  for o in old:
   done.append(o);o.hide_viewport=True;o.hide_render=True
  scene[STATE]=1
  check(scene,True)
  return True
 except Exception:
  for o in done:o.hide_viewport=False;o.hide_render=False
  if done and STATE in scene:del scene[STATE]
  clear(g)
  return False

def restore_v256_north_west_two_court_markings(scene,asset_dir=None):
 try:
  oo=check(scene,True);g=scene.collection.children.get(GROUP)
  if not ready(g) or any(x.users_collection!=(g,)for x in g.objects):return False
 except (RuntimeError,ValueError):return False
 for o in oo:o.hide_viewport=False;o.hide_render=False
 clear(g);del scene[STATE]
 return bool(check(scene,False))
