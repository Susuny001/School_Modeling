"""Restore the short existing garden stone edge without moving its original paving."""
from hashlib import sha256
from pathlib import Path
from struct import pack

import bpy

ASSET = "西南园草舌内侧短缺石缘_原位.blend"
GROUP = "安装 · 西南内园短石缘"
OBJECT = "V233 · 西南内园草舌缺口石缘"
STATE = "v233_southwest_fork_lip"
CFG = {'source': {'GroundSurface_000315__05d6ea12': {'shape': '212a5e0270fc465c94b4546699d92aa5b5e5b46960ec5b73c94cfb132d41a3cc', 'originalMaterial': 'path_cream'}, 'GroundSurface_000323__e7164f35': {'shape': '2fec40555c6ac767a164188f57f03e6db4afb62aba594c6b423eb3151567e302', 'originalMaterial': 'curb'}}, 'track': 'GroundSurface_000323__e7164f35', 'trackMaterial': ['curb', [0.4969329833984375, 0.4793201684951782, 0.42869049310684204, 1.0], 0.7400000095367432, 0.0, 1.0, 0.0, 0.0], 'location': [0.0, 0.0, 0.0], 'newShape': 'c97ad6eb15a2c920f9b672bf821fc07f3811c70614fd8ca092e7ee87105c52f1', 'faceMaterials': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'materials': [['V233 · 原灰石饰面', [0.4969329833984375, 0.4793201684951782, 0.42869049310684204, 1.0], 0.7400000095367432, 0.0, 1.0, 0.0, 0.0]]}


def _shape(obj, from_origin=False):
    h = sha256()
    m = obj.data
    h.update(pack("<II", len(m.vertices), len(m.polygons)))
    for v in m.vertices:
        h.update(pack("<3f", *((obj.location + v.co) if from_origin else (obj.matrix_world @ v.co))))
    for p in m.polygons:
        # Shape scope deliberately ignores any independent finish on original ground.
        h.update(pack("<" + "I" * (len(p.vertices) + 1), len(p.vertices), *p.vertices))
    return h.hexdigest()


def _material(mat):
    if not mat or not mat.use_nodes:
        raise ValueError("园内原石缘材料缺失。")
    b = mat.node_tree.nodes.get("Principled BSDF")
    keys = ("Base Color", "Roughness", "Metallic", "Alpha", "Transmission Weight", "Emission Strength")
    if b is None or any(b.inputs[k].is_linked for k in keys):
        raise ValueError("园内原石缘原材质配置不匹配。")
    v = [list(b.inputs[k].default_value) if k == "Base Color" else b.inputs[k].default_value for k in keys]
    return [mat.name, *v]


def _old(scene):
    bpy.context.view_layer.update()
    for name, spec in CFG["source"].items():
        obj = scene.objects.get(name)
        if (obj is None or obj.type != "MESH" or obj.hide_render or obj.hide_viewport or obj.modifiers
                or _shape(obj) != spec["shape"] or not obj.data.materials
                or obj.data.materials[0].name.split(".")[0] != spec["originalMaterial"]):
            raise ValueError("原硬铺或石缘基准不一致：" + name)
    track = scene.objects[CFG["track"]].data.materials[0]
    spec = CFG["trackMaterial"]
    if _material(track)[1:] != spec[1:]:
        raise ValueError("原石材的饰面不匹配。")
    return track


def _new(col):
    if col is None or col.name != GROUP or col.children or set(col.objects.keys()) != {OBJECT}:
        raise ValueError("西南短石缘快照不完整。")
    obj = col.objects[OBJECT]
    if (obj.type != "MESH" or obj.parent or obj.constraints or obj.modifiers or obj.hide_render or obj.hide_viewport
            or list(obj.location) != CFG["location"] or tuple(obj.rotation_euler) != (0., 0., 0.)
            or tuple(obj.scale) != (1., 1., 1.) or tuple(obj.delta_location) != (0., 0., 0.)
            or tuple(obj.delta_rotation_euler) != (0., 0., 0.) or tuple(obj.delta_scale) != (1., 1., 1.)
            or obj.rotation_mode != "XYZ" or _shape(obj, True) != CFG["newShape"]
            or [p.material_index for p in obj.data.polygons] != CFG["faceMaterials"]
            or [_material(m) for m in obj.data.materials] != CFG["materials"]):
        raise ValueError("草舌内侧短石缘原位网格或材料已变。")
    return obj


def _discard(col):
    if col is None:
        return
    for obj in tuple(col.objects):
        mesh = obj.data if obj.type == "MESH" else None
        mats = tuple(mesh.materials) if mesh is not None else ()
        bpy.data.objects.remove(obj, do_unlink=True)
        if mesh and not mesh.users:
            bpy.data.meshes.remove(mesh)
        for mat in mats:
            if mat and not mat.users and mat.name.startswith("V233 · "):
                bpy.data.materials.remove(mat)
    bpy.data.collections.remove(col, do_unlink=True)


def add_v233_southwest_fork_lip(scene, asset_dir=None):
    if STATE in scene or GROUP in bpy.data.collections or OBJECT in bpy.data.objects:
        raise ValueError("西南短石缘已在工程中。")
    stone = _old(scene)
    home = Path(__file__).resolve().parent if asset_dir is None else Path(asset_dir)
    if not (home / ASSET).is_file():
        raise ValueError("缺少西南短石缘 Blender 原位快照。")
    with bpy.data.libraries.load(str(home / ASSET), link=False) as (src,dst):
        if GROUP not in src.collections:
            raise ValueError("快照缺少短石缘安装组。")
        dst.collections = [GROUP]
    col, = dst.collections
    try:
        obj = _new(col)
        replica = obj.data.materials[0]
        obj.data.materials[0] = stone
        if not replica.users:
            bpy.data.materials.remove(replica)
        scene.collection.children.link(col)
        scene[STATE] = True
        return obj
    except BaseException:
        _discard(col)
        if STATE in scene:
            del scene[STATE]
        raise


def restore_v233_southwest_fork_lip(scene):
    col = bpy.data.collections.get(GROUP)
    if scene.get(STATE) is not True or col is None or GROUP not in scene.collection.children:
        raise ValueError("没有可恢复的西南短石缘。")
    _old(scene)
    _discard(col)
    del scene[STATE]
