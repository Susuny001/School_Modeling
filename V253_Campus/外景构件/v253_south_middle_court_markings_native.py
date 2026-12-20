"""Reversible localized repaint on the original southern complete basketball court."""
from pathlib import Path
import hashlib,json,re,struct,bpy
ROOT=Path(__file__).resolve().parent
ASSET='南排中央篮球全场双端弧线_原位.blend'
STATE='v253_south_middle_court_markings'
GROUP='安装 · 南排中央全场弧线'
MAT='V253 · 南排中央球场线漆'
SPEC={'old': {'GroundSurface_000423__bf113ec3': {'geo': '09fb5ae48e7a93e9c40e8eb0b5a7e8ba742f2091c3e7933fd809e8c71bbfd589', 'hide': False, 'support': True}, 'GroundSurface_000459__3c94f96d': {'geo': '840c3543cd71d8116ce115e09b483a18b9ccd02b0ff3390dcf195b3e4c7468f3', 'hide': False, 'support': False}, 'GroundSurface_000460__ca35391c': {'geo': '640c5c0228332d2b9fcc8a379ad40e3a916bd08219341a58f0430b6df4e2bd7c', 'hide': False, 'support': False}, 'GroundSurface_000463__fb845137': {'geo': 'be0d49de8f92a6171ab60bbfe927897d0d49392b824c5c6dca61a969c3b8c09c', 'hide': False, 'support': False}, 'GroundSurface_000466__072b3978': {'geo': '4e99157ebbdbfc4ca924daf4a2da1c3927d71f34103665af19365ee68d9c040d', 'hide': False, 'support': False}, 'GroundSurface_000469__a241ffa3': {'geo': 'b7a0f4da45b8bb27fb1b13dbf936a7c8c46b0ea038c6846158bdce8c44394cfb', 'hide': True, 'support': False}, 'GroundSurface_000470__08a083f4': {'geo': '7b6cd50e6059d1e394b7f33cbfcf013e6b4d136a3db9eed10896729f745dea8e', 'hide': True, 'support': False}}, 'new': {'V253 · 西端外三分弧和直尾': ('f34d3db373fa715e91cb0637d67fa773168f22070a7a9b6bb65ece76435131b4', 212), 'V253 · 西端罚球半弧': ('8edc1d1cedf78fb50f543fe6f7f4e1196e3c7ec685da97ef48a173fbb172e596', 112), 'V253 · 西端篮下短弧': ('e3edacd7ffa8dad19e3e0c2324494c305e5d505eb967852c4093ca0879530584', 104), 'V253 · 西端原罚球区南线接底线': ('4696542aa9b98e427fde8a0773fc9dbb4025913badb38b6fb48e15d6e895c88d', 2), 'V253 · 西端原罚球区北线接底线': ('379ae23a63c46a7cf985b1e934898eb9fc6e64a43ef03d540c4b6773030c4e89', 2), 'V253 · 东端外三分弧和直尾': ('99f17e97c34854da252bc7c3d65b166a42d444476e43a9c43f39f7e6a98e61d8', 212), 'V253 · 东端罚球半弧': ('eb3c12ed13d4d1d9e6301bdc37e48a649634fd5f8e4448c166e38a082d369888', 112), 'V253 · 东端篮下短弧': ('d8984e898529a6e5d4dbbf4f1d7bed58a274342f39f9f78397025d4290812383', 104), 'V253 · 东端原罚球区南线接底线': ('43674325369a65ee73a7c512da66b1b96e1c774b0305a7e9b018a2427ec82d76', 2), 'V253 · 东端原罚球区北线接底线': ('0249a650dd79560bc51d22bc8cd91644f2890ee21bb39fa40863edd489733204', 2)}, 'priorMat': 'd2191783e4af5b832f9752077beca785b48da7748fc657d71d6df6791a29a147', 'newMat': '615cacb3860fa12801df8d824ad7bb194ea3b1f71376394af493ba157a31e338'}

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
  if not o or o.type!='MESH' or geometry(o)!=row['geo']:raise ValueError('Court source shape changed: '+name)
  if not row['support']:
   if len(o.data.materials)!=1 or material(o.data.materials[0])!=SPEC['priorMat'] or any(p.material_index!=0 for p in o.data.polygons):
    raise ValueError('Court old original paint changed: '+name)
  hide=installed and row['hide']
  if (o.hide_viewport,o.hide_render)!=(hide,hide):raise ValueError('Court old visibility changed: '+name)
  if row['hide']:targets.append(o)
 return targets

def ready(g):
 if not g or g.name!=GROUP or len(g.children) or set(g.objects.keys())!=set(SPEC['new']):return False
 for o in g.objects:
  shape,count=SPEC['new'][o.name]
  if o.type!='MESH' or o.parent or len(o.data.polygons)!=count or geometry(o)!=shape or o.hide_viewport or o.hide_render or o.visible_shadow:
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

def add_v253_south_middle_court_markings(scene,asset_dir=None):
 g=None;done=[]
 try:
  old=check(scene,False)
  if len(old)!=2 or bpy.data.collections.get(GROUP) or bpy.data.materials.get(MAT):return False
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

def restore_v253_south_middle_court_markings(scene,asset_dir=None):
 try:
  oo=check(scene,True);g=scene.collection.children.get(GROUP)
  if not ready(g) or any(x.users_collection!=(g,)for x in g.objects):return False
 except (RuntimeError,ValueError):return False
 for o in oo:o.hide_viewport=False;o.hide_render=False
 clear(g);del scene[STATE]
 return bool(check(scene,False))
