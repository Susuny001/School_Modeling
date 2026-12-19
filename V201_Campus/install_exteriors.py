"""Fit roof exterior assemblies to the guarded V180 building meshes."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V200 = HERE.parent / "V200_Campus" / "install_exteriors.py"
DORM_OLD = "F1_source_local_curved_stair_cap"
ASSETS = {
    "安装 · F1 宿舍上层曲鼻平盖": ("F1宿舍上层曲鼻平盖_原位.blend", 15, 916),
    "安装 · 食堂北翼折口屋面低凸体": ("食堂北翼折口屋面低凸体_原位.blend", 2, 24),
}
ANCHORS = {
    DORM_OLD: ("V177_dorm_gray_coat", 180, (-78.32809, 55.83192, 17.63), (-70.22465, 63.93536, 18.70)),
    "F1_main_flat_waterproofing": ("V177_dorm_roof", 100, (-94.18117, 55.87358, 17.55), (-70.26630, 92.92641, 17.67)),
    "BackMiddleStepCoping_0__34943188": ("HALL130__wall", 12, (27.23555, 92.57222, 11.40), (35.92778, 101.26445, 11.82)),
}
REUSE = {"V177_dorm_gray_coat", "V177_dorm_roof", "DormDetail_brick_red", "V177_dorm_aluminium", "HALL130__wall"}


def require_original(scene, name, material, count, minimum, maximum):
    obj = scene.objects.get(name)
    if obj is None or obj.type != "MESH" or obj.hide_viewport or obj.hide_render:
        raise ValueError("屋面原基准缺失：" + name)
    obj.data.calc_loop_triangles()
    if len(obj.data.loop_triangles) != count or [m.name for m in obj.data.materials] != [material]:
        raise ValueError("屋面原基准网格或材质已变化：" + name)
    points = [tuple(obj.matrix_world @ v.co) for v in obj.data.vertices]
    for n, endpoint in ((min, minimum), (max, maximum)):
        if any(abs(n(p[i] for p in points) - endpoint[i]) > 8e-5 for i in range(3)):
            raise ValueError("屋面原基准坐标不匹配：" + name)
    return obj


def add_v201_roof_exteriors(scene):
    if scene.get("v201_roof_exteriors"):
        raise ValueError("V201 两套屋面外饰已安装。")
    if not scene.get("v200_landscape_ornaments"):
        raise ValueError("请先应用 V200 的整校装配。")
    bpy.context.view_layer.update()
    anchors = {name: require_original(scene, name, *spec) for name, spec in ANCHORS.items()}
    colors = {name: bpy.data.materials.get(name) for name in REUSE}
    if None in colors.values():
        raise ValueError("缺少已有的校内屋面或外墙涂装。")
    new_collections = []
    for pack, (filename, count, triangles) in ASSETS.items():
        with bpy.data.libraries.load(str(HERE / "外景构件" / filename), link=False) as (source, target):
            if pack not in source.collections:
                raise ValueError("缺少屋面外饰合集：" + pack)
            target.collections = [pack]
        c, = target.collections
        if c is None or c.name != pack or len(c.all_objects) != count:
            raise ValueError("屋面外饰件数不全：" + pack)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != triangles:
            raise ValueError("屋面外饰面数不全：" + pack)
        for o in c.all_objects:
            for i, m in enumerate(o.data.materials):
                material = m.name.removeprefix("V201 · ")
                if material in colors:
                    o.data.materials[i] = colors[material]
                elif material != "F1 窄带 · 不透外观" or m.diffuse_color[3] != 1.0:
                    raise ValueError("屋面外饰透明度或材质不匹配：" + o.name)
        new_collections.append(c)
    for c in new_collections:
        scene.collection.children.link(c)
    original = anchors[DORM_OLD]
    original.hide_viewport = True
    original.hide_render = True
    scene["v201_roof_exteriors"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V201安装脚本 -- 新V201.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v200 = run_path(str(V200))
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
    add_v201_roof_exteriors(scene)
    scene["campus_visual_release"] = 201
    base["write_new_copy"](target)
    print("已生成 V201 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
