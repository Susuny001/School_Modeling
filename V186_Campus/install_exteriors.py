"""Append the verified V186 exterior components to a new native copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V185 = HERE.parent / "V185_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "科学楼凸檐与训练门_原位.blend"
GROUPS = {
    "安装 · 科学楼西翼凸檐（已复核）": (6, 132),
    "安装 · 两架训练小球门（简化外框）": (12, 528),
}


def add_v186_exteriors(scene):
    if scene.get("v186_west_eave_and_frames"):
        raise ValueError("V186 的凸檐和训练门已安装。")
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("原位部件合集不全。")
        dst.collections = list(GROUPS)
    for col in dst.collections:
        if col is None or col.name not in GROUPS:
            raise ValueError("未找到验收过的外饰合集。")
        wanted, tris = GROUPS[col.name]
        if len(col.all_objects) != wanted or not all(o.type == "MESH" for o in col.all_objects):
            raise ValueError("原位外饰物件不全。")
        if sum(len(o.data.polygons) for o in col.all_objects) != tris:
            raise ValueError("原位外饰的三角面不全。")
    for col in dst.collections:
        scene.collection.children.link(col)
    scene["v186_west_eave_and_frames"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V186安装脚本 -- 新V186.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v185 = run_path(str(V185))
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
    add_v186_exteriors(scene)
    scene["campus_visual_release"] = 186
    base["write_new_copy"](target)
    print("已生成 V186 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
