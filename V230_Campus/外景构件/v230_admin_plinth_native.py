"""Install the two model-space administrative glazing plinths as editable exterior components."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from struct import pack
import bpy

ASSET = '行政楼双蓝幕灰墙裙与方格_原位.blend'
GROUP = '安装 · 行政楼双侧灰墙裙'
STATE = 'v230_admin_glazing_bases'
PREVIOUS = 'v229_stadium_west_infield_red'
CONFIG = {'sources': {'Window_000096__e9c86b55': ('820c35977e81ad1778e17cffbf358ba56e498db91e6285d928a2ad407bf3d0a4',
                                         156,
                                         (('V176_blue_glazing_V176native',
                                           (0.10000000149011612,
                                            0.25,
                                            0.3100000023841858,
                                            0.44999998807907104),
                                           0.4000000059604645,
                                           0.0),
                                          ('ADMIN_CONFIRMED__admin_trim_V176native',
                                           (0.32314321398735046, 0.32314321398735046, 0.2961382567882538, 1.0),
                                           0.4000000059604645,
                                           0.0))),
             'Window_000100__a49ef6c5': ('1065f57a207ccf4781fa20fa7a07d3a34e929b1997c785a72caa86e27d67d8ba',
                                         156,
                                         (('V176_blue_glazing_V176native',
                                           (0.10000000149011612,
                                            0.25,
                                            0.3100000023841858,
                                            0.44999998807907104),
                                           0.4000000059604645,
                                           0.0),
                                          ('ADMIN_CONFIRMED__admin_trim_V176native',
                                           (0.32314321398735046, 0.32314321398735046, 0.2961382567882538, 1.0),
                                           0.4000000059604645,
                                           0.0))),
             'StructurePart_000144__d08886e4': ('53b7f466ef62123ea5a67d42c7541dad4bf087f6c17bd015e549752b7d08056c',
                                                12,
                                                (('V176_paint_gray_V176native',
                                                  (0.23000000417232513,
                                                   0.2370000034570694,
                                                   0.22599999606609344,
                                                   1.0),
                                                  0.4000000059604645,
                                                  0.0),)),
             'StructurePart_000145__244ee9ff': ('f51a6241ca9244613d26d36cafc4539e827f73c7c490424bcb40ca59615c79ab',
                                                12,
                                                (('V176_paint_gray_V176native',
                                                  (0.23000000417232513,
                                                   0.2370000034570694,
                                                   0.22599999606609344,
                                                   1.0),
                                                  0.4000000059604645,
                                                  0.0),))},
 'paintSource': 'StructurePart_000144__d08886e4',
 'wallNames': ['V230 · 行政楼南侧三面灰墙裙', 'V230 · 行政楼北侧三面灰墙裙'],
 'assetDigest': 'bb704ddc39ac1e10d28b1b5eac0567dc3a2333c6eca31d0d7c01f6e2b3900cc3'}


def _stem(n):
    a,d,b=n.rpartition('.')
    return a if d and b.isdecimal() else n


def _mat(m):
    if not m:
        raise ValueError('灰墙裙关联材质缺失。')
    return (_stem(m.name), tuple(m.diffuse_color),float(m.roughness),float(m.metallic))


def _shape(o):
    h=sha256()
    for v in o.data.vertices:
        h.update(pack('<3f',*(o.matrix_world@v.co)))
    for f in o.data.polygons:
        h.update(pack(f'<{1+len(f.vertices)}I',*f.vertices,f.material_index))
    return h.hexdigest()


def _source(scene):
    bpy.context.view_layer.update()
    old={}
    for name,(sig,num,mats) in CONFIG['sources'].items():
        o=scene.objects.get(name)
        if not o or o.type!='MESH' or o.modifiers or o.hide_render or o.hide_viewport:
            raise ValueError('缺少行政楼原灰墙与蓝幕：'+name)
        o.data.calc_loop_triangles()
        if _shape(o)!=sig or len(o.data.loop_triangles)!=num or tuple(_mat(x) for x in o.data.materials)!=mats:
            raise ValueError('行政楼原灰墙与蓝幕基准不符：'+name)
        old[name]=o
    return old[CONFIG['paintSource']].data.materials[0]


def _assembly(col,check=True):
    if not col or col.children or len(col.objects)!=76:
        raise ValueError('两组墙裙的可编辑构件不齐。')
    h=sha256()
    for o in sorted(col.objects,key=lambda x:x.name):
        if o.type!='MESH' or o.parent or o.modifiers or o.hide_render or o.hide_viewport or len(o.data.materials)!=1:
            raise ValueError('墙裙新构件基础状态不符。')
        ed=Counter(tuple(sorted(k)) for p in o.data.polygons for k in p.edge_keys)
        if not ed or set(ed.values())!={2} or any(p.loop_total!=3 for p in o.data.polygons):
            raise ValueError('墙裙组件不是独立闭合网格。')
        h.update(repr((o.name,_shape(o),_mat(o.data.materials[0]))).encode('utf-8')+b'\0')
    ret=h.hexdigest()
    if check and ret!=CONFIG['assetDigest']:
        raise ValueError('灰墙裙装配文件不符。')
    return ret


def _discard(col):
    objects=list(col.objects)
    meshes={o.data for o in objects if o.type=='MESH'}
    mats={m for me in meshes for m in me.materials if m}
    for o in objects:bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(col)
    for me in meshes:
        if me.users==0:bpy.data.meshes.remove(me)
    for m in mats:
        if m.users==0:bpy.data.materials.remove(m)


def add_v230_admin_glazing_bases(scene, asset_dir=None):
    if scene.get(PREVIOUS) is not True:
        raise ValueError('请先验证 V229 正式外饰。')
    if STATE in scene or GROUP in bpy.data.collections:
        raise ValueError('行政楼对应灰墙裙已经存在。')
    orig_gray=_source(scene)
    path=Path(asset_dir) if asset_dir else Path(__file__).resolve().parent
    with bpy.data.libraries.load(str(path/ASSET),link=False) as (old,new):
        if GROUP not in old.collections:raise ValueError('快照中无独立墙裙组。')
        new.collections=[GROUP]
    col=new.collections[0]
    try:
        scene.collection.children.link(col)
        bpy.context.view_layer.update()
        _assembly(col)
        for n in CONFIG['wallNames']:
            o=col.objects[n];m=o.data.materials[0]
            if _mat(m)!=_mat(orig_gray):raise ValueError('灰墙裙未沿用现有涂装。')
            if m is not orig_gray:
                o.data.materials[0]=orig_gray
                if m.users==0:bpy.data.materials.remove(m)
        _assembly(col)
        scene[STATE]=True
        return col
    except BaseException:
        _discard(col)
        if STATE in scene:del scene[STATE]
        bpy.context.view_layer.update()
        raise


def restore_v230_admin_glazing_bases(scene):
    col=scene.collection.children.get(GROUP)
    if scene.get(STATE) is not True or not col:
        raise ValueError('本场景没有原位安装的 V230 灰墙裙。')
    bpy.context.view_layer.update()
    _assembly(col)
    _discard(col)
    del scene[STATE]
    bpy.context.view_layer.update()
