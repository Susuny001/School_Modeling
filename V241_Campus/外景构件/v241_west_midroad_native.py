"""V241 material-only update; no mesh or object transforms edited."""
import bpy,hashlib,json
from pathlib import Path
W=Path(__file__).resolve().parent
S='v241_north_pad_west_surface'
COAT='V241 · 北组既有西段灰面'
ASSET='北组球台旁既有西段暖灰_原位.blend'
SEALS={'road': 'GroundSurface_000264__17a8def7',
 'curb': 'GroundSurface_000265__4d6b3614',
 'geometry': '794334f19137f3c01a868b71a6ea8b4a58166d757db966411524d75648deee25',
 'curbGeometry': '21f0c89c0c331013abcfe5d05d36578b4086593b619134b380ad33d2c413ac10',
 'oldName': 'V215 · 北组球台旁旧路暖灰',
 'oldGraph': '51156f0019b173753997a93de4c301392d500c66ff001850ebf0bd3f7da3aa87',
 'newGraph': '5efbc304bcb8729797d30aadbc3498f3fb1813a4e9b3f5b90f85654fe6221952',
 'fade': [-91.25, -88.0]}
def sha(v):return hashlib.sha256(json.dumps(v,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def geom(o):return sha([list(map(list,o.matrix_world)),[list(v.co) for v in o.data.vertices],[list(p.vertices) for p in o.data.polygons],[p.material_index for p in o.data.polygons]])
def stock(value):
 if isinstance(value,(float,int,str,bool)):return value
 try:return list(value)
 except TypeError:return str(value)
def material(m):
 N=m.node_tree.nodes;L=m.node_tree.links
 return sha([list(m.diffuse_color),[[n.name,n.type,getattr(n,'interpolation_type',''),getattr(n,'clamp',None),getattr(n,'operation',''),[[i.identifier,stock(i.default_value)] for i in n.inputs if hasattr(i,'default_value')]] for n in N],sorted([[q.from_node.name,q.from_socket.identifier,q.to_node.name,q.to_socket.identifier] for q in L])])
def _refs(d):
 D=SEALS
 o=bpy.data.objects.get(D['road']);c=bpy.data.objects.get(D['curb'])
 if o is None or c is None or o.type!='MESH' or c.type!='MESH' or o.data.users!=1 or len(o.data.materials)!=2:return None,D
 if geom(o)!=D['geometry'] or geom(c)!=D['curbGeometry'] or o.data.materials[0].name!='path_light':return None,D
 return o,D
def add_v241_north_pad_west_surface(scene,asset_dir=None):
 d=Path(asset_dir or W);o,D=_refs(d)
 if o is None or scene.get(S) or COAT in bpy.data.materials:return False
 orig=o.data.materials[1]
 if orig is None or orig.name!=D['oldName'] or material(orig)!=D['oldGraph']:return False
 oldFake=orig.use_fake_user
 M=orig.copy();M.name=COAT;M.use_fake_user=False
 try:
  n=M.node_tree.nodes['Map Range'];n.inputs['From Min'].default_value=D['fade'][0];n.inputs['From Max'].default_value=D['fade'][1]
  if material(M)!=D['newGraph']:raise ValueError('候选着色图不符')
  orig.use_fake_user=True
  o.data.materials[1]=M
  scene[S]=int(oldFake)+1
  return True
 except Exception:
  o.data.materials[1]=orig;orig.use_fake_user=oldFake
  if S in scene:del scene[S]
  bpy.data.materials.remove(M)
  return False
def restore_v241_north_pad_west_surface(scene,asset_dir=None):
 d=Path(asset_dir or W);o,D=_refs(d)
 if o is None or not scene.get(S):return False
 M=o.data.materials[1];orig=bpy.data.materials.get(D['oldName'])
 if M is None or M.name!=COAT or material(M)!=D['newGraph'] or M.users!=1 or orig is None or material(orig)!=D['oldGraph']:return False
 oldFake=bool(int(scene[S])-1)
 o.data.materials[1]=orig;orig.use_fake_user=oldFake;del scene[S];bpy.data.materials.remove(M);return True
