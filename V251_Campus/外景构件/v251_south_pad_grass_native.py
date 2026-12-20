"""V251 variation on signed existing grass faces, no imported meshes."""
from pathlib import Path
import hashlib,json,re,struct,math,bpy
ROOT=Path(__file__).resolve().parent
ASSET='西南南组球台间草面_原位.blend'
STATE='v251_south_pad_grass'
SPEC={'objects': {'GroundSurface_000254__96f0572f': {'geometry': '4e4d47af6833a88ca3b0f3ce20f4b42391f90298eb24db51c7b10affc94978f4', 'prior_seals': ['1992294f941ae9fd64deb64d2dd1fd94128e8801eca5b70ed4c99f2223e66edf', 'f5d90b6f4172b5449e6d549d9e1f160cb1add9bd2f1198b73226222f4a872ac5'], 'indices': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'polygons': [4, 5], 'target': 'V251 · 南组两旧坪间草面叶层'}}, 'materials': {'V251 · 南组两旧坪间草面叶层': '36cfb395887ee7e68bc5d828f62fa7a4aa3e75e341eeac39a4151a099ec7771b'}}
IMAGE="V251 · 夹坪原草轻绿叶层（程序图）"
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
  h=([ (x.name,x.bl_idname,getattr(x,'operation',None),getattr(x,'blend_type',None),getattr(x,'use_clamp',None),[(s.identifier,values(s))for s in x.inputs],(x.image.name,tuple(x.image.size),x.image.colorspace_settings.name,hashlib.sha256(x.image.packed_file.data).hexdigest(),x.interpolation,x.extension) if x.type=='TEX_IMAGE' else None) for x in n.nodes ],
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
   if mats[-1].users!=1 or not (im:=bpy.data.images.get(IMAGE)) or im.users!=1:raise ValueError('新饰材或图已被别处引用')
  if len(mats)!=len(slot) or [mat_seal(a) for a in mats]!=slot or slot_ids(o)!=ids or any(s.link!='DATA' for s in o.material_slots):
   raise ValueError('Unexpected material or face state: '+name)
  jobs.append((o,spec))
 return jobs
def add_v251_south_pad_grass(scene,asset_dir=None):
 try:
  jobs=check(scene,False)
  names=tuple(SPEC['materials'])
  if set(bpy.data.materials.keys()).intersection(names) or bpy.data.images.get(IMAGE):return False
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
  im=bpy.data.images.get(IMAGE)
  if im and not im.users:bpy.data.images.remove(im)
  return False
def restore_v251_south_pad_grass(scene,asset_dir=None):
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
 im=bpy.data.images.get(IMAGE)
 if im and not im.users:bpy.data.images.remove(im)
 return True
