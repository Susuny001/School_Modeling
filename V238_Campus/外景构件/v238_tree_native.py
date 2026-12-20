"""Five supported low trees and flush decorative soil tops, no change to original terrain."""
from pathlib import Path
from hashlib import sha256
from struct import pack
from collections import Counter
import bpy
STATE='v238_science_court_verified_five_trees'
PREVIOUS='v237_science_court_existing_rose_tone'
GROUND='GroundSurface_000263__cf46b023'
ASSET='科学楼相邻院五株矮树和树池_原位.blend'
GROUP='安装 · 科学楼相邻院五株矮树与原位树池'
CFG={'old_shape': 'bee4f1cce499f86b289cac4649072720bc45e1e42217485c1c41b6d45b986dcc',
 'old_slots': (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
 'ma': (('V238 · 原坪内方形树池深灰土面',
         (0.1080000028014183, 0.08699999749660492, 0.07599999755620956, 1.0),
         0.8600000143051147,
         0.0,
         1.0),
        ('V238 · 矮乔木暖灰细枝',
         (0.10700000077486038, 0.06499999761581421, 0.03700000047683716, 1.0),
         0.8899999856948853,
         0.0,
         1.0),
        ('V238 · 矮乔木深橄榄叶',
         (0.04800000041723251, 0.08900000154972076, 0.023000000044703484, 1.0),
         0.8700000047683716,
         0.0,
         1.0),
        ('V238 · 矮乔木橄榄绿叶',
         (0.06499999761581421, 0.11999999731779099, 0.027000000700354576, 1.0),
         0.8700000047683716,
         0.0,
         1.0),
        ('V238 · 矮乔木浅黄绿叶',
         (0.08399999886751175, 0.14399999380111694, 0.03799999877810478, 1.0),
         0.8700000047683716,
         0.0,
         1.0)),
 'meshes': {'V238 · 科学楼相邻院中段矮树与树池 01': ('0c1013142d81cc91394663992e8b9336f3aec0901b0785a245b3fbc0f2533c3d', 860),
            'V238 · 科学楼相邻院中段矮树与树池 02': ('81a0d6d95a9d29ae29eb42f9505c02075a3e0d2a9682f1e54b27dad21dc7cbf4', 860),
            'V238 · 科学楼相邻院中段矮树与树池 03': ('5d78bd7b5695360b6e3126ac33ac92c11d7576698b8e57c2b4aefe85f9a818be', 860),
            'V238 · 科学楼相邻院中段矮树与树池 04': ('7e585cc0488f662183c68fa4d612969150016e006981d60ed92c0c6e802da516', 860),
            'V238 · 科学楼相邻院中段矮树与树池 05': ('5b4a740a6c0c9739d4e064c31dfe39b7790b37a5c339e7646b93177915a7e0a3', 860)}}
def _old_shape(o):
 h=sha256()
 for v in o.data.vertices:h.update(pack('<3f',*(o.matrix_world@v.co)))
 for p in o.data.polygons:h.update(pack(f'<{len(p.vertices)+1}I',len(p.vertices),*p.vertices))
 return h.hexdigest()
def _tree_shape(o):
 h=sha256()
 for v in o.data.vertices:h.update(pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(pack(f'<{len(f.vertices)+2}I',len(f.vertices),*f.vertices,f.material_index))
 return h.hexdigest()
def _mat_sig(m):
 if not m or not m.use_nodes or len(m.node_tree.nodes)!=2 or len(m.node_tree.links)!=1:raise ValueError('树和树池原有配色不符。')
 n=m.node_tree.nodes.get("Principled BSDF")
 output=m.node_tree.nodes.get('Material Output')
 if not n or not output or not output.inputs['Surface'].is_linked:raise ValueError('缺树与树池材质。')
 return (m.name,tuple(n.inputs['Base Color'].default_value),
         n.inputs['Roughness'].default_value,n.inputs['Metallic'].default_value,n.inputs['Alpha'].default_value)
def _source(scene):
 bpy.context.view_layer.update()
 o=scene.objects.get(GROUND)
 if (scene.get(PREVIOUS) is not True or not o or o.type!='MESH' or o.hide_viewport or o.hide_render or
     o.modifiers or o.constraints or len(o.data.vertices)!=14 or len(o.data.polygons)!=24 or
     o.data.users!=1 or _old_shape(o)!=CFG['old_shape'] or
     len(o.data.materials)!=2 or tuple(p.material_index for p in o.data.polygons)!=CFG['old_slots'] or
     o.data.materials[1].name!='V237 · 科学楼相邻院内旧坪灰粉饰面'):
  raise ValueError('两块原硬坪或 V237 饰面签名变了，不安装树池。')
 return o
def _validate(g):
 if not g or g.name!=GROUP or g.children or set(o.name for o in g.objects)!=set(CFG['meshes']):
  raise ValueError('五个原位件不齐。')
 for o in g.objects:
  f,n=CFG['meshes'][o.name]
  if (o.type!='MESH' or o.parent or o.hide_viewport or o.hide_render or o.modifiers or o.constraints or
      len(o.data.polygons)!=n or _tree_shape(o)!=f or tuple(_mat_sig(m)for m in o.data.materials)!=CFG['ma']):
   raise ValueError('原位树结构或配色已改：'+o.name)
  edges=Counter()
  for t in o.data.polygons:
   ij=tuple(t.vertices)
   for a,b in zip(ij,ij[1:]+ij[:1]):edges[tuple(sorted((a,b)))]+=1
  if set(edges.values())!={2}:raise ValueError('树体缺面：'+o.name)
 return g
def _discard(g):
 if not g:return
 o=list(g.objects);me=[x.data for x in o if x.type=='MESH'];m={q for p in me for q in p.materials if q}
 bpy.data.collections.remove(g,do_unlink=True)
 for q in o:bpy.data.objects.remove(q,do_unlink=True)
 for q in me:
  if not q.users:bpy.data.meshes.remove(q)
 for q in m:
  if not q.users:bpy.data.materials.remove(q)
def add_v238_science_court_trees(scene,asset_dir=None):
 if STATE in scene or bpy.data.collections.get(GROUP) or any(n in bpy.data.objects for n in CFG['meshes']):
  raise ValueError('五株树或安装集合已经存在。')
 _source(scene)
 path=Path(asset_dir or Path(__file__).parent)/ASSET
 if not path.is_file():raise ValueError('找不到五株树的原位 Blender 快照。')
 g=None
 try:
  with bpy.data.libraries.load(str(path),link=False) as (src,dst):
   if GROUP not in src.collections:raise ValueError('独立快照的五个原位件不齐。')
   dst.collections=[GROUP]
  g,=dst.collections
  scene.collection.children.link(g)
  bpy.context.view_layer.update()
  _validate(g)
  scene[STATE]=True
  return g
 except BaseException:
  if STATE in scene:del scene[STATE]
  _discard(g)
  raise
def restore_v238_science_court_trees(scene):
 if scene.get(STATE) is not True:return False
 _source(scene);g=_validate(scene.collection.children.get(GROUP))
 _discard(g);del scene[STATE]
 return True
