"""Muted subdivisions on the previously verified opaque east canopy."""
from pathlib import Path
import hashlib,json,struct
import bpy
ASSET='科学楼东尖浅盖低对比分档暗纹_原位.blend'
COL='安装 · V244 科学楼东尖浅盖低对比分档暗纹'
STATE='v244_science_east_shallow_roof_muted_lines'
SOURCE={'V223 · 东尖翼墙旁封实浅坡盖': {'shape': 'fb93978b617b332af7a254f526cc242723d8e93ecde87d0c60bbe2d9690cab78',
                       'mat': ['V223 · 东尖暗青灰不透明盖'],
                       'finish': {'rgba': [0.2313, 0.2889, 0.2817, 1],
                                  'roughness': 0.87,
                                  'metallic': 0,
                                  'existing': False},
                       'verts': 8,
                       'poly': 12},
 'V223 · 东尖浅盖外沿低檐': {'shape': '4bc80f77f00a8178e2791a272e060cad2957cbba411093a535950cb00818dfcd',
                     'mat': ['V223 · 东尖浅灰檐'],
                     'finish': {'rgba': [0.654, 0.66, 0.619, 1],
                                'roughness': 0.87,
                                'metallic': 0,
                                'existing': False},
                     'verts': 8,
                     'poly': 12}}
PARTS={'V244 · 横分档暗纹1': 'b1d170cd677a0d925c3165001626f5565aee7c98000df58b4bdbeb2d9afd8ea5',
 'V244 · 横分档暗纹2': 'b7631d6d0c019b523aa488f571ac379eef6e7fbd7aa69529a5080985a0ebcde3',
 'V244 · 顺坡分档暗纹1.1': '306fd09664dcd901a3679802182137910e532f2867e00343a5730e22ef15039f',
 'V244 · 顺坡分档暗纹1.2': '645da649d1ec08613c283c2056225683d8dfb712bc4aa9f7fe8b3ee44fdc40b1',
 'V244 · 顺坡分档暗纹1.3': '260071639e4a5ace8820de21eddf8264211d337fa537d414cefb6bfca5f0b34f',
 'V244 · 顺坡分档暗纹2.1': '79a54b8a58be3d05bdcc042cc18a549f4d1586b186d3dea2a66c99d7fac4aa97',
 'V244 · 顺坡分档暗纹2.2': '45023d2ef2950bd2b6d8b4d16908efdeab00abf97de7c6a800c03c22f9d7fd7c',
 'V244 · 顺坡分档暗纹2.3': '309039eab671471d8905a8233ca4241cf670c62a6e287896170d8a05cfbfec5c',
 'V244 · 顺坡分档暗纹3.1': '090dabd3cf0de9af7a8cbf2c2a2715858cf493a02289b84bfaf00214c58f8f1e',
 'V244 · 顺坡分档暗纹3.2': '7256977ea483db1cd6c379d636d47da7f6e7b15dddce612fce304ccababb6eba',
 'V244 · 顺坡分档暗纹3.3': '748619cc455a7adbce86a720b61aff3bfa113ce48b1221a99c33f58834347a95'}
FILE_SHA='ef085203d68cd2609b15b1cf886003164aed9f0fa28dc5e874bc6665eddc8a18'
PALETTE={'V244 · 东尖浅盖哑光分档影': {'rgba': [0.185, 0.237, 0.231, 1],
                      'roughness': 0.87,
                      'metallic': 0}}

def shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()

def source_unchanged(scene):
 def intact(o,a):
  if len(o.data.materials)!=1:return False
  m=o.data.materials[0];s=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
  close=lambda a,b:all(abs(x-y)<2e-6 for x,y in zip(a,b,strict=True))
  return (s and close(m.diffuse_color,a['rgba']) and close(s.inputs['Base Color'].default_value,a['rgba']) and
          not any(s.inputs[k].is_linked for k in ('Base Color','Roughness','Alpha','Transmission Weight')) and
          s.inputs['Alpha'].default_value==1 and s.inputs['Transmission Weight'].default_value==0 and
          abs(m.roughness-a['roughness'])<2e-6 and abs(s.inputs['Roughness'].default_value-a['roughness'])<2e-6)
 return all((o:=scene.objects.get(n)) is not None and o.type=='MESH' and not o.hide_render and not o.hide_viewport and
            len(o.data.vertices)==m['verts'] and len(o.data.polygons)==m['poly'] and shape(o)==m['shape'] and [q.name for q in o.data.materials]==m['mat'] and intact(o,m['finish']) for n,m in SOURCE.items())

def contents(C):
 if C is None or C.children or set(C.objects.keys())!=set(PARTS):return False
 for q in C.objects:
  if (q.type!='MESH' or q.parent or q.modifiers or q.constraints or q.hide_viewport or q.hide_render or q.hide_get() or q.visible_shadow or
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

def add_v244_shallow_roof_lines(scene,asset_dir=None):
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

def restore_v244_shallow_roof_lines(scene,asset_dir=None):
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
