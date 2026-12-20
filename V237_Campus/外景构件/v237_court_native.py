"""V237, bounded color refinement on two existing coplanar hardscape top polygons."""
from pathlib import Path
import bpy,json,struct,hashlib
NAME='GroundSurface_000263__cf46b023'
STATE='v237_science_court_existing_rose_tone'
ASSET='科学楼旁原硬坪灰粉饰面_原位.blend'
MAT='V237 · 科学楼相邻院内旧坪灰粉饰面'
KEY='v237_science_court_material_signature'
CFG={'shape': 'bee4f1cce499f86b289cac4649072720bc45e1e42217485c1c41b6d45b986dcc',
 'verts': 14,
 'polys': 24,
 'target': (9, 10),
 'indices': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
 'theme': ('path',
           (0.31854677200317383, 0.18116424977779388, 0.13013647496700287, 1.0),
           0.7400000095367432,
           0.0,
           0.0),
 'x': [38.67, 39.85, 58.0, 60.18],
 'y': [-89.83, -88.6, -46.05, -44.025],
 'rgb': [0.295, 0.204, 0.204, 1.0],
 'strength': 0.91,
 'adjacentFace': 11}
def _shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',len(f.vertices),*f.vertices))
 return h.hexdigest()
def _bsdf(m):
 n=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
 if not n or n.bl_idname!='ShaderNodeBsdfPrincipled':raise ValueError('原硬坪主着色器不符。')
 return n
def _theme(m):
 n=_bsdf(m);stem=m.name;root,sep,d=stem.rpartition('.')
 if sep and d.isdecimal():stem=root
 return (stem,tuple(n.inputs['Base Color'].default_value),n.inputs['Roughness'].default_value,n.inputs['Metallic'].default_value,n.inputs['Transparency Weight'].default_value if n.inputs.get('Transparency Weight') else 0.)
def _graph(m):
 def v(q):
  x=getattr(q,'default_value',None)
  if isinstance(x,(str,int,float,bool)) or x is None:return x
  try:return list(x)
  except TypeError:return None
 t=m.node_tree
 props=('operation','interpolation_type','clamp','blend_type','use_clamp','data_type')
 p=[(n.name,n.bl_idname,[(k,getattr(n,k,None)) for k in props],[(s.identifier,v(s))for s in n.inputs])for n in sorted(t.nodes,key=lambda n:n.name)]
 e=sorted((x.from_node.name,x.from_socket.identifier,x.to_node.name,x.to_socket.identifier)for x in t.links)
 return hashlib.sha256(json.dumps((p,e),ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def _source(scene,active):
 bpy.context.view_layer.update()
 o=scene.objects.get(NAME)
 if (not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or o.data.users!=1
     or len(o.data.vertices)!=CFG['verts'] or len(o.data.polygons)!=CFG['polys'] or _shape(o)!=CFG['shape']):
  raise ValueError('原院硬坪网格、层级或原高程已变。')
 m=o.data;idx=tuple(f.material_index for f in m.polygons);s=CFG['target']
 expect=list(CFG['indices'])
 if active:
  for i in s:expect[i]=1
 if idx!=tuple(expect) or len(m.materials)!=1+int(active) or _theme(m.materials[0])!=CFG['theme']:
  raise ValueError('原硬坪材质不匹配，邻近旧面不得改变。')
 return o
def _build(old):
 n=_bsdf(old)
 if n.inputs['Base Color'].is_linked or _theme(old)!=CFG['theme']:raise ValueError('已改过原基色。')
 m=old.copy();m.name=MAT;m.use_fake_user=False
 try:
  t=m.node_tree;lk=t.links.new
  def node(k,n):
   r=t.nodes.new(k);r.name=n;r.label=n;return r
  def val(v,d):
   if isinstance(v,bpy.types.NodeSocket):lk(v,d)
   else:d.default_value=v
  def ramp(n,p,a,b,out0=0,out1=1):
   z=node('ShaderNodeMapRange',n);z.clamp=True;z.interpolation_type='SMOOTHSTEP'
   for s,v in zip(('Value','From Min','From Max','To Min','To Max'),(p,a,b,out0,out1)):val(v,z.inputs[s])
   return z.outputs['Result']
  def mul(n,a,b):
   q=node('ShaderNodeMath',n);q.operation='MULTIPLY';val(a,q.inputs[0]);val(b,q.inputs[1]);return q.outputs[0]
  q=node('ShaderNodeNewGeometry','原硬坪世界坐标')
  s=node('ShaderNodeSeparateXYZ','不用图片而由原平面取样');lk(q.outputs['Position'],s.inputs[0])
  x,y=s.outputs['X'],s.outputs['Y'];a=CFG['x'];b=CFG['y']
  u=mul('东西限域',ramp('东侧渐入',x,*a[:2]),ramp('西侧渐出',x,*a[2:],1.,0.))
  v=mul('只限可确认院内范围',ramp('远端限域',y,*b[:2]),ramp('近端保留原色',y,*b[2:],1.,0.))
  k=mul('保留原面阴影',mul('有实拍的灰粉色块',u,v),CFG['strength'])
  q=node('ShaderNodeMixRGB','从旧棕色减橙到灰粉');lk(k,q.inputs[0])
  n=_bsdf(m);q.inputs[1].default_value=n.inputs['Base Color'].default_value;q.inputs[2].default_value=CFG['rgb']
  lk(q.outputs[0],n.inputs['Base Color'])
  return m
 except BaseException:
  bpy.data.materials.remove(m,do_unlink=True)
  raise
def add_v237_science_court_tone(scene,asset_dir=None):
 if STATE in scene or bpy.data.materials.get(MAT):raise ValueError('已安装原硬坪灰粉饰面。')
 o=_source(scene,False);m=o.data
 if KEY in o:raise ValueError('旧面标识已占用。')
 q=None
 try:
  q=_build(m.materials[0])
  if q.name!=MAT:raise ValueError('饰面名称被占用。')
  m.materials.append(q)
  for i in CFG['target']:m.polygons[i].material_index=1
  o[KEY]=_graph(q);scene[STATE]=True
  return q
 except BaseException:
  if KEY in o:del o[KEY]
  if STATE in scene:del scene[STATE]
  if len(m.materials)==2:
   for i in CFG['target']:m.polygons[i].material_index=0
   m.materials.pop(index=1)
  if q and q.users==0:bpy.data.materials.remove(q)
  raise
def restore_v237_science_court_tone(scene):
 if scene.get(STATE) is not True:return False
 o=_source(scene,True);m=o.data;q=m.materials[1]
 if KEY not in o or q.name!=MAT or q.users!=1 or _graph(q)!=o[KEY]:
  raise ValueError('灰粉饰面已编辑，不自动覆盖。')
 for i in CFG['target']:m.polygons[i].material_index=0
 m.materials.pop(index=1)
 bpy.data.materials.remove(q,do_unlink=True);del scene[STATE];del o[KEY]
 return True
