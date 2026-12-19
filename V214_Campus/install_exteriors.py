"""Install only the dining canopy fascia and the verified outer plaza finish."""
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
V213 = HERE.parent / "V213_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
BEAM_FILE = PARTS / "食堂东北玻璃罩屋坪侧白梁_原位.blend"
PAVING_FILE = PARTS / "广场外圈对楼段原石饰材_原位.blend"
BEAM = "V214 · 食堂东北玻璃罩屋坪侧白梁"
COLLECTION = "安装 · V214 食堂东北玻璃罩白梁"
STATE = "v214_dining_lintel_and_outer_paving"
PAINT = {k: f"V214 · 原外石灰米底 {k}" for k in ("plaza", "plaza_light", "stone_warm")}
PLAN = json.loads(zlib.decompress(base64.b64decode("eNrVV02PHEUW/C997rXeZ75M3zjBgQMSR4RKL7/A0uCxPGOQQP7vRIHkaa/Yve1a3YdWV1ZNTb7IeBHx/ri8y1/fvP3p8vqPy9fvHz+8nd9/eL9zrIPOTzmOtovW5et84unnvLy+rLGs8V6aSVJdp3qstXlFrt60ZyTNVmv2HptTuLcRsSR56qbll+vll3zGi9495O+Jq8eHeXn9ww/0qjgbeVGx5rUSX+mVV6OopszSzL1gybQVD67sxFqr+5Vf0Y/nDfr7462QFXMsYf3yZj7h9WxXxpPlynHleuV2FboKX0Wuolexq/hVylXix4/Xf4IijkN75S7cXqCQNMlc073NsUsEa1mN1NRlrNJH3cOi+a5sSpGatqJ2AMJSyvw3KI6HNz/9/HwLSBRyMWdWDamkqCioang4t8BW6lkkwGCx6hykxbT+X/Cox+GlpKrJCx44ZsexlKxziM5dVi7Z1pcSZRtVptbWAFqxTVnrkpErFmqqFXXmfVKjHUefKruKvkBhvKb1LGVZ0hBS1GhtjEzerWRZo/dtaUPLNN29j6ydVx1oqp0975caTMexChoeVd6qhvNqnaaYgQqtjdUWrkJzjphlld3X1NlpR3pudNXqvN1FDMepd0kN1eNI1MBD541qNONprNhJnOX3vlpoWyBQ66tqk60gh2tQbm5gjFoU7A+SK9ruWDXUjsM6G4++X/CocxnBZ9x96WTR4tY7yh7VrI8RQr4n064dXRYjIanh03N4Gw79uUtq+HEITnWL3BiKDuoL2/AWaJiamwYvYwjGoio4fd6T0rqNkj7MCknfOGS4jKv7vmNqIGugEwrywrgxFNbWh9bYcxQUOa3EJHiH1KnUim7clBjDHdcEkOA5ujUgJ3aS7C6pgazRWs0U2MAnKIDEwL3Wou02bLNmYYN1eM4VunKDTRmbQuccs2eFqnYBQzYhwPV7ocb3D9n/9lUGI6LGqO0mfY6cNrZV2r2wrpFerCjWClOHQMwwytIdvOmbaSCzhfpIDhf3Oj7B8PT8+HYdv+X7Xz6jBZ18QqKVJviTEwW8CoJjDRpl1epftKAQI2E0JsRKQZX/IQyCpLWyj83+AsME55nD6ojaOlSxFA3ErUlza6mNbEJCIBRzd9hrNfG+AZDIjA4duT8YYKWNmXjSTaroqjCPVMjoJJMpo0Zh6Gr3s01wcSZu2lZG7F7xXPTqvQMP2qvbF4ThPxXKdiZrR2I0uul+loXm1LWi7PPXKgURAQYRVbxAnTB2eZSxs8Itt59D2JkkwYXaZX3J83457M8LhQPqmDyhbDfhqPN0nNXQGF3ZRkqD4iSOXisKXMUXnD98e0FgNAwVQKS32Is6Gd8dsRnGN6LMJXQjc1UwMQYBiRhLzymiNXS0rCY0ErbInpkYmrC/xpi3dfjcjtdNbJnyPmAADk8f3r17fP98Vv7d49Pzv/SVHPjCDIGWbRgQbmYqOFvO6bB4cJ6TmiASGcbIkpMxR26Eh7bDyWqTUTCGC34uhAWJ8DU/gfLNV99+y4r/8Vs+PHxmguBaO78QwIoXuf7zEp1ChEmWDTao8V9hQY2fCvurLoyCzUnqS12FW0Owjy4EHd8LjoZssxBCtgL9mYKawX1bEIaBQ2HY/O45EBK61/1l6vr48U/HB4RY")))


def geometry_digest(o):
    sha = hashlib.sha256()
    for v in o.data.vertices:
        sha.update(struct.pack("<3f", *(o.matrix_world @ v.co)))
    for p in o.data.polygons:
        q = (*p.vertices, p.material_index)
        sha.update(struct.pack(f"<{len(q)}I", *q))
    return sha.hexdigest()


def old_object(scene, name, d):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError(f"缺现有可见构件：{name}")
    if len(o.data.materials) != 1 or geometry_digest(o) != d["sha"]:
        raise ValueError(f"现有网格与所选范围不符：{name}")
    m = o.data.materials[0]
    a, dot, tail = m.name.rpartition(".")
    stem = a if dot and tail.isdecimal() else m.name
    c, r, t = d["old"]
    if (stem != d["mat"] or tuple(m.diffuse_color) != tuple(c)
          or m.roughness != r or m.metallic != t):
        raise ValueError(f"现有构件材质不同：{name}")
    return o


def add_v214_dining_and_outer_paving(scene):
    if scene.get(STATE) or BEAM in bpy.data.objects or COLLECTION in bpy.data.collections:
        raise ValueError("本场景已经包含 V214 外景件。")
    if not scene.get("v213_hex_pavilion_finial_upper_tiles"):
        raise ValueError("请先加载 V213 校园外景。")
    bpy.context.view_layer.update()
    before = {n: old_object(scene, n, d) for n, d in PLAN["support"].items()}
    slabs = [(old_object(scene, n, a), a["ids"], PAINT[a["mat"]]) for n, a in PLAN["paving"].items()]
    if any(n in bpy.data.materials for n in PAINT.values()):
        raise ValueError("已有同名外石饰材。")
    with bpy.data.libraries.load(str(BEAM_FILE), link=False) as (a, dst):
        if BEAM not in a.objects:
            raise ValueError("缺食堂玻璃罩外梁原位件。")
        dst.objects = [BEAM]
    (beam,) = dst.objects
    if beam is None or beam.type != "MESH" or len(beam.data.polygons) != 12 or len(beam.data.vertices) != 8:
        raise ValueError("食堂罩外梁网格不完整。")
    with bpy.data.libraries.load(str(PAVING_FILE), link=False) as (a, dst):
        if not set(PAINT.values()) <= set(a.materials):
            raise ValueError("缺广场外铺饰材。")
        dst.materials = list(PAINT.values())
    m = {q.name: q for q in dst.materials}
    if set(m) != set(PAINT.values()):
        raise ValueError("广场外铺饰材追加失败。")
    for o, selected, finish in slabs:
        if o.data.users > 1:
            o.data = o.data.copy()
        o.data.materials.append(m[finish])
        for k in selected:
            o.data.polygons[k].material_index = 1
    beam.data.materials[0] = next(iter(before.values())).data.materials[0]
    C = bpy.data.collections.new(COLLECTION)
    scene.collection.children.link(C)
    C.objects.link(beam)
    scene[STATE] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V214安装脚本 -- 新V214.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v213 = run_path(str(V213))
    v212 = run_path(str(v213["V212"]))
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
    v213["add_v213_hex_roof"](scene)
    add_v214_dining_and_outer_paving(scene)
    scene["campus_visual_release"] = 214
    base["write_new_copy"](target)
    print("已生成 V214 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
