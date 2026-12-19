"""Apply the checked west roof silhouette and the opaque west rooftop shell."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V205 = HERE.parent / "V205_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
ASSETS = {
    "安装 · 科学楼西段横墙高段": ("科学楼西段横墙高段_原位.blend", 2, 103),
    "安装 · 科学楼西尾白色附体": ("科学楼西尾白色附体_原位.blend", 20, 240),
}
ANCHORS = {
    'ExistingParapet__1c60bc0e': ('SCIENCE_EXTENSION__offwhite', 36, (60.400005, -99.975464, 17.755112), (76.800003, -71.0, 19.200001)),
    'Wall_000219__4a9405a7': ('white', 23, (60.400002, -71.0, 0.05), (76.800003, -19.150002, 18.65)),
}
OPAQUE_TINT = "V206 · 西尾实底窗色"
REUSE = {"SCIENCE_EXTENSION__offwhite", "white"}


def require_old_part(scene, name, material, faces, lo, hi):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("缺少原位屋顶基准：" + name)
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles) != faces or [m.name for m in o.data.materials] != [material]:
        raise ValueError("原位屋顶基准网格或饰面不一致：" + name)
    world = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for fn, corner in ((min, lo), (max, hi)):
        if any(abs(fn(p[k] for p in world) - corner[k]) > 8e-5 for k in range(3)):
            raise ValueError("原位屋顶基准坐标不一致：" + name)
    return o


def add_v206_science_roof(scene):
    if scene.get("v206_science_roof"):
        raise ValueError("V206 科学楼外壳已安装。")
    if not scene.get("v205_dining_and_pad"):
        raise ValueError("请先应用 V205 整校装配。")
    bpy.context.view_layer.update()
    original = [require_old_part(scene, name, *spec) for name, spec in ANCHORS.items()]
    colors = {n: bpy.data.materials.get(n) for n in REUSE}
    if None in colors.values() or OPAQUE_TINT in bpy.data.materials:
        raise ValueError("原屋沿材质或附房表饰载入状态不符。")
    collections = []
    opaque_panels = 0
    for group, (name, n, f) in ASSETS.items():
        with bpy.data.libraries.load(str(PARTS / name), link=False) as (a, d):
            if group not in a.collections:
                raise ValueError("缺少屋面原位合辑：" + group)
            d.collections = [group]
        c, = d.collections
        if c is None or c.name != group or len(c.all_objects) != n:
            raise ValueError("屋面构件数错误：" + group)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("屋面构件三角数错误：" + group)
        for o in c.all_objects:
            for j, mat in enumerate(o.data.materials):
                if mat.name == OPAQUE_TINT:
                    shader = next(q for q in mat.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
                    if (mat.diffuse_color[3] != 1 or shader.inputs["Alpha"].default_value != 1
                            or shader.inputs["Transmission Weight"].default_value != 0):
                        raise ValueError("外观暗窗应为不透明饰面。")
                    opaque_panels += 1
                    continue
                key = mat.name.removeprefix("V206 · ")
                stem, dot, number = key.rpartition(".")
                if dot and number.isdigit():
                    key = stem
                if key not in colors or any(abs(u-v) > 1.e-6 for u,v in zip(
                        mat.diffuse_color, colors[key].diffuse_color, strict=True)):
                    raise ValueError("原屋沿饰面不一致：" + key)
                o.data.materials[j] = colors[key]
        collections.append(c)
    if opaque_panels != 3:
        raise ValueError("西尾附体暗面数量不符。")
    for c in collections:
        scene.collection.children.link(c)
    for o in original:
        o.hide_viewport = o.hide_render = True
    scene["v206_science_roof"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V206安装脚本 -- 新V206.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v205 = run_path(str(V205))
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
    add_v206_science_roof(scene)
    scene["campus_visual_release"] = 206
    base["write_new_copy"](target)
    print("已生成 V206 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
