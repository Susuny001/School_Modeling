"""Conservative planted-bed exterior replacement. Named old parts are retained."""
import bpy, json, struct, hashlib, re
from pathlib import Path
W=Path(__file__).resolve().parent
S='安装 · F2西北L形植带'
ASSET='F2西北L形植带_原位.blend'
CARRIERS=('GroundSurface_000279__17e227d4','Slab_000092__84af4438','GroundSurface_000280__9ab513b1','Slab_000093__2b7ba4a0')
SUP=('GroundSurface_000276__c399b882','GroundSurface_000277__3c684a66')
NEW=('V245_F2_NorthL_Soil','V245_F2_NorthL_RoseBrick')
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
K='v245_f2_lbed_backup'
NATIVE_SEALS={'old': ['GroundSurface_000279__17e227d4',
         'Slab_000092__84af4438',
         'GroundSurface_000280__9ab513b1',
         'Slab_000093__2b7ba4a0',
         'Shrub_000031__2a9f8992',
         'Shrub_000032__4fb13bf4',
         'Shrub_000033__a310a50c',
         'Shrub_000034__b1e7caf1',
         'Shrub_000035__73fa3ddd',
         'Shrub_000036__7f49d623',
         'Shrub_000037__a6302639',
         'Shrub_000038__fe94c1a3',
         'Shrub_000039__6a0adb3a',
         'Shrub_000040__dec16107',
         'Shrub_000041__cee19410',
         'Shrub_000042__f8e45605',
         'Shrub_000043__8a321f1a',
         'Shrub_000044__dc77d1f5',
         'Shrub_000045__7f94d318',
         'Shrub_000046__b69b90ae',
         'Shrub_000047__5310a0c8',
         'Shrub_000048__6d36fa1e',
         'Shrub_000049__a1feec81',
         'Shrub_000050__1bea5b3e',
         'Shrub_000051__1e2cb7ee',
         'Shrub_000052__43985b76',
         'Shrub_000053__1781dc09',
         'Shrub_000054__7166a997',
         'Shrub_000055__330a342e',
         'Shrub_000056__25079e19',
         'Shrub_000057__9489d70d',
         'Shrub_000058__831c59a2',
         'Shrub_000059__2110a889',
         'Shrub_000060__d6742f31',
         'Shrub_000061__3fd1aaf5',
         'Shrub_000062__e20a5fc4',
         'Shrub_000063__dfe0491a',
         'Shrub_000064__266095ae',
         'Shrub_000065__6c0ceafe',
         'Shrub_000066__31969f93',
         'Shrub_000067__c14a6c02',
         'Shrub_000068__f5d3b201',
         'Shrub_000069__64802866',
         'Shrub_000070__c7853ad2',
         'Shrub_000071__a2f2de7f',
         'Shrub_000072__9c937550',
         'Shrub_000073__95f5d3fa',
         'Shrub_000074__23cc3f46',
         'Shrub_000075__161bf076'],
 'original': {'GroundSurface_000279__17e227d4': '585a06d8a8e9cc5192780f9a0070aad7a78039674647bd3141a930f489ab19fb',
              'Slab_000092__84af4438': 'ed8491dcf4b6fe4c1651a3d18814a4e023f86e36d97bae9b58f04c90ae5a3e0e',
              'GroundSurface_000280__9ab513b1': '30e6550e49be7f60c8b962e16c5f814af149db5fb2b974138bd5fcc47aecc73a',
              'Slab_000093__2b7ba4a0': '68e489ce2f54c6df0bca065decaaab1bce0801fc1c7601bbde24cabaeac021b8',
              'Shrub_000031__2a9f8992': 'a1a37022f5061ec81a80667a19f440c09eaa8a037931a4799352819a080874ca',
              'Shrub_000032__4fb13bf4': 'b642bc645308f60106caf5e0c955fee4b073b60a7739baaa094ac06ca3b3d837',
              'Shrub_000033__a310a50c': '93dc675a4c2534094811dd4d3585ae678d082806f78ef8e511d5825974914b26',
              'Shrub_000034__b1e7caf1': '062740a4e23fa2c23a8a8b72c40a9905a28f63495feaa52d6d6ba91e94af8380',
              'Shrub_000035__73fa3ddd': 'cb7b439f2caf8578e6ef489d015a5cf5060793701a400c9517dcb0b53bce7861',
              'Shrub_000036__7f49d623': '2231e41b68c78c5cea8e6540f833975a416c97fffd2df6933b619feb82573e10',
              'Shrub_000037__a6302639': '0295aef7c5428ecd0a4a571fcd9e70e46d7114d013eeb0bad5b3fd3f74d33c88',
              'Shrub_000038__fe94c1a3': '1f864b5626b7543d4a4cf439e455a213fbf1253e6f7af89ae463a70262613ebd',
              'Shrub_000039__6a0adb3a': '308c9b9e5564304574ab2aaed0a940bbd4344e10655aebed7b66a028ffeea1b7',
              'Shrub_000040__dec16107': '63b854ade07971e5bde04b0412ce6381088128431ce03664969f4bd84636be65',
              'Shrub_000041__cee19410': '8a80bd77c6d4f5a35cd9a386da5fed9407e04d4801364618b70150646acdd062',
              'Shrub_000042__f8e45605': '05ead778870569f31b1cc66521c362ce710a2bf88dbf82efdc00c47b9055228d',
              'Shrub_000043__8a321f1a': 'b42ef65f6e7263b5274ed107fa4cc601ee2f13d776c59dc10aea26e35871eb61',
              'Shrub_000044__dc77d1f5': '29ffc34f61c9f128913efec2ab248799421f75ff6f453e1690af0a937b1ea60f',
              'Shrub_000045__7f94d318': 'c3c9b08a85d7fb66b06a0ee888dc58d9c93afbc126ad07efb2afb9e6fbf57e56',
              'Shrub_000046__b69b90ae': 'bfda9cb472c08c8b68ae3cc0c701ccc0ce5dc2f135bc53b2796227941ef7f642',
              'Shrub_000047__5310a0c8': '74c0e2fb704f63c1f7c5dda36a94b361ab072235761212575de909bc3c368b2c',
              'Shrub_000048__6d36fa1e': '245d348b32ee5efae03fcb94dc63590251bf4ef1b825cbc87f5720dc9c6eb4d0',
              'Shrub_000049__a1feec81': 'ae7ab78df3e8ecefbd4eb64a0cf61d44291cb8b5a7f7faf4b3875cb5ff0079ae',
              'Shrub_000050__1bea5b3e': 'bd7aef6f095f1ae4b00adf91d37cd15f4b382b1941d801363a0fff2f6d21845e',
              'Shrub_000051__1e2cb7ee': '4ef103bddc37eea04556c734e73c02b87f2c1541b9e94ea99f7732e8b8c7a870',
              'Shrub_000052__43985b76': 'edb006156508822619334ab273eda6af0272f2112a28fe5d9a9faa650583648e',
              'Shrub_000053__1781dc09': '51e1ac4bb21a8e1b648e62c693df94177e96740fc5ec63e02a889ffb30a9901c',
              'Shrub_000054__7166a997': '27bc79b465b9ec78b807400ce443a55e2fcba49ced524b33a3728cf22cb03575',
              'Shrub_000055__330a342e': '5232d689ac38ad2589ab4799985c3f34eb9c8bed360e137f9b98b65fd1e804bd',
              'Shrub_000056__25079e19': 'e5535120acd6ff40cc74bfb61d9784258353b5c8b3c435ed51929258b359c521',
              'Shrub_000057__9489d70d': '8ff19708c87035ac5b376e888a1fc13ad68c57ac62d04b76fca4ad52b03d9194',
              'Shrub_000058__831c59a2': '245c81e8af66af82e95c92f986a7a50d39c97d35c674075682fa674ab3eafe84',
              'Shrub_000059__2110a889': 'd3f1ef6a37d4dd1c5bdc102cebcb7168cf691d6fc9195e80c1493364a1e89020',
              'Shrub_000060__d6742f31': 'ee365a06ba072c3f113bf9e228edcb12e2f8d2632b1749deacb758f381813f89',
              'Shrub_000061__3fd1aaf5': '2075bc6d350e0a9ec6a07a284afdb8a77003e796019d9949f5fb12cb75f03328',
              'Shrub_000062__e20a5fc4': 'b5ec28b784998ab3ebd18df5d9b76c169398015f569b295353b32685f0c701fb',
              'Shrub_000063__dfe0491a': '880cf7ebc296dc02f99bab4c435528959b4ef0bcca1988cedf6bc0efdd6cb10f',
              'Shrub_000064__266095ae': 'f9dcc663a1897243fa9d8f123b13cc36205951affbeddf50c75aca4752f2205a',
              'Shrub_000065__6c0ceafe': '324e0073809468df29a7f7596a5f9e9fcf3cf82f9b860b457cd7d47b38d72875',
              'Shrub_000066__31969f93': '500a63d2ec538548907fb035fe437c9b0a5377cf4510a46c5532ff8cf0edd937',
              'Shrub_000067__c14a6c02': 'b8e0cc84789f5b40b99ba6e0826ffa57cd7214f45a89bd3d810c4667482fa25a',
              'Shrub_000068__f5d3b201': '641f0bbfe8dcb5c7ea1bed08664aac97ddd414b6b81384b961ecc781e11f49d0',
              'Shrub_000069__64802866': 'd58eeb1c23f2a25b7c0aeb8f8467992b877d525d381be57e4dd1ce4f548b6257',
              'Shrub_000070__c7853ad2': 'ef5e5b0c53d4bc8238b91fc2bb56602977e45858d614dc6cfb8bf88ec5ed0432',
              'Shrub_000071__a2f2de7f': '698a0a0ba90ad33815d27888cfc1a8adb11b60d903bcb483173487fdaa5a6c2f',
              'Shrub_000072__9c937550': 'bb9fed4c7f369b50ee6e6e0e1292b35e343ef9510d328e407711f98628ee99b8',
              'Shrub_000073__95f5d3fa': '303d42fa2da3a1d482893b924a766683fbb806b56f3443c687281e67749b57d7',
              'Shrub_000074__23cc3f46': '4233763d199ac9291fd84f65ef6bbbe1eb1283f0bc1e0a0af0d10623e2e9e51a',
              'Shrub_000075__161bf076': '2025d2c8b025ae928048a035b8ad785befae62ac22c20d7e79cc51f30e7580c1',
              'GroundSurface_000276__c399b882': 'dff1f43aa14c47ea112643155f00d19b489109e90ac2e67b785bbcabcb6f40e7',
              'GroundSurface_000277__3c684a66': '6c8931d838218ccef29a429583ddf8ea2e65af6974f5749cc9704cf76239f0ce'},
 'new': {'V245_F2_NorthL_Soil': 'c766a98a73608575a0bb7c2a230c671480837028877e3a3902832bc3f3126074',
         'V245_F2_NorthL_RoseBrick': 'ea4c0588fc37ee93a183f5ad986b24b376cdf329a1392355486abc55a7e97f62'}}
FILE_SHA='f8d6a15d8d794c8db38c2940465cac785ec9ce9c3cd144129e37455ea061fdd2'
def old(D):
 L=tuple(D['old'])
 if len(L)!=49 or tuple(L[:4])!=CARRIERS or set(L)!=set(D['original'])-set(SUP) or any(not n.startswith('Shrub_') for n in L[4:]):raise ValueError('original scope invalid')
 return L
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
def add_v245_f2_lbed(scene,asset_dir=None):
 d=Path(asset_dir or W)
 D=NATIVE_SEALS;OLD=old(D)
 if not (d/ASSET).is_file() or hashlib.sha256((d/ASSET).read_bytes()).hexdigest()!=FILE_SHA:return False
 if any(n not in scene.objects for n in D['original']):return False
 if K in scene or S in bpy.data.collections or any(get(n) is not None for n in NEW) or not unchanged(D):return False
 C=None; backup={n:state(get(n))for n in OLD}
 orig={kind:set(getattr(bpy.data,kind))for kind in ('collections','objects','meshes','materials')}
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False) as (a,b):
   if S not in a.collections:raise ValueError('missing foldband asset')
   b.collections=[S]
  C=b.collections[0]
  for n,src_name in zip(NEW,OLD):
   o=C.objects.get(n)
   m=get(src_name).data.materials[0]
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
def restore_v245_f2_lbed(scene,asset_dir=None):
 try: D=NATIVE_SEALS; OLD=old(D); backup=json.loads(scene.get(K,'null'))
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
