"""Reversible exterior sculptural silhouette; original ground is never replaced."""
from pathlib import Path
import bpy,hashlib,math,struct,json
W=Path(__file__).resolve().parent
COL="安装 · 西园红台立像"
ASSET="西园红台立像_原位.blend"
_SEALS={'original': {'GroundSurface_000252__7a1acf3e': '1672270928c9d3365e1f59001b56199b415832ed688c3add435a64b368fca3de',
              'GroundSurface_000254__96f0572f': '7785090d23af12c36ccf39febbe4184b2ab02dcbfb6ef0099c964ee93cb406d3'},
 'art': {'V246_WestGarden_RedPedestal': '698d51bc9c7546141670d096099b493e7115016933da08032cb1497d279967e6',
         'V246_WestGarden_PaleCap': '14ee70e3f0c558a947eeb1ebab622ec939d97cdc2581b880b00349527fefc470',
         'V246_WestGarden_DarkFoot': '889db8ec11c2d6c4f828d84df429e52d86ba382c79af5896f4120e6da3a199a7',
         'V246_WestGarden_Robe': '8d8a4e40744c069b06eb2b661b5d67e51a830bb6bc058314d83153c6207089b1',
         'V246_WestGarden_Head': '04cee85a7c654aeb30a91e9f9519c343b26d17a893b0a1cb9b43ad49ea2dba4b'}}
SOURCE=("GroundSurface_000252__7a1acf3e","GroundSurface_000254__96f0572f")
NEW=("V246_WestGarden_RedPedestal","V246_WestGarden_PaleCap","V246_WestGarden_DarkFoot","V246_WestGarden_Robe","V246_WestGarden_Head")
def matrix(o):
 return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis.copy()
def shape(o, art=False):
 m=o.data; M=matrix(o); h=hashlib.sha256()
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 for v in m.vertices:h.update(struct.pack('<3f',*(M@v.co)))
 for f in m.polygons:h.update(struct.pack('<2I',len(f.vertices),f.material_index if art else 0));h.update(struct.pack('<'+'I'*len(f.vertices),*f.vertices))
 if art:
  for a in m.materials:
   p=a.node_tree.nodes.get('Principled BSDF') if a.use_nodes and a.node_tree else None
   if p is None or any(p.inputs[k].is_linked for k in ('Base Color','Metallic','Roughness','Alpha')):raise ValueError('statue PBR changed')
   h.update(struct.pack('<11f',*a.diffuse_color,*p.inputs['Base Color'].default_value,p.inputs['Metallic'].default_value,p.inputs['Roughness'].default_value,p.inputs['Alpha'].default_value))
 return h.hexdigest()
_AC=("西园立像 · 红砌方台","西园立像 · 直立长衣体块","西园立像 · 浅石薄压头",
     "西园立像 · 未刻五官头部薄轮廓","西园立像 · 可辨暗浅座","西园立像 · 可见红基脚")
def _base_name(name):
 return name[:-4] if len(name)>4 and name[-4]=='.' and name[-3:].isdigit() else name
def _collides():
 return (any(_base_name(c.name)==COL for c in bpy.data.collections)
         or any(_base_name(o.name) in (*NEW,*_AC) for o in bpy.data.objects))
def read(d):
 return Path(d or W),_SEALS
def _original_visible(scene,o):
 if o.hide_viewport or o.hide_render:return False
 return any(o.name in layer.objects and o.visible_get(view_layer=layer) for layer in scene.view_layers)
def valid_source(scene,spec):
 return all((o:=scene.objects.get(n)) is not None and o.type=='MESH' and _original_visible(scene,o) and shape(o)==v for n,v in spec['original'].items())
def good_art(c,spec):
 return (c is not None and not c.hide_render and not c.hide_viewport and not len(c.children)
         and set(o.name for o in c.objects)==set(NEW)
         and all(o.type=='MESH' and len(o.users_collection)==1 and not o.hide_render and not o.hide_viewport and not o.modifiers
                 and shape(o,True)==spec['art'][o.name] for o in c.objects))
def add_v246_west_garden_statue(scene,asset_dir=None):
 try:
  d,spec=read(asset_dir)
  if _collides() or not valid_source(scene,spec):return False
 except Exception:return False
 prior={n:set(getattr(bpy.data,n))for n in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False)as(a,b):
   if COL not in a.collections:raise ValueError('statue asset not found')
   b.collections=[COL]
  c=b.collections[0]
  if not good_art(c,spec):raise ValueError('statue geometry guard failure')
  scene.collection.children.link(c)
  return True
 except Exception:
  for n,prev in prior.items():
   coll=getattr(bpy.data,n)
   for item in set(coll)-prev:coll.remove(item,do_unlink=True)
  return False
def restore_v246_west_garden_statue(scene,asset_dir=None):
 try:
  _,spec=read(asset_dir);c=bpy.data.collections.get(COL)
  if c is None or COL not in scene.collection.children or not valid_source(scene,spec) or not good_art(c,spec):return False
 except Exception:return False
 meshes=[o.data for o in c.objects]; mats={m for o in c.objects for m in o.data.materials}
 for o in list(c.objects):bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.collections.remove(c)
 for m in meshes:
  if not m.users:bpy.data.meshes.remove(m)
 for m in mats:
  if m.name.startswith('V246 · ')and not m.users:bpy.data.materials.remove(m)
 return True
