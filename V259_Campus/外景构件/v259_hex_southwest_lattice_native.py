"""Restore only the independently confirmed 04 lattice around its existing center frame."""
from pathlib import Path
import struct,hashlib
import bpy,bmesh
SPEC={'old': '3221e739caa31258d11fb0d5397a5905e62040082ca53ea8308873e0c9c9e662', 'south': ['3f210023fcab1f96be6153e5270514498ee15dc565028769a5db080c2190841b', 'a62a8db1b7ed9fe75d6549144668168236292f2ab801147fcff2f4500ded272c'], 'southPatchName': '六角亭南面外格 · 折角与短接肋', 'new': '26ec9967b7bf1e14707e8e2d9fd016673c6cb6ce1cdece6710fe4de3e238ee35', 'faces': [82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123], 'palette': [['深朱 · 柱', [0.30946892499923706, 0.04817182570695877, 0.03433980792760849, 1.0], [0.30946892499923706, 0.04817182570695877, 0.03433980792760849, 1.0], 0.5899999737739563, 0.0, 1.0], ['赭红 · 木梁', [0.19120168685913086, 0.039546236395835876, 0.02955683507025242, 1.0], [0.19120168685913086, 0.039546236395835876, 0.02955683507025242, 1.0], 0.6299999952316284, 0.0, 1.0], ['红褐格心', [0.09530746936798096, 0.040915198624134064, 0.028426039963960648, 1.0], [0.09530746936798096, 0.040915198624134064, 0.028426039963960648, 1.0], 0.7300000190734863, 0.0, 1.0], ['彩枋青绿', [0.09084171056747437, 0.16826939582824707, 0.1384316086769104, 1.0], [0.09084171056747437, 0.16826939582824707, 0.1384316086769104, 1.0], 0.6600000262260437, 0.0, 1.0], ['彩枋靛蓝', [0.04373503103852272, 0.08228270709514618, 0.13286831974983215, 1.0], [0.04373503103852272, 0.08228270709514618, 0.13286831974983215, 1.0], 0.6600000262260437, 0.0, 1.0], ['米金线脚', [0.47353148460388184, 0.35640013217926025, 0.1946178376674652, 1.0], [0.47353148460388184, 0.35640013217926025, 0.1946178376674652, 1.0], 0.6299999952316284, 0.0, 1.0]], 'remaining': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153], 'overlap': [34, 38, 98, 99, 100, 101, 102, 105, 106, 107, 108, 109, 126, 128, 132, 134]}
NAME='上檐格栅与彩枋 04'
SOUTH='上檐格栅与彩枋 05'
COL='安装 · 六角亭西南斜面折角外格'
PIECE='六角亭西南斜面外格 · 折角与四短接肋'
ASSET='六角亭西南斜面折角外格_原位.blend'
TAG='v259_hex_southwest_lattice'
KEYS=('v259_hex04_source_mesh','v259_hex04_old_fake_user','v259_hex04_live_sig')


def matrix(o):
 return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis

def stem(x):
 m,d,n=x.rpartition('.')
 return m if d and len(n)==3 and n.isdecimal() else x

def shape(o,mesh=None):
 m=o.data if mesh is None else mesh;h=hashlib.sha256();h.update(b'hex04__exterior_v259\0')
 for r in matrix(o):h.update(struct.pack('<4f',*r))
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 for v in m.vertices:h.update(struct.pack('<3f',*v.co))
 for f in m.polygons:h.update(struct.pack(f'<{len(f.vertices)+2}I',f.material_index,len(f.vertices),*f.vertices))
 for a in m.materials:h.update(stem(a.name).encode('utf8')+b'\0')
 return h.hexdigest()

def finish(m):
 b=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
 if not b:raise ValueError('既有木格主饰面无效。')
 return [stem(m.name),list(m.diffuse_color),list(b.inputs['Base Color'].default_value),b.inputs['Roughness'].default_value,b.inputs['Metallic'].default_value,b.inputs['Alpha'].default_value]

def confirmed(s,active=False):
 if (s.get('v182_garden_finish') is not True or s.get('v234_hex_south_lattice') is not True or
     s.get('v200_landscape_ornaments') is not True):raise ValueError('原亭和正南 05 折格须先按原位安装。')
 o=s.objects.get(NAME);oldSouth=s.objects.get(SOUTH);newSouth=s.objects.get(SPEC['southPatchName'])
 if not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.constraints or o.modifiers or o.data.users!=1:
  raise ValueError('西南斜面的旧格未就绪或已被用户编辑。')
 if any(q is None or q.type!='MESH' or q.hide_render or q.hide_viewport for q in (oldSouth,newSouth)) or [shape(q)for q in (oldSouth,newSouth)]!=SPEC['south']:
  raise ValueError('正南 05 原格或已发布折角外格不匹配，保留用户当前模型。')
 current=o.data
 if active:
  if not all(k in o for k in KEYS) or shape(o)!=o[KEYS[2]]:raise ValueError('西南斜面的基准或余格有用户编辑。')
  m=bpy.data.meshes.get(o[KEYS[0]])
  if not m:raise ValueError('已保留的西南原格缺失。')
 else:
  if any(k in o for k in KEYS):raise ValueError('西南旧格回退键已被占用。')
  m=current
 if shape(o,m)!=SPEC['old'] or [finish(a) for a in m.materials]!=SPEC['palette'] or any(m.polygons[j].material_index!=2 for j in SPEC['faces']):
  raise ValueError('04 原窗框、褐木和四段短接肋基准不符。')
 return o,m

def patch_ok(o):
 if (not o or o.type!='MESH' or o.name!=PIECE or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or
     len(o.data.vertices)!=72 or len(o.data.polygons)!=128 or len(o.data.materials)!=1 or
     shape(o)!=SPEC['new']or finish(o.data.materials[0])!=SPEC['palette'][2]):
  raise ValueError('原位折框、四小短肋或木色签名不符。')
 return o

def add_v259_hex_southwest_lattice(scene,asset_dir=None):
 if TAG in scene or bpy.data.collections.get(COL) or bpy.data.objects.get(PIECE):raise ValueError('西南斜面折格已存在。')
 old,previous=confirmed(scene);fake=bool(previous.use_fake_user)
 created=None;coll=None;mat_before=set(bpy.data.materials);mesh_before=set(bpy.data.meshes);obj_before=set(bpy.data.objects)
 try:
  a=Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent
  with bpy.data.libraries.load(str(a/ASSET),link=False)as(src,dst):
   if COL not in src.collections:raise ValueError('西南折格独立原位快照缺失。')
   dst.collections=[COL]
  coll=dst.collections[0]
  if not coll or len(coll.objects)!=1 or coll.children:raise ValueError('原位快照只能包含 04 折角外格。')
  new=patch_ok(coll.objects[0]);new.data.materials[0]=previous.materials[2];patch_ok(new)
  created=previous.copy();bm=bmesh.new()
  try:
   bm.from_mesh(created);bm.faces.ensure_lookup_table();bm.faces.index_update()
   bmesh.ops.delete(bm,geom=[bm.faces[j]for j in SPEC['faces']],context='FACES_ONLY');bm.to_mesh(created)
  finally:bm.free()
  if len(created.polygons)!=126 or len(created.vertices)!=len(previous.vertices):raise ValueError('只可替换 04 的 28 个旧短肋面。')
  nextshape=shape(old,created)
  scene.collection.children.link(coll)
  previous.use_fake_user=True;old.data=created
  old[KEYS[0]]=previous.name;old[KEYS[1]]=fake;old[KEYS[2]]=nextshape
  scene[TAG]=True
  for m in set(bpy.data.materials)-mat_before:
   if not m.users:bpy.data.materials.remove(m)
  return new
 except BaseException:
  if created and old.data==created:old.data=previous
  previous.use_fake_user=fake
  for k in KEYS:
   if k in old:del old[k]
  if TAG in scene:del scene[TAG]
  for o in set(bpy.data.objects)-obj_before:bpy.data.objects.remove(o,do_unlink=True)
  if coll:bpy.data.collections.remove(coll,do_unlink=True)
  for m in set(bpy.data.meshes)-mesh_before:
   if not m.users:bpy.data.meshes.remove(m)
  for m in set(bpy.data.materials)-mat_before:
   if not m.users:bpy.data.materials.remove(m)
  raise

def restore_v259_hex_southwest_lattice(scene,asset_dir=None):
 if not scene.get(TAG):return False
 old,previous=confirmed(scene,True);new=patch_ok(scene.objects.get(PIECE));coll=bpy.data.collections.get(COL)
 if not coll or list(coll.objects)!=[new]or coll.children or new.data.materials[0]!=previous.materials[2]:
  raise ValueError('04 折格在安装后已改变，不自动删除。')
 modified=old.data;old.data=previous;previous.use_fake_user=bool(old[KEYS[1]])
 for k in KEYS:del old[k]
 tmp=new.data;bpy.data.objects.remove(new,do_unlink=True);bpy.data.collections.remove(coll,do_unlink=True)
 if not tmp.users:bpy.data.meshes.remove(tmp)
 if not modified.users:bpy.data.meshes.remove(modified)
 del scene[TAG];return True
