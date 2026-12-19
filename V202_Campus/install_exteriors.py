"""Attach the fitted sport finish and cap to their existing surface edges."""
from pathlib import Path
from runpy import run_path
import sys
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
V201 = HERE.parent / "V201_Campus" / "install_exteriors.py"
ASSETS = {
    "安装 · 操场东南运动面接边": ("操场东南暗绿接边_原位.blend", 2, 9584),
    "安装 · 西南原内弧石缘上口": ("西南旧内弧石缘上口_原位.blend", 1, 1100),
}
ANCHORS = {
    'GroundSurface_000001__b59cbc13': ('ground', 49219, (-360.0, -300.0, -1.251175), (348.0, 430.0, 0.242287)),
    'GroundSurface_000323__e7164f35': ('curb', 80060, (-95.959152, -98.542969, 0.065), (38.720043, 127.909912, 0.165)),
    'GroundSurface_000691__9d653a63': ('track', 1724, (-75.0, 247.0, 0.02), (93.0, 323.0, 0.12)),
    'GroundSurface_000697__696d4266': ('field', 28, (-36.0, 256.5, 0.08), (64.699997, 313.5, 0.16)),
}


def require_surface(scene, name, material, triangles, lower, upper):
    obj = scene.objects.get(name)
    if obj is None or obj.type != "MESH" or obj.hide_viewport or obj.hide_render:
        raise ValueError("现有地表基准缺失：" + name)
    obj.data.calc_loop_triangles()
    if len(obj.data.loop_triangles) != triangles or [m.name for m in obj.data.materials] != [material]:
        raise ValueError("现有地表基准材质或面数不符：" + name)
    points = [obj.matrix_world @ Vector(x) for x in obj.bound_box]
    for fn, corner in ((min, lower), (max, upper)):
        if any(abs(fn(p[k] for p in points) - corner[k]) > 8e-5 for k in range(3)):
            raise ValueError("现有地表基准坐标不符：" + name)
    return obj.data.materials[0]


def add_v202_surface_edges(scene):
    if scene.get("v202_surface_edges"):
        raise ValueError("V202 两类地表边件已安装。")
    if not scene.get("v201_roof_exteriors"):
        raise ValueError("请先应用正式 V201 累计装配。")
    bpy.context.view_layer.update()
    materials = {spec[0]: require_surface(scene, name, *spec) for name, spec in ANCHORS.items()}
    new = []
    for group, (name, count, faces) in ASSETS.items():
        with bpy.data.libraries.load(str(HERE / "外景构件" / name), link=False) as (source, target):
            if group not in source.collections:
                raise ValueError("缺少对应的原位地表合集：" + group)
            target.collections = [group]
        c, = target.collections
        if c is None or c.name != group or len(c.all_objects) != count:
            raise ValueError("地表构件数不符：" + group)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != faces:
            raise ValueError("地表构件面数不符：" + group)
        for o in c.all_objects:
            for i, m in enumerate(o.data.materials):
                key = m.name.removeprefix("V202 · ")
                if key not in {"field", "curb"}:
                    raise ValueError("地表材质不符：" + o.name)
                o.data.materials[i] = materials[key]
        new.append(c)
    for c in new:
        scene.collection.children.link(c)
    scene["v202_surface_edges"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V202安装脚本 -- 新V202.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v201 = run_path(str(V201))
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
    add_v202_surface_edges(scene)
    scene["campus_visual_release"] = 202
    base["write_new_copy"](target)
    print("已生成 V202 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
