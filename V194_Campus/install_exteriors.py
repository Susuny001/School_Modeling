"""Append the V194 east court paint and short exterior science soffit trim."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V193 = HERE.parent / "V193_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "东双场线框与科学楼短折檐_原位.blend"
GROUPS = {
    "安装 · 东双场全线框": (14, 168),
    "安装 · 科学楼东尖短折檐": (1, 20),
}
OLD_EAST_COURT_PAINT = (
    "GroundSurface_000515__9276d019",
    "GroundSurface_000516__5956c936",
    "GroundSurface_000517__22ed4bc4",
    "GroundSurface_000518__0db9bfd3",
    "GroundSurface_000519__5321af89",
    "GroundSurface_000520__046ce39c",
    "GroundSurface_000521__0d8915a2",
    "GroundSurface_000522__902931e2",
    "GroundSurface_000523__41c3d1f3",
    "GroundSurface_000524__1f4670a6",
    "GroundSurface_000525__93d29632",
    "GroundSurface_000526__dbf0506b",
    "GroundSurface_000527__f90cf320",
    "GroundSurface_000528__d4b3f189",
)


def add_v194_east_court_paint_and_short_eave(scene):
    if scene.get("v194_east_court_paint_and_short_eave"):
        raise ValueError("V194 的东双场线框和短折檐已安装。")
    old = []
    for name in OLD_EAST_COURT_PAINT:
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少已核对的东双场原线：" + name)
        if {m.name.split(".")[0] for m in o.data.materials if m} != {"court_line"}:
            raise ValueError("东双场原线材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != 12:
            raise ValueError("东双场原线三角面已变化：" + name)
        old.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("东双场线框或短折檐原位合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取核对过的原位合集。")
        n, faces = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("东双场线框或短折檐独立构件不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != faces:
            raise ValueError("东双场线框或短折檐的原位三角面不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in old:
        o.hide_viewport = True
        o.hide_render = True
    scene["v194_east_court_paint_and_short_eave"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V194安装脚本 -- 新V194.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v193 = run_path(str(V193))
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
    add_v194_east_court_paint_and_short_eave(scene)
    scene["campus_visual_release"] = 194
    base["write_new_copy"](target)
    print("已生成 V194 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
