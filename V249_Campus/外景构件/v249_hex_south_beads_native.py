"""Reversible paired decorative bead rows; existing beam is preserved."""
from pathlib import Path
import bpy,hashlib,math,struct,json
W=Path(__file__).resolve().parent
COL="安装 · 六角亭正南上枋两列浅赭边珠"
ASSET="六角亭正南上枋两列浅赭边珠_原位.blend"
_SEALS={'original': {'上檐格栅与彩枋 05': '0a7566c3ccdbb8428106dc777cf9583adb6f4d377207cfcc60579e06627b8487'}, 'art': {'V249_HexSouth_PearlRowWest': '848bf54b77a36e7b848fa111ebc0c2b40d43576acf7ddaf727db57b5c1335b5d', 'V249_HexSouth_PearlRowEast': '67dec0bba6f9803dd4bf6df24d8b0b818dbce0ee777bd7cca280276f1f82dfe2'}}
SOURCE=('上檐格栅与彩枋 05',)
NEW=('V249_HexSouth_PearlRowWest','V249_HexSouth_PearlRowEast')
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
   if p is None or any(p.inputs[k].is_linked for k in ('Base Color','Metallic','Roughness','Alpha')):raise ValueError('Plaque material was edited')
   h.update(struct.pack('<11f',*a.diffuse_color,*p.inputs['Base Color'].default_value,p.inputs['Metallic'].default_value,p.inputs['Roughness'].default_value,p.inputs['Alpha'].default_value))
 return h.hexdigest()
_AC=('正南05 · 西边七粒浅赭边珠','正南05 · 东边七粒浅赭边珠')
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
def add_v249_hex_south_beads(scene,asset_dir=None):
 try:
  d,spec=read(asset_dir)
  if _collides() or not valid_source(scene,spec):return False
 except Exception:return False
 prior={n:set(getattr(bpy.data,n))for n in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False)as(a,b):
   if COL not in a.collections:raise ValueError('Plaque asset not found')
   b.collections=[COL]
  c=b.collections[0]
  if not good_art(c,spec):raise ValueError('Plaque geometry guard failure')
  scene.collection.children.link(c)
  return True
 except Exception:
  for n,prev in prior.items():
   coll=getattr(bpy.data,n)
   for item in set(coll)-prev:coll.remove(item,do_unlink=True)
  return False
def restore_v249_hex_south_beads(scene,asset_dir=None):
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
  if m.name.startswith('V249 · ')and not m.users:bpy.data.materials.remove(m)
 return True
