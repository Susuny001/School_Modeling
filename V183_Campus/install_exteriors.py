"""Append verified V183 exterior collections to a new Blender copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V182 = HERE.parent / "V182_Campus" / "install_exteriors.py"
WOODLAND = HERE / "外景构件" / "北侧林地缓坡_原位.blend"
F2 = HERE.parent / "V182_Campus" / "外景构件" / "实拍校正单件" / "F2宿舍弧檐端柱_原位.blend"
GROUPS = {
    WOODLAND: ("安装 · 教学楼北侧林地缓坡", 6358),
    F2: ("安装 · F2 宿舍弧檐端柱", 12),
}


def add_v183_exteriors(scene):
    if scene.get("v183_north_relief_f2"):
        raise ValueError("V183 外景构件已安装。")
    gray = bpy.data.materials.get("V177_dorm_gray_coat")
    if gray is None:
        raise ValueError("原宿舍灰色饰面缺失。")
    prepared = []
    for source, (name, triangle_count) in GROUPS.items():
        with bpy.data.libraries.load(str(source), link=False) as (available, target):
            if name not in available.collections:
                raise ValueError("原位构件合集缺失。")
            target.collections = [name]
        collection, = target.collections
        if collection is None or len(collection.all_objects) != 1:
            raise ValueError("合集须只含本次安装的单独物件。")
        obj, = collection.all_objects
        if obj.type != "MESH" or obj.data is None:
            raise ValueError("外景构件网格缺失。")
        obj.data.calc_loop_triangles()
        if len(obj.data.loop_triangles) != triangle_count:
            raise ValueError("外景构件几何与验收结果不符。")
        if source == F2:
            if len(obj.data.materials) != 1:
                raise ValueError("F2 方柱饰面缺失。")
            obj.data.materials[0] = gray
        prepared.append(collection)
    for collection in prepared:
        scene.collection.children.link(collection)
    scene["v183_north_relief_f2"] = True


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(argv) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V183安装脚本 -- 新V183.blend")
    source, output = Path(bpy.data.filepath).resolve(), Path(argv[0]).resolve()
    if output == source or output.exists() or output.suffix.lower() != ".blend" or not output.parent.is_dir():
        raise ValueError("目标须为现有目录中的新 .blend 文件。")
    v182 = run_path(str(V182))
    v181 = run_path(str(v182["V181"]))
    base = v181["base_helpers"]()
    if base["digest_file"](source) != base["SOURCE_SHA"]:
        raise ValueError("请以原版 V180 为底；已编辑场景可手动追加安装合集。")
    scene = bpy.context.scene
    base["add_exteriors"](scene)
    v181["add_foodhall_exteriors"](scene)
    v182["add_garden_exteriors"](scene)
    add_v183_exteriors(scene)
    scene["campus_visual_release"] = 183
    base["write_new_copy"](output)
    print("已生成 V183 全校副本：", output, flush=True)


if __name__ == "__main__":
    main()
