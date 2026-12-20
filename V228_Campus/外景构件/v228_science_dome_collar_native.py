"""Install one removable physical metal skirt on the verified science-dome base."""
from hashlib import sha256
from pathlib import Path
from struct import pack

import bpy

ASSET = "科学楼球罩下缘灰色金属裙板_原位.blend"
GROUP = "安装 · 科学楼球罩下缘金属裙板"
DOME = "安装 · 科学楼外观穹顶"
RIM = "鼓座承托盖 · 原位双层白唇与环形凹槽"
SKIRT = "V228 · 科学楼球罩下缘灰色金属裙板"
STATE = "v228_science_dome_collar_skin"
GUARD = {'dome': 'ea769e7f8ecdfbdedd831c91d4e9b30feeef9386ac9e58763846343ce536ea94',
 'rim': '58e7b997688ab5357fa90ff8e1119ac03cb7db92e0ec0d2a15d45fbbc1b63d84',
 'location': [64.8260498046875, -36.446632385253906, 21.779767990112305],
 'materials': [['V228 · 穹顶灰蓝金属裙板',
                [0.3529999852180481, 0.3720000088214874, 0.3889999985694885, 1.0],
                0.550000011920929,
                0.20999999344348907,
                1.0,
                0.0,
                0.0],
               ['V228 · 穹顶裙板细缝',
                [0.30799999833106995, 0.32899999618530273, 0.34700000286102295, 1.0],
                0.6100000143051147,
                0.18000000715255737,
                1.0,
                0.0,
                0.0],
               ['V228 · 穹顶裙板边口',
                [0.15299999713897705, 0.17900000512599945, 0.19699999690055847, 1.0],
                0.6700000166893005,
                0.10000000149011612,
                1.0,
                0.0,
                0.0]],
 'collar': '0f5ca632fe09c22a9461449ed32036f0b1f7d0271a9353ce572f2153d4536897'}


def _shape(obj):
    h = sha256()
    h.update(pack("<II", len(obj.data.vertices), len(obj.data.polygons)))
    for v in obj.data.vertices:
        h.update(pack("<3f", *(obj.matrix_world @ v.co)))
    for p in obj.data.polygons:
        h.update(pack("<" + "I" * (2 + len(p.vertices)), len(p.vertices), *p.vertices, p.material_index))
    return h.hexdigest()


def _dome_shapes(collection):
    h = sha256()
    meshes = sorted((o for o in collection.all_objects if o.type == "MESH"), key=lambda o:o.name)
    if len(meshes) != 1087 or any(o.hide_viewport or o.hide_render or o.modifiers for o in meshes):
        raise ValueError("科学楼已有球罩面板集合不完整。")
    for obj in meshes:
        h.update(obj.name.encode("utf-8"))
        h.update(b"\0")
        h.update(bytes.fromhex(_shape(obj)))
    return h.hexdigest()


def _validate_old(scene):
    bpy.context.view_layer.update()
    co = bpy.data.collections.get(DOME)
    rim = scene.objects.get(RIM)
    if (co is None or co.name not in scene.collection.children or
        scene.get("v193_science_drum_and_eave") is not True or not rim or rim.type != "MESH"
        or rim.hide_viewport or rim.hide_render or rim.modifiers or _shape(rim) != GUARD["rim"]):
        raise ValueError("请保留已安装的科学楼球罩与原位双层白鼓座。")
    if _dome_shapes(co) != GUARD["dome"]:
        raise ValueError("已有科学楼球罩和下缘原位签名不符。")


def _mat(mat):
    if mat is None or not mat.use_nodes:
        raise ValueError("裙板材质节点缺失。")
    b = mat.node_tree.nodes.get("Principled BSDF")
    keys = ("Base Color", "Roughness", "Metallic", "Alpha", "Transmission Weight", "Emission Strength")
    if b is None or any(b.inputs[k].is_linked for k in keys):
        raise ValueError("裙板实色材料节点异常。")
    v = [tuple(b.inputs[k].default_value) if k == "Base Color" else b.inputs[k].default_value for k in keys]
    return [mat.name, list(v[0]), *v[1:]]


def _validate_new(col):
    if col is None or col.name != GROUP or col.children or set(col.objects.keys()) != {SKIRT}:
        raise ValueError("裙板原位集合不完整。")
    obj = col.objects[SKIRT]
    if (obj.type != "MESH" or obj.parent or obj.constraints or obj.modifiers or obj.hide_viewport
            or obj.hide_render or list(obj.location) != GUARD["location"] or tuple(obj.rotation_euler) != (0., 0., 0.)
            or tuple(obj.scale) != (1., 1., 1.) or len(obj.data.polygons) != 4320
            or len(obj.data.vertices) != 2160 or [_mat(m) for m in obj.data.materials] != GUARD["materials"]):
        raise ValueError("裙板原位网格、几何或材质不匹配。")
    obj.matrix_world.translation = obj.location
    if _shape(obj) != GUARD["collar"]:
        raise ValueError("裙板原位快照坐标签名已变。")
    return obj


def _remove(col):
    if col is None:
        return
    for o in tuple(col.objects):
        mesh = o.data if o.type == "MESH" else None
        mats = tuple(mesh.materials) if mesh else ()
        bpy.data.objects.remove(o, do_unlink=True)
        if mesh is not None and mesh.users == 0:
            bpy.data.meshes.remove(mesh)
        for m in mats:
            if m and m.users == 0 and m.name.startswith("V228 · "):
                bpy.data.materials.remove(m)
    bpy.data.collections.remove(col, do_unlink=True)


def add_v228_science_dome_collar(scene, asset_dir=None):
    if STATE in scene or GROUP in bpy.data.collections or SKIRT in bpy.data.objects:
        raise ValueError("同名裙板已安装或已在工程中。")
    _validate_old(scene)
    root = Path(__file__).resolve().parent if asset_dir is None else Path(asset_dir)
    path = root / ASSET
    if not path.is_file():
        raise ValueError("缺少科学楼球罩裙板原位快照。")
    with bpy.data.libraries.load(str(path), link=False) as (src,out):
        if GROUP not in src.collections:
            raise ValueError("缺少裙板原位安装集合。")
        out.collections = [GROUP]
    col, = out.collections
    try:
        _validate_new(col)
        scene.collection.children.link(col)
        scene[STATE] = True
    except BaseException:
        _remove(col)
        if STATE in scene:
            del scene[STATE]
        raise


def restore_v228_science_dome_collar(scene):
    col = bpy.data.collections.get(GROUP)
    if scene.get(STATE) is not True or col is None or GROUP not in scene.collection.children:
        raise ValueError("没有可恢复的科学楼球罩原位裙板。")
    _validate_old(scene)
    _remove(col)
    del scene[STATE]
