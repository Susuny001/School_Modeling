"""V246 private reversible exact-source training paint. No scene edits on import."""
from pathlib import Path
import bpy,json,hashlib,struct
COL='安装 · V246 主篮球场北排西一训练格白线'
STATE='v246_west1_training_line'
ASSET='主篮球场北排西一训练格白线_原位.blend'
def saved_world(o):
 if o.parent is None:return o.matrix_basis
 if o.parent_type!='OBJECT':raise ValueError('Unsupported hidden parent relationship for '+o.name)
 return saved_world(o.parent)@o.matrix_parent_inverse@o.matrix_basis
def shape(o, hidden=False):
 matrix=saved_world(o) if hidden else o.matrix_world
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(matrix@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()
SHAPES={'西一训练格 · 西基线': {'shape': '15851360147c88a8894960bb01c14ad70e857ae08559a7ac3baf777c2416ec16',
                 'count': 36,
                 'baseRGBA': [0.7605245113372803, 0.7529422044754028, 0.6444796919822693, 1.0]},
 '西一训练格 · 南边线': {'shape': '939a7b3c5f1fef8be2b8cd8f7842bc5ac8897a5b735bf43f146ab82fac4b2003',
                 'count': 36,
                 'baseRGBA': [0.7605245113372803, 0.7529422044754028, 0.6444796919822693, 1.0]},
 '西一训练格 · 北边线': {'shape': '841f4cd785beaba0dd1789d2164ca58493359678933a0abdb8bc1839c4e50346',
                 'count': 36,
                 'baseRGBA': [0.7605245113372803, 0.7529422044754028, 0.6444796919822693, 1.0]},
 '西一训练格 · 分格中线': {'shape': '1b5e88ed9962796361cacc0de26103248f181d6b09bab0714dc5b04c362eb61f',
                  'count': 36,
                  'baseRGBA': [0.7605245113372803, 0.7529422044754028, 0.6444796919822693, 1.0]},
 '西一训练格 · 东基线': {'shape': 'f42f97aa390e28555c6f408d36a9d4aec9fabd7594eccceb6a50e0145c67b7e8',
                 'count': 36,
                 'baseRGBA': [0.7605245113372803, 0.7529422044754028, 0.6444796919822693, 1.0]}}
GUARDS={'mark': {'GroundSurface_000476__c3d98541': {'shape': '16095b3bf619376de1fad5697ad8565fd02ef101d05b14a05236d450e6bda7d1',
                                             'triangles': 12,
                                             'mat': ['court_line']},
          'GroundSurface_000477__3fd14102': {'shape': 'cc8912830fec7653e672e1138bdd0f2f385badf339531cf906fd1899d9ac9259',
                                             'triangles': 12,
                                             'mat': ['court_line']},
          'GroundSurface_000478__dfbebc2c': {'shape': 'edc11bcbb47fefd6bfc523aaa9270f1bb60faa035fb381904e8a5d4a0487c6f7',
                                             'triangles': 12,
                                             'mat': ['court_line']},
          'GroundSurface_000479__3de1c4b5': {'shape': '204ff714feb03b15312cfe7614adca960ebb784870c39df6283b3b40ee33a46b',
                                             'triangles': 12,
                                             'mat': ['court_line']},
          'GroundSurface_000480__95663c3e': {'shape': '16a51af6ad80d77901e3248af44a73b70e501c9b56e3a4b38d9f553ceb52ec01',
                                             'triangles': 12,
                                             'mat': ['court_line']}},
 'joint': {'GroundSurface_000437__6cab0564': {'shape': '718f0e22cee6b7de51d077545d2374345d5fc37295314746f3699431f8fcd884',
                                              'mat': ['court_joint'],
                                              'rows': [1601,
                                                       1602,
                                                       1603,
                                                       1604,
                                                       1605,
                                                       1626,
                                                       1627,
                                                       1629,
                                                       1630,
                                                       1657,
                                                       1658,
                                                       1659]},
           'GroundSurface_000436__0496e49d': {'shape': '9fa0da69b7e5e469aa731afbb18871a5e60481f23595474851ba877b4f82a06d',
                                              'mat': ['court_joint'],
                                              'rows': [1525,
                                                       1526,
                                                       1527,
                                                       1528,
                                                       1529,
                                                       1550,
                                                       1551,
                                                       1553,
                                                       1554,
                                                       1581,
                                                       1582,
                                                       1583]},
           'GroundSurface_000435__2005be8f': {'shape': 'b48026d33e809962673cc1e43892f403b49fceaf1230d8b98c19d216671a2904',
                                              'mat': ['court_joint'],
                                              'rows': [1449,
                                                       1450,
                                                       1451,
                                                       1474,
                                                       1475,
                                                       1477,
                                                       1505,
                                                       1506,
                                                       1507]},
           'GroundSurface_000425__84437fd2': {'shape': '116282c1c166355647251ee437ba2e3ab472d00dd27a9fe0b381e5c1f5463749',
                                              'mat': ['court_joint'],
                                              'rows': [1200,
                                                       1201,
                                                       1203,
                                                       1204,
                                                       1207,
                                                       1208,
                                                       1209,
                                                       1211]},
           'GroundSurface_000424__1cc4c5ea': {'shape': '9dea4e88a23241ab23e10f91149e0db2edb2a473829715cde10f5d41d69dcef7',
                                              'mat': ['court_joint'],
                                              'rows': [1188,
                                                       1189,
                                                       1191,
                                                       1192,
                                                       1195,
                                                       1196,
                                                       1197,
                                                       1199]}},
 'base': {'GroundSurface_000423__bf113ec3': {'raw_shape': '3484088a93ac708904ae5346ddbe10ccb0be1d836039ef5f96a840b424af328f',
                                             'court_top_rows': [3, 4, 5],
                                             'native_top_polygons': [22, 23, 31],
                                             'v245_shape': '5f87f080dfae26ff785e11d56d1a34bc4be9c33c95bcb1ce371023e72da32db5',
                                             'mat': ['court', 'V241 · 大球场原灰水泥'],
                                             'graph': '643b0e5b6dd5c852a11b8231d69c1dab890a682d5ac1133a311c3b9cc1eb62ec'}}}
OLD_PBR={'mark':(.7605245113372803,.7529422044754028,.6444796919822693,1),
         'joint':(.30946892499923706,.2788942754268646,.23074005544185638,1)}
def stem(n):
 a,s,b=n.rpartition('.')
 return a if s and b.isdecimal() else n
def pbr(m,c):
 if not m or not m.node_tree: return False
 n=m.node_tree.nodes.get('Principled BSDF')
 return bool(n and not n.inputs['Base Color'].is_linked and tuple(n.inputs['Base Color'].default_value)==tuple(c)
             and abs(n.inputs['Roughness'].default_value-.74)<1e-6 and n.inputs['Metallic'].default_value==0)

def verify(scene,guard,hidden):
 bpy.context.view_layer.update()
 if scene.get('v241_sports_main_concrete') is not True:raise ValueError('Official V241 concrete is not signed and active')
 found={}
 for kind,a in guard.items():
  for n,p in a.items():
   o=scene.objects.get(n)
   expected=hidden if kind=='mark' else False
   if not o or o.type!='MESH' or o.hide_render!=expected or o.hide_viewport!=expected or shape(o,expected)!=p.get('v245_shape',p.get('shape')) or [stem(m.name) for m in o.data.materials]!=p['mat']:raise ValueError('Original source changed: '+n)
   if kind in OLD_PBR and not pbr(o.data.materials[0],OLD_PBR[kind]):raise ValueError('Original PBR changed: '+n)
   if kind=='base' and o.get('v241_sports_main_concrete_graph')!=p['graph']:raise ValueError('Official V241 concrete graph is not the verified one')
   if kind=='mark' and len(o.data.polygons)!=p['triangles']:raise ValueError('Mark count changed')
   if kind=='mark':found[n]=o
 return found
def check_new(c):
 if not c or {o.name for o in c.all_objects}!=set(SHAPES):raise ValueError('Not the five exact candidate marks')
 for o in c.all_objects:
  m=SHAPES[o.name]
  if o.parent or o.modifiers or o.constraints or o.hide_render or o.hide_viewport or not o.matrix_basis.is_identity or shape(o)!=m['shape'] or len(o.data.polygons)!=m['count']:raise ValueError('Changed candidate shape')
  if len(o.data.materials)!=1 or not pbr(o.data.materials[0],m['baseRGBA']):raise ValueError('Candidate material changed')
def _clean(c):
 objects=list(c.objects); data=[o.data for o in objects]
 mats={m for d in data for m in d.materials}
 bpy.data.collections.remove(c)
 for o in objects:bpy.data.objects.remove(o,do_unlink=True)
 for d in data:
  if not d.users:bpy.data.meshes.remove(d)
 for m in mats:
  if not m.users:bpy.data.materials.remove(m)
def add_v246_west_first_training_outline(scene, asset_dir=None):
 p=Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent;guard=GUARDS
 if scene.get(STATE) or bpy.data.collections.get(COL) or any(scene.objects.get(n) for n in SHAPES):raise ValueError('Duplicate V246 candidate')
 old=verify(scene,guard,False);c=None
 before=(set(bpy.data.collections),set(bpy.data.objects),set(bpy.data.meshes),set(bpy.data.materials))
 try:
  with bpy.data.libraries.load(str(p/ASSET),link=False) as (a,b):
   if COL not in a.collections:raise ValueError('Missing V246 collection')
   b.collections=[COL]
  c=b.collections[0];check_new(c)
  scene.collection.children.link(c)
  for o in old.values():o.hide_render=o.hide_viewport=True
  scene[STATE]=True
  verify(scene,guard,True)
  return c
 except Exception:
  for o in old.values():o.hide_render=o.hide_viewport=False
  if STATE in scene:del scene[STATE]
  for d,k in zip((bpy.data.collections,bpy.data.objects,bpy.data.meshes,bpy.data.materials),before):
   for q in [v for v in d if v not in k]:d.remove(q)
  raise
def restore_v246_west_first_training_outline(scene, asset_dir=None):
 p=Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent;guard=GUARDS
 if scene.get(STATE) is not True:raise ValueError('V246 candidate not marked installed')
 c=scene.collection.children.get(COL);check_new(c)
 old=verify(scene,guard,True)
 _clean(c)
 for o in old.values():o.hide_render=o.hide_viewport=False
 del scene[STATE]
 verify(scene,guard,False)
