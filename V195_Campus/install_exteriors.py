"""Append the V195 rear science exterior windows and mullions."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V194 = HERE.parent / "V194_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "科学楼背面宽窗与普通窗框_原位.blend"
GROUPS = {
    "安装 · 科学楼背面两组宽窗": (44, 1592),
    "安装 · 科学楼背面四组普通窗框": (36, 432),
}
LEGACY_WINDOW_MATERIALS = {
    "SCIENCE_LEGACY_WINDOW_WALL__clear_glass",
    "SCIENCE_LEGACY_WINDOW_WALL__offwhite",
    "SCIENCE_LEGACY_WINDOW_WALL__stone",
}
OLD_WEST_UPPER = {
    "Wall_000153__241f72bb": (912, {"SCIENCE_LEGACY_WINDOW_WALL__white"}),
    "Window_000524__73610437": (108, LEGACY_WINDOW_MATERIALS),
    "Window_000529__2039ef51": (108, LEGACY_WINDOW_MATERIALS),
}


def add_v195_rear_science_window_details(scene):
    if scene.get("v195_rear_science_window_details"):
        raise ValueError("V195 的背面宽窗和窗框已安装。")
    old = []
    for name, (triangles, materials) in OLD_WEST_UPPER.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少核对过的西翼旧窗墙：" + name)
        if {m.name.split(".")[0] for m in o.data.materials if m} != materials:
            raise ValueError("西翼旧窗墙材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != triangles:
            raise ValueError("西翼旧窗墙三角面已变化：" + name)
        old.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("背面宽窗或四组普通窗框合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取核对过的原位合集。")
        n, faces = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("宽窗或普通窗框独立构件不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != faces:
            raise ValueError("宽窗或普通窗框原位三角面不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in old:
        o.hide_viewport = True
        o.hide_render = True
    scene["v195_rear_science_window_details"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V195安装脚本 -- 新V195.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v194 = run_path(str(V194))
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
    add_v195_rear_science_window_details(scene)
    scene["campus_visual_release"] = 195
    base["write_new_copy"](target)
    print("已生成 V195 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
