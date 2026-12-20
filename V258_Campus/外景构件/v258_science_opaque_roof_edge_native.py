"""V258: suppress coplanar, plaster-covered roof side portions, retaining the complete native solid."""
from pathlib import Path
import bpy,hashlib,json,struct
SPEC={'scope': [[73.20999908447266, -24.799999237060547, -3.608], [73.20999908447266, 4.264, 23.565], [73.20999908447266, 24.437, 37.45999526977539], [76.80000305175781, -99.972, -24.799999237060547]], 'native': {'name': 'V219 · 原科学楼连续屋面与首段封底槽', 'shape': '082cd5351dfbdec23ea2024d64d48fc7560a583d365bb14a5a93679e2e0a011c', 'verts': 84, 'faces': 164, 'materials': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'plan': [[98, [3]], [99, [3]], [100, [3]], [101, [3]], [102, [3]], [103, [3]], [104, [3]], [105, [3]], [106, [3]], [107, [3]], [108, [3]], [109, [3]], [110, [3]], [111, [3]], [114, [0]], [115, [0]], [116, [0]], [117, [0]], [118, [0]], [119, [0]], [120, [0, 1]], [121, [0, 1]], [122, [1]], [123, [1]], [124, [1]], [125, [1]], [126, [1]], [127, [1]], [128, [1, 2]], [129, [1, 2]], [130, [2]], [131, [2]]]}, 'themes': ['206bd6b6f6e78b1119e0df5969b0db794da35a640853db0d5494eee0ee797b77', '8d670aca7c7f499ed5742d4c8a8bf1f768947127dd99034e0cb407d0dc535bbf'], 'material': '2d786d3a0da0ece9f9e585c98b4dfa3f8a27672b00c5ca081237a194e7f1fda7'}
STATE='v258_science_opaque_roof_edge'
PRE='v239_science_long_roof_wear'
PRE_ROOF='v219_science_long_slot_roof'
NAME=SPEC['native']['name']
MAT='V258 · 科学楼屋边被浅墙覆盖部分'
DONOR='V258 · 科学楼上沿共面校正原位参照'
ASSET='科学楼上沿屋边共面校正_原位.blend'

def matrix(o):
 return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis

def shape(o):
 h=hashlib.sha256();transform=matrix(o)
 for x in o.data.vertices:h.update(struct.pack('<3f',*(transform@x.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',len(f.vertices),*f.vertices))
 return h.hexdigest()

def graph(m):
 def val(q):
  x=getattr(q,'default_value',None)
  if isinstance(x,(str,int,float,bool))or x is None:return x
  try:return list(x)
  except TypeError:return None
 if not m or not m.use_nodes or not m.node_tree:raise ValueError('某个签名屋面饰面缺失。')
 t=m.node_tree
 keys=('operation','interpolation_type','clamp','blend_type','use_clamp','data_type','is_active_output')
 nodes=[(n.name,n.bl_idname,[(k,getattr(n,k,None))for k in keys],[(s.identifier,val(s))for s in n.inputs])for n in sorted(t.nodes,key=lambda n:n.name)]
 links=sorted((k.from_node.name,k.from_socket.identifier,k.to_node.name,k.to_socket.identifier)for k in t.links)
 d=(nodes,links,tuple(m.diffuse_color),m.roughness,m.metallic,m.surface_render_method)
 return hashlib.sha256(json.dumps(d,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()

def create(old):
 m=old.copy();m.name=MAT;m.use_fake_user=False;m.surface_render_method='DITHERED'
 try:
  t=m.node_tree;link=t.links.new
  def node(kind,label):
   q=t.nodes.new(kind);q.name=label;q.label=label;return q
  def assign(d,q):
   if isinstance(d,bpy.types.NodeSocket):link(d,q)
   else:q.default_value=d
  def op(name,key,a,b):
   n=node('ShaderNodeMath',name);n.operation=key;assign(a,n.inputs[0]);assign(b,n.inputs[1]);return n.outputs[0]
  out=t.nodes.get('Material Output');solid=t.nodes.get('Principled BSDF')
  if not out or not solid or len(out.inputs['Surface'].links)!=1 or out.inputs['Surface'].links[0].from_node!=solid:
   raise ValueError('原不透明屋面未用预期着色器。')
  p=node('ShaderNodeNewGeometry','仅用这 32 个屋边面的世界坐标')
  se=node('ShaderNodeSeparateXYZ','对照原有两墙所在 X，及确证的 Y 走向');link(p.outputs['Position'],se.inputs[0])
  x,y=se.outputs['X'],se.outputs['Y'];safe=0.0
  for i,(cx,a,b) in enumerate(SPEC['scope'],1):
   d=op(f'区 {i} · 到原墙所在平面','SUBTRACT',x,cx)
   ax=op(f'区 {i} · 墙面误差绝对值','ABSOLUTE',d,0.0)
   cx=op(f'区 {i} · 只在原墙平面','LESS_THAN',ax,.00006)
   lo=op(f'区 {i} · 下界','GREATER_THAN',y,a)
   hi=op(f'区 {i} · 上界','LESS_THAN',y,b)
   yclip=op(f'区 {i} · 原浅墙连续区','MULTIPLY',lo,hi)
   f=op(f'区 {i} · 确证同位重叠','MULTIPLY',cx,yclip)
   safe=op(f'区 {i} · 合并，保留玻璃和中断处','MAXIMUM',safe,f)
  trans=node('ShaderNodeBsdfTransparent','被不透明外墙挡住的重复旧屋边')
  mix=node('ShaderNodeMixShader','未被原墙覆盖的屋边保留原色')
  link(safe,mix.inputs[0]);link(solid.outputs[0],mix.inputs[1]);link(trans.outputs[0],mix.inputs[2]);link(mix.outputs[0],out.inputs['Surface'])
  return m
 except BaseException:
  bpy.data.materials.remove(m,do_unlink=True);raise

def stamp(o,installed):
 p=SPEC['native'];m=o.data if o and o.type=='MESH' else None
 if (not m or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or
     (len(m.vertices),len(m.polygons))!=(p['verts'],p['faces'])or shape(o)!=p['shape']):
  raise ValueError('V219 连续屋面完整拓扑、原位和已有下沉槽签名不符。')
 faces=set(r for r,c in p['plan'])
 if len(faces)!=32 or len(m.materials)!=2+int(installed)or any(q.material_index!=(2 if installed and q.index in faces else p['materials'][q.index])for q in m.polygons):
  raise ValueError('原 32 个重叠边或 V239 既有六片灰屋膜未保持。')
 if [graph(v) for v in m.materials][:2]!=SPEC['themes'] or installed and graph(m.materials[2])!=SPEC['material']:
  raise ValueError('原饰面、六片灰卷材或新重叠遮罩的着色数据有变化。')
 return m

def source(s,active):
 o=s.objects.get(NAME)
 if s.get(PRE_ROOF) is not True or s.get(PRE) is not True or not o or o.data.users!=1:
  raise ValueError('应先装妥 V219 原槽与 V239 原灰卷材。')
 return stamp(o,active)

def add_v258_science_opaque_roof_edge(scene,asset_dir=None):
 if STATE in scene or bpy.data.materials.get(MAT):raise ValueError('檐下重叠校正已存在。')
 m=source(scene,False);p=SPEC['native'];root=Path(asset_dir)if asset_dir else Path(__file__).parent
 file=root/ASSET
 if not file.is_file():raise ValueError('科学楼上沿原位对照资产缺失。')
 q=None
 try:
  with bpy.data.libraries.load(str(file),link=False)as(a,b):
   if MAT not in a.materials:raise ValueError('原位对照资产未带校正材料。')
   b.materials=[MAT]
  q=b.materials[0]
  if not q or q.name!=MAT or graph(q)!=SPEC['material']:raise ValueError('原位对照素材的裁除边界或材色数据不符。')
  m.materials.append(q)
  for r,c in p['plan']:m.polygons[r].material_index=2
  source(scene,True);scene[STATE]=True
  return q
 except BaseException:
  if len(m.materials)==3:
   for r,c in p['plan']:m.polygons[r].material_index=p['materials'][r]
   m.materials.pop(index=2)
  if q and not q.users:bpy.data.materials.remove(q)
  raise

def restore_v258_science_opaque_roof_edge(scene,asset_dir=None):
 if scene.get(STATE)is not True:return False
 m=source(scene,True);q=m.materials[2]
 if q.users!=1 or q.name!=MAT:raise ValueError('已成其他对象的材质或改名，不自动撤回。')
 for r,c in SPEC['native']['plan']:m.polygons[r].material_index=SPEC['native']['materials'][r]
 m.materials.pop(index=2);bpy.data.materials.remove(q);del scene[STATE]
 return True
