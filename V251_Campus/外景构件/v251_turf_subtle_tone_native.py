"""Recolor the 18 verified V216 top surfaces while leaving all original geometry intact."""
from pathlib import Path
import hashlib,json,re,struct,math,bpy
ROOT=Path(__file__).resolve().parent
ASSET='主足球场草带降亮饰材_原位.blend'
STATE='v251_turf_subtle_tone'
SPEC={'objects': {'GroundSurface_000697__696d4266': {'geometry': 'b3d8533766f3b77e2ed531643cc90fba31b41869798cf171f0c51307945a0330', 'prior_seals': ['239b64723a7f57f463aabb3e324a64e91e30acb24340d91c679aadc21ba1f439', '254f750f15f6376c97f412ebe142b3137620ef834904ccf9c1b76133e8ac633d'], 'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [10, 11, 12, 13, 14, 15], 'target': 'V251 · 主场低亮草带 · 原底场'}, 'GroundSurface_000698__3c4c86df': {'geometry': '4a60c503af97066de26de798ccea6e8dadd1442232675512f66a5658967b6ae9', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}, 'GroundSurface_000699__7de5f178': {'geometry': '6ee54f653c6d6864f7ebf8b61c006c8f9b00814453e2d86a02727b43c910faeb', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}, 'GroundSurface_000700__325afc9a': {'geometry': '6a339c20a90adb8527ad290db46af0cebaf9d2ff9494dbf5b72c821e1b2bddfb', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}, 'GroundSurface_000701__c8050911': {'geometry': 'bb4d9d4d14f8afce4d4989df655f61f203ca6f566111df344b43b04f226c6d6d', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}, 'GroundSurface_000702__36da7d3e': {'geometry': 'c1850c1bcdc9233ee9dd4650bfde98e8ad128cb6342360c4a448604c325bce9c', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}, 'GroundSurface_000703__3e231dea': {'geometry': '968d4cae84b4608afb3614d6f1a5f1a08a36f87a83f0a161ca48faf08bfcc937', 'prior_seals': ['c7f1b3876cd883f9c03b464e8d4607da9bb6dfdbdcb8972e8c6835049da4e872', '7291bdf9ab0f8ba808810d8a55712f8149a5759ae60c1ccea4adbb18a1bec5cc'], 'indices': [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [2, 3], 'target': 'V251 · 主场低亮草带 · 原叠色层'}}, 'materials': {'V251 · 主场低亮草带 · 原底场': '81cf3a2f8d99e4fe0ba19701f3a70fbbcae45764bf4ac521d18003739d5be040', 'V251 · 主场低亮草带 · 原叠色层': 'd0e359677cc7169a430c5f22f7556adc2e23dbe072e530f3b136fb2f936d21fa'}}
def rounded(x):
 if isinstance(x,(str,int,bool)):return x
 if isinstance(x,float):return round(x,6)
 return tuple(rounded(a)for a in x)
def digest(x):
 return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def geometry(o):
 m=o.data
 h=hashlib.sha256()
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 for v in m.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for p in m.polygons:h.update(struct.pack('<'+'I'*(len(p.vertices)+1),len(p.vertices),*p.vertices))
 return h.hexdigest()
def values(socket):
 if not hasattr(socket,'default_value'):return None
 try:return rounded(socket.default_value)
 except (TypeError,ValueError):raise ValueError('Unsupported material sockets')
def mat_seal(a):
 names=(a.name.rsplit('.',1)[0] if re.search(r'\.\d{3}$',a.name) else a.name)
 n=a.node_tree if a.use_nodes else None
 h=()
 if n:
  h=([ (x.name,x.bl_idname,getattr(x,'operation',None),getattr(x,'blend_type',None),getattr(x,'use_clamp',None),[(s.identifier,values(s))for s in x.inputs]) for x in n.nodes ],
     sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier)for l in n.links))
 return digest([names,rounded(a.diffuse_color),rounded(a.roughness),rounded(a.metallic),h])
def slot_ids(o):
 return [p.material_index for p in o.data.polygons]
def visible(scene,o):
 return not o.hide_render and not o.hide_viewport and any(o.name in l.objects and o.visible_get(view_layer=l) for l in scene.view_layers)
def check(scene,installed):
 if scene.get(STATE,0)!=(1 if installed else 0):raise ValueError('Unexpected installation state')
 bpy.context.view_layer.update()
 jobs=[]
 for name,spec in SPEC['objects'].items():
  o=scene.objects.get(name)
  if not o or o.type!='MESH' or o.data.users!=1 or not visible(scene,o) or geometry(o)!=spec['geometry']:
   raise ValueError('Unexpected source geometry or visibility: '+name)
  mats=o.data.materials
  slot=[*spec['prior_seals']]
  ids=spec['indices'][:]
  target=spec['target']
  if installed:
   slot.append(SPEC['materials'][target])
   for i in spec['polygons']:ids[i]=len(slot)-1
   if mats[-1].name!=target:raise ValueError('Unexpected new color slot: '+name)
  if len(mats)!=len(slot) or [mat_seal(a) for a in mats]!=slot or slot_ids(o)!=ids or any(s.link!='DATA' for s in o.material_slots):
   raise ValueError('Unexpected material or face state: '+name)
  jobs.append((o,spec))
 return jobs
def add_v251_turf_subtle_tone(scene,asset_dir=None):
 try:
  jobs=check(scene,False)
  names=tuple(SPEC['materials'])
  if set(bpy.data.materials.keys()).intersection(names):return False
 except Exception:return False
 saved=[];staged={}
 try:
  with bpy.data.libraries.load(str(Path(asset_dir or ROOT)/ASSET),link=False)as(a,b):
   if not set(names)<=set(a.materials):raise ValueError('Incomplete material library')
   b.materials=list(names)
  staged=dict(zip(names,b.materials,strict=True))
  for m in staged.values():
   if m:m.use_fake_user=False
  if any(not a or a.name!=n or mat_seal(a)!=SPEC['materials'][n] for n,a in staged.items()):
   raise ValueError('Material options are not the approved surfaces')
  for o,s in jobs:
   n=len(o.data.materials);o.data.materials.append(staged[s['target']]);saved.append((o,s))
   for i in s['polygons']:o.data.polygons[i].material_index=n
  scene[STATE]=1
  check(scene,True)
  return True
 except Exception:
  if STATE in scene:del scene[STATE]
  for o,s in reversed(saved):
   o.data.materials.pop(index=len(o.data.materials)-1)
   for i,v in enumerate(s['indices']):o.data.polygons[i].material_index=v
  for a in staged.values():
   if a and not a.users:bpy.data.materials.remove(a)
  return False
def restore_v251_turf_subtle_tone(scene,asset_dir=None):
 try:jobs=check(scene,True)
 except Exception:return False
 saved=[]
 try:
  for o,s in jobs:
   m=o.data.materials[-1]
   o.data.materials.pop(index=len(o.data.materials)-1);saved.append((o,s,m))
   for i,v in enumerate(s['indices']):o.data.polygons[i].material_index=v
  del scene[STATE]
  check(scene,False)
 except Exception:
  scene[STATE]=1
  for o,s,m in saved:
   n=len(o.data.materials);o.data.materials.append(m)
   for i,v in enumerate(s['indices']):o.data.polygons[i].material_index=n if i in s['polygons'] else v
  return False
 for m in {m for o,s,m in saved}:
  if not m.users:bpy.data.materials.remove(m)
 return True
