"""Apply the localized hex-pavilion central ornament and upper tile finishes."""
from pathlib import Path
from runpy import run_path
import base64
import hashlib
import json
import struct
import sys
import zlib
import bpy

HERE = Path(__file__).resolve().parent
V212 = HERE.parent / "V212_Campus" / "install_exteriors.py"
PART = HERE / "外景构件" / "六角亭圆珠脊饰与上檐瓦面_原位.blend"
OLD_CAP = "上层檐 · 脊顶饰"
NEW_CAP = "V213 · 六角亭四节圆珠脊饰"
INSTALL = "安装 · V213 六角亭中央脊饰"
STATE = "v213_hex_pavilion_finial_upper_tiles"

# Build-time selected surface indices, checked against exact native geometry.
PLAN = json.loads(zlib.decompress(base64.b64decode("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")))
MATERIALS = {key: tuple(f"V213 · 上瓦 {key} {i}" for i in (1, 2, 3))
             for key in PLAN["selected_materials"]}


def fingerprint(o):
    h = hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack("<fff", *v.co))
    for p in o.data.polygons:
        q = (*p.vertices, p.material_index)
        h.update(struct.pack(f"<{len(q)}I", *q))
    return h.hexdigest()


def original(scene, name, rule, expected):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or any((o.hide_viewport, o.hide_render)):
        raise ValueError(f"六角亭原位网格缺失或已遮盖：{name}")
    if fingerprint(o) != rule["shape"] or any(
        abs(x - y) > 0.000027
        for a, b in zip(o.matrix_world, rule["transform"], strict=True)
        for x, y in zip(a, b, strict=True)
    ):
        raise ValueError(f"六角亭原位网格和摆位不匹配：{name}")
    signature = o.data.materials
    if len(signature) != len(expected):
        raise ValueError(f"六角亭原材质槽数不符：{name}")
    for slot, (prefix, color, roughness, metallic) in zip(signature, expected, strict=True):
        stem, dot, suffix = (slot.name if slot else "").rpartition(".")
        label = stem if dot and suffix.isdecimal() else (slot.name if slot else "")
        if (label != prefix or tuple(slot.diffuse_color) != tuple(color)
            or slot.roughness != roughness or slot.metallic != metallic):
            raise ValueError(f"六角亭原材质不匹配：{name}")
    return o


def material_signatures(items):
    return [(m["n"], m["rgba"], m["rough"], m["metal"]) for m in items]


def add_v213_hex_roof(scene):
    if scene.get(STATE) or NEW_CAP in bpy.data.objects or INSTALL in bpy.data.collections:
        raise ValueError("本场景已有 V213 的亭顶构件。")
    if not scene.get("v212_inner_plaza_and_north_annex"):
        raise ValueError("请按顺序先载入 V212 校园外景。")
    if not PART.is_file():
        raise FileNotFoundError(PART)
    bpy.context.view_layer.update()
    cap = original(scene, OLD_CAP, PLAN["old"], material_signatures(PLAN["old"]["m"]))
    roster = []
    for name, rule in PLAN["objects"].items():
        o = original(scene, name, rule, material_signatures(rule["m"]))
        to_color = rule["selected"]
        if any(o.data.polygons[p].material_index != 0 or c not in (0, 1, 2) for p, c in to_color):
            raise ValueError(f"现有筒瓦饰面范围不一致：{name}")
        roster.append((o, MATERIALS[rule["m"][0]["n"]], to_color))
    names = [n for group in MATERIALS.values() for n in group]
    if any(n in bpy.data.materials for n in names):
        raise ValueError("存在同名的 V213 材质，请从未安装场景开始。")
    with bpy.data.libraries.load(str(PART), link=False) as (src, dst):
        if NEW_CAP not in src.objects or not set(names) <= set(src.materials):
            raise ValueError("V213 有缺失的脊饰或瓦面材质。")
        dst.objects = [NEW_CAP]
        dst.materials = list(names)
    ornament, = dst.objects
    paints = {m.name: m for m in dst.materials}
    if ornament is None or ornament.type != "MESH" or len(ornament.data.polygons) != PLAN["new_triangles"]:
        raise ValueError("V213 脊饰网格不完整。")
    if set(paints) != set(names):
        raise ValueError("V213 瓦饰材质读取不完整。")
    for o, keys, locators in roster:
        if o.data.users > 1:
            o.data = o.data.copy()
        slot0 = len(o.data.materials)
        for m in keys:
            o.data.materials.append(paints[m])
        for i, kid in locators:
            o.data.polygons[i].material_index = slot0 + kid
    old_paint = cap.data.materials[0]
    ornament.data.materials[0] = old_paint
    c = bpy.data.collections.new(INSTALL)
    scene.collection.children.link(c)
    c.objects.link(ornament)
    cap.hide_viewport = True
    cap.hide_render = True
    scene[STATE] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V213安装脚本 -- 新V213.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v212 = run_path(str(V212))
    v211 = run_path(str(v212["V211"]))
    v210 = run_path(str(v211["V210"]))
    v209 = run_path(str(v210["V209"]))
    v208 = run_path(str(v209["V208"]))
    v207 = run_path(str(v208["V207"]))
    v206 = run_path(str(v207["V206"]))
    v205 = run_path(str(v206["V205"]))
    v204 = run_path(str(v205["V204"]))
    v203 = run_path(str(v204["V203"]))
    v202 = run_path(str(v203["V202"]))
    v201 = run_path(str(v202["V201"]))
    v200 = run_path(str(v201["V200"]))
    v199 = run_path(str(v200["V199"]))
    v198 = run_path(str(v199["V198"]))
    v197 = run_path(str(v198["V197"]))
    v196 = run_path(str(v197["V196"]))
    v195 = run_path(str(v196["V195"]))
    v194 = run_path(str(v195["V194"]))
    v193 = run_path(str(v194["V193"]))
    v192 = run_path(str(v193["V192"]))
    v191 = run_path(str(v192["V191"]))
    v190 = run_path(str(v191["V190"]))
    v189 = run_path(str(v190["V189"]))
    v188 = run_path(str(v189["V188"]))
    v187 = run_path(str(v188["V187"]))
    v186 = run_path(str(v187["V186"]))
    v185 = run_path(str(v186["V185"]))
    v184 = run_path(str(v185["V184"]))
    v183 = run_path(str(v184["V183"]))
    v182 = run_path(str(v183["V182"]))
    v181 = run_path(str(v182["V181"]))
    base = v181["base_helpers"]()
    if base["digest_file"](src) != base["SOURCE_SHA"]:
        raise ValueError("仅支持仓库原版 V180；不会覆盖其他研究版本。")
    scene = bpy.context.scene
    base["add_exteriors"](scene)
    v181["add_foodhall_exteriors"](scene)
    v182["add_garden_exteriors"](scene)
    v183["add_v183_exteriors"](scene)
    v184["apply_v184_exteriors"](scene)
    v185["add_paired_roofs"](scene)
    v186["add_v186_exteriors"](scene)
    v187["add_v187_roofs"](scene)
    v188["apply_v188_exteriors"](scene)
    v189["add_v189_sport"](scene)
    v190["add_v190_upper_roof_and_wall"](scene)
    v191["add_v191_garden_stones_and_lab_edge"](scene)
    v192["add_v192_court_and_main_goals"](scene)
    v193["add_v193_science_drum_and_eave"](scene)
    v194["add_v194_east_court_paint_and_short_eave"](scene)
    v195["add_v195_rear_science_window_details"](scene)
    v196["add_v196_dorm_rect_roofs"](scene)
    v197["add_v197_stones_and_outer_roof"](scene)
    v198["add_v198_exterior_grilles_and_north_coping"](scene)
    v199["add_v199_science_upper_windows"](scene)
    v200["add_v200_landscape_ornaments"](scene)
    v201["add_v201_roof_exteriors"](scene)
    v202["add_v202_surface_edges"](scene)
    v203["add_v203_roof_profiles"](scene)
    v204["add_v204_teaching_roofs"](scene)
    v205["add_v205_local_exteriors"](scene)
    v206["add_v206_science_roof"](scene)
    v207["add_v207_exterior_finishes"](scene)
    v208["add_v208_admin_roof"](scene)
    v209["add_v209_roof_and_surface_finish"](scene)
    v210["add_v210_science_annex_and_garden_lamp"](scene)
    v211["add_v211_s3_rim_and_thin_banner"](scene)
    v212["add_v212_inner_plaza_and_north_annex"](scene)
    add_v213_hex_roof(scene)
    scene["campus_visual_release"] = 213
    base["write_new_copy"](target)
    print("已生成 V213 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
