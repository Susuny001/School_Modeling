"""Append the V192 upper sport-court surface and main football goal components."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V191 = HERE.parent / "V191_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "东双场铺面与足球主球门_原位.blend"
GROUPS = {
    "安装 · 东双场上层铺面": (8, 160),
    "安装 · 足球主球门": (20, 912),
}
OLD_MAIN_GOALS = (
    "GroundSurface_000714__4deb1763",
    "GroundSurface_000715__b2d0ebfd",
    "GroundSurface_000716__0ab296ad",
    "GroundSurface_000721__2883d2d5",
    "GroundSurface_000722__49828f00",
    "GroundSurface_000723__266a529b",
)


OLD_COURT_DIVIDER = {
    "GroundSurface_000645__9e06a5ec": 12,
    "GroundSurface_000646__bad2e297": 12,
    "GroundSurface_000647__6b296a36": 12,
    "GroundSurface_000648__d7767ebf": 12,
    "GroundSurface_000649__4b7c3d22": 12,
    "GroundSurface_000651__e3f14d54": 12,
    "GroundSurface_000653__f892ab13": 12,
    "GroundSurface_000655__506ebf13": 12,
    "GroundSurface_000657__c6e2dc6f": 12,
    "GroundSurface_000659__e1fec91a": 12,
    "GroundSurface_000661__daa593bb": 12,
    "GroundSurface_000663__13194c56": 12,
    "GroundSurface_000665__cf260473": 12,
    "GroundSurface_000667__bcd5ab21": 12,
    "GroundSurface_000669__ad59d623": 12,
    "GroundSurface_000671__1b5c2b39": 12,
    "GroundSurface_000673__8c7ce7b8": 12,
    "GroundSurface_000675__0991f8c9": 12,
    "GroundSurface_000677__454ffa74": 12,
    "GroundSurface_000679__5921bfd7": 12,
    "GroundSurface_000688__757a48e3": 12,
    "GroundSurface_000689__b64b7a5f": 12,
}


def add_v192_court_and_main_goals(scene):
    if scene.get("v192_court_and_main_goals"):
        raise ValueError("V192 的东双场上层铺面和主球门已安装。")
    to_hide = []
    for name in OLD_MAIN_GOALS:
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少核对过的主球门原件：" + name)
        if {m.name.split(".")[0] for m in o.data.materials if m} != {"court_line"}:
            raise ValueError("主球门原材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != 12:
            raise ValueError("主球门原三角面已变化：" + name)
        to_hide.append(o)
    for name, n in OLD_COURT_DIVIDER.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH" or {m.name.split(".")[0] for m in o.data.materials if m} != {"curb"}:
            raise ValueError("场内旧球网原件不匹配：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != n:
            raise ValueError("场内旧球网原三角面已变化：" + name)
        to_hide.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("东双场铺面或足球主球门合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取核对过的原位合集。")
        n, f = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("铺面或主球门独立构件不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("铺面或主球门的原位三角面不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in to_hide:
        o.hide_viewport = True
        o.hide_render = True
    scene["v192_court_and_main_goals"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V192安装脚本 -- 新V192.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v191 = run_path(str(V191))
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
    add_v192_court_and_main_goals(scene)
    scene["campus_visual_release"] = 192
    base["write_new_copy"](target)
    print("已生成 V192 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
