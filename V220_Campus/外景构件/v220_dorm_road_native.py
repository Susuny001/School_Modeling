"""V220: tint the confirmed middle of the existing dormitory exterior paving only."""
from pathlib import Path
import hashlib
import json
import struct

import bpy

ASSET_NAME = "折角宿舍东侧旧硬铺暖灰饰面_原位.blend"
GROUP = "V220 · 折角宿舍东铺暖灰覆层"
MATERIAL = "V220 · 折角宿舍东侧旧硬铺暖灰"
ROAD = "GroundSurface_000268__d65eaf00"
STATES_PREVIOUS = ("v219_garden_dry_bed_tone", "v219_science_long_slot_roof")
STATE = "v220_dorm_east_existing_paving_tone"
SHAPE = "9490fdc5eaf0266257e19944a9c1b6c2cdb9cb6fd00fd9204f78a082e0e9d482"
GROUP_DIGEST = "bc42c08e95f4111d7fa2c4c25bac5cbf5ea0fdaeb6848ee5777885f3c0b714d0"
TOP = (2, 3)
LIMITS = (-2.14093, 2.95907, 57., 88.)
FEATHERS = (.035, 1.55)
TONE = (.400, .365, .325, 1.)
STRENGTH = .86


def shape_digest(obj):
    h = hashlib.sha256()
    for v in obj.data.vertices:
        h.update(struct.pack("<3f", *(obj.matrix_world @ v.co)))
    for f in obj.data.polygons:
        h.update(struct.pack(f"<{len(f.vertices)+1}I", *f.vertices, f.material_index))
    return h.hexdigest()


def _as_value(v):
    if isinstance(v, (str, bool, int, float)) or v is None:
        return v
    try:
        return list(v)
    except TypeError:
        return None


def _links(tree):
    return {(l.from_node.name, l.from_socket.identifier,
             l.to_node.name, l.to_socket.identifier) for l in tree.links}


def overlay_digest(tree):
    rows = []
    for node in sorted(tree.nodes, key=lambda x: x.name):
        props = {k: getattr(node, k) for k in
                 ("operation", "interpolation_type", "clamp", "blend_type", "use_clamp", "data_type")
                 if hasattr(node, k)}
        inputs = [(i.identifier, _as_value(getattr(i, "default_value", None)))
                  for i in node.inputs]
        rows.append((node.name, node.bl_idname, props, inputs))
    sockets = [(s.name, s.in_out, s.socket_type, _as_value(getattr(s, "default_value", None)))
               for s in tree.interface.items_tree if s.item_type == "SOCKET"]
    canonical = [tree.bl_idname, sockets, rows, sorted(_links(tree))]
    return hashlib.sha256(json.dumps(canonical, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def _eq(a, b, eps=3e-6):
    return len(a) == len(b) and all(abs(x-y) <= eps for x,y in zip(a,b))


def guard_previous_material(mat):
    if mat is None or not mat.node_tree:
        raise ValueError("V220 缺原硬铺材质节点。")
    stem, sep, suffix = mat.name.partition(".")
    if (stem != "path_light" or (sep and not suffix.isdecimal())
            or not _eq(mat.diffuse_color, (.462076992,.318546772,.230740055,1.))
            or mat.metallic != 0.):
        raise ValueError("原硬铺材质签名不符。")
    n=mat.node_tree.nodes.get("Principled BSDF")
    if n is None or "Base Color" not in n.inputs:
        raise ValueError("原硬铺主着色器不符。")
    # The known original paving has an unlinked base color. If a future
    # local graph already drives it, the linked output is kept rather
    # than deleting or rewriting the pre-existing material.
    return n.inputs["Base Color"]


def apply_to_material(previous, group):
    guard_previous_material(previous)
    material = previous.copy()
    try:
        material.name = MATERIAL
        material.use_fake_user = False
        tree = material.node_tree
        base = tree.nodes["Principled BSDF"].inputs["Base Color"]
        old = tuple(base.links)
        if len(old) > 1:
            raise ValueError("原硬铺主色存在多个输入。")
        source = old[0].from_socket if old else None
        fallback = tuple(base.default_value)
        node = tree.nodes.new("ShaderNodeGroup")
        node.name = "V220 · 暖灰中段"
        node.label = "仅既有主铺中段；形状、边缘与邻接材质不变"
        node.node_tree = group
        assert node.inputs.get("原有颜色") and node.outputs.get("合成颜色")
        node.location = (90, 340)
        if source is not None:
            tree.links.remove(old[0])
            tree.links.new(source, node.inputs["原有颜色"])
        else:
            node.inputs["原有颜色"].default_value = fallback
        tree.links.new(node.outputs["合成颜色"], base)
        return material
    except BaseException:
        bpy.data.materials.remove(material)
        raise


def add_v220_dorm_road_tone(scene, asset_dir=None):
    """Apply only the registered old paving; return its isolated tint material."""
    if (scene.get(STATE) or MATERIAL in bpy.data.materials or GROUP in bpy.data.node_groups):
        raise ValueError("本场景已经包含 V220 折角宿舍东侧旧铺暖灰。")
    if not all(scene.get(k) for k in STATES_PREVIOUS):
        raise ValueError("请先完整安装正式 V219 外景。")

    road = scene.objects.get(ROAD)
    if (not road or road.type != "MESH" or road.hide_viewport or road.hide_render
            or road.data.users != 1 or len(road.data.vertices) != 8
            or len(road.data.polygons) != 12 or len(road.data.materials) != 1
            or any(f.material_index != 0 for f in road.data.polygons)
            or shape_digest(road) != SHAPE):
        raise ValueError("原硬铺网格、原位置、旧侧面或材质槽不符。")
    guard_previous_material(road.data.materials[0])
    path = Path(asset_dir) / ASSET_NAME if asset_dir is not None else Path(__file__).with_name(ASSET_NAME)
    if not path.is_file():
        raise ValueError("缺少 V220 暖灰饰面原位快照。")

    loaded = material = None
    staged = False
    had_state, prior_state = STATE in scene, scene.get(STATE)
    try:
        with bpy.data.libraries.load(str(path), link=False) as (src, dest):
            if GROUP not in src.node_groups:
                raise ValueError("V220 快照缺少对应暖灰覆层节点组。")
            dest.node_groups = [GROUP]
        loaded, = dest.node_groups
        if loaded is None or loaded.name != GROUP or overlay_digest(loaded) != GROUP_DIGEST:
            raise ValueError("V220 快照的覆层计算或蒙版范围签名不符。")
        material = apply_to_material(road.data.materials[0], loaded)
        if material.name != MATERIAL:
            raise ValueError("V220 暖灰材质名称被占用。")
        road.data.materials.append(material)
        staged = True
        for p in TOP:
            road.data.polygons[p].material_index = 1
        scene[STATE] = True
        return material
    except BaseException:
        if staged:
            for p in TOP:
                road.data.polygons[p].material_index = 0
            road.data.materials.pop(index=1)
        if had_state:
            scene[STATE] = prior_state
        elif STATE in scene:
            del scene[STATE]
        if material is not None:
            bpy.data.materials.remove(material)
        if loaded is not None:
            bpy.data.node_groups.remove(loaded)
        raise
