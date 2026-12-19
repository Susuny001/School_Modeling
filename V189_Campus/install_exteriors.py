"""Apply V189 football paint and the southwest track-apron finish."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V188 = HERE.parent / "V188_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "足球场标线与跑道青绿面_原位.blend"
GROUPS = {
    "安装 · 足球场标线": (10, 872),
    "安装 · 西南跑道青绿铺面": (1, 448),
}
OLD_PAINT = {
    "GroundSurface_000705__1ea1344e": 28,
    "GroundSurface_000710__b9ea7765": 12,
    "GroundSurface_000717__b4c3d917": 12,
}


def add_v189_sport(scene):
    if scene.get("v189_football_and_track_finish"):
        raise ValueError("V189 的运动区饰面已安装。")
    obsolete = []
    for name, n in OLD_PAINT.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH" or len(o.data.materials) != 1:
            raise ValueError("缺少核对过的原足球旧线：" + name)
        m = o.data.materials[0]
        if m is None or m.name.split(".")[0] != "court_line":
            raise ValueError("原标线材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != n:
            raise ValueError("原标线面数已变化：" + name)
        obsolete.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("足球场标线或青绿铺面合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取验收过的运动区合集。")
        n, f = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("运动区原位网格不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("运动区表面几何不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in obsolete:
        o.hide_viewport = True
        o.hide_render = True
    scene["v189_football_and_track_finish"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V189安装脚本 -- 新V189.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v188 = run_path(str(V188))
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
    add_v189_sport(scene)
    scene["campus_visual_release"] = 189
    base["write_new_copy"](target)
    print("已生成 V189 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
