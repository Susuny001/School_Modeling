"""Install the sealed N1 face finish and the short stone finish next to the old plinth."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V206 = HERE.parent / "V206_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
GROUPS = {
    "安装 · N1高肩暗面": ("N1高肩暗面_原位.blend", 3, 44),
    "安装 · 联方亭东侧贴脚灰拼石": ("联方亭东侧贴脚灰拼石_原位.blend", 2, 3232),
}
ANCHORS = {
    'N1_west_source_aperture_wall': ('V177_dorm_gray_coat', 1312, (-94.977371, 124.54892, 0.8), (-94.727371, 173.645813, 17.549999)),
    'N1_west_source_aperture_wall_panel_joints': ('DormDetail_panel_joint', 4508, (-94.984375, 124.549004, 0.8), (-94.984375, 173.645798, 17.549999)),
    'N1_west_L5_sill13': ('V177_dorm_gray_coat', 12, (-95.002373, 170.907471, 15.12), (-94.70237, 172.607483, 15.18)),
    'N1_west_L5_source_window13_glazing': ('V177_dorm_glass', 12, (-94.859871, 171.012482, 15.215), (-94.844872, 172.502472, 16.465)),
    'GroundSurface_000253__2225f7f9': ('grass', 12, (-101.881371, 2.579563, 0.015), (-41.470131, 45.037453, 0.1)),
}
PAINT = "V177_dorm_gray_coat"
MAT = {"V207 · N1深灰实底", "V207 · N1窄形受光灰带", "V207 · 联方亭近脚灰底",
       "V207 · 拼石浅灰", "V207 · 拼石青灰", "V207 · 拼石暖暗灰"}


def require_source(scene, name, material, count, lo, hi):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("缺少现有原位基准：" + name)
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles) != count or [m.name for m in o.data.materials] != [material]:
        raise ValueError("原位基准网格或饰面不一致：" + name)
    pts = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for fn, corner in ((min, lo),(max, hi)):
        if any(abs(fn(p[k] for p in pts) - corner[k]) > 8e-5 for k in range(3)):
            raise ValueError("原位基准坐标不一致：" + name)
    return o


def add_v207_exterior_finishes(scene):
    if scene.get("v207_facade_and_plinth"):
        raise ValueError("V207 的现有外饰已安装。")
    if not scene.get("v206_science_roof") or not scene.get("v185_paired_hipped_roof"):
        raise ValueError("请先应用 V206 整校装配。")
    bpy.context.view_layer.update()
    for name, spec in ANCHORS.items():
        require_source(scene, name, *spec)
    old_paint = bpy.data.materials.get(PAINT)
    if old_paint is None or MAT.intersection(bpy.data.materials.keys()):
        raise ValueError("原灰漆材质或附加饰面载入状态不符。")
    ready = []
    for group, (file, parts, tris) in GROUPS.items():
        with bpy.data.libraries.load(str(PARTS / file), link=False) as (a, d):
            if group not in a.collections:
                raise ValueError("缺少原位外饰合集：" + group)
            d.collections = [group]
        c, = d.collections
        if c is None or c.name != group or len(c.all_objects) != parts:
            raise ValueError("外饰合集不完整：" + group)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != tris:
            raise ValueError("外饰网格不完整：" + group)
        for o in c.all_objects:
            for j, mat in enumerate(o.data.materials):
                if mat.name == "V207 · " + PAINT:
                    if tuple(mat.diffuse_color) != tuple(old_paint.diffuse_color):
                        raise ValueError("配套饰面与原灰漆色不同。")
                    o.data.materials[j] = old_paint
                else:
                    if mat.name not in MAT or mat.diffuse_color[3] != 1:
                        raise ValueError("需要原位不透空饰面：" + mat.name)
                    bs = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
                    if bs.inputs["Alpha"].default_value != 1 or bs.inputs["Transmission Weight"].default_value != 0:
                        raise ValueError("不透空饰面有透明节点：" + mat.name)
        ready.append(c)
    for c in ready:
        scene.collection.children.link(c)
    scene["v207_facade_and_plinth"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V207安装脚本 -- 新V207.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v206 = run_path(str(V206))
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
    add_v207_exterior_finishes(scene)
    scene["campus_visual_release"] = 207
    base["write_new_copy"](target)
    print("已生成 V207 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
