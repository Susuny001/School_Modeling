"""Install only the signed surface planes of the public plaza color band."""
from pathlib import Path
import bpy, bmesh, hashlib, struct
ART="旗台广场彩环内缘_原位.blend"
COL="V248 · 广场原彩环内缘"
STATE="v248_plaza_inner_color_ring"
MARK="v248_original_plaza_rose_mesh"
SOURCES=[('GroundSurface_000004__87c3a574', 1024, (4, 5, 12, 13, 20, 21, 28, 29, 36, 37, 44, 45, 52, 53, 60, 61, 68, 69, 76, 77, 84, 85, 92, 93, 100, 101, 108, 109, 116, 117, 124, 125, 132, 133, 140, 141, 148, 149, 156, 157, 164, 165, 172, 173, 180, 181, 188, 189, 196, 197, 204, 205, 212, 213, 220, 221, 228, 229, 236, 237, 244, 245, 252, 253, 260, 261, 268, 269, 276, 277, 284, 285, 292, 293, 300, 301, 308, 309, 316, 317, 324, 325, 332, 333, 340, 341, 348, 349, 356, 357, 364, 365, 372, 373, 380, 381, 388, 389, 396, 397, 404, 405, 412, 413, 420, 421, 428, 429, 436, 437, 444, 445, 452, 453, 460, 461, 468, 469, 476, 477, 484, 485, 492, 493, 500, 501, 508, 509, 516, 517, 524, 525, 532, 533, 540, 541, 548, 549, 556, 557, 564, 565, 572, 573, 580, 581, 588, 589, 596, 597, 604, 605, 612, 613, 620, 621, 628, 629, 636, 637, 644, 645, 652, 653, 660, 661, 668, 669, 676, 677, 684, 685, 692, 693, 700, 701, 708, 709, 716, 717, 724, 725, 732, 733, 740, 741, 748, 749, 756, 757, 764, 765, 772, 773, 780, 781, 788, 789, 796, 797, 804, 805, 812, 813, 820, 821, 828, 829, 836, 837, 844, 845, 852, 853, 860, 861, 868, 869, 876, 877, 884, 885, 892, 893, 900, 901, 908, 909, 916, 917, 924, 925, 932, 933, 940, 941, 948, 949, 956, 957, 964, 965, 972, 973, 980, 981, 988, 989, 996, 997, 1004, 1005, 1012, 1013, 1020, 1021), '94581b43f4a1dbd7b865844c55282bf841fa5293bea8f81255f95b970bfc3451'), ('GroundSurface_000078__48d91545', 8, (0, 1, 2, 3, 4, 5, 6, 7), '1981a1c3eeb7fc0a350963da0259edb046ed629fd0e987dd1e2b175b203d7304'), ('GroundSurface_000077__8157194d', 8, (0, 1, 2, 3, 4, 5, 6, 7), '33551631437d8cbaabebd552eb52a8c09b9e1d8dd3a8f4dd05d5524c09f6d57e'), ('GroundSurface_000076__524f1621', 8, (0, 1, 2, 3, 4, 5, 6, 7), '894ba4b305b7c1c0362ba07b3f8a70119b71e46e538fd43cde6c42d1afdeb77b'), ('GroundSurface_000075__0d8f555e', 8, (0, 1, 2, 3, 4, 5, 6, 7), '7f93569ae5dc19a4410aece81ebe0c3ce07c821b3a929ae432db63f639dde28b'), ('GroundSurface_000074__9cad35d9', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'b5d18b1802c09708f64448abd1bdbc56283288c671c2c8618e69a541affdd89c'), ('GroundSurface_000073__e4b4d520', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'cec6aed1af367731d6f40c69a0cab0c84267894a837035dd92d87c59d8ffb939'), ('GroundSurface_000072__1b5dff56', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'cc1e598e3caee1ba1796119fc0ae91de2064bef069352c86ce38e3e9784aa3e4'), ('GroundSurface_000071__e4e9cb02', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'b96c95ebffbc2f9bdd6ae3ce94a26d0f9893818197caa69332b41d5783ccec7c'), ('GroundSurface_000070__6e4a21fc', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'f26ad6a4287b95a5fea8be4d2b8970ca80e1a0df9331e0a660260688cbaf76e1'), ('GroundSurface_000069__88a4e98b', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'a5776cb061fecc537cca82c2fd8576472898f3e1b973d9aa7d0c2f70e8be6ee1'), ('GroundSurface_000068__f89dff6c', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'f15f55b305f5c073c4b9ea1e77cc1389223c91bf51d14d42e5303909e556541a'), ('GroundSurface_000067__297fe9a0', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'b238ac3cc86189b6b194db050d3f52b7ccf3173bbe886b362f8868a0e11e17fc'), ('GroundSurface_000066__671f51c3', 8, (0, 1, 2, 3, 4, 5, 6, 7), '5f359c40e068d98dbe27382b4df6b9e105b967ccdb0cf9921288f20a01db4a58'), ('GroundSurface_000065__010d8221', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'da3959e56cc4d25597843518b2c14667a02fdf74576936be92d97d26781c5a39'), ('GroundSurface_000064__e430c6f2', 8, (0, 1, 2, 3, 4, 5, 6, 7), '8294d8e460914354c01298501c9b7548d869d6791861b94d377b74da89fcdada'), ('GroundSurface_000063__c9df7f92', 8, (0, 1, 2, 3, 4, 5, 6, 7), '65bb3136c3206a38204684cf0e2325c4ba64dccd713307b325b9dd7bd2310756'), ('GroundSurface_000062__fa8b343d', 8, (0, 1, 2, 3, 4, 5, 6, 7), '3e19723db71d71d08f90f069259f6df2d7988fb808794323fc7523f5be021db8'), ('GroundSurface_000061__1024a699', 8, (0, 1, 2, 3, 4, 5, 6, 7), 'e1924d93b4808446b9ee0234772ca8a83e923ada48fbab7426189b6a3383281a')]
NEW={'V248_PlazaRoseRemain': '33e1e0dc8fa8eba6f6a1f6e554f9ed596d44ca83b57a962025b12a6743513a00', 'V248_PlazaDarkTips': '91632162f9a189f38145ebc38b07ac157d0c4a6108e3e2dacff37cdcfd19aecc', 'V248_PlazaWarmStoneReturn': '149704c7001acbcb29fd9825a4d9a3c35d26dac6e2a3a0cf3b13537c14f65442', 'V248_PlazaNearGrayEdge': '8ee4c5a33aff8c372c57d28fc17dbdc2dcfdd09aea36b55bf8809df5d79dbab0'}
OLD_ART={"旗台彩环 · 保留外粉","旗台彩环 · 保留相位的深色尖","旗台彩环 · 延续内浅暖","旗台彩环 · 薄浅灰近缘"}
def m_sig(m):
    n=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m.node_tree else None
    return (m.name,tuple(m.diffuse_color),m.roughness,m.metallic,
     None if n is None else (tuple(n.inputs['Base Color'].default_value),n.inputs['Roughness'].default_value,n.inputs['Metallic'].default_value))
def matrix(o):
    # Hidden Blender objects may have an unevaluated identity matrix_world
    # after reopening. These source meshes have signed static transforms.
    return matrix(o.parent) @ o.matrix_parent_inverse @ o.matrix_basis if o.parent else o.matrix_basis.copy()
def pose(o):
    return tuple(round(x,6) for row in matrix(o) for x in row)
def sig(o, mesh=None):
    a=mesh if mesh is not None else o.data
    h=hashlib.sha256();h.update(repr((pose(o),len(a.vertices),len(a.polygons),tuple(m_sig(m) for m in a.materials))).encode())
    for v in a.vertices:h.update(struct.pack('<3f',*v.co))
    for p in a.polygons:
        h.update(repr((tuple(p.vertices),p.material_index,p.use_smooth)).encode())
        # Preserve any existing per-corner UVs, including the untouched band sides.
        for u in a.uv_layers:
            h.update(repr((u.name,[tuple(u.data[i].uv)for i in p.loop_indices])).encode())
    return h.hexdigest()
def fkey(a,p):
    v=[tuple(round(x,7)for x in a.vertices[i].co)for i in p.vertices]
    return min(tuple(v[k:]+v[:k])for k in range(len(v))),p.material_index,p.use_smooth,tuple(
      (layer.name,tuple(sorted((tuple(round(x,7)for x in a.vertices[a.loops[l].vertex_index].co),tuple(layer.data[l].uv)) for l in p.loop_indices)))
      for layer in a.uv_layers)
def _parts(asset_dir):
    return Path(asset_dir) if asset_dir is not None else Path(__file__).resolve().parent
def _clean_group(c):
    mats=set(m for o in c.objects if o.type=='MESH' for m in o.data.materials if m)
    for o in list(c.objects):
        ms=o.data;bpy.data.objects.remove(o,do_unlink=True)
        if ms and ms.users==0:bpy.data.meshes.remove(ms)
    bpy.data.collections.remove(c)
    for m in mats:
        if m.users==0 and m.name.startswith('V248_Plaza'):bpy.data.materials.remove(m)
def _check_group(c):
    return (c and len(c.children)==0 and set(c.objects.keys())==NEW.keys() and
            all(o.type=='MESH' and not o.hide_render and not o.hide_viewport and not o.modifiers and sig(o)==NEW[o.name] for o in c.objects))
def _find(scene):
    out=[]
    for name,n,i,s in SOURCES:
        o=scene.objects.get(name)
        if not o or o.type!='MESH' or len(o.data.polygons)!=n or o.modifiers or o.constraints or o.hide_render or o.hide_viewport or sig(o)!=s:
            raise ValueError("原彩带源对象不完整或已改动："+name)
        out.append(o)
    return out
def add_v248_plaza_ring(scene,asset_dir=None):
    if scene.get(STATE) or MARK in scene or COL in bpy.data.collections or any(n.split('.')[0] in NEW.keys()|OLD_ART for n in bpy.data.objects.keys()):
        return False
    bpy.context.view_layer.update()
    old=_find(scene); rose=old[0];before=rose.data; orig_fake=before.use_fake_user
    if before.users!=1:raise ValueError("彩带原网格被分享，不能只替原地这一面。")
    kill=set(SOURCES[0][2]); kept=sorted(fkey(before,f)for f in before.polygons if f.index not in kill)
    tmp=before.copy(); b=bmesh.new()
    try:
        b.from_mesh(tmp); b.faces.ensure_lookup_table()
        bmesh.ops.delete(b,geom=[b.faces[i]for i in kill],context='FACES_ONLY')
        b.to_mesh(tmp); tmp.update()
    finally:b.free()
    if sorted(fkey(tmp,f)for f in tmp.polygons)!=kept:
        bpy.data.meshes.remove(tmp);raise ValueError("原彩带底和侧面不能逐个保留。")
    c=None; masks=[]
    try:
        with bpy.data.libraries.load(str(_parts(asset_dir)/ART),link=False)as(a,z):
            if COL not in a.collections:raise ValueError("独立彩带材质面缺失。")
            z.collections=[COL]
        c=z.collections[0];scene.collection.children.link(c)
        bpy.context.view_layer.update()
        if not _check_group(c):raise ValueError("独立彩带材质面数据不符。")
        for o in old[1:]:
            if o.hide_get():raise ValueError("原深尖已被其他局部操作隐藏。")
            masks.append(o);o.hide_render=True;o.hide_viewport=True
        before.use_fake_user=True;rose.data=tmp
        scene[MARK]=before.name
        scene[STATE]=sig(rose)
        scene[STATE+"_fake"]=orig_fake
    except BaseException:
        rose.data=before;before.use_fake_user=orig_fake
        for o in masks:o.hide_render=False;o.hide_viewport=False
        for k in (MARK,STATE,STATE+"_fake"):
            if k in scene:del scene[k]
        if tmp.users==0:bpy.data.meshes.remove(tmp)
        if c:_clean_group(c)
        raise
    return True
def restore_v248_plaza_ring(scene,asset_dir=None):
    s=scene.get(STATE);name=scene.get(MARK);c=scene.collection.children.get(COL)
    if not s or not name or not _check_group(c):return False
    od=bpy.data.meshes.get(name);ro=scene.objects.get(SOURCES[0][0])
    if not ro or not od or sig(ro)!=s or sig(ro,od)!=SOURCES[0][3] or ro.hide_render or ro.hide_viewport:return False
    others=[]
    for n,_,__,seal in SOURCES[1:]:
        o=scene.objects.get(n)
        if not o or not o.hide_render or not o.hide_viewport or sig(o)!=seal:return False
        others.append(o)
    cut=ro.data;ro.data=od;od.use_fake_user=bool(scene.get(STATE+"_fake"))
    if cut.users==0:bpy.data.meshes.remove(cut)
    for o in others:o.hide_render=False;o.hide_viewport=False
    _clean_group(c)
    for k in (MARK,STATE,STATE+"_fake"):del scene[k]
    return True
