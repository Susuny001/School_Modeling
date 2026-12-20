"""Selected exterior planter, add-only and fails closed."""
import hashlib,json,struct
from pathlib import Path
import bpy
W=Path(__file__).resolve().parent
S='安装 · 西侧第四外柱贴边花槽'
ASSET='教学楼西侧单盆白边花槽_原位.blend'
NATIVE_SEALS={'original': {'Slab_000037__fce5140a': '45c3eeee970842182ce56ceb23a65d72aed569ed3d4f6fdf9f679654b222f827',
              'Slab_000001__877c38ca': '2b01de34bed1ff0f4f51fd8e3d229b472662261c154f7715d2c6340698521c41'},
 'new': {'花槽 · 槽底托板': '6d8ef6e792578a3be33ab6b9c6bd0528d580b76f0a36c4824f943dd9b9516e0c',
         '花槽 · 白色前缘': 'b1fc6559a030600c52c27029c53f3d23cf5e75f14368546832dc49dd1808bc75',
         '花槽 · 白色短端甲': '67c4bbefce05beba479a8df008edc1d04a2b1f156cfce3913439b24737cd77da',
         '花槽 · 白色短端乙': 'b5ede6d88782f3ee7159e9b9642433b01fc9cc86e876506ed49896344fb29ab2',
         '花槽 · 深色栽植基衬': 'afe9173a2ceaa860fe337851e48e84ea09f4788d141f2cd8f39e96a25ee34a5e',
         '花槽 · 矮绿枝团 01': 'b00f6036579cce9bcb9acbe8522b06b57702ed6c10ca7dab3ea0397984cb2154',
         '花槽 · 矮绿枝团 02': 'dea79fd97cdbf0366fd69f9e136ff26cde29ce3e03526e01da405c63aa92df2f',
         '花槽 · 矮绿枝团 03': '702aa5ddf3935010639e844204934266af5c8c0bf7efa255305b9a017737bb39',
         '花槽 · 矮绿枝团 04': 'c83a173e8b8f8cddfc8e53f7af6be2819848035f7c1eefe774ce16da8339c86e',
         '花槽 · 矮绿枝团 05': '682052d857a039a4a11e2cef27659b4cdafdde7809884e1464a234898f81fde6'}}
FILE_SHA='83b2abc5483270045f0688678c74576b4b4ce6dd5fa628e5f35b0abb1a536ad1'
ACTIVE='v242_planter_preserve_materials'
def sig(o):
 h=hashlib.sha256();m=o.data
 h.update(struct.pack('<2I',len(m.vertices),len(m.polygons)))
 for q in m.vertices:h.update(struct.pack('<3f',*(o.matrix_world@q.co)))
 for f in m.polygons:
  h.update(struct.pack('<II',f.material_index,len(f.vertices)));h.update(struct.pack('<'+'I'*len(f.vertices),*f.vertices))
 h.update(json.dumps([p.name for p in m.materials],ensure_ascii=False).encode())
 return h.hexdigest()
def guards(D):
 return all((o:=bpy.data.objects.get(n)) is not None and o.type=='MESH' and sig(o)==v for n,v in D['original'].items())
def material_stamp(C):
 vals=[]
 for m in sorted({m for o in C.objects for m in o.data.materials if m},key=lambda q:q.name):
  q=m.node_tree
  p=q.nodes.get('Principled BSDF') if q else None
  if not p:return ''
  vals.append((m.name,list(m.diffuse_color),list(p.inputs['Base Color'].default_value),p.inputs['Roughness'].default_value,p.inputs['Metallic'].default_value,
    tuple((n.name,n.bl_idname)for n in sorted(q.nodes,key=lambda n:n.name)),
    tuple(sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier)for l in q.links))))
 return hashlib.sha256(json.dumps(vals,separators=(',',':')).encode()).hexdigest()
def add_v242_single_planter(scene,asset_dir=None):
 d=Path(asset_dir or W);D=NATIVE_SEALS
 bpy.context.view_layer.update()
 if S in bpy.data.collections or scene.get(ACTIVE) or not guards(D):return False
 if not (d/ASSET).is_file() or hashlib.sha256((d/ASSET).read_bytes()).hexdigest()!=FILE_SHA:return False
 oo=set(bpy.data.objects);cc=set(bpy.data.collections)
 try:
  with bpy.data.libraries.load(str(d/ASSET),link=False) as (a,b):
   if S not in a.collections:raise ValueError('缺花槽原位集合')
   b.collections=[S]
  C=b.collections[0]
  if C is None or set(o.name for o in C.objects)!=set(D['new']) or any(sig(o)!=D['new'][o.name] for o in C.objects):raise ValueError('新花槽签名不符')
  scene.collection.children.link(C);scene[ACTIVE]=material_stamp(C);return True
 except Exception:
  for g in set(bpy.data.collections)-cc:bpy.data.collections.remove(g)
  for o in set(bpy.data.objects)-oo:bpy.data.objects.remove(o,do_unlink=True)
  return False
def restore_v242_single_planter(scene,asset_dir=None):
 d=Path(asset_dir or W);D=NATIVE_SEALS
 C=bpy.data.collections.get(S)
 if C is None or C.name not in scene.collection.children or len(C.children) or set(o.name for o in C.objects)!=set(D['new']) or any(sig(o)!=D['new'][o.name] or len(o.users_collection)!=1 for o in C.objects):return False
 if scene.get(ACTIVE)!=material_stamp(C):return False
 mats={m for o in C.objects for m in o.data.materials if m}
 for o in list(C.objects):
  m=o.data;bpy.data.objects.remove(o,do_unlink=True)
  if m.users==0:bpy.data.meshes.remove(m)
 bpy.data.collections.remove(C)
 for m in mats:
  if m.users==0:bpy.data.materials.remove(m)
 if ACTIVE in scene:del scene[ACTIVE]
 return True
