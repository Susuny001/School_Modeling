"""V230 reversible, ornamental foliage only: no existing data, material, or surface is written."""
from pathlib import Path
from hashlib import sha256
from struct import pack
import re
import bpy

STATE = 'v230_admin_west_arc_shrubs'
ASSET = '行政楼外弧四丛矮灌木_原位.blend'
COL = '安装 · 行政楼外弧矮灌木'
OBJECTS = tuple(f'V230 · 行政楼外弧矮灌木 {i+1:02}' for i in range(4))
PREF = 'V230 · 弧墙园艺绿'
SOURCE = {'GroundSurface_000001__b59cbc13': {'shape': 'ab07aa34c444c1d9fd560aada7b6bcbbba5380d5e00afabc8a091ee163bcd369', 'bounds': [[-360.0, -300.0, -1.251175045967102], [348.0, 430.0, 0.24228668212890625]], 'v': 92486, 'f': 49219, 'm': ['ground']}, 'Admin_curved_wall_with_reveals_61': {'shape': '51b381616e753ba64a2edf2ab69cbc6d9d09c36876d5817c4adc4c537bb0451a', 'bounds': [[-38.20425796508789, -13.479508399963379, 0.5600000023841858], [-37.80794906616211, -12.898818016052246, 18.920000076293945]], 'v': 48, 'f': 72, 'm': ['V176_paint_gray_V176native']}, 'Admin_curved_wall_with_reveals_67': {'shape': 'af47c7445429eabe77b9649d41c94bb4530a6ba0c198cb64dd45ea31f773b02d', 'bounds': [[-38.78955841064453, -11.966312408447266, 0.5600000023841858], [-38.415992736816406, -11.393945693969727, 18.920000076293945]], 'v': 48, 'f': 72, 'm': ['V176_paint_gray_V176native']}, 'Admin_curved_wall_with_reveals_85': {'shape': '13083479b4585516166ff7653211bae87a24182738b29c0880cd9fdb3cf1592c', 'bounds': [[-40.103477478027344, -7.426728248596191, 0.5600000023841858], [-39.793968200683594, -6.879328727722168, 18.920000076293945]], 'v': 48, 'f': 72, 'm': ['V176_paint_gray_V176native']}, 'Admin_curved_wall_with_reveals_103': {'shape': 'bab77860faf820a3648c71b79d8add5383b1b9310b04bef179e60370cec0ed7e', 'bounds': [[-40.80585479736328, -2.887143611907959, 0.5600000023841858], [-40.55772399902344, -2.364713191986084, 18.920000076293945]], 'v': 48, 'f': 72, 'm': ['V176_paint_gray_V176native']}}
NEW = {'shape': {'V230 · 行政楼外弧矮灌木 01': 'e6dab3e92bb7b9802e19e4f8d80c325625e25aa8da080f3eff85e720663c700b', 'V230 · 行政楼外弧矮灌木 02': 'aca9a6ec524e31c0a1816cc3d38b18263ee5cef2388fb587fecbed1e4c269aec', 'V230 · 行政楼外弧矮灌木 03': '7e82031c2b594e39bebf22d3bf263126060440ce87734c43fb45bb7e5173b427', 'V230 · 行政楼外弧矮灌木 04': '8f3bd901071df436adbbcef3871702312d03124dd144d006db33a186f99b5aa7'}, 'faceMats': {'V230 · 行政楼外弧矮灌木 01': 'f70653c16cc7561f2352d3f5849e4c1b154f4c29eb7eab94b68288e4e21b4f69', 'V230 · 行政楼外弧矮灌木 02': 'e53456b9038b519bf2ff69748e409d45a9d590abb0df1ae3ab2195e0bddcbfc8', 'V230 · 行政楼外弧矮灌木 03': '7b02bf9e56bdf72e53ba47448a7a065dac8643e80c320f269b7a189dbdc739b6', 'V230 · 行政楼外弧矮灌木 04': 'e90a14a40719877d92587c4abbe0f58182df8dd19eb4d8963fce59fb0c3cfd65'}, 'factors': [['V230 · 弧墙园艺绿 1', [0.023000000044703484, 0.05700000002980232, 0.019999999552965164, 1.0], 0.8799999952316284, 0.0, 1.0, 0.0, 0.0], ['V230 · 弧墙园艺绿 2', [0.03200000151991844, 0.07500000298023224, 0.02500000037252903, 1.0], 0.8799999952316284, 0.0, 1.0, 0.0, 0.0], ['V230 · 弧墙园艺绿 3', [0.03999999910593033, 0.09099999815225601, 0.029999999329447746, 1.0], 0.8799999952316284, 0.0, 1.0, 0.0, 0.0]]}
WALL_SHADER = {'factor': {'Alpha': 1.0, 'Anisotropic': 0.0, 'Anisotropic Rotation': 0.0, 'Base Color': [0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0], 'Coat IOR': 1.5, 'Coat Normal': [0.0, 0.0, 0.0], 'Coat Roughness': 0.029999999329447746, 'Coat Tint': [1.0, 1.0, 1.0, 1.0], 'Coat Weight': 0.0, 'Diffuse Roughness': 0.0, 'Emission Color': [1.0, 1.0, 1.0, 1.0], 'Emission Strength': 0.0, 'IOR': 1.5, 'Metallic': 0.0, 'Normal': [0.0, 0.0, 0.0], 'Roughness': 0.699999988079071, 'Sheen Roughness': 0.5, 'Sheen Tint': [1.0, 1.0, 1.0, 1.0], 'Sheen Weight': 0.0, 'Specular IOR Level': 0.5, 'Specular Tint': [1.0, 1.0, 1.0, 1.0], 'Subsurface Anisotropy': 0.0, 'Subsurface IOR': 1.399999976158142, 'Subsurface Radius': [1.0, 0.20000000298023224, 0.10000000149011612], 'Subsurface Scale': 0.05000000074505806, 'Subsurface Weight': 0.0, 'Tangent': [0.0, 0.0, 0.0], 'Thin Film IOR': 1.3300000429153442, 'Thin Film Thickness': 0.0, 'Transmission Weight': 0.0, 'Weight': 0.0}, 'links': [['Principled BSDF', 'BSDF', 'Material Output', 'Surface']], 'nodes': [['Material Output', 'ShaderNodeOutputMaterial'], ['Principled BSDF', 'ShaderNodeBsdfPrincipled']]}

def _shape(o):
    h=sha256()
    for v in o.data.vertices:h.update(pack('<3f',*(o.matrix_world@v.co)))
    for p in o.data.polygons:
        h.update(pack('<I',len(p.vertices)))
        h.update(pack('<'+'I'*len(p.vertices),*p.vertices))
    return h.hexdigest()

def _mat_factors(m):
    b=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes else None
    keys=['Base Color','Roughness','Metallic','Alpha','Transmission Weight','Emission Strength']
    if b is None or any(b.inputs[k].is_linked for k in keys):raise ValueError('弧墙灌木快照材质缺失。')
    return [m.name, list(b.inputs[keys[0]].default_value), *[b.inputs[k].default_value for k in keys[1:]]]

def _old_wall_shader(m):
    t=m.node_tree if m and m.use_nodes else None
    if t is None:return None
    def norm(x):return float(x) if isinstance(x,(float,int)) else list(x)
    b=t.nodes.get('Principled BSDF')
    if b is None:return None
    return dict(nodes=sorted([n.name,n.bl_idname] for n in t.nodes),
                links=sorted([l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier] for l in t.links),
                factor={q.identifier:norm(q.default_value) for q in b.inputs if hasattr(q,'default_value')})

def _source(scene):
    bpy.context.view_layer.update()
    for n,c in SOURCE.items():
        o=scene.objects.get(n)
        if o is None or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or len(o.data.vertices)!=c['v'] or len(o.data.polygons)!=c['f'] or _shape(o)!=c['shape']:
            raise ValueError('原外弧或原下方地面与快照基准不匹配：'+n)
        if not n.startswith('GroundSurface'):
            mats=o.data.materials
            if (len(mats)!=1 or mats[0] is None or
                re.fullmatch(re.escape(c['m'][0])+r'(?:\.\d{3})?',mats[0].name) is None or
                _old_wall_shader(mats[0])!=WALL_SHADER):
                raise ValueError('原弧墙材质图不一致：'+n)

def _candidate(c):
    if c is None or c.name!=COL or c.children or set(c.objects.keys())!=set(OBJECTS):raise ValueError('弧墙灌木快照缺少原位安装组。')
    out=[]
    for name in OBJECTS:
        o=c.objects[name]
        if (o.type!='MESH' or o.parent or o.constraints or o.modifiers or o.hide_render or o.hide_viewport or
            tuple(o.location)!=(0.,0.,0.) or tuple(o.rotation_euler)!=(0.,0.,0.) or tuple(o.scale)!=(1.,1.,1.) or
            tuple(o.delta_location)!=(0.,0.,0.) or tuple(o.delta_rotation_euler)!=(0.,0.,0.) or tuple(o.delta_scale)!=(1.,1.,1.) or
            _shape(o)!=NEW['shape'][name] or sha256(bytes(p.material_index for p in o.data.polygons)).hexdigest()!=NEW['faceMats'][name] or
            [_mat_factors(m) for m in o.data.materials]!=NEW['factors']):raise ValueError('弧墙单丛灌木网格或哑光材料已变：'+name)
        out.append(o)
    return tuple(out)

def _remove(c):
    if c is None:return
    for ob in tuple(c.objects):
        mesh=ob.data if ob.type=='MESH' else None
        mats=tuple(mesh.materials) if mesh is not None else ()
        bpy.data.objects.remove(ob,do_unlink=True)
        if mesh is not None and not mesh.users:bpy.data.meshes.remove(mesh)
        for m in mats:
            if m is not None and not m.users and m.name.startswith(PREF):bpy.data.materials.remove(m)
    bpy.data.collections.remove(c,do_unlink=True)

def add_v230_admin_west_arc_shrubs(scene, asset_dir=None):
    if STATE in scene or COL in bpy.data.collections or any(k in bpy.data.objects for k in OBJECTS) or any(x[0] in bpy.data.materials for x in NEW['factors']):
        raise ValueError('弧墙矮灌木已安装。')
    _source(scene)
    p=(Path(asset_dir) if asset_dir else Path(__file__).resolve().parent)/ASSET
    if not p.is_file():raise ValueError('弧墙灌木原位 .blend 不存在。')
    with bpy.data.libraries.load(str(p),link=False) as (src,dst):
        if COL not in src.collections:raise ValueError('弧墙原位 .blend 缺少安装组。')
        dst.collections=[COL]
    c,=dst.collections
    try:
        o=_candidate(c);scene.collection.children.link(c);scene[STATE]=True
        return o
    except BaseException:
        _remove(c)
        if STATE in scene:del scene[STATE]
        raise

def restore_v230_admin_west_arc_shrubs(scene):
    if scene.get(STATE) is not True or COL not in scene.collection.children: return False
    c=scene.collection.children[COL];_candidate(c);_remove(c);del scene[STATE]
    return True
