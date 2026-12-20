"""V229: localized linear color on four original low ground triangles."""
import bpy,hashlib,struct
STATE='v229_south_inner_existing_west_tone'
ASSET='操场南直段西半旧绿边饰面_原位.blend'
MAT='V229 · 南直段西半现有衬面暗绿'
D={'mask': {'x': [-10.72, -8.2, 14.35, 16.94], 'y': [255.5005, 255.525, 256.475, 256.4995]}, 'guard': {'name': 'ground', 'n': 77643, 'ni': 147657, 'ph': 1366529905, 'ih': 493844056}, 'rows': [14833, 14834, 14835, 14836], 'current': {'baseColorFactor': [0.07421357184648514, 0.10461648553609848, 0.05126945674419403, 1], 'metallicFactor': 0, 'roughnessFactor': 0.7400000095367432}, 'target': [0.028426039963960648, 0.11697066575288773, 0.040915198624134064, 1], 'exact': {'14833': [[-10.909090995788574, 253.03030395507812, -0.1777116060256958], [10.90909194946289, 253.03030395507812, -0.2113792896270752], [10.90909194946289, 275.1515197753906, -0.1694011688232422]], '14834': [[-10.909090995788574, 253.03030395507812, -0.1777116060256958], [10.90909194946289, 275.1515197753906, -0.1694011688232422], [-10.909090995788574, 275.1515197753906, -0.140053391456604]], '14835': [[10.90909194946289, 275.1515197753906, -0.1694011688232422], [10.90909194946289, 253.03030395507812, -0.2113792896270752], [32.727272033691406, 275.1515197753906, -0.19695031642913818]], '14836': [[32.727272033691406, 275.1515197753906, -0.19695031642913818], [10.90909194946289, 253.03030395507812, -0.2113792896270752], [32.727272033691406, 253.03030395507812, -0.24298381805419922]]}, 'native': {'name': 'GroundSurface_000001__b59cbc13', 'verts': 92486, 'polys': 49219, 'shape': 'ab07aa34c444c1d9fd560aada7b6bcbbba5380d5e00afabc8a091ee163bcd369', 'materials': ['ground'], 'rows': {'14833': 16392, '14834': 16393, '14836': 16394, '14835': 16395}}}

def _shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for p in o.data.polygons:
  h.update(struct.pack('<I',len(p.vertices)));h.update(struct.pack('<'+'I'*len(p.vertices),*p.vertices))
 return h.hexdigest()

def _base(mat):
 n=mat.node_tree.nodes.get('Principled BSDF') if mat and mat.node_tree else None
 if n is None or n.bl_idname!='ShaderNodeBsdfPrincipled':raise ValueError('旧原地基础色不存在。')
 return n.inputs['Base Color']

def _source(s):
 a=D['native'];o=s.objects.get(a['name'])
 bpy.context.view_layer.update()
 if not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.data.users!=1 or o.modifiers or len(o.data.vertices)!=a['verts'] or len(o.data.polygons)!=a['polys'] or _shape(o)!=a['shape']:
  raise ValueError('原低地面的几何签名未通过。')
 return o

def _build(old):
 mat=old.copy();mat.name=MAT;mat.use_fake_user=False
 try:
  t=mat.node_tree;L=t.links.new
  def node(tid,name,loc):
   k=t.nodes.new(tid);k.name=name;k.label=name;k.location=loc;return k
  xyz=node('ShaderNodeNewGeometry','原地面世界坐标',(-760,240))
  xy=node('ShaderNodeSeparateXYZ','不改变高程',(-560,240));L(xyz.outputs['Position'],xy.inputs[0])
  ramps=[]
  for j,ax in enumerate(['x','y']):
   p=D['mask'][ax]
   for k,z in enumerate([p[:2],p[2:]]):
    q=node('ShaderNodeMapRange',ax.upper()+(' 起' if k==0 else ' 收'),(-330,390-(j*2+k)*190));q.interpolation_type='SMOOTHSTEP';q.clamp=True
    q.inputs['From Min'].default_value=z[0];q.inputs['From Max'].default_value=z[1]
    q.inputs['To Min'].default_value=float(k);q.inputs['To Max'].default_value=float(1-k)
    L(xy.outputs[ax.upper()],q.inputs['Value']);ramps.append(q.outputs['Result'])
  fact=ramps[0]
  for j,other in enumerate(ramps[1:]):
   m=node('ShaderNodeMath',f'限定原缝第{j+1}向',(-80+j*160,350-j*80));m.operation='MULTIPLY';L(fact,m.inputs[0]);L(other,m.inputs[1]);fact=m.outputs[0]
  mix=node('ShaderNodeMixRGB','与原运动深绿接色',(420,250));dest=_base(mat)
  mix.inputs[1].default_value=dest.default_value;mix.inputs[2].default_value=D['target'];L(fact,mix.inputs[0]);L(mix.outputs[0],dest)
  return mat
 except BaseException:
  bpy.data.materials.remove(mat,do_unlink=True);raise

def add_v229_south_inner_west_tone(scene,asset_dir=None):
 if scene.get(STATE) or bpy.data.materials.get(MAT):raise ValueError('旧地衬色已安装。')
 o=_source(scene);m=o.data;ids=sorted(D['native']['rows'].values())
 if not m.materials or any(m.polygons[i].material_index!=0 for i in ids) or not m.materials[0].name.startswith('ground'):
  raise ValueError('原有四面材质分配未通过。')
 old=m.materials[0];src=_base(old)
 if src.is_linked or list(src.default_value)!=D['current']['baseColorFactor']:raise ValueError('旧地基础色与实测不符。')
 mat=None;k=len(m.materials)
 try:
  mat=_build(old);m.materials.append(mat)
  for i in ids:m.polygons[i].material_index=k
  scene[STATE]=True
  return mat
 except BaseException:
  if STATE in scene:del scene[STATE]
  if len(m.materials)==k+1:
   for i in ids:m.polygons[i].material_index=0
   m.materials.pop(index=k)
  if mat:bpy.data.materials.remove(mat,do_unlink=True)
  raise

def restore_v229_south_inner_west_tone(scene):
 if scene.get(STATE) is not True:raise ValueError('未安装旧接色。')
 o=_source(scene);m=o.data;k=len(m.materials)-1;ids=sorted(D['native']['rows'].values())
 if k<1 or m.materials[k].name!=MAT or m.materials[k].users!=1 or [p.index for p in m.polygons if p.material_index==k]!=ids:
  raise ValueError('原位饰面已被其它工作改动。')
 c=m.materials[k]
 for i in ids:m.polygons[i].material_index=0
 m.materials.pop(index=k);bpy.data.materials.remove(c,do_unlink=True);del scene[STATE]
