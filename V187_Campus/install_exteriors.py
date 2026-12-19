"""Append verified V187 roof pieces to a new copy of the original V180 scene."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V186 = HERE.parent / "V186_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "教学楼高屋盖与宿舍横墙_原位.blend"
GROUPS = {
    "安装 · S1教学楼西端高屋盖": 9,
    "安装 · S2教学楼西端高屋盖": 9,
    "安装 · S3教学楼西端高屋盖": 9,
    "安装 · F1宿舍屋顶横墙": 2,
    "安装 · F2宿舍屋顶横墙": 2,
}


def add_v187_roofs(scene):
    if scene.get("v187_rooftop_profiles"):
        raise ValueError("V187 的屋顶构件已安装。")
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("屋顶原位合集不全。")
        dst.collections = list(GROUPS)
    for col in dst.collections:
        if col is None or col.name not in GROUPS:
            raise ValueError("未找到验收过的原位合集。")
        n = GROUPS[col.name]
        if len(col.all_objects) != n or any(
            o.type != "MESH" or len(o.data.polygons) != 12 for o in col.all_objects
        ):
            raise ValueError("原位构件不全。")
    for col in dst.collections:
        scene.collection.children.link(col)
    scene["v187_rooftop_profiles"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V187安装脚本 -- 新V187.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v186 = run_path(str(V186))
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
    add_v187_roofs(scene)
    scene["campus_visual_release"] = 187
    base["write_new_copy"](target)
    print("已生成 V187 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
