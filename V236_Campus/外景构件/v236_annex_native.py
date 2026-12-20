"""Install only opaque external fenestration accents; retain the two original masonry triangles."""
from pathlib import Path
from hashlib import sha256
from struct import pack
from collections import Counter
import bpy
STATE='v236_dining_annex_east_opaque_lattice'
PREVIOUS='v212_inner_plaza_and_north_annex'
ASSET='食堂小红顶附房东面八外窗格_原位.blend'
GROUP='安装 · 食堂红顶附房东面八外窗格'
CFG={'wall': 'Wall_000093__02c93153',
 'old_shape': 'b19b29a7266ba40dfe5b72ed942af53b66b251fb3575b18db4824cb2ac8d89c7',
 'wall_mat': ('white',
              (0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0),
              0.4000000059604645,
              0.0),
 'roof': 'Roof_000002__93c574f5',
 'roof_gable_mat': 'V212 · 原南山墙浅白与红窄边',
 'meshes': {'V236 · 食堂附房东外窗格 下01': ('65b0e95ed20d50bda8b981456d42c5d2eb2ce76a2ddec3b7df89c3d6d186951e',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 下02': ('07f0c931dc0cd4f15f4fae148565b897e964a73d14666322cc39f87ef4705d6b',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 下03': ('8df2abaec2e4a7edf8133416a71e28960574670a3d49dde8ba4f5132bf3f0548',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 下04': ('7be9d4b9debc7b619ddbbf12a0aa85733532e552c64a71f8a8e8862b4a74b544',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 上01': ('c8c329420c294a9d9b64a8f171d52f9d858265a966df55de6a864973a9560157',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 上02': ('fcce3ddb8d03ee4ab1a0bf619f3529765708b26442ad4e86731dcbfb1900dc16',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 上03': ('d824053d1dcd3cb7592bfa5d91f09f0bc6c5160ecc521804e0c48aa1b46433c0',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0))),
            'V236 · 食堂附房东外窗格 上04': ('c747af80574021d576a2760dcef072f153ba957328589317d74d15a299afa352',
                                    44,
                                    (('V236 · 附房旧浅灰窗框',
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      (0.34700000286102295, 0.34299999475479126, 0.32100000977516174, 1.0),
                                      0.6200000047683716,
                                      0.08500000089406967,
                                      1.0,
                                      0.0),
                                     ('V236 · 附房外窗深灰不透视饰面',
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      (0.07000000029802322, 0.08399999886751175, 0.08799999952316284, 1.0),
                                      0.5699999928474426,
                                      0.04500000178813934,
                                      1.0,
                                      0.0)))}}
def _shape(o):
 h=sha256()
 for v in o.data.vertices:h.update(pack('<3f',*(o.matrix_world@v.co)))
 for p in o.data.polygons:h.update(pack(f'<{len(p.vertices)+2}I',len(p.vertices),*p.vertices,p.material_index))
 return h.hexdigest()
def _mat_sig(m,principled=False):
 stem=m.name
 if not principled:
  base,sep,no=stem.rpartition('.')
  if sep and no.isdecimal():stem=base
 v=(stem,tuple(m.diffuse_color),m.roughness,m.metallic)
 if not principled:return v
 n=m.node_tree.nodes.get("Principled BSDF") if m.use_nodes and m.node_tree else None
 if not n or any(n.inputs[s].is_linked for s in ('Base Color','Roughness','Metallic','Alpha','Transmission Weight')):
  raise ValueError('外窗格须使用原封实饰面。')
 return v+tuple(tuple(n.inputs[s].default_value) if s=='Base Color' else n.inputs[s].default_value for s in ('Base Color','Roughness','Metallic','Alpha','Transmission Weight'))
def _source(scene):
 o=scene.objects.get(CFG['wall']);r=scene.objects.get(CFG['roof'])
 if (scene.get(PREVIOUS) is not True or not o or o.type!='MESH' or o.hide_render or o.hide_viewport
       or o.modifiers or o.constraints or _shape(o)!=CFG['old_shape']
       or len(o.data.polygons)!=2 or len(o.data.materials)!=1 or _mat_sig(o.data.materials[0])!=CFG['wall_mat']):
  raise ValueError('附房东白墙或 V212 基准不符。')
 if not r or r.type!='MESH' or r.hide_render or r.hide_viewport or len(r.data.polygons)!=6 or len(r.data.materials)!=2:
  raise ValueError('已修南山墙需要保留。')
 d=r.data.polygons[4].material_index
 if d!=1 or not r.data.materials[d].name.startswith(CFG['roof_gable_mat']):
  raise ValueError('已修的 V212 薄饰面不符。')
 return o
def _validate(g):
 if not g or g.name!=GROUP or g.children or set(o.name for o in g.objects)!=set(CFG['meshes']):
  raise ValueError('正式快照八个可编辑外窗格不齐。')
 for o in g.objects:
  sig,ns,mat=CFG['meshes'][o.name]
  if (o.type!='MESH' or o.parent or o.hide_render or o.hide_viewport or o.modifiers or o.constraints
      or _shape(o)!=sig or len(o.data.polygons)!=ns or tuple(_mat_sig(m,True)for m in o.data.materials)!=mat
      or any(v[7]!=1. or v[8]!=0. for v in mat)):
   raise ValueError('附房外窗格以外的内容不安装：'+o.name)
  used,entered=Counter(),Counter()
  for f in o.data.polygons:
   idx=tuple(f.vertices)
   for i,j in zip(idx,idx[1:]+idx[:1]):
    a,b=tuple(sorted((i,j)));used[a,b]+=1;entered[a,b]+=1 if (i,j)==(a,b) else -1
  if set(used.values())!={2} or set(entered.values())!={0}:raise ValueError('外窗格几何不闭合。')
 return g
def _discard(g):
 if not g:return
 ptr=list(g.objects);meshes=[o.data for o in ptr if o.type=='MESH'];mat={m for d in meshes for m in d.materials if m}
 bpy.data.collections.remove(g,do_unlink=True)
 for o in ptr:bpy.data.objects.remove(o,do_unlink=True)
 for m in meshes:
  if not m.users:bpy.data.meshes.remove(m)
 for m in mat:
  if not m.users:bpy.data.materials.remove(m)
def add_v236_annex_east_lattice(scene,asset_dir=None):
 if STATE in scene or bpy.data.collections.get(GROUP):raise ValueError('外窗格已安装。')
 _source(scene)
 if any(n in bpy.data.objects for n in CFG['meshes']):raise ValueError('窗格名称被占用。')
 a=Path(asset_dir or Path(__file__).parent)/ASSET
 if not a.is_file():raise ValueError('缺少外窗格原位快照。')
 g=None
 try:
  with bpy.data.libraries.load(str(a),link=False) as (src,dest):
   if GROUP not in src.collections:raise ValueError('未找到原位窗格集合。')
   dest.collections=[GROUP]
  g,=dest.collections
  _validate(g)
  scene.collection.children.link(g)
  scene[STATE]=True
  return g
 except BaseException:
  if STATE in scene:del scene[STATE]
  _discard(g)
  raise
def restore_v236_annex_east_lattice(scene):
 if scene.get(STATE) is not True:raise ValueError('本场景没有安装东面外窗格。')
 _source(scene)
 g=_validate(scene.collection.children.get(GROUP))
 _discard(g);del scene[STATE]
