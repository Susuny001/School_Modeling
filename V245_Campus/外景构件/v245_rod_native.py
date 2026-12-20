"""Add the source-confirmed science annex roof rod and its seat only."""
from pathlib import Path
import hashlib,json,struct
import bpy
ASSET='科学楼穹顶旁附房屋面细杆与方座_原位.blend'
COL='安装 · V245 科学楼穹顶旁附房屋面细杆与方座'
STATE='v245_science_dome_annex_rod_base'
SOURCE={'科学楼 · 穹顶旁薄缘暖炭灰平顶': {'shape': 'ab0a093c31848027ad33945fbf70543c272e0aed2ba405859f364fd4851a4a3c',
                      'mat': ['offwhite', 'V210 · 球罩旁附房暖炭灰顶'],
                      'verts': 8,
                      'poly': 12,
                      'finishes': [{'name': 'offwhite',
                                    'rgba': [0.6514056324958801,
                                             0.6583748459815979,
                                             0.5906188488006592,
                                             1.0],
                                    'roughness': 0.4000000059604645,
                                    'metallic': 0.0,
                                    'pbr': {'Base Color': [0.6514056324958801,
                                                           0.6583748459815979,
                                                           0.5906188488006592,
                                                           1.0],
                                            'Roughness': 0.7400000095367432,
                                            'Metallic': 0.0,
                                            'Alpha': 1.0,
                                            'Transmission Weight': 0.0}},
                                   {'name': 'V210 · 球罩旁附房暖炭灰顶',
                                    'rgba': [0.06800000369548798,
                                             0.0560000017285347,
                                             0.05900000035762787,
                                             1.0],
                                    'roughness': 0.8600000143051147,
                                    'metallic': 0.0,
                                    'pbr': {'Base Color': [0.06800000369548798,
                                                           0.0560000017285347,
                                                           0.05900000035762787,
                                                           1.0],
                                            'Roughness': 0.8600000143051147,
                                            'Metallic': 0.0,
                                            'Alpha': 1.0,
                                            'Transmission Weight': 0.0}}]}}
PARTS={'V245 · 附房外露细直杆': 'a7302f32fdd78a76a4b717b5644f2087259a67e917206e060c018b3a12898d94',
 'V245 · 附房外露浅方座': '0f5819cff80d1ceb4471bd9dba7ee209c376f5ea4d405ceaa7c9c4875cb757a7'}
FILE_SHA='08c24135d0523a71c7e45f6c8fe6741d459a6570e39832a65e6c934bd3199727'
PALETTE={'V245 · 细直杆中性灰': {'rgba': [0.13563334, 0.14995979, 0.13843161, 1],
                   'roughness': 0.74,
                   'metallic': 0},
 'V245 · 细直杆浅方座': {'rgba': [0.65140563, 0.65837485, 0.59061885, 1],
                   'roughness': 0.74,
                   'metallic': 0}}

def shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()

def source_unchanged(scene):
 def finish(m,expected):
  q=m.node_tree.nodes.get('Principled BSDF')if m.use_nodes and m.node_tree else None
  return (list(m.diffuse_color)==expected['rgba'] and m.roughness==expected['roughness'] and m.metallic==expected['metallic'] and
     ((q is None and expected['pbr'] is None) or (q and expected['pbr'] and all(not q.inputs[k].is_linked and
       (list(q.inputs[k].default_value)if k=='Base Color'else q.inputs[k].default_value)==v for k,v in expected['pbr'].items()))))
 return all((o:=scene.objects.get(n)) is not None and o.type=='MESH' and not o.hide_render and not o.hide_viewport and
            len(o.data.vertices)==m['verts'] and len(o.data.polygons)==m['poly'] and shape(o)==m['shape'] and [q.name for q in o.data.materials]==m['mat'] and
            all(finish(q,p)for q,p in zip(o.data.materials,m['finishes'],strict=True)) for n,m in SOURCE.items())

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

def add_v245_dome_annex_rod_base(scene,asset_dir=None):
 p=Path(asset_dir or Path(__file__).resolve().parent)/ASSET
 bpy.context.view_layer.update()
 if scene.get(STATE) or bpy.data.collections.get(COL) or any(bpy.data.objects.get(n) for n in PARTS) or any(bpy.data.materials.get(n)for n in PALETTE):return False
 if any(o.name.split('.')[0] in {'附房屋顶_立杆外套和细圆杆','附房屋顶_浅灰实体方座'}for o in scene.objects):return False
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

def restore_v245_dome_annex_rod_base(scene,asset_dir=None):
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
