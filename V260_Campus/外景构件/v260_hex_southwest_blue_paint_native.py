"""V260: one original 04 painted blue board; replace its placeholder strip with two flat color traces."""
from pathlib import Path
import bpy,bmesh,hashlib,struct
SPEC={'base': '66422bf052a486f0e9d23b4d33e4d3e6fc715582b034c573dd0d58e61deff2f9', 'palette': [['深朱 · 柱', [0.30946892499923706, 0.04817182570695877, 0.03433980792760849, 1.0], [0.30946892499923706, 0.04817182570695877, 0.03433980792760849, 1.0], 0.5899999737739563, 0.0, 1.0], ['赭红 · 木梁', [0.19120168685913086, 0.039546236395835876, 0.02955683507025242, 1.0], [0.19120168685913086, 0.039546236395835876, 0.02955683507025242, 1.0], 0.6299999952316284, 0.0, 1.0], ['红褐格心', [0.09530746936798096, 0.040915198624134064, 0.028426039963960648, 1.0], [0.09530746936798096, 0.040915198624134064, 0.028426039963960648, 1.0], 0.7300000190734863, 0.0, 1.0], ['彩枋青绿', [0.09084171056747437, 0.16826939582824707, 0.1384316086769104, 1.0], [0.09084171056747437, 0.16826939582824707, 0.1384316086769104, 1.0], 0.6600000262260437, 0.0, 1.0], ['彩枋靛蓝', [0.04373503103852272, 0.08228270709514618, 0.13286831974983215, 1.0], [0.04373503103852272, 0.08228270709514618, 0.13286831974983215, 1.0], 0.6600000262260437, 0.0, 1.0], ['米金线脚', [0.47353148460388184, 0.35640013217926025, 0.1946178376674652, 1.0], [0.47353148460388184, 0.35640013217926025, 0.1946178376674652, 1.0], 0.6299999952316284, 0.0, 1.0]], 'cut': [120, 121, 122, 123, 124, 125], 'keep': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119], 'art': {'六角亭 04 · 蓝枋下沿外浅弧': {'shape': 'd5ef706db9685c1af0e4b3b6f39288cea0075bde3c85ee4f78ae8de3c65f0cbd', 'material': ['V260 · 蓝枋浅外弧', [0.34605517983436584, 0.32205960154533386, 0.2622302174568176, 1.0], [0.34605517983436584, 0.32205960154533386, 0.2622302174568176, 1.0], 0.8799999952316284, 0.0, 1.0]}, '六角亭 04 · 蓝枋下沿内浅弧': {'shape': '34d63ced92725e0d6456c2278bd9de2a8848052044e0f45be9664157a4bef32a', 'material': ['V260 · 蓝枋浅内弧', [0.29681864380836487, 0.2770552933216095, 0.2310815006494522, 1.0], [0.29681864380836487, 0.2770552933216095, 0.2310815006494522, 1.0], 0.8799999952316284, 0.0, 1.0]}}, 'retain': {'六角亭西南斜面外格 · 折角与四短接肋': '4d447ecf450d92f6cad6004f2cdd3985dfe346692a0042497285faf060f7616d', '上檐格栅与彩枋 05': '98e42c7197dc3922b04121ad04d5e2a939581c24284e60107b34e285c2b8e7e4', '六角亭南面外格 · 折角与短接肋': '16b251045b551a4b5e9476a89b3a45dadf9881848f30493f2c4bf446753f35a0', 'V250_HexSouth_PaintedGround': '92e3d93b255fab5add764643fe7a346ae26a8d3f3117bcd9efc7d67ebe00394c', 'V250_HexSouth_PaintedCrest': '471ce266827e3d087398e9d9d93d328d46fa02552c80b45664357ae1dc223d38'}}
NAME='上檐格栅与彩枋 04'
TAG='v260_hex_southwest_blue_paint'
COL='安装 · 六角亭西南 04 蓝枋两道浅弧'
REF='原位参考 · 04 原蓝板'
ASSET='六角亭西南蓝枋两道浅弧_原位.blend'
KEYS=('v260_blue04_source','v260_blue04_old_fake_user','v260_blue04_installed_mesh')


def matrix(o):
 return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis

def stem(x):
 h,t,n=x.rpartition('.')
 return h if t and len(n)==3 and n.isdecimal() else x

def raw_finish(m):
 a=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
 if not a or any(a.inputs[k].is_linked for k in ('Base Color','Roughness','Metallic','Alpha')):raise ValueError('原枋或彩弧饰面基准变更。')
 return [stem(m.name),list(m.diffuse_color),list(a.inputs['Base Color'].default_value),a.inputs['Roughness'].default_value,a.inputs['Metallic'].default_value,a.inputs['Alpha'].default_value]

def shape(o,m=None):
 if m is None:m=o.data
 h=hashlib.sha256();h.update(b'v260_blue04_flat_paint\0')
 for a in matrix(o):h.update(struct.pack('<4f',*a))
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 for v in m.vertices:h.update(struct.pack('<3f',*v.co))
 for f in m.polygons:h.update(struct.pack('<'+str(2+len(f.vertices))+'I',f.material_index,len(f.vertices),*f.vertices))
 for p in m.materials:h.update(stem(p.name).encode('utf8')+b'\0')
 return h.hexdigest()

def base(s,installed):
 o=s.objects.get(NAME)
 if s.get('v259_hex_southwest_lattice') is not True or not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or o.data.users!=1:
  raise ValueError('需保留原 04 蓝枋与已签发的 V259 木格。')
 for k,h in SPEC['retain'].items():
  x=s.objects.get(k)
  if not x or x.type!='MESH' or x.hide_render or x.hide_viewport or shape(x)!=h:raise ValueError('西南木格或相邻正南 05 已改变，保留原状。')
 if installed:
  if any(k not in o for k in KEYS) or shape(o)!=o[KEYS[2]]:raise ValueError('安装后余枋已被编辑，不自动撤回。')
  m=bpy.data.meshes.get(o[KEYS[0]])
  if not m:raise ValueError('原直线脚回退数据未找到。')
 else:
  if any(k in o for k in KEYS):raise ValueError('原蓝枋的回退槽被占用。')
  m=o.data
 if shape(o,m)!=SPEC['base'] or [raw_finish(x)for x in m.materials]!=SPEC['palette'] or [q.index for q in m.polygons if q.material_index==5]!=SPEC['cut']:
  raise ValueError('只允许换 04 的六面旧奶黄色线脚。')
 return o,m

def art(c):
 if not c or c.children or c.hide_render or c.hide_viewport or set(c.objects.keys())!=set(SPEC['art']):raise ValueError('原位快照未提供两道独立浅弧。')
 for o in c.objects:
  p=SPEC['art'][o.name]
  if (o.type!='MESH' or o.hide_render or o.hide_viewport or len(o.users_collection)!=1 or o.visible_shadow or o.modifiers or o.constraints or
      len(o.data.vertices)!=98 or len(o.data.polygons)!=96 or shape(o)!=p['shape'] or len(o.data.materials)!=1 or raw_finish(o.data.materials[0])!=p['material']):
   raise ValueError('原位薄彩弧的几何或饰面签名有变化。')
 return c

def add_v260_hex_southwest_blue_paint(scene,asset_dir=None):
 if TAG in scene or COL in bpy.data.collections or any(n in bpy.data.objects for n in SPEC['art']):raise ValueError('西南 04 蓝枋浅弧已装。')
 o,old=base(scene,False);flag=bool(old.use_fake_user);dst=None;c=None
 track={k:set(getattr(bpy.data,k))for k in ('objects','collections','meshes','materials')}
 try:
  p=Path(asset_dir)if asset_dir is not None else Path(__file__).resolve().parent
  with bpy.data.libraries.load(str(p/ASSET),link=False)as(a,b):
   if COL not in a.collections:raise ValueError('独立 04 蓝枋改动快照缺失。')
   b.collections=[COL]
  c=art(b.collections[0]);dst=old.copy()
  bn=bmesh.new()
  try:
   bn.from_mesh(dst);bn.faces.ensure_lookup_table();bn.faces.index_update()
   bmesh.ops.delete(bn,geom=[bn.faces[j]for j in SPEC['cut']],context='FACES_ONLY');bn.to_mesh(dst)
  finally:bn.free()
  if len(dst.polygons)!=120 or len(dst.vertices)!=len(old.vertices):raise ValueError('误触原木格或原蓝板。')
  stamp=shape(o,dst);scene.collection.children.link(c);old.use_fake_user=True;o.data=dst
  o[KEYS[0]]=old.name;o[KEYS[1]]=flag;o[KEYS[2]]=stamp;scene[TAG]=True
  return c
 except BaseException:
  if dst and o.data==dst:o.data=old
  old.use_fake_user=flag
  for k in KEYS:
   if k in o:del o[k]
  if TAG in scene:del scene[TAG]
  for k in track:
   coll=getattr(bpy.data,k)
   for x in set(coll)-track[k]:coll.remove(x,do_unlink=True)
  raise

def restore_v260_hex_southwest_blue_paint(scene,asset_dir=None):
 if not scene.get(TAG):return False
 o,old=base(scene,True);c=art(bpy.data.collections.get(COL));dst=o.data
 o.data=old;old.use_fake_user=bool(o[KEYS[1]])
 for k in KEYS:del o[k]
 names=set(SPEC['art']);assets=[q.data for q in c.objects];colors={m for d in assets for m in d.materials}
 for q in list(c.objects):bpy.data.objects.remove(q,do_unlink=True)
 bpy.data.collections.remove(c,do_unlink=True)
 for a in [*assets,dst]:
  if not a.users:bpy.data.meshes.remove(a)
 for a in colors:
  if not a.users:bpy.data.materials.remove(a)
 del scene[TAG];return True
