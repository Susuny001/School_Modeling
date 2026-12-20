"""Reversible single-direction basketball hardware; original court is never replaced."""
from pathlib import Path
import bpy,hashlib,math,struct,json
W=Path(__file__).resolve().parent
COL="安装 · 北排西端单向绿篮架"
ASSET="北排西端单向绿篮架_原位.blend"
_SEALS={'original': {'GroundSurface_000423__bf113ec3': 'fc8a64cd840355cce48a9bee9dbba7c25b5b873dc44eaa9a202364e7033b3fef'}, 'art': {'V247_WestHoop_Foot': '4e703428902ed5e110c0082f3db953659744a9101888bbef9e2a4be1b2701c0a', 'V247_WestHoop_BentPost': 'd2e3db0896f6edbf7a90dd625d5d6cacdbbc581c97fccb72ebc19dcfc8f322e2', 'V247_WestHoop_Brace': '3acf2e7c7414eee61c86b4743240e7357d23d98e0cd499306633b2fcf72f35b2', 'V247_WestHoop_Board': 'af212e52900b79ddd4322149e73b5bbe9a22f4c02793a10bc57121132d43b853', 'V247_WestHoop_FrameTop': '62d6c8ad2b2430613005af4ae5a796aad2bf2c698d9f3398d46e00270d84376d', 'V247_WestHoop_FrameBottom': 'd20572b6b3767741caa368e63e8ec1c7d9ce947d1b363fd80183716e53794e1f', 'V247_WestHoop_FrameNorth': 'a648a3c85d67592856d9b05a672a8d32596b27a1f6d2dcec6433b446b8b9f39d', 'V247_WestHoop_FrameSouth': '5932f136b7584a3e19df9d85bc5c9bf7844580e140bbb32d17e3e1cc35849aac', 'V247_WestHoop_Rim': '7333cef7e6950611094dce4b1ab4c6529fd077042c1c1546dbf47b7cf7d8b03a', 'V247_WestHoop_RimSeat': '2b5cf5e6080960b602ae0f89a0036dd8bb0271319d589c4c48df635bf4ef9703', 'V247_WestHoop_TargetThreeSides': 'c2adbd5a2999ab1a2c36eb3a54f97e84476131c9d2f18794b956436139e97992'}}
SOURCE=("GroundSurface_000423__bf113ec3",)
NEW=("V247_WestHoop_Foot","V247_WestHoop_BentPost","V247_WestHoop_Brace","V247_WestHoop_Board",
     "V247_WestHoop_FrameTop","V247_WestHoop_FrameBottom","V247_WestHoop_FrameNorth","V247_WestHoop_FrameSouth",
     "V247_WestHoop_Rim","V247_WestHoop_RimSeat","V247_WestHoop_TargetThreeSides")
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
   if p is None or any(p.inputs[k].is_linked for k in ('Base Color','Metallic','Roughness','Alpha')):raise ValueError('basketball hoop PBR changed')
   h.update(struct.pack('<11f',*a.diffuse_color,*p.inputs['Base Color'].default_value,p.inputs['Metallic'].default_value,p.inputs['Roughness'].default_value,p.inputs['Alpha'].default_value))
 return h.hexdigest()
_AC=()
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
def add_v247_west_single_hoop(scene,asset_dir=None):
 try:
  d,spec=read(asset_dir)
  if _collides() or not valid_source(scene,spec):return False
 except Exception:return False
 prior={n:set(getattr(bpy.data,n))for n in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False)as(a,b):
   if COL not in a.collections:raise ValueError('basketball hoop asset not found')
   b.collections=[COL]
  c=b.collections[0]
  if not good_art(c,spec):raise ValueError('basketball hoop geometry guard failure')
  scene.collection.children.link(c)
  return True
 except Exception:
  for n,prev in prior.items():
   coll=getattr(bpy.data,n)
   for item in set(coll)-prev:coll.remove(item,do_unlink=True)
  return False
def restore_v247_west_single_hoop(scene,asset_dir=None):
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
  if m.name.startswith('V247 · ')and not m.users:bpy.data.materials.remove(m)
 return True
