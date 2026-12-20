"""F2 exterior roof piece. Existing roof, trim and finish stay untouched."""
from pathlib import Path
import hashlib,json,struct
import bpy
ASSET='F2主屋面露明直细件_原位.blend'
COL='安装 · V243 F2 主屋面露明直细件'
STATE='v243_f2_visible_straight_roof_piece'
SOURCE={'F2_main_flat_waterproofing': {'shape': 'aad131c69e1777fbf5c32de20495b5d7d51f4f5f316adc68a612fbb02a79a2e3',
                                'mat': ['V177_dorm_roof'],
                                'verts': 68,
                                'poly': 132}}
PARTS={'V243 · F2 主屋面直段': 'c3279018f5a9109fca86c3791e2fbe341315e0caeda770d95dbd62293c87839a',
 'V243 · F2 原面短脚 1': '0375e50d7abbcde5b0e082d895af332bb5fc704a5f30c1d39ea11342bf944e1e',
 'V243 · F2 近轴短折 1': 'df46cf6376591a5f664487ba3541b06b1bcdc2418a1086b12e39cfe246daf254',
 'V243 · F2 原面短脚 2': 'e690d72d06691c25d294cb522b1bf06b93412eabbf4afebd68b81c1066d6d7ed',
 'V243 · F2 近轴短折 2': 'bfef2c1a08800c04f8ab2d112501f953af274c58637d0fd7ad7a8199b7733cd7',
 'V243 · F2 原面短脚 3': 'b459d54c6b8e2dff5c7cd35ca07a3f6b5050e343fe930523df7559c17f7b635f',
 'V243 · F2 近轴短折 3': '4d392c59457147e8fa0207527abcd0a1b12527330a79a213ca61b007de888977'}
FILE_SHA='de73f5b26e328fce6a304748cf471c19d364349aad87275235bc9181fddcbc06'
PALETTE={'V243 · F2 浅灰不透明细构件': {'rgba': [0.36, 0.376, 0.37, 1],
                        'roughness': 0.8,
                        'metallic': 0}}

def shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()

def source_unchanged(scene):
 return all((o:=scene.objects.get(n)) is not None and o.type=='MESH' and not o.hide_render and not o.hide_viewport and
            len(o.data.vertices)==m['verts'] and len(o.data.polygons)==m['poly'] and shape(o)==m['shape'] and [q.name for q in o.data.materials]==m['mat'] for n,m in SOURCE.items())

def contents(C):
 if C is None or C.children or set(C.objects.keys())!=set(PARTS):return False
 for q in C.objects:
  if (q.type!='MESH' or q.parent or q.modifiers or q.constraints or q.hide_viewport or q.hide_render or q.hide_get() or
      len(q.users_collection)!=1 or not q.matrix_basis.is_identity or not q.matrix_world.is_identity or len(q.data.materials)!=1 or shape(q)!=PARTS[q.name]):return False
  m=q.data.materials[0];g=PALETTE.get(m.name)if m else None
  p=m.node_tree.nodes.get('Principled BSDF')if m and m.use_nodes and m.node_tree else None
  if not g or not p:return False
  vals=lambda v,s:all(abs(a-b)<1e-6 for a,b in zip(v,s,strict=True))
  if not vals(m.diffuse_color,g['rgba'])or not vals(p.inputs['Base Color'].default_value,g['rgba']):return False
  if abs(m.roughness-g['roughness'])>1e-6 or abs(p.inputs['Roughness'].default_value-g['roughness'])>1e-6 or p.inputs['Metallic'].default_value!=g['metallic'] or p.inputs['Alpha'].default_value!=1:return False
 return True

def material_stamp(C):
 data=[]
 def value(s):
  v=getattr(s,'default_value',None)
  if isinstance(v,(float,int,str,bool))or v is None:return v
  try:return tuple(v)
  except TypeError:return None
 for m in sorted({o.data.materials[0]for o in C.objects},key=lambda x:x.name):
  nodes=sorted(m.node_tree.nodes,key=lambda x:x.name)
  data.append([m.name,tuple(m.diffuse_color),m.roughness,m.metallic,
   [(n.name,n.bl_idname,[(a.identifier,value(a))for a in n.inputs])for n in nodes],
   sorted((k.from_node.name,k.from_socket.identifier,k.to_node.name,k.to_socket.identifier)for k in m.node_tree.links)])
 return hashlib.sha256(json.dumps(data,separators=(',',':')).encode()).hexdigest()

def add_v243_f2_roof_piece(scene,asset_dir=None):
 p=Path(asset_dir or Path(__file__).resolve().parent)/ASSET
 bpy.context.view_layer.update()
 if scene.get(STATE) or bpy.data.collections.get(COL) or any(bpy.data.objects.get(n) for n in PARTS) or any(bpy.data.materials.get(n)for n in PALETTE):return False
 if not source_unchanged(scene) or not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=FILE_SHA:return False
 before={k:set(getattr(bpy.data,k))for k in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(p),link=False)as (a,b):
   if COL not in a.collections:raise ValueError('缺原位屋面小件')
   b.collections=[COL]
  C=b.collections[0]
  scene.collection.children.link(C);bpy.context.view_layer.update()
  if not contents(C):raise ValueError('原位小件材料或网格不符')
  scene[STATE]=material_stamp(C);return True
 except Exception:
  if STATE in scene:del scene[STATE]
  for k,x in before.items():
   ds=getattr(bpy.data,k)
   for b in set(ds)-x:ds.remove(b,do_unlink=True)
  return False

def restore_v243_f2_roof_piece(scene,asset_dir=None):
 C=bpy.data.collections.get(COL);bpy.context.view_layer.update()
 if not C or COL not in scene.collection.children or not contents(C)or scene.get(STATE)!=material_stamp(C):return False
 mats={o.data.materials[0]for o in C.objects}
 for o in list(C.objects):
  m=o.data;bpy.data.objects.remove(o,do_unlink=True)
  if not m.users:bpy.data.meshes.remove(m)
 bpy.data.collections.remove(C)
 for m in mats:
  if not m.users:bpy.data.materials.remove(m)
 del scene[STATE];return True
