"""V218: tint only the registered center of the existing two V209 tops."""
from pathlib import Path
import hashlib
import json
import struct

import bpy

ASSET_NAME = "西南两组球台间硬铺中段暖灰_原位.blend"
GROUP = "V218 · 球台间硬铺中段暖灰覆层"
MATERIAL = "V218 · 两组球台间旧铺中段暖灰"
ROAD = "GroundSurface_000261__d4e1b515"
OLD = ("path_light", "V209 · 西南横路深浅拼铺")
PREVIOUS_STATE = "v217_double_hex_curls_dining_sw_lintel_garden_stone"
STATE = "v218_middle_pad_cross_tone"
SHAPE = "09c4d9af038dec103ff634173bc67fb5e704b185861d1a0959a6a250f917b522"
IMAGE = "e627fe10039ea18b216cac67e26409f75b0b6f0f0baee7ca61e621ef4a3c73d1"
GROUP_DIGEST = "7bb50c2d5ef73dc046049ae67eec73f8dda8f5db792028929984b72aa113be93"
TOP = (2, 3)
LIMITS = (-84., -56., .72, 5.22)
FEATHERS = (1.25, .34)
TONE = (.403, .362, .307, 1.)
STRENGTH = .88
_GRAPH_TYPES = {
    "Principled BSDF": "ShaderNodeBsdfPrincipled",
    "Material Output": "ShaderNodeOutputMaterial",
    "Geometry": "ShaderNodeNewGeometry",
    "Vector Math": "ShaderNodeVectorMath",
    "Vector Math.001": "ShaderNodeVectorMath",
    "Image Texture": "ShaderNodeTexImage",
    "Mix (Legacy)": "ShaderNodeMixRGB",
}
_GRAPH_LINKS = {
    ("Principled BSDF", "BSDF", "Material Output", "Surface"),
    ("Geometry", "Position", "Vector Math", "Vector"),
    ("Vector Math", "Vector", "Vector Math.001", "Vector"),
    ("Vector Math.001", "Vector", "Image Texture", "Vector"),
    ("Image Texture", "Color", "Mix (Legacy)", "Color2"),
    ("Image Texture", "Alpha", "Mix (Legacy)", "Fac"),
    ("Mix (Legacy)", "Color", "Principled BSDF", "Base Color"),
}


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
    if mat is None or mat.name != OLD[1] or not mat.node_tree:
        raise ValueError("V218 缺上一版既有 V209 横铺材质。")
    tree = mat.node_tree
    N = tree.nodes
    if ({n.name:n.bl_idname for n in N} != _GRAPH_TYPES
            or _links(tree) != _GRAPH_LINKS):
        raise ValueError("V209 原铺面节点或连接签名不符。")
    A, B, P, mx = (N[k] for k in ("Vector Math", "Vector Math.001", "Image Texture", "Mix (Legacy)"))
    if (A.operation != "SUBTRACT" or B.operation != "DIVIDE"
            or not _eq(A.inputs[1].default_value, (-96.27,.494,.175),7e-6)
            or not _eq(B.inputs[1].default_value, (3.7,4.959,1.))
            or P.extension != "CLIP" or P.interpolation != "Linear"
            or mx.blend_type != "MIX"):
        raise ValueError("V209 原窄拼铺的裁剪参数不符。")
    im = P.image
    if (im is None or not im.packed_file or tuple(im.size) != (384,512)
            or im.colorspace_settings.name != "sRGB"
            or hashlib.sha256(im.packed_file.data).hexdigest() != IMAGE):
        raise ValueError("已装 V209 的内嵌旧纹理不符。")
    return N["Principled BSDF"].inputs["Base Color"]


def apply_to_material(previous, group):
    guard_previous_material(previous)
    material = previous.copy()
    try:
        material.name = MATERIAL
        material.use_fake_user = False
        tree = material.node_tree
        base = tree.nodes["Principled BSDF"].inputs["Base Color"]
        orig, = base.links
        source = orig.from_socket
        node = tree.nodes.new("ShaderNodeGroup")
        node.name = "V218 · 中段颜色"
        node.label = "仅既有硬铺中段；V209 纹样和贴图保留"
        node.node_tree = group
        assert node.inputs.get("原有颜色") and node.outputs.get("合成颜色")
        node.location = (90, 340)
        # Insert between the original V209 texture composite and the previous shader.
        tree.links.remove(orig)
        tree.links.new(source, node.inputs["原有颜色"])
        tree.links.new(node.outputs["合成颜色"], base)
        return material
    except BaseException:
        bpy.data.materials.remove(material)
        raise


def add_v218_mid_cross_tone(scene, asset_dir=None):
    """Apply and return the new material after the real V217 (including V209)."""
    if (scene.get(STATE) or MATERIAL in bpy.data.materials or GROUP in bpy.data.node_groups):
        raise ValueError("本场景已经包含 V218 球台间硬铺中段饰面。")
    if not scene.get(PREVIOUS_STATE):
        raise ValueError("请先完整安装正式 V217 外景。")

    road = scene.objects.get(ROAD)
    if (not road or road.type != "MESH" or road.hide_viewport or road.hide_render
            or road.data.users != 1 or len(road.data.vertices) != 8
            or len(road.data.polygons) != 12 or len(road.data.materials) != 2
            or tuple(m.name if m else None for m in road.data.materials) != OLD
            or any(f.material_index != (1 if f.index in TOP else 0) for f in road.data.polygons)
            or shape_digest(road) != SHAPE):
        raise ValueError("原横铺网格、原位、旧侧面或 V209 面槽不符。")
    guard_previous_material(road.data.materials[1])
    path = Path(asset_dir) / ASSET_NAME if asset_dir is not None else Path(__file__).with_name(ASSET_NAME)
    if not path.is_file():
        raise ValueError("缺少 V218 暖灰饰面原位快照。")

    loaded = material = None
    staged = False
    had_state, prior_state = STATE in scene, scene.get(STATE)
    try:
        with bpy.data.libraries.load(str(path), link=False) as (src, dest):
            if GROUP not in src.node_groups:
                raise ValueError("V218 快照缺少对应暖灰覆层节点组。")
            dest.node_groups = [GROUP]
        loaded, = dest.node_groups
        if loaded is None or loaded.name != GROUP or overlay_digest(loaded) != GROUP_DIGEST:
            raise ValueError("V218 快照的覆层计算或蒙版范围签名不符。")
        material = apply_to_material(road.data.materials[1], loaded)
        if material.name != MATERIAL:
            raise ValueError("V218 暖灰材质名称被占用。")
        road.data.materials.append(material)
        staged = True
        for p in TOP:
            road.data.polygons[p].material_index = 2
        scene[STATE] = True
        return material
    except BaseException:
        if staged:
            for p in TOP:
                road.data.polygons[p].material_index = 1
            road.data.materials.pop(index=2)
        if had_state:
            scene[STATE] = prior_state
        elif STATE in scene:
            del scene[STATE]
        if material is not None:
            bpy.data.materials.remove(material)
        if loaded is not None:
            bpy.data.node_groups.remove(loaded)
        raise
