"""Weathered gray roof membrane on six surfaces of the exact V219 roof carrier."""
from pathlib import Path
import bpy,hashlib,struct,json
NAME='V219 · 原科学楼连续屋面与首段封底槽'
PREVIOUS='v219_science_long_slot_roof'
STATE='v239_science_long_roof_wear'
ASSET='科学楼长屋面灰卷材_原位.blend'
MAT='V239 · 科学楼既有长屋面灰卷材饰面'
KEY='v239_roof_material_signature'
CFG={'nativeShape': '082cd5351dfbdec23ea2024d64d48fc7560a583d365bb14a5a93679e2e0a011c',
 'nativeCount': 164,
 'nativeFaces': [46, 47, 48, 57, 58, 59],
 'theme': ('roof',
           (0.024157632142305374, 0.023153366521000862, 0.020288562402129173, 1.0),
           0.7400000095367432,
           0.0,
           1.0),
 'recipe': [['roofx', 'SUBTRACT', 'x', 60.0],
            ['roofy', 'ADD', 'y', 72.0],
            ['low_u', 'MULTIPLY', 'roofx', 0.48],
            ['low_v', 'MULTIPLY', 'roofy', 0.27],
            ['low_cellx', 'FLOOR', 'low_u'],
            ['low_celly', 'FLOOR', 'low_v'],
            ['low_stepx', 'ADD', 'low_cellx', 1.0],
            ['low_stepy', 'ADD', 'low_celly', 1.0],
            ['low_fracx', 'FRACT', 'low_u'],
            ['low_rx', 'SMOOTHSTEP', 'low_fracx', 0.0, 1.0],
            ['low_fracy', 'FRACT', 'low_v'],
            ['low_ry', 'SMOOTHSTEP', 'low_fracy', 0.0, 1.0],
            ['low_0x', 'MULTIPLY', 'low_cellx', 37.0],
            ['low_0y', 'MULTIPLY', 'low_celly', 59.0],
            ['low_0comb', 'ADD', 'low_0x', 'low_0y'],
            ['low_0norm', 'DIVIDE', 'low_0comb', 163.0],
            ['low_0part', 'FRACT', 'low_0norm'],
            ['low_0shift', 'ADD', 'low_0part', 0.271],
            ['low_0quadratic', 'MULTIPLY', 'low_0shift', 'low_0shift'],
            ['low_0scale', 'MULTIPLY', 'low_0quadratic', 43.81],
            ['low_0val', 'FRACT', 'low_0scale'],
            ['low_1x', 'MULTIPLY', 'low_stepx', 37.0],
            ['low_1y', 'MULTIPLY', 'low_celly', 59.0],
            ['low_1comb', 'ADD', 'low_1x', 'low_1y'],
            ['low_1norm', 'DIVIDE', 'low_1comb', 163.0],
            ['low_1part', 'FRACT', 'low_1norm'],
            ['low_1shift', 'ADD', 'low_1part', 0.271],
            ['low_1quadratic', 'MULTIPLY', 'low_1shift', 'low_1shift'],
            ['low_1scale', 'MULTIPLY', 'low_1quadratic', 43.81],
            ['low_1val', 'FRACT', 'low_1scale'],
            ['low_2x', 'MULTIPLY', 'low_cellx', 37.0],
            ['low_2y', 'MULTIPLY', 'low_stepy', 59.0],
            ['low_2comb', 'ADD', 'low_2x', 'low_2y'],
            ['low_2norm', 'DIVIDE', 'low_2comb', 163.0],
            ['low_2part', 'FRACT', 'low_2norm'],
            ['low_2shift', 'ADD', 'low_2part', 0.271],
            ['low_2quadratic', 'MULTIPLY', 'low_2shift', 'low_2shift'],
            ['low_2scale', 'MULTIPLY', 'low_2quadratic', 43.81],
            ['low_2val', 'FRACT', 'low_2scale'],
            ['low_3x', 'MULTIPLY', 'low_stepx', 37.0],
            ['low_3y', 'MULTIPLY', 'low_stepy', 59.0],
            ['low_3comb', 'ADD', 'low_3x', 'low_3y'],
            ['low_3norm', 'DIVIDE', 'low_3comb', 163.0],
            ['low_3part', 'FRACT', 'low_3norm'],
            ['low_3shift', 'ADD', 'low_3part', 0.271],
            ['low_3quadratic', 'MULTIPLY', 'low_3shift', 'low_3shift'],
            ['low_3scale', 'MULTIPLY', 'low_3quadratic', 43.81],
            ['low_3val', 'FRACT', 'low_3scale'],
            ['low_lineadelta', 'SUBTRACT', 'low_1val', 'low_0val'],
            ['low_linealerp', 'MULTIPLY', 'low_rx', 'low_lineadelta'],
            ['low_linea', 'ADD', 'low_0val', 'low_linealerp'],
            ['low_linebdelta', 'SUBTRACT', 'low_3val', 'low_2val'],
            ['low_lineblerp', 'MULTIPLY', 'low_rx', 'low_linebdelta'],
            ['low_lineb', 'ADD', 'low_2val', 'low_lineblerp'],
            ['low_noisedelta', 'SUBTRACT', 'low_lineb', 'low_linea'],
            ['low_noiselerp', 'MULTIPLY', 'low_ry', 'low_noisedelta'],
            ['low_noise', 'ADD', 'low_linea', 'low_noiselerp'],
            ['roll_u', 'MULTIPLY', 'roofx', 1.21],
            ['roll_v', 'MULTIPLY', 'roofy', 0.78],
            ['roll_cellx', 'FLOOR', 'roll_u'],
            ['roll_celly', 'FLOOR', 'roll_v'],
            ['roll_stepx', 'ADD', 'roll_cellx', 1.0],
            ['roll_stepy', 'ADD', 'roll_celly', 1.0],
            ['roll_fracx', 'FRACT', 'roll_u'],
            ['roll_rx', 'SMOOTHSTEP', 'roll_fracx', 0.0, 1.0],
            ['roll_fracy', 'FRACT', 'roll_v'],
            ['roll_ry', 'SMOOTHSTEP', 'roll_fracy', 0.0, 1.0],
            ['roll_0x', 'MULTIPLY', 'roll_cellx', 37.0],
            ['roll_0y', 'MULTIPLY', 'roll_celly', 59.0],
            ['roll_0comb', 'ADD', 'roll_0x', 'roll_0y'],
            ['roll_0norm', 'DIVIDE', 'roll_0comb', 163.0],
            ['roll_0part', 'FRACT', 'roll_0norm'],
            ['roll_0shift', 'ADD', 'roll_0part', 0.271],
            ['roll_0quadratic', 'MULTIPLY', 'roll_0shift', 'roll_0shift'],
            ['roll_0scale', 'MULTIPLY', 'roll_0quadratic', 43.81],
            ['roll_0val', 'FRACT', 'roll_0scale'],
            ['roll_1x', 'MULTIPLY', 'roll_stepx', 37.0],
            ['roll_1y', 'MULTIPLY', 'roll_celly', 59.0],
            ['roll_1comb', 'ADD', 'roll_1x', 'roll_1y'],
            ['roll_1norm', 'DIVIDE', 'roll_1comb', 163.0],
            ['roll_1part', 'FRACT', 'roll_1norm'],
            ['roll_1shift', 'ADD', 'roll_1part', 0.271],
            ['roll_1quadratic', 'MULTIPLY', 'roll_1shift', 'roll_1shift'],
            ['roll_1scale', 'MULTIPLY', 'roll_1quadratic', 43.81],
            ['roll_1val', 'FRACT', 'roll_1scale'],
            ['roll_2x', 'MULTIPLY', 'roll_cellx', 37.0],
            ['roll_2y', 'MULTIPLY', 'roll_stepy', 59.0],
            ['roll_2comb', 'ADD', 'roll_2x', 'roll_2y'],
            ['roll_2norm', 'DIVIDE', 'roll_2comb', 163.0],
            ['roll_2part', 'FRACT', 'roll_2norm'],
            ['roll_2shift', 'ADD', 'roll_2part', 0.271],
            ['roll_2quadratic', 'MULTIPLY', 'roll_2shift', 'roll_2shift'],
            ['roll_2scale', 'MULTIPLY', 'roll_2quadratic', 43.81],
            ['roll_2val', 'FRACT', 'roll_2scale'],
            ['roll_3x', 'MULTIPLY', 'roll_stepx', 37.0],
            ['roll_3y', 'MULTIPLY', 'roll_stepy', 59.0],
            ['roll_3comb', 'ADD', 'roll_3x', 'roll_3y'],
            ['roll_3norm', 'DIVIDE', 'roll_3comb', 163.0],
            ['roll_3part', 'FRACT', 'roll_3norm'],
            ['roll_3shift', 'ADD', 'roll_3part', 0.271],
            ['roll_3quadratic', 'MULTIPLY', 'roll_3shift', 'roll_3shift'],
            ['roll_3scale', 'MULTIPLY', 'roll_3quadratic', 43.81],
            ['roll_3val', 'FRACT', 'roll_3scale'],
            ['roll_lineadelta', 'SUBTRACT', 'roll_1val', 'roll_0val'],
            ['roll_linealerp', 'MULTIPLY', 'roll_rx', 'roll_lineadelta'],
            ['roll_linea', 'ADD', 'roll_0val', 'roll_linealerp'],
            ['roll_linebdelta', 'SUBTRACT', 'roll_3val', 'roll_2val'],
            ['roll_lineblerp', 'MULTIPLY', 'roll_rx', 'roll_linebdelta'],
            ['roll_lineb', 'ADD', 'roll_2val', 'roll_lineblerp'],
            ['roll_noisedelta', 'SUBTRACT', 'roll_lineb', 'roll_linea'],
            ['roll_noiselerp', 'MULTIPLY', 'roll_ry', 'roll_noisedelta'],
            ['roll_noise', 'ADD', 'roll_linea', 'roll_noiselerp'],
            ['fine_u', 'MULTIPLY', 'roofx', 5.25],
            ['fine_v', 'MULTIPLY', 'roofy', 4.41],
            ['fine_cellx', 'FLOOR', 'fine_u'],
            ['fine_celly', 'FLOOR', 'fine_v'],
            ['fine_stepx', 'ADD', 'fine_cellx', 1.0],
            ['fine_stepy', 'ADD', 'fine_celly', 1.0],
            ['fine_fracx', 'FRACT', 'fine_u'],
            ['fine_rx', 'SMOOTHSTEP', 'fine_fracx', 0.0, 1.0],
            ['fine_fracy', 'FRACT', 'fine_v'],
            ['fine_ry', 'SMOOTHSTEP', 'fine_fracy', 0.0, 1.0],
            ['fine_0x', 'MULTIPLY', 'fine_cellx', 37.0],
            ['fine_0y', 'MULTIPLY', 'fine_celly', 59.0],
            ['fine_0comb', 'ADD', 'fine_0x', 'fine_0y'],
            ['fine_0norm', 'DIVIDE', 'fine_0comb', 163.0],
            ['fine_0part', 'FRACT', 'fine_0norm'],
            ['fine_0shift', 'ADD', 'fine_0part', 0.271],
            ['fine_0quadratic', 'MULTIPLY', 'fine_0shift', 'fine_0shift'],
            ['fine_0scale', 'MULTIPLY', 'fine_0quadratic', 43.81],
            ['fine_0val', 'FRACT', 'fine_0scale'],
            ['fine_1x', 'MULTIPLY', 'fine_stepx', 37.0],
            ['fine_1y', 'MULTIPLY', 'fine_celly', 59.0],
            ['fine_1comb', 'ADD', 'fine_1x', 'fine_1y'],
            ['fine_1norm', 'DIVIDE', 'fine_1comb', 163.0],
            ['fine_1part', 'FRACT', 'fine_1norm'],
            ['fine_1shift', 'ADD', 'fine_1part', 0.271],
            ['fine_1quadratic', 'MULTIPLY', 'fine_1shift', 'fine_1shift'],
            ['fine_1scale', 'MULTIPLY', 'fine_1quadratic', 43.81],
            ['fine_1val', 'FRACT', 'fine_1scale'],
            ['fine_2x', 'MULTIPLY', 'fine_cellx', 37.0],
            ['fine_2y', 'MULTIPLY', 'fine_stepy', 59.0],
            ['fine_2comb', 'ADD', 'fine_2x', 'fine_2y'],
            ['fine_2norm', 'DIVIDE', 'fine_2comb', 163.0],
            ['fine_2part', 'FRACT', 'fine_2norm'],
            ['fine_2shift', 'ADD', 'fine_2part', 0.271],
            ['fine_2quadratic', 'MULTIPLY', 'fine_2shift', 'fine_2shift'],
            ['fine_2scale', 'MULTIPLY', 'fine_2quadratic', 43.81],
            ['fine_2val', 'FRACT', 'fine_2scale'],
            ['fine_3x', 'MULTIPLY', 'fine_stepx', 37.0],
            ['fine_3y', 'MULTIPLY', 'fine_stepy', 59.0],
            ['fine_3comb', 'ADD', 'fine_3x', 'fine_3y'],
            ['fine_3norm', 'DIVIDE', 'fine_3comb', 163.0],
            ['fine_3part', 'FRACT', 'fine_3norm'],
            ['fine_3shift', 'ADD', 'fine_3part', 0.271],
            ['fine_3quadratic', 'MULTIPLY', 'fine_3shift', 'fine_3shift'],
            ['fine_3scale', 'MULTIPLY', 'fine_3quadratic', 43.81],
            ['fine_3val', 'FRACT', 'fine_3scale'],
            ['fine_lineadelta', 'SUBTRACT', 'fine_1val', 'fine_0val'],
            ['fine_linealerp', 'MULTIPLY', 'fine_rx', 'fine_lineadelta'],
            ['fine_linea', 'ADD', 'fine_0val', 'fine_linealerp'],
            ['fine_linebdelta', 'SUBTRACT', 'fine_3val', 'fine_2val'],
            ['fine_lineblerp', 'MULTIPLY', 'fine_rx', 'fine_linebdelta'],
            ['fine_lineb', 'ADD', 'fine_2val', 'fine_lineblerp'],
            ['fine_noisedelta', 'SUBTRACT', 'fine_lineb', 'fine_linea'],
            ['fine_noiselerp', 'MULTIPLY', 'fine_ry', 'fine_noisedelta'],
            ['fine_noise', 'ADD', 'fine_linea', 'fine_noiselerp'],
            ['softgray', 'MULTIPLY', 'low_noise', 0.105],
            ['groundGray', 'ADD', 0.059, 'softgray'],
            ['spotsBig', 'SMOOTHSTEP', 'roll_noise', 0.46, 0.88],
            ['spotsSmall', 'SMOOTHSTEP', 'fine_noise', 0.34, 0.9],
            ['joined_mottle', 'MULTIPLY', 'spotsBig', 'spotsSmall'],
            ['speck_coverage', 'MULTIPLY', 0.49, 'joined_mottle'],
            ['linedelta', 'SUBTRACT', 'x', 63.06],
            ['roll_phase', 'DIVIDE', 'linedelta', 1.42],
            ['stripfrac', 'FRACT', 'roll_phase'],
            ['dist_midline', 'SUBTRACT', 'stripfrac', 0.5],
            ['near_seam', 'ABSOLUTE', 'dist_midline'],
            ['seam_fall', 'SMOOTHSTEP', 'near_seam', 0.014, 0.057],
            ['join', 'SUBTRACT', 1.0, 'seam_fall'],
            ['jointed_weather', 'MULTIPLY', 'roll_noise', 0.46],
            ['patchy_joint', 'ADD', 0.36, 'jointed_weather'],
            ['joint_visibility', 'MULTIPLY', 'join', 'patchy_joint'],
            ['thin_join', 'MULTIPLY', 0.1, 'joint_visibility'],
            ['patina', 'ADD', 'groundGray', 'speck_coverage'],
            ['spread', 'SUBTRACT', 'patina', 'thin_join'],
            ['pattern', 'CLAMP01', 'spread'],
            ['limitxa', 'SMOOTHSTEP', 'x', 62.73, 63.3],
            ['limitxc', 'SMOOTHSTEP', 'x', 69.4, 70.03],
            ['limitxb', 'SUBTRACT', 1.0, 'limitxc'],
            ['limitx', 'MULTIPLY', 'limitxa', 'limitxb'],
            ['limitya', 'SMOOTHSTEP', 'y', -69.99, -68.55],
            ['limityc', 'SMOOTHSTEP', 'y', -26.27, -25.09],
            ['limityb', 'SUBTRACT', 1.0, 'limityc'],
            ['limity', 'MULTIPLY', 'limitya', 'limityb'],
            ['soft_limits', 'MULTIPLY', 'limitx', 'limity']],
 'pattern': 'pattern',
 'mask': 'soft_limits',
 'darkRGB': [0.0255, 0.0245, 0.0215],
 'lightRGB': [0.091, 0.086, 0.077]}
def _shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',len(f.vertices),*f.vertices))
 return h.hexdigest()
def _bsdf(m):
 r=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
 if not r or r.bl_idname!='ShaderNodeBsdfPrincipled':raise ValueError('原连续屋面主着色器不符。')
 return r
def _theme(m):
 r=_bsdf(m);n=m.name;k,s,j=n.rpartition('.');stem=k if s and j.isdecimal() else n
 return (stem,tuple(r.inputs['Base Color'].default_value),r.inputs['Roughness'].default_value,r.inputs['Metallic'].default_value,r.inputs['Alpha'].default_value)
def _graph(m):
 def value(q):
  v=getattr(q,'default_value',None)
  if isinstance(v,(str,int,float,bool)) or v is None:return v
  try:return list(v)
  except TypeError:return None
 t=m.node_tree;keys=('operation','interpolation_type','clamp','blend_type','use_clamp','data_type')
 ns=[(n.name,n.bl_idname,[(k,getattr(n,k,None))for k in keys],[(s.identifier,value(s))for s in n.inputs])for n in sorted(t.nodes,key=lambda n:n.name)]
 e=sorted((k.from_node.name,k.from_socket.identifier,k.to_node.name,k.to_socket.identifier)for k in t.links)
 return hashlib.sha256(json.dumps((ns,e),ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def _source(scene,active):
 bpy.context.view_layer.update()
 o=scene.objects.get(NAME)
 if (scene.get(PREVIOUS) is not True or not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or
     o.data.users!=1 or len(o.data.vertices)!=84 or len(o.data.polygons)!=164 or _shape(o)!=CFG['nativeShape']):
  raise ValueError('V219 连续屋面网格与接边基准不符。')
 m=o.data;expected=tuple(int(active and i in CFG['nativeFaces']) for i in range(CFG['nativeCount']))
 if tuple(f.material_index for f in m.polygons)!=expected or len(m.materials)!=1+int(active) or _theme(m.materials[0])!=CFG['theme']:
  raise ValueError('V219 原屋面饰面已更动，不替换。')
 return o
def _build(old):
 r=_bsdf(old)
 if r.inputs['Base Color'].is_linked or _theme(old)!=CFG['theme']:raise ValueError('旧屋面颜色无法原位混合。')
 m=old.copy();m.name=MAT;m.use_fake_user=False
 try:
  t=m.node_tree;lk=t.links.new
  def node(k,name):
   r=t.nodes.new(k);r.name=name;r.label=name;return r
  def val(v,q):
   if isinstance(v,bpy.types.NodeSocket):lk(v,q)
   else:q.default_value=v
  def mix(n,f,a,b):
   r=node('ShaderNodeMixRGB',n);val(f,r.inputs[0]);val(a,r.inputs[1]);val(b,r.inputs[2]);return r.outputs[0]
  geometry=node('ShaderNodeNewGeometry','原屋面世界坐标')
  comp=node('ShaderNodeSeparateXYZ','仅使用既有屋面的 X 与 Y');lk(geometry.outputs['Position'],comp.inputs[0])
  vals={'x':comp.outputs['X'],'y':comp.outputs['Y']}
  for name,operation,*a in CFG['recipe']:
   a=[vals[v]if isinstance(v,str)else v for v in a]
   if operation=='SMOOTHSTEP':
    z=node('ShaderNodeMapRange',name);z.clamp=True;z.interpolation_type='SMOOTHSTEP'
    for j,w in zip(('Value','From Min','From Max','To Min','To Max'),[*a,0.,1.]):val(w,z.inputs[j])
    vals[name]=z.outputs['Result']
   else:
    r=node('ShaderNodeMath',name)
    r.operation='ADD' if operation=='CLAMP01' else operation
    r.use_clamp=operation=='CLAMP01'
    if operation=='CLAMP01':a=[a[0],0.]
    for k,b in enumerate(a):val(b,r.inputs[k])
    vals[name]=r.outputs[0]
  shade=mix('灰卷材与自然浅灰磨痕',vals[CFG['pattern']],(*CFG['darkRGB'],1.),(*CFG['lightRGB'],1.))
  r=_bsdf(m)
  q=mix('保留原屋面的限域软边',vals[CFG['mask']],r.inputs['Base Color'].default_value,shade)
  lk(q,r.inputs['Base Color'])
  return m
 except BaseException:
  bpy.data.materials.remove(m,do_unlink=True)
  raise
def add_v239_science_roof_material(scene,asset_dir=None):
 if STATE in scene or bpy.data.materials.get(MAT):raise ValueError('长屋面灰卷材饰面已存在。')
 o=_source(scene,False);m=o.data
 if KEY in o:raise ValueError('原屋面的饰面标识被占用。')
 q=None
 try:
  q=_build(m.materials[0])
  if q.name!=MAT:raise ValueError('灰卷材饰面名称被占用。')
  m.materials.append(q)
  for j in CFG['nativeFaces']:m.polygons[j].material_index=1
  o[KEY]=_graph(q);scene[STATE]=True
  return q
 except BaseException:
  if KEY in o:del o[KEY]
  if STATE in scene:del scene[STATE]
  if len(m.materials)==2:
   for j in CFG['nativeFaces']:m.polygons[j].material_index=0
   m.materials.pop(index=1)
  if q and not q.users:bpy.data.materials.remove(q)
  raise
def restore_v239_science_roof_material(scene):
 if scene.get(STATE) is not True:return False
 o=_source(scene,True);m=o.data;q=m.materials[1]
 if KEY not in o or q.name!=MAT or q.users!=1 or _graph(q)!=o[KEY]:
  raise ValueError('现用饰面已被编辑，不自动撤回。')
 for j in CFG['nativeFaces']:m.polygons[j].material_index=0
 m.materials.pop(index=1);bpy.data.materials.remove(q,do_unlink=True)
 del scene[STATE];del o[KEY]
 return True
