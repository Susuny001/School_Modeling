"""Install the two roof curb arms and the joint finish on one existing concrete pad."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V204 = HERE.parent / "V204_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
DINING = "食堂南尖屋坪内两臂"
JOINT = "西南球台坪旧表缝"
ROOF = ("FlatWings__62424d77", "HALL130__roof", 108, (5.199999,34.659824,11.335), (61.014477,117.75,11.4))
PAD = ("GroundSurface_000189__42b5db7e", "V188 · 暖灰混凝土", 12, (-60.188732,9.677002,.065), (-51.767750,37.348877,.165))
TRIM = "HALL130__wall"
FINISH = "V205 · " + JOINT
GROUP = "安装 · " + DINING


def source_piece(scene, spec):
    name, material, faces, lo, hi = spec
    obj = scene.objects.get(name)
    if obj is None or obj.type != "MESH" or obj.hide_viewport or obj.hide_render:
        raise ValueError("缺少可见的原位基准：" + name)
    obj.data.calc_loop_triangles()
    if len(obj.data.loop_triangles) != faces or [q.name for q in obj.data.materials] != [material]:
        raise ValueError("原位三角网或原饰面范围与基准不一致：" + name)
    bounds = [tuple(obj.matrix_world @ p.co) for p in obj.data.vertices]
    for fn, expected in ((min, lo),(max, hi)):
        if any(abs(fn(p[k] for p in bounds)-expected[k]) > 8e-5 for k in range(3)):
            raise ValueError("原位坐标不一致：" + name)
    return obj


def add_v205_local_exteriors(scene):
    if scene.get("v205_dining_and_pad"):
        raise ValueError("V205 屋面围边和表缝饰面已安装。")
    if not scene.get("v204_teaching_roofs"):
        raise ValueError("请先应用 V204 的整校装配。")
    bpy.context.view_layer.update()
    source_piece(scene, ROOF)
    pad = source_piece(scene, PAD)
    old_pad_material = pad.data.materials[0]
    original = bpy.data.materials.get(TRIM)
    if original is None or FINISH in bpy.data.materials or len(pad.data.vertices) != 8:
        raise ValueError("原屋沿材质、混凝土板或表缝载入状态不符。")

    with bpy.data.libraries.load(str(PARTS / (DINING + "_原位.blend")), link=False) as (a, d):
        if GROUP not in a.collections:
            raise ValueError("缺少食堂屋面两臂。")
        d.collections = [GROUP]
    c, = d.collections
    if c is None or c.name != GROUP or len(c.all_objects) != 1:
        raise ValueError("屋面围边合集不完整。")
    obj, = c.all_objects
    if (obj.type != "MESH" or len(obj.data.vertices) != 12 or len(obj.data.polygons) != 20
            or [mat.name for mat in obj.data.materials] != ["V205 · " + TRIM]):
        raise ValueError("屋面围边网格不完整。")

    with bpy.data.libraries.load(str(PARTS / (JOINT + "_原位.blend")), link=False) as (a, d):
        if FINISH not in a.materials:
            raise ValueError("缺少既有水泥坪的表缝材质。")
        d.materials = [FINISH]
    finish, = d.materials
    if (finish is None or finish.name != FINISH or finish.roughness != old_pad_material.roughness
            or tuple(finish.diffuse_color) != tuple(old_pad_material.diffuse_color)
            or not any(n.type == "GROUP" and n.node_tree.name == "西南球台坪 · 有限表缝"
                       for n in finish.node_tree.nodes)):
        raise ValueError("既有混凝土基色、粗糙度或表缝节点不完整。")

    obj.data.materials[0] = original
    scene.collection.children.link(c)
    if pad.data.users > 1:
        pad.data = pad.data.copy()
    pad.data.materials[0] = finish
    scene["v205_dining_and_pad"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V205安装脚本 -- 新V205.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v204 = run_path(str(V204))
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
    add_v205_local_exteriors(scene)
    scene["campus_visual_release"] = 205
    base["write_new_copy"](target)
    print("已生成 V205 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
