"""Reversible localized repaint on the original southern complete basketball court."""
from pathlib import Path
import hashlib,json,re,struct,bpy
ROOT=Path(__file__).resolve().parent
ASSET='南排西一全场白线_原位.blend'
STATE='v255_south_westmost_court_markings'
GROUP='安装 · 南排西一全场白线'
MAT='V255 · 南排西一全场线漆'
SPEC={'old': {'GroundSurface_000423__bf113ec3': {'geo': '09fb5ae48e7a93e9c40e8eb0b5a7e8ba742f2091c3e7933fd809e8c71bbfd589', 'hide': False, 'support': True}, 'GroundSurface_000438__961f32a4': {'geo': 'b597a0c2d1062c38be54ec4906be87cc2c4a8624069411735ac51508564054ed', 'hide': False, 'support': False}, 'GroundSurface_000439__41a7d5b4': {'geo': '3f667201c61b948fd7cced8ca080fab6ab1e04c06e2d46048d9dc4e748134129', 'hide': False, 'support': False}, 'GroundSurface_000440__c48e571b': {'geo': 'c8a2b6710568ecf9674b12548f1a468f83b1ebf2beaea79319922e10292f7010', 'hide': False, 'support': False}, 'GroundSurface_000441__866949a1': {'geo': '75ae61a347ee7a438eb972f4a566a13081427293e1e2e1c46a58d38acfd80f44', 'hide': False, 'support': False}, 'GroundSurface_000442__189623f8': {'geo': 'bbb8a0970c7b9b94583564caf3ddd8cca7a43b1b8d6aa43109cc7d0b49c127df', 'hide': False, 'support': False}, 'GroundSurface_000443__d6a5abf2': {'geo': '8033c4c4e4c437c7ffb2bacef17219977a2fb9131d01de95ce61275c002af998', 'hide': False, 'support': False}, 'GroundSurface_000444__3e15b398': {'geo': 'e83dff14937baf27719d2b18358d4aae990a93f7141bfd21dbe965ce80aa3b77', 'hide': True, 'support': False}, 'GroundSurface_000445__5b359cc8': {'geo': 'f3c03a307a56c6e782d4bafc63de9787b256fe96d4417dfd99622597429024c8', 'hide': True, 'support': False}, 'GroundSurface_000446__1de1ecc9': {'geo': '35665915ecdc04a356de3a5cbc82abd1554fdb267cda04f9a5b72bcf54586a09', 'hide': True, 'support': False}, 'GroundSurface_000447__7b432070': {'geo': '893b8e0990f7f461ad91f2562b98663d4ddf73ee91e457753f3c800deafc9b1d', 'hide': True, 'support': False}, 'GroundSurface_000448__3c057af2': {'geo': '9c9503ce09271ac65b9c5e011240158905d9463aa62cd318fd888a7806fc46d9', 'hide': True, 'support': False}, 'GroundSurface_000449__8a83a02a': {'geo': 'f9a25f1e000fdae9a0cba50bdd4859fd08e79559a7f6536357ba8f10f5ceb444', 'hide': True, 'support': False}, 'GroundSurface_000450__29560f56': {'geo': '30c1e0dc3a1115fed4979a95816178e93adae46bf3fa5411efe627fa12c11428', 'hide': True, 'support': False}, 'GroundSurface_000451__25358bd3': {'geo': 'e9f0dac68ce7af41310bed7ffe87e7f433763f04c5212ff33398cd0431d57360', 'hide': True, 'support': False}}, 'new': {'V255 · 西端外弧与两条直尾': ('8711d47d4e00481ae8a57ab33725d95e963d13f8819d34f28732733ce94006ec', 244), 'V255 · 西端罚球区三边接原底线': ('756f12198d70ee5db13f96ed400efbaa950609222fd25f769c5b00a84ddf3720', 6), 'V255 · 西端罚球半弧': ('84e9317052a71c31d2ff259d8b400d595ebd6ab9de8ad31a8c50d318074811fc', 132), 'V255 · 西端篮下短半弧': ('a8079378e8b5ed0b7cd7965182cc9df331882141d8e6f4ce79c0263f55b1df2d', 120), 'V255 · 东端外弧与两条直尾': ('55c58c92e8bb3cfc0a8275e94c089f8db53da5af2ee32021cafb8569dd729c87', 244), 'V255 · 东端罚球区三边接原底线': ('1783a4984798e6cadfd397cdb76851129b2cba280b4f987d7fc1f122b8e0cd5a', 6), 'V255 · 东端罚球半弧': ('7cacf5fca356f339477056e167ddf832a3a606c7f0aceaad0804a87ba95bb9e6', 132), 'V255 · 东端篮下短半弧': ('060e789fe7435edeefc529fb59dff4bd6970fb85c5ec772a4d3e01cd71a51cce', 120), 'V255 · 东端罚球区南侧四处短标': ('698f5b3cfbe8d308cc9535298d06bd749fd0e1e6e78576f630cfb42a1ea04872', 8), 'V255 · 东端罚球区北侧四处短标': ('fe67589377cc9c79c7c30a9c7591d71f68054ec2f9a9038ff2c06f4556ee9f7f', 8)}, 'priorMat': 'd2191783e4af5b832f9752077beca785b48da7748fc657d71d6df6791a29a147', 'newMat': '0c7b1eac695ebfa7ae46f299aaae86e33a4c5562699411b6e362865c12f36960'}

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

def add_v255_south_westmost_court_markings(scene,asset_dir=None):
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

def restore_v255_south_westmost_court_markings(scene,asset_dir=None):
 try:
  oo=check(scene,True);g=scene.collection.children.get(GROUP)
  if not ready(g) or any(x.users_collection!=(g,)for x in g.objects):return False
 except (RuntimeError,ValueError):return False
 for o in oo:o.hide_viewport=False;o.hide_render=False
 clear(g);del scene[STATE]
 return bool(check(scene,False))
