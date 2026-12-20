"""Change the material of five exact original running-lane lines, and nothing else."""
from pathlib import Path
import hashlib,json,re,struct,math,bpy
ROOT=Path(__file__).resolve().parent
ASSET='红跑道淡分道线饰材_原位.blend'
STATE='v252_track_faded_lane_paint'
TITLE='V252 · 红跑道 · 淡暖分道漆'
SPEC={'objects': {'GroundSurface_000692__12e294ed': 'eb0612dacb2cd313c902a2c96158f0b8ddd712a2f20282be00683d3a0c8b5e39', 'GroundSurface_000693__fd7d7497': '6a8a7a7c457844ed9dc86ea21bbd08c480c2ea42e78c8ccd1cd54b9ed6ab666f', 'GroundSurface_000694__f7bd17c2': 'e0ec13be4156df99f94d309b38d6d1022c7b5527403cf305313c116649758a10', 'GroundSurface_000695__fcbae205': 'af36b8d525295be5807411e145e6a65fef5be240f8a7f051a2023aaad5899a75', 'GroundSurface_000696__36121dd6': 'bfea852716cb536625c80786f599829f1cfaf843ff2f2169d2bdb94faf4370dd'}, 'polygonsPerObject': 2456, 'originalMat': 'd2191783e4af5b832f9752077beca785b48da7748fc657d71d6df6791a29a147', 'revisedMat': 'b1a4ae06ad818390a2489c89b7cea746ffbfcb00f65ebce7e4cc87d526e7da40'}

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

def values(s):
 return rounded(s.default_value) if hasattr(s,'default_value') else None

def material(a):
 if not a or not a.use_nodes:return None
 q=a.node_tree
 n=[(x.name,x.bl_idname,[(s.identifier,values(s))for s in x.inputs])for x in q.nodes]
 l=sorted((p.from_node.name,p.from_socket.identifier,p.to_node.name,p.to_socket.identifier)for p in q.links)
 return digest([a.name,rounded(a.diffuse_color),rounded(a.roughness),rounded(a.metallic),n,l])

def check(scene,installed):
 if scene.get(STATE,0)!=int(installed):raise ValueError('Unexpected running-line paint state')
 bpy.context.view_layer.update(); out=[]
 for name,ident in SPEC['objects'].items():
  o=scene.objects.get(name)
  if o is None or o.type!='MESH' or o.hide_viewport or o.hide_render or o.data.users!=1:
   raise ValueError('Running-line source object unavailable')
  if not any(o.name in l.objects and o.visible_get(view_layer=l)for l in scene.view_layers):
   raise ValueError('Original running line not visible')
  m=o.data
  if len(m.polygons)!=SPEC['polygonsPerObject'] or geometry(o)!=ident:raise ValueError('Changed running-line mesh')
  if len(m.materials)!=1+int(installed) or any(s.link!='DATA'for s in o.material_slots) or material(m.materials[0])!=SPEC['originalMat']:
   raise ValueError('Running-line original material already modified')
  if installed and material(m.materials[1])!=SPEC['revisedMat']:raise ValueError('Revised running paint has been edited')
  if any(p.material_index!=int(installed)for p in m.polygons):raise ValueError('Running-line face assignments changed')
  out.append(o)
 return out

def add_v252_track_faded_lane_paint(scene,asset_dir=None):
 m=None;done=[]
 try:
  job=check(scene,False)
  if bpy.data.materials.get(TITLE):return False
  with bpy.data.libraries.load(str(Path(asset_dir or ROOT)/ASSET),link=False)as(a,b):
   if TITLE not in a.materials:raise ValueError('Track color snapshot incomplete')
   b.materials=[TITLE]
  m,=b.materials
  if material(m)!=SPEC['revisedMat']:raise ValueError('Track color snapshot no longer matches')
  m.use_fake_user=False
  for o in job:
   o.data.materials.append(m);done.append(o)
   for p in o.data.polygons:p.material_index=1
  scene[STATE]=1
  check(scene,True)
  return True
 except Exception:
  if STATE in scene and done:del scene[STATE]
  for o in reversed(done):
   for p in o.data.polygons:p.material_index=0
   o.data.materials.pop(index=1)
  if m and not m.users:bpy.data.materials.remove(m)
  return False

def restore_v252_track_faded_lane_paint(scene,asset_dir=None):
 try:job=check(scene,True)
 except (RuntimeError,ValueError):return False
 done=[];m=job[0].data.materials[1]
 try:
  for o in job:
   o.data.materials.pop(index=1);done.append(o)
   for p in o.data.polygons:p.material_index=0
  del scene[STATE]
  check(scene,False)
 except Exception:
  scene[STATE]=1
  for o in reversed(done):
   o.data.materials.append(m)
   for p in o.data.polygons:p.material_index=1
  return False
 if not m.users:bpy.data.materials.remove(m)
 return True
