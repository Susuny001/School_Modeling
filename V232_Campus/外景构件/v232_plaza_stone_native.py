"""Add two painted groups and the registered east stone edge, preserving the original plaza."""
from pathlib import Path
from hashlib import sha256
from struct import pack
from collections import Counter
import bpy
ASSET='广场东缘浅石面与标线_原位.blend'
GROUP='安装 · 广场东缘浅石与标线'
STATE='v232_plaza_east_stone_marks'
PREVIOUS='v231_center_flag_square_stone'
CFG={'base': {'GroundSurface_000005__b3899fdb': ('50bc19a83cb7aee0c0d67c45dc44d2fdc9ffa72c4765cb056c0433ac6f6c3cd4',
                                             512,
                                             1024),
          'GroundSurface_000001__b59cbc13': ('ab07aa34c444c1d9fd560aada7b6bcbbba5380d5e00afabc8a091ee163bcd369',
                                             92486,
                                             49219)},
 'bushes': {'Shrub_000023__cb8565e0': ('15d63cb38cce8c423fd710ac6f8c274abb8b2fd02fe8956bff1d51aec45e1455',
                                       42,
                                       80,
                                       ('tree_leaf3',)),
            'Shrub_000024__4bc11fb0': ('9c6693749b3ede6fedb954301d2232278607c163cc1b90bb54a48b5930a2502f',
                                       42,
                                       80,
                                       ('tree_leaf3',)),
            'Shrub_000025__46b345ac': ('61e4e77f7daa5e2874adb6eb418085041a3a308a9f8052ad161226fa24bca3ff',
                                       42,
                                       80,
                                       ('tree_leaf',)),
            'Shrub_000026__86b345a5': ('cb68e6da6961b532c5ab4dd8354b719e85d6cfc2a6fa6f97c7bf8de0a0767d24',
                                       42,
                                       80,
                                       ('tree_leaf2',)),
            'Shrub_000027__84eebf59': ('4c3b48495022b672b7a04f58807f86a52492c960e91efbca3982f6bd084d6479',
                                       42,
                                       80,
                                       ('tree_leaf3',)),
            'Shrub_000028__a5547079': ('f42534b072765d0b87f8b7542dce4d93e18ebc47957797300997ae433bdf6dcd',
                                       42,
                                       80,
                                       ('tree_leaf3',))},
 'objects': {'V232 · 广场东缘浅石外沿': ('9017127d529b6f9ded8ca627aaf4473171722c4bbefddea91fca4d59281a7950',
                                 412,
                                 (('V232 · 广场现状浅暖灰石',
                                   (0.44200000166893005, 0.4300000071525574, 0.4000000059604645, 1.0),
                                   0.7599999904632568,
                                   0.0,
                                   1.0,
                                   0.0),
                                  ('V232 · 广场旧净白浅线',
                                   (0.6050000190734863, 0.593999981880188, 0.550000011920929, 1.0),
                                   0.7900000214576721,
                                   0.0,
                                   1.0,
                                   0.0),
                                  ('V232 · 广场旧暖白浅线',
                                   (0.6439999938011169, 0.6230000257492065, 0.5740000009536743, 1.0),
                                   0.800000011920929,
                                   0.0,
                                   1.0,
                                   0.0))),
             'V232 · 广场东缘第1组旧浅色线': ('421d5c1e962025773d4669decee91d7fc0a1cb01e0b57808d0ecf55ecb2ce5f4',
                                    2296,
                                    (('V232 · 广场现状浅暖灰石',
                                      (0.44200000166893005, 0.4300000071525574, 0.4000000059604645, 1.0),
                                      0.7599999904632568,
                                      0.0,
                                      1.0,
                                      0.0),
                                     ('V232 · 广场旧净白浅线',
                                      (0.6050000190734863, 0.593999981880188, 0.550000011920929, 1.0),
                                      0.7900000214576721,
                                      0.0,
                                      1.0,
                                      0.0),
                                     ('V232 · 广场旧暖白浅线',
                                      (0.6439999938011169, 0.6230000257492065, 0.5740000009536743, 1.0),
                                      0.800000011920929,
                                      0.0,
                                      1.0,
                                      0.0))),
             'V232 · 广场东缘第2组旧浅色线': ('86e49452f9b9d85d6bba85707f0180bbe2e9cf2859f2e7c91624bf18f338d73e',
                                    2368,
                                    (('V232 · 广场现状浅暖灰石',
                                      (0.44200000166893005, 0.4300000071525574, 0.4000000059604645, 1.0),
                                      0.7599999904632568,
                                      0.0,
                                      1.0,
                                      0.0),
                                     ('V232 · 广场旧净白浅线',
                                      (0.6050000190734863, 0.593999981880188, 0.550000011920929, 1.0),
                                      0.7900000214576721,
                                      0.0,
                                      1.0,
                                      0.0),
                                     ('V232 · 广场旧暖白浅线',
                                      (0.6439999938011169, 0.6230000257492065, 0.5740000009536743, 1.0),
                                      0.800000011920929,
                                      0.0,
                                      1.0,
                                      0.0)))}}


def _geometry(o,include_material=False,matrix=None):
    h=sha256()
    m=o.matrix_world if matrix is None else matrix
    for v in o.data.vertices:h.update(pack('<3f',*(m@v.co)))
    for f in o.data.polygons:
        h.update(pack(f'<{len(f.vertices)+1}I',len(f.vertices),*f.vertices))
        if include_material:h.update(pack('<I',f.material_index))
    return h.hexdigest()


def _colors(m):
    if not m or not m.use_nodes:raise ValueError('缺少石面或浅线饰材。')
    b=m.node_tree.nodes.get('Principled BSDF')
    keys=('Base Color','Roughness','Metallic','Alpha','Transmission Weight')
    if not b or any(b.inputs[k].is_linked for k in keys):raise ValueError('石面饰材参数不符。')
    return (str(m.name),tuple(b.inputs[keys[0]].default_value),*(float(b.inputs[k].default_value) for k in keys[1:]))


def _static_world(o):
    # Hidden objects are not evaluated on Blend reopen; their matrix_world can
    # be identity. Compose the saved local object transforms without unhiding.
    if o.constraints or (o.parent and o.parent_type!='OBJECT'):
        raise ValueError('灌木的静态层级已变：'+o.name)
    return (_static_world(o.parent) @ o.matrix_parent_inverse @ o.matrix_basis
            if o.parent else o.matrix_basis)


def _source(scene,hidden=False):
    bpy.context.view_layer.update()
    for name, (sig, verts, polys) in CFG['base'].items():
        o=scene.objects.get(name)
        if (not o or o.type!='MESH' or o.modifiers or o.hide_render or o.hide_viewport or
                len(o.data.vertices)!=verts or len(o.data.polygons)!=polys or _geometry(o)!=sig):
            raise ValueError('原广场浅石接边或基底不符：'+name)
    bushes=[]
    for name,(sig,verts,polys,mt) in CFG['bushes'].items():
        o=scene.objects.get(name)
        if (not o or o.type!='MESH' or o.modifiers or o.children or
                o.hide_render!=hidden or o.hide_viewport!=hidden or
                len(o.data.vertices)!=verts or len(o.data.polygons)!=polys or
                not o.parent or o.parent.name!='Shrubs__9c7b4b78' or _geometry(o,True,_static_world(o))!=sig or
                tuple(m.name.split('.')[0] for m in o.data.materials)!=mt):
            raise ValueError('广场已核低灌木对象不符：'+name)
        bushes.append(o)
    return bushes


def _candidate(col):
    if not col or col.children or set(col.objects.keys())!=set(CFG['objects']):
        raise ValueError('未找到完整的东缘浅石面与浅线组。')
    for n,(digest,count,mats) in CFG['objects'].items():
        o=col.objects[n]
        if (o.type!='MESH' or o.parent or o.modifiers or o.hide_render or o.hide_viewport or
                len(o.data.polygons)!=count or _geometry(o,True)!=digest or
                tuple(_colors(m) for m in o.data.materials)!=mats):
            raise ValueError('原位外沿饰件缺失或被更改：'+n)
        ed=Counter(tuple(sorted(e)) for f in o.data.polygons for e in f.edge_keys)
        if not ed or set(ed.values())!={2}:raise ValueError('原位饰件需独立闭合。')
    return col


def _remove(c):
    meshes={o.data for o in c.objects if o.type=='MESH'}
    mats={m for me in meshes for m in me.materials if m}
    for o in list(c.objects):bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(c)
    for me in meshes:
        if not me.users:bpy.data.meshes.remove(me)
    for m in mats:
        if not m.users:bpy.data.materials.remove(m)


def add_v232_plaza_east_stone_marks(scene, asset_dir=None):
    if scene.get(PREVIOUS) is not True:raise ValueError('请先验证 V231 整校外饰。')
    if STATE in scene or GROUP in bpy.data.collections or any(n in bpy.data.objects for n in CFG['objects']):
        raise ValueError('广场东缘饰件已经安装。')
    bushes=_source(scene)
    p=(Path(asset_dir) if asset_dir else Path(__file__).resolve().parent)/ASSET
    with bpy.data.libraries.load(str(p),link=False) as (a,b):
        if GROUP not in a.collections:raise ValueError('原位快照缺失东缘安装组。')
        b.collections=[GROUP]
    c=b.collections[0]
    try:
        scene.collection.children.link(c);bpy.context.view_layer.update()
        _candidate(c)
        for o in bushes:o.hide_render=o.hide_viewport=True
        scene[STATE]=True
        return c
    except BaseException:
        for o in bushes:o.hide_render=o.hide_viewport=False
        _remove(c)
        if STATE in scene:del scene[STATE]
        bpy.context.view_layer.update();raise


def restore_v232_plaza_east_stone_marks(scene):
    if scene.get(STATE) is not True:raise ValueError('本场景未安装广场东缘饰件。')
    c=scene.collection.children.get(GROUP)
    bpy.context.view_layer.update();_candidate(c);bushes=_source(scene,hidden=True);_remove(c)
    for o in bushes:o.hide_render=o.hide_viewport=False
    del scene[STATE];bpy.context.view_layer.update()
