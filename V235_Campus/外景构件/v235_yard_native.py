"""V235: local exterior pavement color on the original low terrain with no geometric edits."""
from pathlib import Path
import bpy,hashlib,struct,json
D={'base': [0.07421357184648514, 0.10461648553609848, 0.05126945674419403, 1], 'y': [-75.7, -73.15, -41.8, -39.0], 'east': [-32.05, -31.72], 'grassEdge': [[-77.51099, -38.917], [-51.00193, -40.14274], [-36.40375, -43.57481]], 'edge': [-0.024, 0.08], 'margin': [0.62, 1.24], 'central': [0.303, 0.235, 0.244, 1.0], 'side': [0.209, 0.168, 0.174, 1.0], 'strength': 0.94, 'northInset': [-45.5, -40.4, 1.1]}
NAME='GroundSurface_000001__b59cbc13'
STATE='v235_teaching_west_yard'
ASSET='教学楼西侧原地灰玫瑰铺面_原位.blend'
MAT='V235 · 教学楼西面灰玫瑰原铺'
NATIVE=[648,649,650,651,796,797,798,799]
ORIG='ab07aa34c444c1d9fd560aada7b6bcbbba5380d5e00afabc8a091ee163bcd369'
GRASS=('GroundSurface_000252__7a1acf3e',18,32,'f7d0aaee86f3fe9cc168b330b0d129e6a8c4ead59399b57ff165c97b040bb63c')
PRIOR=[16392,16393,16394,16395]
KEY='v235_material_graph_signature'
def _shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for p in o.data.polygons:
  h.update(struct.pack('<I',len(p.vertices)));h.update(struct.pack('<'+'I'*len(p.vertices),*p.vertices))
 return h.hexdigest()
def _theme(m):
 n=m.node_tree.nodes.get('Principled BSDF') if m and m.node_tree else None
 if n is None or n.bl_idname!='ShaderNodeBsdfPrincipled':raise ValueError('原地面基色节点缺失。')
 return n.inputs['Base Color']
def _graph(m):
 t=m.node_tree
 def val(s):
  v=getattr(s,'default_value',None)
  return tuple(v) if hasattr(v,'__len__') and not isinstance(v,str) else v
 n=sorted((k.name,k.bl_idname,getattr(k,'operation',None),getattr(k,'blend_type',None),getattr(k,'interpolation_type',None),getattr(k,'clamp',None),[val(s) for s in k.inputs]) for k in t.nodes)
 e=sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier) for l in t.links)
 return hashlib.sha256(json.dumps([n,e],ensure_ascii=False,default=str,separators=(',',':')).encode()).hexdigest()
def _source(scene):
 bpy.context.view_layer.update()
 o=scene.objects.get(NAME);a=scene.objects.get(GRASS[0])
 if not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.data.users!=1 or o.modifiers or len(o.data.vertices)!=92486 or len(o.data.polygons)!=49219 or _shape(o)!=ORIG:
  raise ValueError('原低地基准与几何不匹配。')
 if not a or a.type!='MESH' or a.hide_render or a.hide_viewport or len(a.data.vertices)!=GRASS[1] or len(a.data.polygons)!=GRASS[2] or _shape(a)!=GRASS[3]:
  raise ValueError('紧邻原真草边基准不匹配。')
 m=o.data;n=len(m.materials)
 if n<2 or not m.materials[0].name.startswith('ground') or m.materials[1].name!='V229 · 南直段西半现有衬面暗绿' or any(m.polygons[i].material_index!=1 for i in PRIOR):
  raise ValueError('V229 原四处已着色面需保持。')
 return o
def _build(old):
 mat=old.copy();mat.name=MAT;mat.use_fake_user=False
 try:
  t=mat.node_tree;L=t.links.new
  def node(typ,n):
   k=t.nodes.new(typ);k.name=n;k.label=n;return k
  def assign(out,s):
   if isinstance(out,bpy.types.NodeSocket):L(out,s)
   else:s.default_value=out
  def ar(op,n,a,b):
   q=node('ShaderNodeMath',n);q.operation=op;assign(a,q.inputs[0]);assign(b,q.inputs[1]);return q.outputs[0]
  def mr(n,a,b,out,v0=0,v1=1,interp='SMOOTHSTEP'):
   q=node('ShaderNodeMapRange',n);q.interpolation_type=interp;q.clamp=True
   for k,v in zip(('Value','From Min','From Max','To Min','To Max'),(out,a,b,v0,v1)):assign(v,q.inputs[k])
   return q.outputs['Result']
  g=node('ShaderNodeNewGeometry','原地面世界坐标')
  sep=node('ShaderNodeSeparateXYZ','原始顶面不变形');L(g.outputs['Position'],sep.inputs[0])
  x,y=sep.outputs['X'],sep.outputs['Y']
  e=D['grassEdge']
  # Piecewise interpolation at the verified boundary. Linear segments sum continuously at the join.
  a=mr('草边第一段',e[0][0],e[1][0],y,e[0][1],e[1][1],'LINEAR')
  b=mr('草边第二段',e[1][0],e[2][0],y,0.,e[2][1]-e[1][1],'LINEAR')
  ni=D['northInset']
  safe=mr('北半遮绿保守缩窄',*ni[:2],y,0.,ni[2])
  off=ar('SUBTRACT','到原草边距离',x,ar('ADD','保留树荫遮绿原面',ar('ADD','相接实测草边',a,b),safe))
  ya=D['y'];east=D['east']
  ramps=[mr('原铺南端保守渐收',*ya[:2],y),mr('原铺北端保守渐收',*ya[2:],y,1,0),mr('保留原墙外缘',*east,x,1,0),mr('不到真草',*D['edge'],off)]
  f=ramps[0]
  for i,q in enumerate(ramps[1:]):f=ar('MULTIPLY',f'局部权重 {i+1}',f,q)
  f=ar('MULTIPLY','混入既有地面着色',f,D['strength'])
  c=node('ShaderNodeMixRGB','灰玫瑰底和低饱和边带')
  L(mr('已见较深原铺缘',*D['margin'],off),c.inputs[0]);c.inputs[1].default_value=D['side'];c.inputs[2].default_value=D['central']
  mix=node('ShaderNodeMixRGB','保留原铺底其他通道');dest=_theme(mat)
  mix.inputs[1].default_value=dest.default_value;L(c.outputs[0],mix.inputs[2]);L(f,mix.inputs[0]);L(mix.outputs[0],dest)
  return mat
 except BaseException:
  bpy.data.materials.remove(mat,do_unlink=True);raise
def add_v235_teaching_west_yard(scene,asset_dir=None):
 if scene.get(STATE) or bpy.data.materials.get(MAT):raise ValueError('已存在教学楼西侧铺面。')
 o=_source(scene);m=o.data;k=len(m.materials)
 if KEY in o or any(m.polygons[i].material_index!=0 for i in NATIVE):raise ValueError('只许可变更旧未着色八面。')
 old=m.materials[0];s=_theme(old)
 if s.is_linked or list(s.default_value)!=D['base']:raise ValueError('旧地原基色不符。')
 made=None
 try:
  made=_build(old);m.materials.append(made)
  for i in NATIVE:m.polygons[i].material_index=k
  o[KEY]=_graph(made);scene[STATE]=True
  return made
 except BaseException:
  if KEY in o:del o[KEY]
  if STATE in scene:del scene[STATE]
  if len(m.materials)==k+1:
   for i in NATIVE:m.polygons[i].material_index=0
   m.materials.pop(index=k)
  if made:bpy.data.materials.remove(made,do_unlink=True)
  raise
def restore_v235_teaching_west_yard(scene):
 if not scene.get(STATE):return False
 o=_source(scene);m=o.data;k=len(m.materials)-1;c=m.materials[k]
 if k<2 or KEY not in o or c.name!=MAT or c.users!=1 or _graph(c)!=o[KEY] or [p.index for p in m.polygons if p.material_index==k]!=NATIVE:
  raise ValueError('原位着色已被改动，不自动丢弃。')
 for i in NATIVE:m.polygons[i].material_index=0
 m.materials.pop(index=k);bpy.data.materials.remove(c,do_unlink=True);del o[KEY];del scene[STATE];return True
