"""Original-position pair beneath the verified transom of pavilion roof faces 04/05."""
from pathlib import Path
from hashlib import sha256
from struct import pack
import json,bpy
ASSET='六角亭上檐04与05之间双托木_原位.blend'
GROUP='安装 · 六角亭南角上檐双托木'
STATE='v240_hex_upper_corner_timbers'
D={'old': {'上层檐 · 瓦面 04': 'aca1386a8f7814f9937a969c0f16e572b9253a253a9f64c6a54e70b680b107c4',
         '上层檐 · 瓦面 05': '283676adee52ed81379995b09b0dce89ef1845175f424f0ac44ae68cf8247971',
         '上层檐 · 瓦垄与椽头 04': '9ab489c48c91d9e28e6de1f1fbc75d1b07017ff1329cb17e52d7e0876c4b4606',
         '上层檐 · 瓦垄与椽头 05': 'a4cfeb5969f36f02e162eb73d10cb1a3676131ceb7176d5e7e2698ab27e42467'},
 'new': {'六角亭南角托木 01': '4a1c11338b335057da654ddf32b9c68b724fd41813f9c52fecf4ee658e13c239',
         '六角亭南角托木 02': 'b5eb4c0caae4b26163ecaa3a481c47a33679cd83ae3101ce72877412e0623fef'},
 'materials': {'南角檐托旧木调 1': ((0.02425433322787285, 0.025306828320026398, 0.01825750805437565, 1.0),
                             (0.02425433322787285, 0.025306828320026398, 0.01825750805437565, 1.0),
                             0.8899999856948853,
                             0.0,
                             1.0),
               '檐托克制灰青端': ((0.09009494632482529, 0.10777564346790314, 0.07828831672668457, 1.0),
                           (0.09009494632482529, 0.10777564346790314, 0.07828831672668457, 1.0),
                           0.8899999856948853,
                           0.0,
                           1.0),
               '南角檐托旧木调 2': ((0.023482024669647217, 0.023737842217087746, 0.016753943637013435, 1.0),
                             (0.023482024669647217, 0.023737842217087746, 0.016753943637013435, 1.0),
                             0.8899999856948853,
                             0.0,
                             1.0)}}
def _shape(o):
 h=sha256();m=o.data
 for co in o.matrix_world:h.update(pack('<4f',*co))
 h.update(pack('<2I',len(m.vertices),len(m.polygons)))
 for v in m.vertices:h.update(pack('<3f',*v.co))
 for f in m.polygons:
  h.update(pack('<II',f.material_index,len(f.vertices)))
  h.update(pack('<'+'I'*len(f.vertices),*f.vertices))
 h.update(json.dumps([q.name for q in m.materials if q],ensure_ascii=False).encode())
 return h.hexdigest()
def _source(scene):
 bpy.context.view_layer.update()
 for name,sig in D['old'].items():
  o=scene.objects.get(name)
  if not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.constraints or o.modifiers or _shape(o)!=sig:
   raise ValueError('原上檐 04/05 的瓦面或旧方椽无法核对。')
def _color(m):
 n=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes else None
 if not n or len(m.node_tree.nodes)!=2 or len(m.node_tree.links)!=1:
  raise ValueError('托木材质图已变。')
 return (tuple(m.diffuse_color),tuple(n.inputs['Base Color'].default_value),
         n.inputs['Roughness'].default_value,n.inputs['Metallic'].default_value,n.inputs['Alpha'].default_value)
def _verify(group):
 if not group or group.name!=GROUP or group.children or set(o.name for o in group.objects)!=set(D['new']):
  raise ValueError('独立上檐快照必须是两件。')
 for o in group.objects:
  if (o.type!='MESH' or o.parent or o.modifiers or o.constraints or o.hide_render or o.hide_viewport or
      len(o.data.vertices)!=28 or len(o.data.polygons)!=52 or _shape(o)!=D['new'][o.name] or
      len(o.data.materials)!=2 or any(_color(m)!=D['materials'][m.name] for m in o.data.materials)):
   raise ValueError('上檐双托木形态或饰色不匹配：'+o.name)
 return group
def _discard(gr):
 if not gr:return
 objects=list(gr.objects);meshes=[x.data for x in objects if x.type=='MESH'];mats={q for m in meshes for q in m.materials if q}
 bpy.data.collections.remove(gr,do_unlink=True)
 for o in objects:bpy.data.objects.remove(o,do_unlink=True)
 for m in meshes:
  if not m.users:bpy.data.meshes.remove(m)
 for m in mats:
  if not m.users:bpy.data.materials.remove(m)
def add_v240_hex_south_corner_timbers(scene,asset_dir=None):
 if STATE in scene or bpy.data.collections.get(GROUP) or any(n in bpy.data.objects for n in D['new']):
  raise ValueError('上檐双托木已安装或对象名被占用。')
 _source(scene)
 f=Path(asset_dir or Path(__file__).parent)/ASSET
 if not f.is_file():raise ValueError('找不到上檐双托木原位快照。')
 gr=None
 try:
  with bpy.data.libraries.load(str(f),link=False)as (src,dst):
   if GROUP not in src.collections:raise ValueError('缺上檐双托木集合。')
   dst.collections=[GROUP]
  gr,=dst.collections
  scene.collection.children.link(gr);bpy.context.view_layer.update()
  _verify(gr);scene[STATE]=True
  return gr
 except BaseException:
  _discard(gr)
  if STATE in scene:del scene[STATE]
  raise
def restore_v240_hex_south_corner_timbers(scene):
 if scene.get(STATE) is not True:return False
 _source(scene);gr=_verify(scene.collection.children.get(GROUP))
 if any(len(o.users_collection)!=1 or o.data.users!=1 for o in gr.objects):raise ValueError('木件已被交叉引用，不自动回退。')
 _discard(gr);del scene[STATE];return True
