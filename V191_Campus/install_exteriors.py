"""Append the V191 southwest stones and laboratory curved edge."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V190 = HERE.parent / "V190_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "西南景石与实验楼弧翼外沿_原位.blend"
GROUPS = {
    "安装 · 西南三处景石": (3, 132),
    "安装 · 实验楼弧翼外沿": (3, 1164),
}
OLD_LIP = {
    "PlatformSlab__1e162332": (12, "offwhite"),
    "DarkWalkingSurface__6e2d3871": (12, "roof"),
    "WhiteEdge_1__8bcad8fc": (12, "offwhite"),
}


def add_v191_garden_stones_and_lab_edge(scene):
    if scene.get("v191_garden_stones_and_lab_edge"):
        raise ValueError("V191 的景石和弧形外沿已安装。")
    to_hide = []
    for name, (n, material) in OLD_LIP.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少核对过的弧翼原件：" + name)
        if {m.name.split(".")[0] for m in o.data.materials if m} != {material}:
            raise ValueError("弧翼原材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != n:
            raise ValueError("弧翼原三角面已变化：" + name)
        to_hide.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("景石或弧形外沿合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取核对过的原位合集。")
        n, f = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("景石或弧形外沿独立构件不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("景石或弧形外沿的原位三角面不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in to_hide:
        o.hide_viewport = True
        o.hide_render = True
    scene["v191_garden_stones_and_lab_edge"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V191安装脚本 -- 新V191.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v190 = run_path(str(V190))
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
    add_v191_garden_stones_and_lab_edge(scene)
    scene["campus_visual_release"] = 191
    base["write_new_copy"](target)
    print("已生成 V191 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
