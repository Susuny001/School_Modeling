"""Append the V193 science building opaque pier and roof details."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V192 = HERE.parent / "V192_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "科学楼鼓座与背檐_原位.blend"
GROUPS = {
    "安装 · 科学楼鼓座白墩": (1, 36),
    "安装 · 科学楼鼓座双层白边": (1, 3836),
    "安装 · 科学楼西翼背檐": (1, 32),
}
OLD_DRUM = {
    "PhysicalWindow__d6a9400b": (72, {"SCIENCE150__clear_glass", "offwhite"}),
    "ClosedUpperDrumCap__94736a59": (508, {"offwhite"}),
}


def add_v193_science_drum_and_eave(scene):
    if scene.get("v193_science_drum_and_eave"):
        raise ValueError("V193 的鼓座和灰檐已安装。")
    old = []
    for name, (triangles, materials) in OLD_DRUM.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少已核对的鼓座原件：" + name)
        if {m.name.split(".")[0] for m in o.data.materials if m} != materials:
            raise ValueError("鼓座原材质已变化：" + name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles) != triangles:
            raise ValueError("鼓座原三角面已变化：" + name)
        old.append(o)
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("鼓座或灰檐原位合集缺失。")
        dst.collections = list(GROUPS)
    for c in dst.collections:
        if c is None or c.name not in GROUPS:
            raise ValueError("无法读取核对过的原位合集。")
        n, faces = GROUPS[c.name]
        if len(c.all_objects) != n or any(o.type != "MESH" for o in c.all_objects):
            raise ValueError("鼓座或灰檐独立构件不全。")
        if sum(len(o.data.polygons) for o in c.all_objects) != faces:
            raise ValueError("鼓座或灰檐的原位三角面不全。")
    for c in dst.collections:
        scene.collection.children.link(c)
    for o in old:
        o.hide_viewport = True
        o.hide_render = True
    scene["v193_science_drum_and_eave"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V193安装脚本 -- 新V193.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v192 = run_path(str(V192))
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
    add_v193_science_drum_and_eave(scene)
    scene["campus_visual_release"] = 193
    base["write_new_copy"](target)
    print("已生成 V193 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
