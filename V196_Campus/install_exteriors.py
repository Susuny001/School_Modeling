"""Append the V196 three exterior dorm roof variants to a new campus copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V195 = HERE.parent / "V195_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "三栋宿舍直边屋盖_原位.blend"
GROUPS = {
    "安装 · N1 宿舍直边屋盖": (2, 40),
    "安装 · N2 宿舍直边屋盖": (2, 40),
    "安装 · N3 宿舍直边屋盖": (1, 28),
}
OLD_DORM_ROOFS = tuple(f"N{i}_source_local_curved_stair_cap" for i in (1, 2, 3))


def add_v196_dorm_rect_roofs(scene):
    if scene.get("v196_dorm_rect_roofs"):
        raise ValueError("V196 局部直边屋盖已经安装。")
    old = []
    for n in OLD_DORM_ROOFS:
        o = scene.objects.get(n)
        if o is None or o.type != "MESH":
            raise ValueError("找不到对应的原宿舍局部盖：" + n)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != 180 or {m.name.split(".")[0] for m in o.data.materials if m} != {"V177_dorm_gray_coat"}:
            raise ValueError("原宿舍局部盖已变化：" + n)
        old.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (a, b):
        if not set(GROUPS).issubset(a.collections):
            raise ValueError("缺少核对过的 N1、N2 或 N3 屋盖原位合集。")
        b.collections = list(GROUPS)
    for c in b.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("找不到独立屋盖合集。")
        n, f = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("独立屋盖部件数不符。")
        if sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("独立屋盖三角面数不符。")
    for c in b.collections:
        scene.collection.children.link(c)
    for o in old:
        o.hide_viewport = True
        o.hide_render = True
    scene["v196_dorm_rect_roofs"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V196安装脚本 -- 新V196.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v195 = run_path(str(V195))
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
    add_v196_dorm_rect_roofs(scene)
    scene["campus_visual_release"] = 196
    base["write_new_copy"](target)
    print("已生成 V196 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
