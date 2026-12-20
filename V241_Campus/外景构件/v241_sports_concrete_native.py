"""Reversible finish on the original large basketball court, preserving geometry and every joint."""
from pathlib import Path
import bpy,hashlib,json,struct
TAG='v241_sports_main_concrete'
MAT='V241 · 大球场原灰水泥'
ASSET='操场旁篮球场主坪灰水泥_原位.blend'
OBJFLAG=TAG+'_graph'
CFG={'GroundSurface_000514__a8cc7702': {'shape': '052199ae9ef6926dc2677f5109be0360654eab75df74a2b9d8eb8a3978fe45c2',
                                    'p': 12,
                                    'v': 8,
                                    'faces': (2, 3),
                                    'kind': 'base',
                                    'old': ('court',
                                            (0.4564110338687897,
                                             0.3967552185058594,
                                             0.30946892499923706,
                                             1.0),
                                            0.7400000095367432,
                                            0.0),
                                    'indices': [0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0]},
 'GroundSurface_000423__bf113ec3': {'shape': '1a0877bc33eec09a1bcaa00465e7deaf2cb7b31a090dfc2f86d0be46c1843aed',
                                    'p': 76,
                                    'v': 40,
                                    'faces': (22,
                                              23,
                                              24,
                                              25,
                                              26,
                                              27,
                                              28,
                                              29,
                                              30,
                                              31,
                                              32,
                                              33,
                                              34,
                                              35,
                                              36,
                                              37,
                                              38,
                                              39),
                                    'kind': 'base',
                                    'old': ('court',
                                            (0.4564110338687897,
                                             0.3967552185058594,
                                             0.30946892499923706,
                                             1.0),
                                            0.7400000095367432,
                                            0.0),
                                    'indices': [0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0,
                                                0]},
 '东双场纵缝 · 面板 1': {'shape': '173b485b91d2e99ecf5fd360e4b96defea0900e953471aea8077aded66264204',
                  'p': 12,
                  'v': 8,
                  'faces': (2, 3),
                  'kind': 'bridge',
                  'old': ('V192 · court',
                          (0.4564110338687897,
                           0.3967552185058594,
                           0.30946892499923706,
                           1.0),
                          0.7400000095367432,
                          0.0),
                  'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
 '东双场纵缝 · 面板 2': {'shape': '93d56c726b707feec9506a4fdfa35851b7b16a1762226ca0ec759f5fe62dca7c',
                  'p': 12,
                  'v': 8,
                  'faces': (2, 3),
                  'kind': 'bridge',
                  'old': ('V192 · court',
                          (0.4564110338687897,
                           0.3967552185058594,
                           0.30946892499923706,
                           1.0),
                          0.7400000095367432,
                          0.0),
                  'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
 '东双场纵缝 · 面板 3': {'shape': '557a18edf1dd5dd710c91dea7d098fa490037db26d33e9632cc82db0e142fe9e',
                  'p': 12,
                  'v': 8,
                  'faces': (2, 3),
                  'kind': 'bridge',
                  'old': ('V192 · court',
                          (0.4564110338687897,
                           0.3967552185058594,
                           0.30946892499923706,
                           1.0),
                          0.7400000095367432,
                          0.0),
                  'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
 '东双场南侧 · 原边续面': {'shape': 'e3e8f2509eb8397ab170f82c496373b51e2219e1d6a6b0aab4f7a0308f689dba',
                  'p': 12,
                  'v': 8,
                  'faces': (2, 3),
                  'kind': 'bridge',
                  'old': ('V192 · court',
                          (0.4564110338687897,
                           0.3967552185058594,
                           0.30946892499923706,
                           1.0),
                          0.7400000095367432,
                          0.0),
                  'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
 '东双场北侧 · 原边续面': {'shape': 'd435d014520554b665e86706f8e66b648f65b6c9df85d3cff3f3a38a9a4b16dd',
                  'p': 12,
                  'v': 8,
                  'faces': (2, 3),
                  'kind': 'bridge',
                  'old': ('V192 · court',
                          (0.4564110338687897,
                           0.3967552185058594,
                           0.30946892499923706,
                           1.0),
                          0.7400000095367432,
                          0.0),
                  'indices': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}
OPS=([('court_x', 'ADD', 'x', 78.625),
  ('court_y', 'SUBTRACT', 'y', 196.34),
  ('broad_u', 'MULTIPLY', 'court_x', 0.17),
  ('broad_v', 'MULTIPLY', 'court_y', 0.24),
  ('broad_a', 'FLOOR', 'broad_u'),
  ('broad_b', 'FLOOR', 'broad_v'),
  ('broad_aa', 'ADD', 'broad_a', 1.0),
  ('broad_bb', 'ADD', 'broad_b', 1.0),
  ('broad_x', 'FRACT', 'broad_u'),
  ('broad_fx', 'SMOOTHSTEP', 'broad_x', 0.0, 1.0),
  ('broad_y', 'FRACT', 'broad_v'),
  ('broad_fy', 'SMOOTHSTEP', 'broad_y', 0.0, 1.0),
  ('broad_k0x', 'MULTIPLY', 'broad_a', 37.0),
  ('broad_k0y', 'MULTIPLY', 'broad_b', 59.0),
  ('broad_k0z', 'ADD', 'broad_k0x', 'broad_k0y'),
  ('broad_k0h', 'ADD', 'broad_k0z', 53.0),
  ('broad_k0d', 'DIVIDE', 'broad_k0h', 163.0),
  ('broad_k0f', 'FRACT', 'broad_k0d'),
  ('broad_k0m', 'ADD', 'broad_k0f', 0.271),
  ('broad_k0square', 'MULTIPLY', 'broad_k0m', 'broad_k0m'),
  ('broad_k0scale', 'MULTIPLY', 43.81, 'broad_k0square'),
  ('broad_k0r', 'FRACT', 'broad_k0scale'),
  ('broad_k1x', 'MULTIPLY', 'broad_aa', 37.0),
  ('broad_k1y', 'MULTIPLY', 'broad_b', 59.0),
  ('broad_k1z', 'ADD', 'broad_k1x', 'broad_k1y'),
  ('broad_k1h', 'ADD', 'broad_k1z', 53.0),
  ('broad_k1d', 'DIVIDE', 'broad_k1h', 163.0),
  ('broad_k1f', 'FRACT', 'broad_k1d'),
  ('broad_k1m', 'ADD', 'broad_k1f', 0.271),
  ('broad_k1square', 'MULTIPLY', 'broad_k1m', 'broad_k1m'),
  ('broad_k1scale', 'MULTIPLY', 43.81, 'broad_k1square'),
  ('broad_k1r', 'FRACT', 'broad_k1scale'),
  ('broad_k2x', 'MULTIPLY', 'broad_a', 37.0),
  ('broad_k2y', 'MULTIPLY', 'broad_bb', 59.0),
  ('broad_k2z', 'ADD', 'broad_k2x', 'broad_k2y'),
  ('broad_k2h', 'ADD', 'broad_k2z', 53.0),
  ('broad_k2d', 'DIVIDE', 'broad_k2h', 163.0),
  ('broad_k2f', 'FRACT', 'broad_k2d'),
  ('broad_k2m', 'ADD', 'broad_k2f', 0.271),
  ('broad_k2square', 'MULTIPLY', 'broad_k2m', 'broad_k2m'),
  ('broad_k2scale', 'MULTIPLY', 43.81, 'broad_k2square'),
  ('broad_k2r', 'FRACT', 'broad_k2scale'),
  ('broad_k3x', 'MULTIPLY', 'broad_aa', 37.0),
  ('broad_k3y', 'MULTIPLY', 'broad_bb', 59.0),
  ('broad_k3z', 'ADD', 'broad_k3x', 'broad_k3y'),
  ('broad_k3h', 'ADD', 'broad_k3z', 53.0),
  ('broad_k3d', 'DIVIDE', 'broad_k3h', 163.0),
  ('broad_k3f', 'FRACT', 'broad_k3d'),
  ('broad_k3m', 'ADD', 'broad_k3f', 0.271),
  ('broad_k3square', 'MULTIPLY', 'broad_k3m', 'broad_k3m'),
  ('broad_k3scale', 'MULTIPLY', 43.81, 'broad_k3square'),
  ('broad_k3r', 'FRACT', 'broad_k3scale'),
  ('broad_lxd', 'SUBTRACT', 'broad_k1r', 'broad_k0r'),
  ('broad_lxm', 'MULTIPLY', 'broad_fx', 'broad_lxd'),
  ('broad_lx', 'ADD', 'broad_k0r', 'broad_lxm'),
  ('broad_uxd', 'SUBTRACT', 'broad_k3r', 'broad_k2r'),
  ('broad_uxm', 'MULTIPLY', 'broad_fx', 'broad_uxd'),
  ('broad_ux', 'ADD', 'broad_k2r', 'broad_uxm'),
  ('broad_zd', 'SUBTRACT', 'broad_ux', 'broad_lx'),
  ('broad_zm', 'MULTIPLY', 'broad_fy', 'broad_zd'),
  ('broad_z', 'ADD', 'broad_lx', 'broad_zm'),
  ('mid_u', 'MULTIPLY', 'court_x', 0.61),
  ('mid_v', 'MULTIPLY', 'court_y', 0.78),
  ('mid_a', 'FLOOR', 'mid_u'),
  ('mid_b', 'FLOOR', 'mid_v'),
  ('mid_aa', 'ADD', 'mid_a', 1.0),
  ('mid_bb', 'ADD', 'mid_b', 1.0),
  ('mid_x', 'FRACT', 'mid_u'),
  ('mid_fx', 'SMOOTHSTEP', 'mid_x', 0.0, 1.0),
  ('mid_y', 'FRACT', 'mid_v'),
  ('mid_fy', 'SMOOTHSTEP', 'mid_y', 0.0, 1.0),
  ('mid_k0x', 'MULTIPLY', 'mid_a', 37.0),
  ('mid_k0y', 'MULTIPLY', 'mid_b', 59.0),
  ('mid_k0z', 'ADD', 'mid_k0x', 'mid_k0y'),
  ('mid_k0h', 'ADD', 'mid_k0z', 67.0),
  ('mid_k0d', 'DIVIDE', 'mid_k0h', 163.0),
  ('mid_k0f', 'FRACT', 'mid_k0d'),
  ('mid_k0m', 'ADD', 'mid_k0f', 0.271),
  ('mid_k0square', 'MULTIPLY', 'mid_k0m', 'mid_k0m'),
  ('mid_k0scale', 'MULTIPLY', 43.81, 'mid_k0square'),
  ('mid_k0r', 'FRACT', 'mid_k0scale'),
  ('mid_k1x', 'MULTIPLY', 'mid_aa', 37.0),
  ('mid_k1y', 'MULTIPLY', 'mid_b', 59.0),
  ('mid_k1z', 'ADD', 'mid_k1x', 'mid_k1y'),
  ('mid_k1h', 'ADD', 'mid_k1z', 67.0),
  ('mid_k1d', 'DIVIDE', 'mid_k1h', 163.0),
  ('mid_k1f', 'FRACT', 'mid_k1d'),
  ('mid_k1m', 'ADD', 'mid_k1f', 0.271),
  ('mid_k1square', 'MULTIPLY', 'mid_k1m', 'mid_k1m'),
  ('mid_k1scale', 'MULTIPLY', 43.81, 'mid_k1square'),
  ('mid_k1r', 'FRACT', 'mid_k1scale'),
  ('mid_k2x', 'MULTIPLY', 'mid_a', 37.0),
  ('mid_k2y', 'MULTIPLY', 'mid_bb', 59.0),
  ('mid_k2z', 'ADD', 'mid_k2x', 'mid_k2y'),
  ('mid_k2h', 'ADD', 'mid_k2z', 67.0),
  ('mid_k2d', 'DIVIDE', 'mid_k2h', 163.0),
  ('mid_k2f', 'FRACT', 'mid_k2d'),
  ('mid_k2m', 'ADD', 'mid_k2f', 0.271),
  ('mid_k2square', 'MULTIPLY', 'mid_k2m', 'mid_k2m'),
  ('mid_k2scale', 'MULTIPLY', 43.81, 'mid_k2square'),
  ('mid_k2r', 'FRACT', 'mid_k2scale'),
  ('mid_k3x', 'MULTIPLY', 'mid_aa', 37.0),
  ('mid_k3y', 'MULTIPLY', 'mid_bb', 59.0),
  ('mid_k3z', 'ADD', 'mid_k3x', 'mid_k3y'),
  ('mid_k3h', 'ADD', 'mid_k3z', 67.0),
  ('mid_k3d', 'DIVIDE', 'mid_k3h', 163.0),
  ('mid_k3f', 'FRACT', 'mid_k3d'),
  ('mid_k3m', 'ADD', 'mid_k3f', 0.271),
  ('mid_k3square', 'MULTIPLY', 'mid_k3m', 'mid_k3m'),
  ('mid_k3scale', 'MULTIPLY', 43.81, 'mid_k3square'),
  ('mid_k3r', 'FRACT', 'mid_k3scale'),
  ('mid_lxd', 'SUBTRACT', 'mid_k1r', 'mid_k0r'),
  ('mid_lxm', 'MULTIPLY', 'mid_fx', 'mid_lxd'),
  ('mid_lx', 'ADD', 'mid_k0r', 'mid_lxm'),
  ('mid_uxd', 'SUBTRACT', 'mid_k3r', 'mid_k2r'),
  ('mid_uxm', 'MULTIPLY', 'mid_fx', 'mid_uxd'),
  ('mid_ux', 'ADD', 'mid_k2r', 'mid_uxm'),
  ('mid_zd', 'SUBTRACT', 'mid_ux', 'mid_lx'),
  ('mid_zm', 'MULTIPLY', 'mid_fy', 'mid_zd'),
  ('mid_z', 'ADD', 'mid_lx', 'mid_zm'),
  ('sand_u', 'MULTIPLY', 'court_x', 2.72),
  ('sand_v', 'MULTIPLY', 'court_y', 3.11),
  ('sand_a', 'FLOOR', 'sand_u'),
  ('sand_b', 'FLOOR', 'sand_v'),
  ('sand_aa', 'ADD', 'sand_a', 1.0),
  ('sand_bb', 'ADD', 'sand_b', 1.0),
  ('sand_x', 'FRACT', 'sand_u'),
  ('sand_fx', 'SMOOTHSTEP', 'sand_x', 0.0, 1.0),
  ('sand_y', 'FRACT', 'sand_v'),
  ('sand_fy', 'SMOOTHSTEP', 'sand_y', 0.0, 1.0),
  ('sand_k0x', 'MULTIPLY', 'sand_a', 37.0),
  ('sand_k0y', 'MULTIPLY', 'sand_b', 59.0),
  ('sand_k0z', 'ADD', 'sand_k0x', 'sand_k0y'),
  ('sand_k0h', 'ADD', 'sand_k0z', 101.0),
  ('sand_k0d', 'DIVIDE', 'sand_k0h', 163.0),
  ('sand_k0f', 'FRACT', 'sand_k0d'),
  ('sand_k0m', 'ADD', 'sand_k0f', 0.271),
  ('sand_k0square', 'MULTIPLY', 'sand_k0m', 'sand_k0m'),
  ('sand_k0scale', 'MULTIPLY', 43.81, 'sand_k0square'),
  ('sand_k0r', 'FRACT', 'sand_k0scale'),
  ('sand_k1x', 'MULTIPLY', 'sand_aa', 37.0),
  ('sand_k1y', 'MULTIPLY', 'sand_b', 59.0),
  ('sand_k1z', 'ADD', 'sand_k1x', 'sand_k1y'),
  ('sand_k1h', 'ADD', 'sand_k1z', 101.0),
  ('sand_k1d', 'DIVIDE', 'sand_k1h', 163.0),
  ('sand_k1f', 'FRACT', 'sand_k1d'),
  ('sand_k1m', 'ADD', 'sand_k1f', 0.271),
  ('sand_k1square', 'MULTIPLY', 'sand_k1m', 'sand_k1m'),
  ('sand_k1scale', 'MULTIPLY', 43.81, 'sand_k1square'),
  ('sand_k1r', 'FRACT', 'sand_k1scale'),
  ('sand_k2x', 'MULTIPLY', 'sand_a', 37.0),
  ('sand_k2y', 'MULTIPLY', 'sand_bb', 59.0),
  ('sand_k2z', 'ADD', 'sand_k2x', 'sand_k2y'),
  ('sand_k2h', 'ADD', 'sand_k2z', 101.0),
  ('sand_k2d', 'DIVIDE', 'sand_k2h', 163.0),
  ('sand_k2f', 'FRACT', 'sand_k2d'),
  ('sand_k2m', 'ADD', 'sand_k2f', 0.271),
  ('sand_k2square', 'MULTIPLY', 'sand_k2m', 'sand_k2m'),
  ('sand_k2scale', 'MULTIPLY', 43.81, 'sand_k2square'),
  ('sand_k2r', 'FRACT', 'sand_k2scale'),
  ('sand_k3x', 'MULTIPLY', 'sand_aa', 37.0),
  ('sand_k3y', 'MULTIPLY', 'sand_bb', 59.0),
  ('sand_k3z', 'ADD', 'sand_k3x', 'sand_k3y'),
  ('sand_k3h', 'ADD', 'sand_k3z', 101.0),
  ('sand_k3d', 'DIVIDE', 'sand_k3h', 163.0),
  ('sand_k3f', 'FRACT', 'sand_k3d'),
  ('sand_k3m', 'ADD', 'sand_k3f', 0.271),
  ('sand_k3square', 'MULTIPLY', 'sand_k3m', 'sand_k3m'),
  ('sand_k3scale', 'MULTIPLY', 43.81, 'sand_k3square'),
  ('sand_k3r', 'FRACT', 'sand_k3scale'),
  ('sand_lxd', 'SUBTRACT', 'sand_k1r', 'sand_k0r'),
  ('sand_lxm', 'MULTIPLY', 'sand_fx', 'sand_lxd'),
  ('sand_lx', 'ADD', 'sand_k0r', 'sand_lxm'),
  ('sand_uxd', 'SUBTRACT', 'sand_k3r', 'sand_k2r'),
  ('sand_uxm', 'MULTIPLY', 'sand_fx', 'sand_uxd'),
  ('sand_ux', 'ADD', 'sand_k2r', 'sand_uxm'),
  ('sand_zd', 'SUBTRACT', 'sand_ux', 'sand_lx'),
  ('sand_zm', 'MULTIPLY', 'sand_fy', 'sand_zd'),
  ('sand_z', 'ADD', 'sand_lx', 'sand_zm'),
  ('centerA', 'SUBTRACT', 'broad_z', 0.5),
  ('mottledValues', 'MULTIPLY', 0.043, 'centerA'),
  ('unevenWeathering', 'SMOOTHSTEP', 'mid_z', 0.35, 0.86),
  ('faintDiscoloring', 'MULTIPLY', -0.019, 'unevenWeathering'),
  ('centerC', 'SUBTRACT', 'sand_z', 0.5),
  ('lightGrain', 'MULTIPLY', 0.013, 'centerC'),
  ('concreteBody', 'ADD', 'mottledValues', 'faintDiscoloring'),
  ('lightVariation', 'ADD', 'concreteBody', 'lightGrain'),
  ('lateEastOnly', 'SMOOTHSTEP', 'x', 69.0, 108.0),
  ('warmEasternEnd', 'MULTIPLY', 0.28, 'lateEastOnly'),
  ('areaWeight', 'SUBTRACT', 0.92, 'warmEasternEnd')],
 'lightVariation',
 'areaWeight')
RGB=(0.347, 0.316, 0.311)
def _shape(o):
 h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
 for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',len(f.vertices),*f.vertices))
 return h.hexdigest()
def _principled(m):
 p=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes and m.node_tree else None
 if not p or p.type!='BSDF_PRINCIPLED':raise ValueError('篮球场原主材质不符。')
 return p
def _theme(m):
 n=_principled(m)
 return (m.name.split('.')[0],tuple(n.inputs['Base Color'].default_value),n.inputs['Roughness'].default_value,n.inputs['Metallic'].default_value)
def _graph(m):
 def value(x):
  v=getattr(x,'default_value',None)
  try:return list(v)
  except TypeError:return v
 p=m.node_tree; attributes=('operation','clamp','interpolation_type','data_type','blend_type')
 a=[[n.name,n.bl_idname,[(k,getattr(n,k,None))for k in attributes],[(x.identifier,value(x))for x in n.inputs]]for n in sorted(p.nodes,key=lambda n:n.name)]
 e=sorted([[x.from_node.name,x.from_socket.identifier,x.to_node.name,x.to_socket.identifier]for x in p.links])
 return hashlib.sha256(json.dumps([list(m.diffuse_color),a,e],separators=(',',':')).encode()).hexdigest()
def _source(scene,installed):
 bpy.context.view_layer.update()
 if not scene.get('v192_court_and_main_goals'):raise ValueError('既有配套东端接板尚未安装。')
 objs={}
 for name,c in CFG.items():
  o=scene.objects.get(name)
  if (not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or o.data.users!=1 or
      len(o.data.vertices)!=c['v'] or len(o.data.polygons)!=c['p'] or _shape(o)!=c['shape']):
   raise ValueError('原球场的网格不是已核对的版本：'+name)
  m=o.data
  if (len(m.materials)!=1+int(installed) or not m.materials[0] or _theme(m.materials[0])!=tuple(c['old']) or
      _principled(m.materials[0]).inputs['Base Color'].is_linked or
      any(f.material_index!=(1 if installed and f.index in c['faces'] else c['indices'][f.index]) for f in m.polygons)):
   raise ValueError('篮球场原材质槽或非顶面已改：'+name)
  objs[name]=o
 return objs
def _build(s):
 m=s.copy();m.name=MAT;m.use_fake_user=False;m.diffuse_color=(*RGB,1.)
 t=m.node_tree; link=t.links.new
 def node(k,n,label=None):
  x=t.nodes.new(k);x.name=n;x.label=label or n;return x
 def val(d,q):
  if isinstance(q,bpy.types.NodeSocket):link(q,d)
  else:d.default_value=q
 try:
  g=node('ShaderNodeNewGeometry','Existing world position','原面世界坐标')
  j=node('ShaderNodeSeparateXYZ','Court XY','只用真实原顶面坐标')
  link(g.outputs['Position'],j.inputs[0])
  f={k:j.outputs[k.upper()]for k in ('x','y')}
  for i,(k,op,*v)in enumerate(OPS[0]):
   v=[f[a] if isinstance(a,str)else a for a in v]
   if op=='SMOOTHSTEP':
    n=node('ShaderNodeMapRange',k);n.interpolation_type='SMOOTHSTEP';n.clamp=True
    for key,a in zip(('Value','From Min','From Max','To Min','To Max'),[*v,0.,1.]):val(n.inputs[key],a)
    f[k]=n.outputs['Result']
   else:
    n=node('ShaderNodeMath',k);n.operation=op
    for a,b in zip(n.inputs,v):val(a,b)
    f[k]=n.outputs[0]
   n.location=(200*(i//16),-140*(i%16))
  c=node('ShaderNodeCombineXYZ','One scalar wear field','无接缝和无重复贴图')
  for q in c.inputs:val(q,f[OPS[1]])
  b=node('ShaderNodeVectorMath','Gray concrete albedo','原混凝土灰色及云斑');b.operation='ADD'
  link(c.outputs[0],b.inputs[0]);b.inputs[1].default_value=RGB
  z=node('ShaderNodeMixRGB','Keep stock outside scope','接到原色，不添加表面')
  p=_principled(m);val(z.inputs[0],f[OPS[2]])
  z.inputs[1].default_value=p.inputs['Base Color'].default_value
  link(b.outputs['Vector'],z.inputs[2]);link(z.outputs[0],p.inputs['Base Color'])
  return m
 except BaseException:
  bpy.data.materials.remove(m,do_unlink=True)
  raise
def add_v241_sport_concrete(scene,asset_dir=None):
 if scene.get(TAG) or bpy.data.materials.get(MAT):raise ValueError('原球场灰水泥已安装。')
 objs=_source(scene,False)
 if any(OBJFLAG in o for o in objs.values()):raise ValueError('原球场状态标记已被占用。')
 mats=set()
 for o in objs.values():
  m=o.data.materials[0];u=_theme(m)
  # Distinct original names are retained on their geometry, but the target recipe uses one stock PBR.
  mats.add(u[1:])
 if len(mats)!=1:raise ValueError('相接的原大坪没有同一种水泥基材。')
 p=None;changed=[]
 try:
  p=_build(next(iter(objs.values())).data.materials[0]);sig=_graph(p)
  for n,o in objs.items():
   m=o.data;m.materials.append(p);changed.append((n,o))
   for k in CFG[n]['faces']:m.polygons[k].material_index=1
   o[OBJFLAG]=sig
  scene[TAG]=True
  return p
 except BaseException:
  for n,o in changed:
   m=o.data
   for k in CFG[n]['faces']:m.polygons[k].material_index=CFG[n]['indices'][k]
   m.materials.pop(index=1)
   if OBJFLAG in o:del o[OBJFLAG]
  if TAG in scene:del scene[TAG]
  if p and p.users==0:bpy.data.materials.remove(p)
  raise
def restore_v241_sport_concrete(scene):
 if scene.get(TAG) is not True:return False
 objs=_source(scene,True);p=next(iter(objs.values())).data.materials[1];sig=_graph(p)
 if p.name!=MAT or p.users!=len(objs) or any(o.data.materials[1]!=p or o.get(OBJFLAG)!=sig for o in objs.values()):
  raise ValueError('球场饰材已编辑，保留现场改动。')
 for n,o in objs.items():
  m=o.data
  for k in CFG[n]['faces']:m.polygons[k].material_index=CFG[n]['indices'][k]
  m.materials.pop(index=1);del o[OBJFLAG]
 bpy.data.materials.remove(p,do_unlink=True);del scene[TAG]
 return True
