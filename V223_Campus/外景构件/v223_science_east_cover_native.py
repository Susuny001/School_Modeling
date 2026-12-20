"""Append the two independently verified sealed science-east roof parts."""
from collections import Counter
from pathlib import Path
import hashlib
import math
import struct
import bpy

EAST223_ASSET = '科学楼东尖翼墙旁浅屋盖_原位.blend'
EAST223_COLLECTION = '安装 · V223 科学楼东尖独立浅屋盖'
EAST223_STATE = 'v223_science_east_cover'
EAST223_SOURCE = 'PhysicalWallWithSmallSourceOpening__994961c6'
EAST223_PREV = ('v222_admin_false_roof_box_hidden','v222_southwest_lawn_shallow_stones')
EAST223_PLAN = {'source': {'V219 · 原科学楼连续屋面与首段封底槽': {'shape': 'b5f5ffcba92c6469bfad586559ee7f84013360af30ceb440028a1f8aba424160', 'mat': ['roof'], 'box': [[60.400001525878906, -99.9754638671875, 16.440000534057617], [76.80000305175781, 37.45999526977539, 17.755111694335938]], 'tex': [['roof', [0.024157632142305374, 0.023153366521000862, 0.020288562402129173, 1.0], 0.4000000059604645, 0.0]]}, 'PhysicalWallWithSmallSourceOpening__994961c6': {'shape': 'a6f7b250bdbdea7c6da8990016daefb4d4dffaf4ee56cf088f03f3ed66e5312e', 'mat': ['white.003'], 'box': [[66.5, 24.059999465942383, 0.34999847412109375], [75.33999633789062, 24.280000686645508, 23.18000030517578]], 'tex': [['white.003', [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0], 0.4000000059604645, 0.0]]}}, 'meshes': {'V223 · 东尖翼墙旁封实浅坡盖': {'p': [[67.69999694824219, 18.652000427246094, 17.750999450683594], [72.8550033569336, 18.652000427246094, 17.750999450683594], [72.8550033569336, 23.91699981689453, 17.750999450683594], [67.69999694824219, 23.91699981689453, 17.750999450683594], [67.69999694824219, 18.652000427246094, 18.136999130249023], [72.8550033569336, 18.652000427246094, 18.136999130249023], [72.8550033569336, 23.91699981689453, 18.445999145507812], [67.69999694824219, 23.91699981689453, 18.445999145507812]], 't': [[0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], 'mat': ['V223 · 东尖暗青灰不透明盖'], 'slots': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}, 'V223 · 东尖浅盖外沿低檐': {'p': [[67.65499877929688, 18.611000061035156, 17.753999710083008], [72.88600158691406, 18.611000061035156, 17.753999710083008], [72.88600158691406, 18.785999298095703, 17.753999710083008], [67.65499877929688, 18.785999298095703, 17.753999710083008], [67.65499877929688, 18.611000061035156, 18.170000076293945], [72.88600158691406, 18.611000061035156, 18.170000076293945], [72.88600158691406, 18.785999298095703, 18.180999755859375], [67.65499877929688, 18.785999298095703, 18.180999755859375]], 't': [[0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], 'mat': ['V223 · 东尖浅灰檐'], 'slots': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}, 'palette': {'V223 · 东尖暗青灰不透明盖': {'rgba': [0.2313, 0.2889, 0.2817, 1], 'roughness': 0.87, 'metallic': 0, 'existing': False}, 'V223 · 东尖浅灰檐': {'rgba': [0.654, 0.66, 0.619, 1], 'roughness': 0.87, 'metallic': 0, 'existing': False}}}


def eastcover223_shape(o):
    h=hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
    for f in o.data.polygons:
        h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
    return h.hexdigest()


def eastcover223_stem(n):
    a,d,b=n.rpartition('.')
    return a if d and b.isdecimal() else n


def eastcover223_guard(scene,plan):
    if not all(scene.get(s) is True for s in EAST223_PREV):
        raise ValueError('请先验证并安装完整 V222 外景。')
    src=plan['source']
    if EAST223_SOURCE not in src:
        raise ValueError('缺少科学楼原屋膜或白翼的原位承托引用。')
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
        if not sha or eastcover223_shape(o)!=sha:
            raise ValueError('原位网格签名不符 '+n)
        if mats is not None and [eastcover223_stem(m.name) if m else None for m in o.data.materials]!=[eastcover223_stem(n) for n in mats]:
            raise ValueError('原位饰面签名不符 '+n)
        mat_ref=r.get('tex')
        if mat_ref is not None and all(isinstance(m,list) and len(m)==4 for m in mat_ref):
            for m,(_,c,ro,me) in zip(o.data.materials,mat_ref,strict=True):
                if tuple(m.diffuse_color)!=tuple(c) or m.roughness!=ro or m.metallic!=me:
                    raise ValueError('原位饰面数值不符 '+n)
        held[n]=o
    return held


def eastcover223_mats(d):
    return d.get('mat',['STADIUM_ACCESS__wall'])


def eastcover223_check(o,d):
    if not o or o.type!='MESH' or o.parent or o.modifiers or o.constraints or o.hide_viewport or o.hide_render:
        raise ValueError('V223 浅盖快照含非预期对象状态。')
    p=[list(o.matrix_world@q.co) for q in o.data.vertices]
    t=[list(q.vertices) for q in o.data.polygons]
    if p!=d['p'] or t!=d['t'] or any(len(f)!=3 for f in t) or not all(math.isfinite(v) for q in p for v in q):
        raise ValueError('快照网格签名不符 '+o.name)
    es=Counter((a,b) for f in t for a,b in zip(f,f[1:]+f[:1]))
    if not es or not all(v==1 and es[b,a]==1 for (a,b),v in es.items()):
        raise ValueError('东尖浅盖必须由闭合实体组成。')
    slots=d.get('slots',[0]*len(t))
    if ([q.material_index for q in o.data.polygons]!=slots or
        [eastcover223_stem(m.name) if m else None for m in o.data.materials]!=eastcover223_mats(d)):
        raise ValueError('快照饰面槽不符 '+o.name)
    for m in o.data.materials:
        if not m or m.diffuse_color[3]!=1:
            raise ValueError('浅盖不可透视。')
        if m.use_nodes:
            bs=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
            if len(bs)!=1 or any(bs[0].inputs[k].is_linked or bs[0].inputs[k].default_value!=v
                                 for k,v in [('Alpha',1),('Transmission Weight',0)]):
                raise ValueError('浅盖材质不可透视。')


def eastcover223_ptrs():
    keys=('objects','collections','meshes','materials','node_groups','images')
    return {k:{x.as_pointer() for x in getattr(bpy.data,k)} for k in keys}


def eastcover223_discard(before,orphans=False):
    for k,save in before.items():
        seq=getattr(bpy.data,k)
        for x in list(seq):
            if x.as_pointer() not in save and (not orphans or x.users==0):
                seq.remove(x,do_unlink=True)


def add_v223_science_east_cover(scene, asset_dir):
    """Append the plan only; no existing asset is hidden or edited."""
    plan=EAST223_PLAN
    if not plan or not plan['meshes']:
        raise ValueError('V223 无已核准的墙体网格。')
    if (scene.get(EAST223_STATE) or EAST223_COLLECTION in bpy.data.collections
          or any(n in bpy.data.objects for n in plan['meshes'])):
        raise ValueError('V223 东尖浅盖已安装。')
    held=eastcover223_guard(scene,plan)
    before=eastcover223_ptrs()
    anchored={eastcover223_stem(m.name):m for o in held.values() for m in o.data.materials if m}
    try:
        p=Path(asset_dir)/EAST223_ASSET
        if not p.is_file(): raise ValueError('缺少科学楼东尖原位快照。')
        with bpy.data.libraries.load(str(p),link=False) as (a,b):
            if set(a.objects)!=set(plan['meshes']) or EAST223_COLLECTION not in a.collections:
                raise ValueError('原位快照含非计划对象。')
            b.objects=list(plan['meshes'])
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            if not o or o.name!=name: raise ValueError('缺少东尖浅盖单件 '+name)
            eastcover223_check(o,plan['meshes'][name])
        c=bpy.data.collections.new(EAST223_COLLECTION)
        scene.collection.children.link(c)
        for name,o in zip(plan['meshes'],b.objects,strict=True):
            d=plan['meshes'][name]
            for i,key in enumerate(eastcover223_mats(d)):
                row=plan.get('palette',{}).get(key)
                src=anchored.get(key)
                if src is not None:
                    o.data.materials[i]=src
                elif row is None or row.get('existing',False):
                    raise ValueError('缺少有效原位材质 '+key)
                m=o.data.materials[i]
                if row and (any(abs(x-y)>2e-6 for x,y in zip(m.diffuse_color,row['rgba'],strict=True))
                            or abs(m.roughness-row['roughness'])>2e-6 or abs(m.metallic-row['metallic'])>2e-6):
                    raise ValueError('V223 浅盖饰面数值不符 '+key)
            eastcover223_check(o,d)
            c.objects.link(o)
        eastcover223_discard(before,orphans=True)
        scene[EAST223_STATE]=True
        bpy.context.view_layer.update()
        return c
    except BaseException:
        if EAST223_STATE in scene: del scene[EAST223_STATE]
        eastcover223_discard(before)
        bpy.context.view_layer.update()
        raise
