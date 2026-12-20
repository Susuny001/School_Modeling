"""Install the registered east rear wall while retaining the bounded original center strip."""
from collections import Counter
from pathlib import Path
import hashlib
import math
import struct
import bpy

STAND221_ASSET = '北看台东翼排后墙与中央原墙保留段_原位.blend'
STAND221_COLLECTION = '安装 · V221 北看台东翼排后墙与中央原墙保留段'
STAND221_STATE = 'v221_east_stand_wall'
STAND221_SOURCE = 'Wall_000001__48ebb6d9'
STAND221_PREV = ('v220_west_stand_wall','v220_dorm_east_existing_paving_tone')
STAND221_PLAN = {'meshes': {'V221 · 东翼后缘白墙': {'p': [[40.61800003051758, 339.2460021972656, 3.940999984741211], [40.61800003051758, 339.53900146484375, 3.940999984741211], [40.61800003051758, 339.53900146484375, 5.011000156402588], [40.61800003051758, 339.3738098144531, 5.011000156402588], [40.61800003051758, 339.3738098144531, 4.0157999992370605], [40.61800003051758, 339.2460021972656, 4.0157999992370605], [55.03200149536133, 339.2460021972656, 3.940999984741211], [55.03200149536133, 339.53900146484375, 3.940999984741211], [55.03200149536133, 339.53900146484375, 5.011000156402588], [55.03200149536133, 339.3738098144531, 5.011000156402588], [55.03200149536133, 339.3738098144531, 4.0157999992370605], [55.03200149536133, 339.2460021972656, 4.0157999992370605]], 't': [[4, 1, 0], [6, 7, 10], [5, 4, 0], [6, 10, 11], [3, 2, 1], [7, 8, 9], [4, 3, 1], [7, 9, 10], [0, 1, 7], [0, 7, 6], [1, 2, 8], [1, 8, 7], [2, 3, 9], [2, 9, 8], [3, 4, 10], [3, 10, 9], [4, 5, 11], [4, 11, 10], [5, 0, 6], [5, 6, 11]], 'mat': ['STADIUM_ACCESS__wall_warm'], 'slots': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}, 'V221 · 原中棚前墙保留段': {'p': [[-6.5, 331.010009765625, 3.25], [-6.5, 331.19000244140625, 3.25], [-6.5, 331.19000244140625, 4.650000095367432], [-6.5, 331.010009765625, 4.650000095367432], [40.599998474121094, 331.010009765625, 3.25], [40.599998474121094, 331.19000244140625, 3.25], [40.599998474121094, 331.19000244140625, 4.650000095367432], [40.599998474121094, 331.010009765625, 4.650000095367432]], 't': [[2, 1, 0], [4, 5, 6], [3, 2, 0], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], 'mat': ['STADIUM_ACCESS__wall_warm'], 'slots': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}, 'source': {'Wall_000001__48ebb6d9': {'name': 'Wall_000001__48ebb6d9', 'p': [[-6.5, 331.010009765625, 3.25], [-6.5, 331.010009765625, 4.650000095367432], [-6.5, 331.19000244140625, 3.25], [-6.5, 331.19000244140625, 4.650000095367432], [67.0, 331.010009765625, 3.25], [67.0, 331.010009765625, 4.650000095367432], [67.0, 331.19000244140625, 3.25], [67.0, 331.19000244140625, 4.650000095367432]], 't': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'poly': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['STADIUM_ACCESS__wall_warm', [0.715693473815918, 0.68668532371521, 0.5906188488006592, 1.0], 0.4000000059604645, 0.0]], 'box': [[-6.5, 331.010009765625, 3.25], [67.0, 331.19000244140625, 4.650000095367432]], 'sha': '3b8766974815a49613ec472d50128642d4e2e9066241f16767d3362291f0d921', 'exact_material_rows': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]}, 'Slab_000118__1250347a': {'name': 'Slab_000118__1250347a', 'p': [[-28.700000762939453, 338.0250244140625, 3.5399999618530273], [-28.700000762939453, 338.0250244140625, 4.019999980926514], [-28.700000762939453, 339.375, 3.5399999618530273], [-28.700000762939453, 339.375, 4.019999980926514], [58.70000076293945, 338.0250244140625, 3.5399999618530273], [58.70000076293945, 338.0250244140625, 4.019999980926514], [58.70000076293945, 339.375, 3.5399999618530273], [58.70000076293945, 339.375, 4.019999980926514]], 't': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'poly': [[1, 3, 0], [4, 1, 0], [0, 3, 2], [2, 4, 0], [1, 7, 3], [5, 1, 4], [5, 7, 1], [3, 7, 2], [6, 4, 2], [2, 7, 6], [6, 5, 4], [7, 5, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['offwhite', [0.6514056324958801, 0.6583748459815979, 0.5906188488006592, 1.0], 0.4000000059604645, 0.0]], 'box': [[-28.700000762939453, 338.0250244140625, 3.5399999618530273], [58.70000076293945, 339.375, 4.019999980926514]], 'sha': 'af28f2ba79d896049ccd671fe961316431c8d2291f4fff00ac993f6e5ed242fc', 'exact_material_rows': [132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143]}, 'StructurePart_000002__4d03ffd6': {'name': 'StructurePart_000002__4d03ffd6', 'p': [[37.19999694824219, 329.20001220703125, 0.05000000074505806], [37.19999694824219, 331.20001220703125, 0.05000000074505806], [67.0, 331.20001220703125, 0.05000000074505806], [67.0, 329.20001220703125, 0.05000000074505806], [37.19999694824219, 329.20001220703125, 3.549999952316284], [37.19999694824219, 331.20001220703125, 3.549999952316284], [67.0, 331.20001220703125, 3.549999952316284], [67.0, 329.20001220703125, 3.549999952316284]], 't': [[0, 1, 2], [2, 3, 0], [6, 5, 4], [4, 7, 6], [4, 5, 0], [0, 5, 1], [5, 6, 1], [1, 6, 2], [7, 4, 3], [3, 4, 0], [6, 7, 2], [2, 7, 3]], 'poly': [[0, 1, 2], [2, 3, 0], [6, 5, 4], [4, 7, 6], [4, 5, 0], [0, 5, 1], [5, 6, 1], [1, 6, 2], [7, 4, 3], [3, 4, 0], [6, 7, 2], [2, 7, 3]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['STADIUM_ACCESS__wall', [0.7230551242828369, 0.7304607629776001, 0.6653872728347778, 1.0], 0.4000000059604645, 0.0]], 'box': [[37.19999694824219, 329.20001220703125, 0.05000000074505806], [67.0, 331.20001220703125, 3.549999952316284]], 'sha': '8784687b0853fe4f8015b7f2167c791070758687ea0a0dadd1752db2a6f2f764', 'exact_material_rows': [28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]}, 'StructurePart_000001__d45c6615': {'name': 'StructurePart_000001__d45c6615', 'p': [[40.599998474121094, 329.2200012207031, 0.05000000074505806], [67.0, 323.0, 0.05000000074505806], [40.599998474121094, 323.0, 0.05000000074505806], [37.20000076293945, 329.2200012207031, 0.05000000074505806], [37.20000076293945, 323.0, 0.05000000074505806], [-37.0, 323.0, 0.05000000074505806], [67.0, 331.0, 0.05000000074505806], [-37.0, 331.0, 0.05000000074505806], [40.599998474121094, 329.2200012207031, 3.25], [67.0, 323.0, 3.25], [40.599998474121094, 323.0, 3.25], [37.20000076293945, 329.2200012207031, 3.25], [37.20000076293945, 323.0, 3.25], [-37.0, 323.0, 3.25], [67.0, 331.0, 3.25], [-37.0, 331.0, 3.25]], 't': [[0, 1, 2], [3, 4, 5], [1, 0, 6], [3, 5, 7], [3, 6, 0], [6, 3, 7], [10, 9, 8], [13, 12, 11], [14, 8, 9], [15, 13, 11], [8, 14, 11], [15, 11, 14], [10, 8, 2], [2, 8, 0], [9, 10, 1], [1, 10, 2], [8, 11, 0], [0, 11, 3], [11, 12, 3], [3, 12, 4], [12, 13, 4], [4, 13, 5], [14, 9, 6], [6, 9, 1], [13, 15, 5], [5, 15, 7], [15, 14, 7], [7, 14, 6]], 'poly': [[0, 1, 2], [3, 4, 5], [1, 0, 6], [3, 5, 7], [3, 6, 0], [6, 3, 7], [10, 9, 8], [13, 12, 11], [14, 8, 9], [15, 13, 11], [8, 14, 11], [15, 11, 14], [10, 8, 2], [2, 8, 0], [9, 10, 1], [1, 10, 2], [8, 11, 0], [0, 11, 3], [11, 12, 3], [3, 12, 4], [12, 13, 4], [4, 13, 5], [14, 9, 6], [6, 9, 1], [13, 15, 5], [5, 15, 7], [15, 14, 7], [7, 14, 6]], 'mi': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['STADIUM_ACCESS__wall', [0.7230551242828369, 0.7304607629776001, 0.6653872728347778, 1.0], 0.4000000059604645, 0.0]], 'box': [[-37.0, 323.0, 0.05000000074505806], [67.0, 331.0, 3.25]], 'sha': '8016257ba9bfb8dd60ab3e32b2f9182b8004df5e8df56f8bbfb812df2fa2c327', 'exact_material_rows': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]}}}


def eaststand221_shape(o):
    h=hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
    for f in o.data.polygons:
        h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
    return h.hexdigest()


def eaststand221_stem(n):
    a,d,b=n.rpartition('.')
    return a if d and b.isdecimal() else n


def eaststand221_guard(scene,plan):
    if not all(scene.get(s) is True for s in STAND221_PREV):
        raise ValueError('请先验证并安装完整 V220 外景。')
    src=plan['source']
    if set(src)!={STAND221_SOURCE,'Slab_000118__1250347a','StructurePart_000001__d45c6615','StructurePart_000002__4d03ffd6'}:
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
        if not sha or eaststand221_shape(o)!=sha:
            raise ValueError('原位网格签名不符 '+n)
        if mats is not None and [eaststand221_stem(m.name) if m else None for m in o.data.materials]!=mats:
            raise ValueError('原位饰面签名不符 '+n)
        mat_ref=r.get('materials')
        if mat_ref is not None and all(isinstance(m,list) and len(m)==4 for m in mat_ref):
            for m,(_,c,ro,me) in zip(o.data.materials,mat_ref,strict=True):
                if tuple(m.diffuse_color)!=tuple(c) or m.roughness!=ro or m.metallic!=me:
                    raise ValueError('原位饰面数值不符 '+n)
        held[n]=o
    return held


def eaststand221_mats(d):
    return d.get('mat',['STADIUM_ACCESS__wall'])


def eaststand221_check(o,d):
    if not o or o.type!='MESH' or o.parent or o.modifiers or o.constraints or o.hide_viewport or o.hide_render:
        raise ValueError('V221 外墙快照含非预期对象状态。')
    p=[list(o.matrix_world@q.co) for q in o.data.vertices]
    t=[list(q.vertices) for q in o.data.polygons]
    if p!=d['p'] or t!=d['t'] or any(len(f)!=3 for f in t) or not all(math.isfinite(v) for q in p for v in q):
        raise ValueError('快照网格签名不符 '+o.name)
    es=Counter((a,b) for f in t for a,b in zip(f,f[1:]+f[:1]))
    if not es or not all(v==1 and es[b,a]==1 for (a,b),v in es.items()):
        raise ValueError('东翼白墙必须由闭合实体组成。')
    slots=d.get('slots',[0]*len(t))
    if ([q.material_index for q in o.data.polygons]!=slots or
        [eaststand221_stem(m.name) if m else None for m in o.data.materials]!=eaststand221_mats(d)):
        raise ValueError('快照饰面槽不符 '+o.name)
    for m in o.data.materials:
        if not m or m.diffuse_color[3]!=1:
            raise ValueError('外墙不可透视。')
        if m.use_nodes:
            bs=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
            if len(bs)!=1 or any(bs[0].inputs[k].is_linked or bs[0].inputs[k].default_value!=v
                                 for k,v in [('Alpha',1),('Transmission Weight',0)]):
                raise ValueError('外墙材质不可透视。')


def eaststand221_ptrs():
    keys=('objects','collections','meshes','materials','node_groups','images')
    return {k:{x.as_pointer() for x in getattr(bpy.data,k)} for k in keys}


def eaststand221_discard(before,orphans=False):
    for k,save in before.items():
        seq=getattr(bpy.data,k)
        for x in list(seq):
            if x.as_pointer() not in save and (not orphans or x.users==0):
                seq.remove(x,do_unlink=True)


def add_v221_east_stand_wall(scene, asset_dir):
    """Hide only the superseded continuous upper strip after the guarded parts are linked."""
    plan=STAND221_PLAN
    if not plan or not plan['meshes']:
        raise ValueError('V221 无已核准的墙体网格。')
    if (scene.get(STAND221_STATE) or STAND221_COLLECTION in bpy.data.collections
          or any(n in bpy.data.objects for n in plan['meshes'])):
        raise ValueError('V221 东翼后墙已安装。')
    held=eaststand221_guard(scene,plan)
    before=eaststand221_ptrs()
    anchored={eaststand221_stem(m.name):m for o in held.values() for m in o.data.materials if m}
    try:
        p=Path(asset_dir)/STAND221_ASSET
        if not p.is_file(): raise ValueError('缺少北看台西翼原位快照。')
        with bpy.data.libraries.load(str(p),link=False) as (a,b):
            if set(a.objects)!=set(plan['meshes']) or STAND221_COLLECTION not in a.collections:
                raise ValueError('原位快照含非计划对象。')
            b.objects=list(plan['meshes'])
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            if not o or o.name!=name: raise ValueError('缺少东翼白墙单件 '+name)
            eaststand221_check(o,plan['meshes'][name])
        c=bpy.data.collections.new(STAND221_COLLECTION)
        scene.collection.children.link(c)
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            d=plan['meshes'][name]
            for i,key in enumerate(eaststand221_mats(d)):
                row=plan.get('palette',{}).get(key)
                src=anchored.get(key)
                if src is not None:
                    o.data.materials[i]=src
                elif row is None or row.get('existing',False):
                    raise ValueError('缺少有效原位材质 '+key)
                m=o.data.materials[i]
                if row and (any(abs(x-y)>2e-6 for x,y in zip(m.diffuse_color,row['rgba'],strict=True))
                            or abs(m.roughness-row['roughness'])>2e-6 or abs(m.metallic-row['metallic'])>2e-6):
                    raise ValueError('V221 外墙饰面数值不符 '+key)
            eaststand221_check(o,d)
            c.objects.link(o)
        eaststand221_discard(before,orphans=True)
        original=held[STAND221_SOURCE]
        original.hide_viewport=True
        original.hide_render=True
        scene[STAND221_STATE]=True
        bpy.context.view_layer.update()
        return c
    except BaseException:
        held[STAND221_SOURCE].hide_viewport=False
        held[STAND221_SOURCE].hide_render=False
        if STAND221_STATE in scene: del scene[STAND221_STATE]
        eaststand221_discard(before)
        bpy.context.view_layer.update()
        raise
