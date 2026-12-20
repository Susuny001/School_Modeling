"""Display-only S1 garden-side façade skin, no old visibility or topology changes."""
from pathlib import Path
import hashlib,struct
import bpy
A='S1园侧三四层不透明三窗外饰_原位.blend'
C='安装 · V249 S1园侧三四层封闭窗饰'
F='v249_teaching_s1_opaque_garden_facade'
M={'meshes': {'V249 · S1 园侧第3层闭合外白面': {'shape': 'a07c1ce242d2b99f7bc509ea4f4b25541a5f855b22a3876ca540f6df8fe01101',
                                     'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · S1 园侧第3层原标高细红腰': {'shape': 'bca4e9e7c8b3659d26315d030f85d562ec26d679f883fdb58707f59840615720',
                                      'material': 'V249 · S1 原红腰线色'},
            'V249 · 3层窗外浅框1': {'shape': 'd1273037d79ae1a9a71b5517782c984f13634eaa9a2eef49feb1452709d360c7',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 3层窗浅槛1': {'shape': 'f0cb94a696e2533e3421f817a03d50cd4bea39e63ef40ddc4ef0cbb6ab6fe6be',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 3层窗1下反光外色（不透）': {'shape': '64dea5d87bf2c3abca5255c0258e146485f1f8dd09d6ba2f59fd345c1aa76a72',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 3层窗1上亮外色（不透）': {'shape': 'f938415c12d88797148dd54e259f7b51e22977e36dfde3c347d97eab46888a90',
                                    'material': 'V249 · S1 不透明淡上亮色'},
            'V249 · 3层窗外浅框2': {'shape': '9355206873a43c0a9ba62b6ff69126b65f10fdf5ed9dd7e581b990adce9c0aa1',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 3层窗浅槛2': {'shape': 'aa3a1324e6b3a5bbf9fd031982219ce41637e6854d352b51c83301166ce030c4',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 3层窗2下反光外色（不透）': {'shape': '2afdb5264963df003fd701a55772e7d214f27e197bf260490c71210e15bd241d',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 3层窗2上亮外色（不透）': {'shape': '690f44054e3dd750cb903f84c514d52cfbb7448b2b1ae1d23feedaf8da93324e',
                                    'material': 'V249 · S1 不透明淡上亮色'},
            'V249 · 3层窗外浅框3': {'shape': '6051537415d8e4b7389f8010d6e356346ae83f86b073551cbb90fa91efea39bc',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 3层窗浅槛3': {'shape': '369bb8ffa26e600583ed00f8f4e06e266758d17e7ba33d102daee6f0ffd1ddde',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 3层窗3下反光外色（不透）': {'shape': 'de7843e435352d3dbe4e514b655c037ae0d4ca4cac0562de9ad29cf5bb898ffe',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 3层窗3上亮外色（不透）': {'shape': 'b7d5a19386e215b460aba2bcd54523ca60a9a8c2bc032ef3b82f8691d91020a5',
                                    'material': 'V249 · S1 不透明淡上亮色'},
            'V249 · S1 园侧第4层闭合外白面': {'shape': '015b95cebcd222184a2b0fd94c3bf3d00a48c766e908ef91f68e4d4ea1d674c3',
                                     'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · S1 园侧第4层原标高细红腰': {'shape': '6266572a55cc3c6d235db25a2e0f67178f4c7d9592ebfe4ad6a160466df2a74a',
                                      'material': 'V249 · S1 原红腰线色'},
            'V249 · 4层窗外浅框1': {'shape': '5ee46805912cab6f700037c516f2a2d7ef4d6c731c37953dfc1595f2c447f7b4',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 4层窗浅槛1': {'shape': '7f8a634a4004ad37a1c94cb1555075b1cbfce8c02c1b3390871a7ebf63c1523e',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 4层窗1下反光外色（不透）': {'shape': '43637f1df694a1071727fb2d130bc633e324755750c216daff0f2fdd0286bc34',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 4层窗1上亮外色（不透）': {'shape': 'fa10c39507103119c0f81e6d78cbe4942891780c050a1bd17b042ee5cdcc0d32',
                                    'material': 'V249 · S1 不透明淡上亮色'},
            'V249 · 4层窗外浅框2': {'shape': 'f992efa450f48773667ee5b942f48188c1daaba488ed224bdd412bd12624b074',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 4层窗浅槛2': {'shape': '1af22e2e2d31d87a99eb23f480857f990c1accb7274edd28ce9cc38c00173654',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 4层窗2下反光外色（不透）': {'shape': 'b27622c5b0fd9fea03383e93e57199d3e12d6338d7d9410c490a23847f335e6f',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 4层窗2上亮外色（不透）': {'shape': '0fb1a8579d39a7ad2a49e8a86fb51c81bdfadcf619c13004b767c442ff6380b7',
                                    'material': 'V249 · S1 不透明淡上亮色'},
            'V249 · 4层窗外浅框3': {'shape': '7525a7081a5a9a983048ebf04402fa9f5d3bd4b44fc26db99214568b62663e81',
                               'material': 'V249 · S1 浅框线'},
            'V249 · 4层窗浅槛3': {'shape': '5d482c7df9d770d4f5397633a62e47937fb7d0d438addddd6d06023fa61f6e13',
                              'material': 'V249 · S1 旧色白墙闭合面'},
            'V249 · 4层窗3下反光外色（不透）': {'shape': '8fb50b9a3202054bfa0664c6c022a43a4cabf3f2a702bbd602a98354ef602f45',
                                     'material': 'V249 · S1 不透明灰蓝下窗色'},
            'V249 · 4层窗3上亮外色（不透）': {'shape': '33d1e1838e66b299cc3b3efbfda2a54071c8fdeed1feb8eef519c5998101cce3',
                                    'material': 'V249 · S1 不透明淡上亮色'}},
 'source': {'NorthEnd__901d1098': {'shape': 'b6834a6773c704f6d24287a7339fa1a6bc52490dd2361327111b8f5e893b21a5',
                                   'mat': ['TEACHING_SKETCH135_WRAPS__metal'],
                                   'polygons': 640},
            'NorthEnd__108752ed': {'shape': 'eb013c10e3a0d9f168c557561fef4950923c5f45a271991ea837cf3cba988bc9',
                                   'mat': ['TEACHING_SKETCH135_WRAPS__metal'],
                                   'polygons': 640},
            'WalkingSlab__c854f3dc': {'shape': '0d044b4c04723a8a7f51d4b9fa737cc2e7b864c95fdc00b8b8485f82dba80d27',
                                      'mat': ['TEACHING_SKETCH135_WRAPS__offwhite'],
                                      'polygons': 20},
            'WalkingSlab__1d038430': {'shape': '89961219a1d6ab6d55701113ed07f7f36d6bba3edc83867d0411a50760bbc05a',
                                      'mat': ['TEACHING_SKETCH135_WRAPS__offwhite'],
                                      'polygons': 20}},
 'palette': {'V249 · S1 旧色白墙闭合面': {'rgba': [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1],
                                   'roughness': 0.74},
             'V249 · S1 浅框线': {'rgba': [0.595, 0.61, 0.58, 1], 'roughness': 0.73},
             'V249 · S1 不透明灰蓝下窗色': {'rgba': [0.137, 0.191, 0.204, 1], 'roughness': 0.73},
             'V249 · S1 不透明淡上亮色': {'rgba': [0.181, 0.224, 0.233, 1], 'roughness': 0.73},
             'V249 · S1 原红腰线色': {'rgba': [0.28314873576164246, 0.028426039963960648, 0.024157632142305374, 1],
                                 'roughness': 0.74}}}
def mesh_hash(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
 return h.hexdigest()
def old(scene):
 bpy.context.view_layer.update()
 for n,q in M['source'].items():
  o=scene.objects.get(n)
  if o is None or o.type!='MESH' or o.hide_render or o.hide_viewport or mesh_hash(o)!=q['shape'] or len(o.data.polygons)!=q['polygons'] or [m.name for m in o.data.materials]!=q['mat']:raise ValueError('Original outer reference altered: '+n)
def finish(c,installed=False):
 if not c or set(M['meshes'])!={o.name for o in c.all_objects}:raise ValueError('Candidate components differ')
 for o in c.all_objects:
  q=M['meshes'][o.name]
  if o.type!='MESH' or not o.matrix_basis.is_identity or o.parent or len(o.modifiers) or len(o.constraints) or o.hide_render or o.hide_viewport or mesh_hash(o)!=q['shape'] or len(o.data.materials)!=1:raise ValueError('Candidate exterior object edited: '+o.name)
  m=o.data.materials[0];p=M['palette'][q['material']]
  b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
  if m.name!=q['material'] or b is None or b.inputs['Base Color'].is_linked or any(abs(x-y)>1e-6 for x,y in zip(b.inputs['Base Color'].default_value,p['rgba'])) or abs(b.inputs['Roughness'].default_value-p['roughness'])>1e-6 or b.inputs['Transmission Weight'].default_value!=0 or b.inputs['Alpha'].default_value!=1:raise ValueError('Candidate exterior color edited')
  if installed and (o.data.users!=1 or len(o.users_collection)!=1):raise ValueError('Candidate objects now shared')
def add_v249_s1_garden_facade(scene,asset_dir=None):
 if scene.get(F) or bpy.data.collections.get(C) or any(scene.objects.get(n) for n in M['meshes']) or any(bpy.data.collections.get(n) for n in ('安装 · S1西接廊园侧三层实体三窗','安装 · S1西接廊园侧四层实体三窗')):raise ValueError('Duplicate or incompatible option')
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
def restore_v249_s1_garden_facade(scene,asset_dir=None):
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
