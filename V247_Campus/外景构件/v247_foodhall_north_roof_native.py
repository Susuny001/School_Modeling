"""Reassign exactly the original V246 northern principal roof top faces."""
from pathlib import Path
from hashlib import sha256
from struct import pack
import bpy
STATE='v247_foodhall_north_roof_tone'
MAT='V247 · 食堂北主屋面中性暖灰'
ASSET='食堂北翼原屋面暖灰材质_原位.blend'
D={'native': {'object': 'FlatWings__62424d77',
            'shape': '50564ba15cd92c0c3e211b2ccd18ad1ef270b2d09da8e7b5791034b67bef4901',
            'polygons': {'44': 34,
                         '46': 41,
                         '53': 45,
                         '59': 40,
                         '60': 47,
                         '61': 49,
                         '62': 44,
                         '77': 48,
                         '85': 43,
                         '86': 46,
                         '87': 37,
                         '95': 39,
                         '100': 38},
            'old_slot_names': ['HALL130__roof', 'V226 · 食堂南翼灰色卷材屋面'],
            'old_color': [0.3613067865371704, 0.34670406579971313, 0.30054378509521484, 1.0],
            'old_south': {'4': 25, '13': 28, '15': 31, '26': 27, '29': 33, '30': 32, '31': 29, '32': 30, '38': 26},
            'tris': 108},
 'pbr': {'baseColorFactor': [0.3613067865371704, 0.34670406579971313, 0.30054378509521484, 1],
         'metallicFactor': 0,
         'roughnessFactor': 0.7400000095367432},
 'target': [0.248, 0.239, 0.226, 1]}
N=D['native']
OWN=tuple(sorted(N['polygons'].values()))
SOUTH=tuple(sorted(N['old_south'].values()))
def shape(o):
 m=o.data;m.calc_loop_triangles();h=sha256()
 for v in m.vertices:h.update(pack('<3f',*(o.matrix_world@v.co)))
 for t in m.loop_triangles:h.update(pack('<3I',*t.vertices))
 return h.hexdigest(),len(m.loop_triangles)
def bind(m):
 b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'] if m and m.node_tree else []
 if len(b)!=1:raise ValueError('Roof material needs one Principled shader')
 return b[0]
def close(a,b):return len(a)==len(b) and all(abs(x-y)<1e-6 for x,y in zip(a,b))
def validate_old(scene,installed=False):
 if scene.get('v226_dining_south_membrane') is not True:raise ValueError('V226 south roof not ready')
 bpy.context.view_layer.update();o=scene.objects.get(N['object'])
 if not o or o.type!='MESH' or o.hide_viewport or o.hide_render or o.data.users!=1 or shape(o)!=(N['shape'],N['tris']):raise ValueError('Original roof signature differs')
 m=o.data
 if [x.name for x in m.materials]!=N['old_slot_names']+([MAT] if installed else []):raise ValueError('Original roof material slots differ')
 b=bind(m.materials[0])
 if not close(b.inputs['Base Color'].default_value,N['old_color']) or b.inputs['Base Color'].is_linked or abs(b.inputs['Roughness'].default_value-D['pbr']['roughnessFactor'])>1e-6 or b.inputs['Metallic'].default_value!=0:raise ValueError('Original roof PBR differs')
 if any(g.material_index!=(1 if g.index in SOUTH else 2 if installed and g.index in OWN else 0) for g in m.polygons):raise ValueError('Existing roof ownership differs')
 return o
def validate_new(m):
 b=bind(m)
 if m.name!=MAT or not close(m.diffuse_color,D['target']) or not close(b.inputs['Base Color'].default_value,D['target']) or b.inputs['Base Color'].is_linked or abs(b.inputs['Roughness'].default_value-D['pbr']['roughnessFactor'])>1e-6 or b.inputs['Metallic'].default_value!=0 or b.inputs['Alpha'].default_value!=1 or b.inputs['Transmission Weight'].default_value!=0:raise ValueError('Candidate material edited')
def add_v247_foodhall_north_roof(scene,asset_dir=None):
 p=Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent
 if STATE in scene or bpy.data.materials.get(MAT):raise ValueError('Already installed')
 o=validate_old(scene); m=o.data;new=None
 try:
  with bpy.data.libraries.load(str(p/ASSET),link=False) as (a,b):
   if MAT not in a.materials:raise ValueError('Exact snapshot material missing')
   b.materials=[MAT]
  new=b.materials[0];validate_new(new);new.use_fake_user=False;m.materials.append(new)
  for i in OWN:m.polygons[i].material_index=2
  scene[STATE]=True
  validate_old(scene,True)
 except Exception:
  for i in OWN:m.polygons[i].material_index=0
  if len(m.materials)==3:m.materials.pop(index=2)
  if STATE in scene:del scene[STATE]
  if new and not new.users:bpy.data.materials.remove(new)
  raise
 return o
def restore_v247_foodhall_north_roof(scene,asset_dir=None):
 if scene.get(STATE) is not True:raise ValueError('Not installed')
 o=validate_old(scene,True);m=o.data;new=m.materials[2];validate_new(new)
 if new.users!=1:raise ValueError('Candidate material shared or altered')
 for i in OWN:m.polygons[i].material_index=0
 m.materials.pop(index=2);del scene[STATE];bpy.data.materials.remove(new)
 return o
