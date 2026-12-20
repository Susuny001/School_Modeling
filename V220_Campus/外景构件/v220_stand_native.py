"""Append only the verified V220 closed rear-wall appearance."""
from collections import Counter
from pathlib import Path
import hashlib
import math
import struct
import bpy

STAND220_ASSET = '北看台西翼连续后墙_原位.blend'
STAND220_COLLECTION = '安装 · V220 北看台西翼连续后墙'
STAND220_STATE = 'v220_west_stand_wall'
STAND220_SOURCE = 'Wall_000001__48ebb6d9'
STAND220_PREV = ('v219_science_long_slot_roof','v219_garden_dry_bed_tone')
STAND220_PLAN = {'source': {'Wall_000001__48ebb6d9': {'shape': '3b8766974815a49613ec472d50128642d4e2e9066241f16767d3362291f0d921', 'mat': ['STADIUM_ACCESS__wall_warm'], 'ref': {'name': 'Wall_000001__48ebb6d9', 'p': [[-6.5, 331.010009765625, 3.25], [-6.5, 331.010009765625, 4.650000095367432], [-6.5, 331.19000244140625, 3.25], [-6.5, 331.19000244140625, 4.650000095367432], [67.0, 331.010009765625, 3.25], [67.0, 331.010009765625, 4.650000095367432], [67.0, 331.19000244140625, 3.25], [67.0, 331.19000244140625, 4.650000095367432]], 't': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'poly': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['STADIUM_ACCESS__wall_warm', [0.715693473815918, 0.68668532371521, 0.5906188488006592, 1.0], 0.4000000059604645, 0.0]], 'box': [[-6.5, 331.010009765625, 3.25], [67.0, 331.19000244140625, 4.650000095367432]], 'sha': '3b8766974815a49613ec472d50128642d4e2e9066241f16767d3362291f0d921'}}, 'Slab_000118__1250347a': {'shape': 'af28f2ba79d896049ccd671fe961316431c8d2291f4fff00ac993f6e5ed242fc', 'mat': ['offwhite'], 'ref': {'name': 'Slab_000118__1250347a', 'p': [[-28.700000762939453, 338.0250244140625, 3.5399999618530273], [-28.700000762939453, 338.0250244140625, 4.019999980926514], [-28.700000762939453, 339.375, 3.5399999618530273], [-28.700000762939453, 339.375, 4.019999980926514], [58.70000076293945, 338.0250244140625, 3.5399999618530273], [58.70000076293945, 338.0250244140625, 4.019999980926514], [58.70000076293945, 339.375, 3.5399999618530273], [58.70000076293945, 339.375, 4.019999980926514]], 't': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'poly': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'box': [[-28.700000762939453, 338.0250244140625, 3.5399999618530273], [58.70000076293945, 339.375, 4.019999980926514]]}}, 'Slab_000126__4bdef694': {'shape': 'e5ec118e37ce04064cfe9e34690522fdfd152e5e18949692b313dcfc5084f711', 'mat': ['stone'], 'ref': {'name': 'Slab_000126__4bdef694', 'p': [[-8.5, 338.010009765625, 4.03000020980835], [-8.5, 338.010009765625, 4.130000114440918], [-8.5, 339.3900146484375, 4.03000020980835], [-8.5, 339.3900146484375, 4.130000114440918], [-5.5, 338.010009765625, 4.03000020980835], [-5.5, 338.010009765625, 4.130000114440918], [-5.5, 339.3900146484375, 4.03000020980835], [-5.5, 339.3900146484375, 4.130000114440918]], 't': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'poly': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'box': [[-8.5, 338.010009765625, 4.03000020980835], [-5.5, 339.3900146484375, 4.130000114440918]]}}}, 'meshes': {'V220 · 北看台西翼连续后墙': {'p': [[-28.670000076293945, 339.24700927734375, 3.943000078201294], [-28.670000076293945, 339.52899169921875, 3.943000078201294], [-28.670000076293945, 339.52899169921875, 5.03000020980835], [-28.670000076293945, 339.3738098144531, 5.03000020980835], [-28.670000076293945, 339.3738098144531, 4.015600204467773], [-28.670000076293945, 339.24700927734375, 4.015600204467773], [-8.508000373840332, 339.24700927734375, 3.943000078201294], [-8.508000373840332, 339.52899169921875, 3.943000078201294], [-8.508000373840332, 339.52899169921875, 5.03000020980835], [-8.508000373840332, 339.3738098144531, 5.03000020980835], [-8.508000373840332, 339.3738098144531, 4.015600204467773], [-8.508000373840332, 339.24700927734375, 4.015600204467773]], 't': [[4, 1, 0], [6, 7, 10], [5, 4, 0], [6, 10, 11], [3, 2, 1], [7, 8, 9], [4, 3, 1], [7, 9, 10], [0, 1, 7], [0, 7, 6], [1, 2, 8], [1, 8, 7], [2, 3, 9], [2, 9, 8], [3, 4, 10], [3, 10, 9], [4, 5, 11], [4, 11, 10], [5, 0, 6], [5, 6, 11]], 'mat': ['STADIUM_ACCESS__wall_warm'], 'slots': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}}


def weststand220_shape(o):
    h=hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
    for f in o.data.polygons:
        h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
    return h.hexdigest()


def weststand220_stem(n):
    a,d,b=n.rpartition('.')
    return a if d and b.isdecimal() else n


def weststand220_guard(scene,plan):
    if not all(scene.get(s) is True for s in STAND220_PREV):
        raise ValueError('请先验证并安装完整 V219 外景。')
    src=plan['source']
    if STAND220_SOURCE not in src:
        raise ValueError('缺不可替换的看台承托引用。')
    bpy.context.view_layer.update()
    held={}
    for n,r in src.items():
        o=scene.objects.get(n)
        sha=r.get('shape',r.get('sha'))
        mats=r.get('mat')
        if mats is None and 'materials' in r:
            mats=[m[0] if isinstance(m,list) else m for m in r['materials']]
        if not o or o.type!='MESH' or o.hide_viewport or o.hide_render:
            raise ValueError('缺少原位外饰构件 '+n)
        if not sha or weststand220_shape(o)!=sha:
            raise ValueError('原位网格签名不符 '+n)
        if mats is not None and [weststand220_stem(m.name) if m else None for m in o.data.materials]!=mats:
            raise ValueError('原位饰面签名不符 '+n)
        mat_ref=r.get('materials')
        if mat_ref is not None and all(isinstance(m,list) and len(m)==4 for m in mat_ref):
            for m,(_,c,ro,me) in zip(o.data.materials,mat_ref,strict=True):
                if tuple(m.diffuse_color)!=tuple(c) or m.roughness!=ro or m.metallic!=me:
                    raise ValueError('原位饰面数值不符 '+n)
        held[n]=o
    return held


def weststand220_mats(d):
    return d.get('mat',['STADIUM_ACCESS__wall'])


def weststand220_check(o,d):
    if not o or o.type!='MESH' or o.parent or o.modifiers or o.constraints or o.hide_viewport or o.hide_render:
        raise ValueError('V220 外墙快照含非预期对象状态。')
    p=[list(o.matrix_world@q.co) for q in o.data.vertices]
    t=[list(q.vertices) for q in o.data.polygons]
    if p!=d['p'] or t!=d['t'] or any(len(f)!=3 for f in t) or not all(math.isfinite(v) for q in p for v in q):
        raise ValueError('快照网格签名不符 '+o.name)
    es=Counter((a,b) for f in t for a,b in zip(f,f[1:]+f[:1]))
    if not es or not all(v==1 and es[b,a]==1 for (a,b),v in es.items()):
        raise ValueError('西翼外墙必须由闭合实体组成。')
    slots=d.get('slots',[0]*len(t))
    if ([q.material_index for q in o.data.polygons]!=slots or
        [weststand220_stem(m.name) if m else None for m in o.data.materials]!=weststand220_mats(d)):
        raise ValueError('快照饰面槽不符 '+o.name)
    for m in o.data.materials:
        if not m or m.diffuse_color[3]!=1:
            raise ValueError('外墙不可透视。')
        if m.use_nodes:
            bs=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
            if len(bs)!=1 or any(bs[0].inputs[k].is_linked or bs[0].inputs[k].default_value!=v
                                 for k,v in [('Alpha',1),('Transmission Weight',0)]):
                raise ValueError('外墙材质不可透视。')


def weststand220_ptrs():
    keys=('objects','collections','meshes','materials','node_groups','images')
    return {k:{x.as_pointer() for x in getattr(bpy.data,k)} for k in keys}


def weststand220_discard(before,orphans=False):
    for k,save in before.items():
        seq=getattr(bpy.data,k)
        for x in list(seq):
            if x.as_pointer() not in save and (not orphans or x.users==0):
                seq.remove(x,do_unlink=True)


def add_v220_west_stand_wall(scene, asset_dir):
    """Append the plan only; no existing asset is hidden or edited."""
    plan=STAND220_PLAN
    if not plan or not plan['meshes']:
        raise ValueError('V220 无已核准的墙体网格。')
    if (scene.get(STAND220_STATE) or STAND220_COLLECTION in bpy.data.collections
          or any(n in bpy.data.objects for n in plan['meshes'])):
        raise ValueError('V220 西翼后墙已安装。')
    held=weststand220_guard(scene,plan)
    before=weststand220_ptrs()
    anchored={weststand220_stem(m.name):m for o in held.values() for m in o.data.materials if m}
    try:
        p=Path(asset_dir)/STAND220_ASSET
        if not p.is_file(): raise ValueError('缺少北看台西翼原位快照。')
        with bpy.data.libraries.load(str(p),link=False) as (a,b):
            if set(a.objects)!=set(plan['meshes']) or STAND220_COLLECTION not in a.collections:
                raise ValueError('原位快照含非计划对象。')
            b.objects=list(plan['meshes'])
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            if not o or o.name!=name: raise ValueError('缺少西翼外墙单件 '+name)
            weststand220_check(o,plan['meshes'][name])
        c=bpy.data.collections.new(STAND220_COLLECTION)
        scene.collection.children.link(c)
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            d=plan['meshes'][name]
            for i,key in enumerate(weststand220_mats(d)):
                row=plan.get('palette',{}).get(key)
                src=anchored.get(key)
                if src is not None:
                    o.data.materials[i]=src
                elif row is None or row.get('existing',False):
                    raise ValueError('缺少有效原位材质 '+key)
                m=o.data.materials[i]
                if row and (any(abs(x-y)>2e-6 for x,y in zip(m.diffuse_color,row['rgba'],strict=True))
                            or abs(m.roughness-row['roughness'])>2e-6 or abs(m.metallic-row['metallic'])>2e-6):
                    raise ValueError('V220 外墙饰面数值不符 '+key)
            weststand220_check(o,d)
            c.objects.link(o)
        weststand220_discard(before,orphans=True)
        scene[STAND220_STATE]=True
        bpy.context.view_layer.update()
        return c
    except BaseException:
        if STAND220_STATE in scene: del scene[STAND220_STATE]
        weststand220_discard(before)
        bpy.context.view_layer.update()
        raise
