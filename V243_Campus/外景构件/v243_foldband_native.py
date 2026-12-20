"""Conservative planted-bed exterior replacement. Named old parts are retained."""
import bpy, json, struct, hashlib, re
from pathlib import Path
W=Path(__file__).resolve().parent
S='安装 · F2西南折长花带'
ASSET='F2西南折长花带_原位.blend'
OLD=("GroundSurface_000282__b66f4880","Slab_000095__92a9413c")
OLD=(*OLD,*('Shrub_000096__01a44cf7', 'Shrub_000097__c5e8defe', 'Shrub_000098__823386a5', 'Shrub_000099__a2c1adcb', 'Shrub_000100__6edb35f3', 'Shrub_000101__35e97d6d', 'Shrub_000102__9c73384c', 'Shrub_000103__f988ceb4', 'Shrub_000104__2b343dad', 'Shrub_000105__3d7c3b4b', 'Shrub_000106__173b84d8', 'Shrub_000107__4f2f485b', 'Shrub_000108__a40c19f4', 'Shrub_000109__f8f5bf7e', 'Shrub_000110__a30d2f06', 'Shrub_000111__ceafd3b8', 'Shrub_000112__4d790c65'))
SUP=('GroundSurface_000276__c399b882','GroundSurface_000277__3c684a66')
NEW=('V243_F2_Foldband_Soil','V243_F2_Foldband_RoseBrick')
def matrix(o):
 return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis.copy()
def material_sig(m):
 name=re.sub(r'\.\d{3}$','',m.name)
 if name not in {'soil','brick3','plaza_light','curb','tree_leaf','tree_leaf2','tree_leaf3'}:name=m.name
 P=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes and m.node_tree else None
 if P:
  vals=[]
  for k in ('Base Color','Metallic','Roughness','Alpha'):
   socket=P.inputs[k]
   a=socket.default_value
   vals.append((list(a) if hasattr(a,'__len__') else a, sorted((l.from_node.bl_idname,l.from_socket.name) for l in socket.links)))
  return (name,bool(m.use_nodes),list(m.diffuse_color),vals)
 return (name,bool(m.use_nodes),list(m.diffuse_color),m.roughness,m.metallic)
def sig(o):
 h=hashlib.sha256();m=o.data
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 M=matrix(o)
 for x in m.vertices:h.update(struct.pack('<3f',*(M@x.co)))
 for f in m.polygons:
  h.update(struct.pack('<II',f.material_index,len(f.vertices)));h.update(struct.pack('<'+'I'*len(f.vertices),*f.vertices))
 h.update(json.dumps([material_sig(x) for x in m.materials],ensure_ascii=False).encode())
 return h.hexdigest()
def get(o):return bpy.data.objects.get(o)
K='v243_f2_foldband_backup'
NATIVE_SEALS={'original': {'GroundSurface_000282__b66f4880': 'f0b03d64e0ec2df0f5541b5186cbf570be57c87f158ec857fc6158761cca1ed2',
              'Slab_000095__92a9413c': '2e8fde7d45c3e4a2767bbbde08dce3155b828a48830cca2b302adba83fded306',
              'Shrub_000096__01a44cf7': '48f20a21e58954448dd3239e8e89628fe2624e40ca052f025f34b744ffc64803',
              'Shrub_000097__c5e8defe': 'b32b61478990111c222d835987f83c88ff996bedd935288bd26418764c8c658e',
              'Shrub_000098__823386a5': 'a0131b92fb4b0c352779f16b2f71b1bdf75bf69bb76a9ed55c9948278ae572cb',
              'Shrub_000099__a2c1adcb': 'c1a6388243a3e46c3bd3dabf0a2ca5c35327dec53f647e35b7646dc40e9ba5c9',
              'Shrub_000100__6edb35f3': '805bd03004c0ca7c1629e644bb894685ffdb46e6a627291b9e1bafd4b5b5edaa',
              'Shrub_000101__35e97d6d': '09b463c6feec44d4ff95d1d2a0bb2cce411e8c1b73e7704dba65e2e04d160a5e',
              'Shrub_000102__9c73384c': '9ee704ee68f5dd9f3deafdc461f188ad53370a2b1c125b7549208b644dc243e6',
              'Shrub_000103__f988ceb4': 'f8f782c85bd94b9390bb462f5ff9fac2c379699ec38e1cccd23afd14fb575700',
              'Shrub_000104__2b343dad': 'b45e374bcbcb3be8c139f3fba0af42ed99c3efa9463f2a7ef626197b9cf9172e',
              'Shrub_000105__3d7c3b4b': 'ff453328c51742ce4dffe59bd8a566c4f305cfa3cb7a5096996c79d1944b0418',
              'Shrub_000106__173b84d8': '016c476cdc4f694fb5860fd996f0c5411086283b0367f43de245eda2c5344a98',
              'Shrub_000107__4f2f485b': '2edcd55ef03ad3e339c4c2110e842dc6c36a1db052c692dfa797646892c29df8',
              'Shrub_000108__a40c19f4': 'f1df5b2ca6b57684a0076d4190d0e931d59e8d8aad894a5f57a4cf5811fdfbb2',
              'Shrub_000109__f8f5bf7e': 'fc3dd65ceb429c3edb7cd4adbde79b1312192255c2ded553215dacd64cde28ae',
              'Shrub_000110__a30d2f06': '6195aa6ae076d6f3839d56bf72831647a4ed81c380696b2e2f962d852b76abb4',
              'Shrub_000111__ceafd3b8': 'b2d8cb8c87eeb018b9a9fc6ba221f770b30e0484a05f17e3acd8ec46db57ed6f',
              'Shrub_000112__4d790c65': 'f10bc3b5f34e719a50bd3c780f829efad481cb6c1ef632bd89d90cf8fefc9bd9',
              'GroundSurface_000276__c399b882': 'dff1f43aa14c47ea112643155f00d19b489109e90ac2e67b785bbcabcb6f40e7',
              'GroundSurface_000277__3c684a66': '6c8931d838218ccef29a429583ddf8ea2e65af6974f5749cc9704cf76239f0ce'},
 'new': {'V243_F2_Foldband_Soil': '3163bebd931e42cdbee37df7d3a4bc4bdc37fdfdc73b98f86ead4530ee1d00a4',
         'V243_F2_Foldband_RoseBrick': 'a05688dab126748cca14fa7f6c54d0f9f428f8c6ee834071fff234fe2cc18d2e'}}
FILE_SHA='bb15abc15e48fbf0d7650b4c4de1360c06c333d07a7fbbf04bd4d0df3a1849dd'
def unchanged(D):
 return all((o:=get(n)) is not None and o.type=='MESH' and sig(o)==v for n,v in D['original'].items())
def exact(C,D):
 return (len(C.children)==0 and set(o.name for o in C.objects)==set(D['new'])
         and all(o.type=='MESH' and o.parent is None and not o.modifiers and not o.constraints and not o.hide_viewport and not o.hide_render
                 and o.matrix_basis.is_identity and sig(o)==D['new'][o.name] and len(o.users_collection)==1 for o in C.objects))
def state(o):
 return [bool(o.hide_viewport),bool(o.hide_render)]
def apply_state(o, v):
 o.hide_viewport,o.hide_render=v
def add_v243_foldband(scene,asset_dir=None):
 d=Path(asset_dir or W)
 D=NATIVE_SEALS
 if not (d/ASSET).is_file() or hashlib.sha256((d/ASSET).read_bytes()).hexdigest()!=FILE_SHA:return False
 if K in scene or S in bpy.data.collections or any(get(n) is not None for n in NEW) or not unchanged(D):return False
 C=None; backup={n:state(get(n))for n in OLD}
 orig={kind:set(getattr(bpy.data,kind))for kind in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False) as (a,b):
   if S not in a.collections:raise ValueError('missing foldband asset')
   b.collections=[S]
  C=b.collections[0]
  for n,old in zip(NEW,OLD):
   o=C.objects.get(n)
   m=get(old).data.materials[0]
   if o is None or len(o.data.materials)!=1 or material_sig(o.data.materials[0])!=material_sig(m):raise ValueError('raw material mismatch')
   o.data.materials[0]=m
  for material in set(bpy.data.materials)-orig["materials"]:
   if material.users==0:bpy.data.materials.remove(material)
  if not exact(C,D):raise ValueError('foldband signature changed')
  scene.collection.children.link(C)
  for n in OLD:apply_state(get(n),[True,True])
  scene[K]=json.dumps(backup,sort_keys=True)
  return True
 except Exception:
  for n,v in backup.items():apply_state(get(n),v)
  if K in scene:del scene[K]
  for kind,oldset in orig.items():
   block=getattr(bpy.data,kind)
   for o in set(block)-oldset:block.remove(o,do_unlink=True)
  return False
def restore_v243_foldband(scene,asset_dir=None):
 try: D=NATIVE_SEALS; backup=json.loads(scene.get(K,'null'))
 except Exception:return False
 C=bpy.data.collections.get(S)
 if C is None or S not in scene.collection.children or not unchanged(D) or not exact(C,D):return False
 if not isinstance(backup,dict) or set(backup)!=set(OLD) or any(not isinstance(v,list) or len(v)!=2 or any(type(t) is not bool for t in v) for v in backup.values()):return False
 if any(state(get(n))!=[True,True] for n in OLD):return False
 meshes=[]
 for o in list(C.objects):
  meshes.append(o.data);bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.collections.remove(C)
 for m in meshes:
  if not m.users:bpy.data.meshes.remove(m)
 for n,v in backup.items():apply_state(get(n),v)
 del scene[K]
 return True
