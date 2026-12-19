"""Append the V199 two exterior Science building corrections."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V198 = HERE.parent / "V198_Campus" / "install_exteriors.py"
ASSETS = {
    "安装 · 科学楼附房下两组顶层宽窗": ("科学楼附房下两组顶层宽窗_原位.blend", 44, 1690),
    "安装 · 科学楼近蓝幕顶窗实隔墩": ("科学楼近蓝幕顶窗实隔墩_原位.blend", 57, 684),
}
REST = "科学楼西翼原背墙（双宽窗修正区以外）"
RIBBON = "Ribbon_2__98b371df"
TRANSMISSIVE = "SCIENCE150__clear_glass"
WINDOW_MATS = {
    "SCIENCE_LEGACY_WINDOW_WALL__clear_glass",
    "SCIENCE_LEGACY_WINDOW_WALL__offwhite",
    "SCIENCE_LEGACY_WINDOW_WALL__stone",
}
OLD = {
    REST: (988, {"V195 · SCIENCE_LEGACY_WINDOW_WALL__white"}),
    "Window_000559__b7dcb09a": (108, WINDOW_MATS),
    "Window_000564__973f4aa5": (108, WINDOW_MATS),
    RIBBON: (396, {TRANSMISSIVE, "offwhite"}),
}


def add_v199_science_upper_windows(scene):
    if scene.get("v199_science_upper_windows"):
        raise ValueError("V199 科学楼顶层窗已经安装。")
    old = {}
    for n, (faces, materials) in OLD.items():
        o = scene.objects.get(n)
        if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
            raise ValueError("旧窗或正式 V195 保留墙片已变化：" + n)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != faces or {m.name.split(".")[0] for m in o.data.materials if m} != materials:
            raise ValueError("旧窗或正式 V195 保留墙片的三角面／材质不符：" + n)
        old[n] = o
    g, = [m for m in old[RIBBON].data.materials if m and m.name.split(".")[0] == TRANSMISSIVE]
    new = []
    glass_count = 0
    for name, (path, meshes, triangles) in ASSETS.items():
        with bpy.data.libraries.load(str(HERE / "外景构件" / path), link=False) as (a, b):
            if name not in a.collections:
                raise ValueError("缺少对应的原位合集：" + name)
            b.collections = [name]
        c, = b.collections
        if c is None or c.name != name or len(c.all_objects) != meshes:
            raise ValueError("原位构件数不全：" + name)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != triangles:
            raise ValueError("原位三角面不全：" + name)
        for o in c.all_objects:
            if o.get("v199_keep_source_glass"):
                if len(o.data.materials) != 1 or name != "安装 · 科学楼近蓝幕顶窗实隔墩":
                    raise ValueError("原材质只能用于正面七组前窗。")
                o.data.materials[0] = g
                glass_count += 1
        new.append(c)
    if glass_count != 7:
        raise ValueError("正面七组窗玻璃数量不符。")
    for c in new:
        scene.collection.children.link(c)
    for o in old.values():
        o.hide_viewport = True
        o.hide_render = True
    scene["v199_science_upper_windows"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V199安装脚本 -- 新V199.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v198 = run_path(str(V198))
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
    add_v199_science_upper_windows(scene)
    scene["campus_visual_release"] = 199
    base["write_new_copy"](target)
    print("已生成 V199 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
