"""Display-only S2 shallow exterior plate, no old visibility or topology changes."""
from pathlib import Path
import hashlib,struct
import bpy
A='S2南墙低位浅斜挑板与薄折边_原位.blend'
C='安装 · V251 S2南墙低位浅斜挑板与薄折边'
F='v251_teaching_s2_shallow_plate'
M={'meshes': {'V251 · S2 南墙外低位浅斜挑板与薄折边': {'shape': '3b77221cfbaf8dc31a4dc87be989bea454d288d528a7f555e31056ed2fa4509e',
                                        'material': ['V251 · S2 低位薄挑板原白系', 'V251 · S2 挑板低位背灰']}},
 'source': {'S2_F01_East_Stair_SouthWall': {'shape': 'd78c97302703d53344f68a9b04ef0da9ccf2450bd3d2145ce436e6596896822a',
                                            'mat': ['WEST_S2__white'],
                                            'rows': [[0, ['WEST_S2__white', 4016]],
                                                     [2, ['WEST_S2__white', 4051]],
                                                     [6, ['WEST_S2__white', 4025]],
                                                     [10, ['WEST_S2__white', 4026]],
                                                     [30, ['WEST_S2__white', 4020]],
                                                     [31, ['WEST_S2__white', 4019]]]}},
 'palette': {'V251 · S2 低位薄挑板原白系': {'rgba': [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1],
                                    'roughness': 0.74,
                                    'metallic': 0},
             'V251 · S2 挑板低位背灰': {'rgba': [0.484, 0.454, 0.43, 1], 'roughness': 0.74, 'metallic': 0}}}
def mesh_hash(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()
def stem(n):
 a,s,b=n.rpartition('.')
 return a if s and b.isdecimal() else n
def old(scene):
 bpy.context.view_layer.update()
 for n,q in M['source'].items():
  o=scene.objects.get(n)
  if o is None or o.type!='MESH' or o.hide_render or o.hide_viewport or mesh_hash(o)!=q['shape']  or [stem(m.name) for m in o.data.materials]!=q['mat']:raise ValueError('Original outer reference altered: '+n)
def finish(c,installed=False):
 if not c or set(M['meshes'])!={o.name for o in c.all_objects}:raise ValueError('Candidate components differ')
 for o in c.all_objects:
  q=M['meshes'][o.name]
  if o.type!='MESH' or not o.matrix_basis.is_identity or o.parent or len(o.modifiers) or len(o.constraints) or o.hide_render or o.hide_viewport or mesh_hash(o)!=q['shape'] or [m.name for m in o.data.materials]!=q['material']:raise ValueError('Candidate exterior object edited: '+o.name)
  for m in o.data.materials:
   p=M['palette'][m.name]; b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
   if b is None or b.inputs['Base Color'].is_linked or any(abs(x-y)>1e-6 for x,y in zip(b.inputs['Base Color'].default_value,p['rgba'])) or abs(b.inputs['Roughness'].default_value-p['roughness'])>1e-6 or b.inputs['Transmission Weight'].default_value!=0 or b.inputs['Alpha'].default_value!=1:raise ValueError('Candidate exterior color edited')
  if installed and (o.data.users!=1 or len(o.users_collection)!=1):raise ValueError('Candidate objects now shared')
def add_v251_s2_shallow_plate(scene,asset_dir=None):
 if scene.get(F) or bpy.data.collections.get(C) or any(scene.objects.get(n) for n in M['meshes']) or any(bpy.data.collections.get(n) for n in ('安装 · S2南首层低位斜挑板坐脚贴合','安装 · S2南首层低位白色斜挑板')):raise ValueError('Duplicate or incompatible option')
 old(scene);p=Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent
 ds=(bpy.data.collections,bpy.data.objects,bpy.data.meshes,bpy.data.materials); before=[set(d) for d in ds]
 try:
  with bpy.data.libraries.load(str(p/A),link=False) as (a,b):
   if C not in a.collections:raise ValueError('Native exterior archive missing')
   b.collections=[C]
  c=b.collections[0];finish(c);scene.collection.children.link(c);scene[F]=True;return c
 except Exception:
  for d,s in zip(ds,before):
   for o in [q for q in d if q not in s]:d.remove(o)
  if F in scene:del scene[F]
  raise
def restore_v251_s2_shallow_plate(scene,asset_dir=None):
 if scene.get(F) is not True:raise ValueError('Candidate is not active')
 old(scene);c=scene.collection.children.get(C);finish(c,True)
 objs=list(c.objects);mesh=[o.data for o in objs];mats=set(m for d in mesh for m in d.materials)
 if any(m.users!=sum(m in d.materials[:] for d in mesh) for m in mats):raise ValueError('Candidate color now shared')
 bpy.data.collections.remove(c)
 for o in objs:bpy.data.objects.remove(o,do_unlink=True)
 for d in mesh:bpy.data.meshes.remove(d)
 for m in mats:bpy.data.materials.remove(m)
 del scene[F]
 return True
