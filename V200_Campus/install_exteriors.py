"""Append V200 surface inlay and six upper pavilion capital ends."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V199 = HERE.parent / "V199_Campus" / "install_exteriors.py"
ASSETS = {
    "安装 · 西南相叠三环拼石": ("西南相叠三环拼石_原位.blend", 3, 4580),
    "安装 · 六角亭上层六柱头端块": ("六角亭上层六柱头_原位.blend", 18, 1944),
}


def add_v200_landscape_ornaments(scene):
    if scene.get("v200_landscape_ornaments"):
        raise ValueError("V200 三环和柱头端块已经安装。")
    if not scene.get("v182_garden_finish"):
        raise ValueError("请先应用正式 V182 园林外饰。")
    for j in range(1, 7):
        n = f"上檐格栅与彩枋 {j:02d}"
        o = scene.objects.get(n)
        if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
            raise ValueError("V182 既有上层枋柱缺失：" + n)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != 352:
            raise ValueError("V182 既有上层枋柱网格已变化：" + n)
    new = []
    for name, (path, meshes, triangles) in ASSETS.items():
        with bpy.data.libraries.load(str(HERE / "外景构件" / path), link=False) as (a, b):
            if name not in a.collections:
                raise ValueError("缺少对应原位合集：" + name)
            b.collections = [name]
        c, = b.collections
        if c is None or c.name != name or len(c.all_objects) != meshes:
            raise ValueError("原位构件数不全：" + name)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != triangles:
            raise ValueError("原位三角面数不全：" + name)
        new.append(c)
    for c in new:
        scene.collection.children.link(c)
    scene["v200_landscape_ornaments"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V200安装脚本 -- 新V200.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v199 = run_path(str(V199))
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
    add_v200_landscape_ornaments(scene)
    scene["campus_visual_release"] = 200
    base["write_new_copy"](target)
    print("已生成 V200 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
