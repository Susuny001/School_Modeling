"""Install the confirmed paired roofs in a new Blender copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V184 = HERE.parent / "V184_Campus" / "install_exteriors.py"
ROOF = HERE / "外景构件" / "联方亭错接瓦顶_原位.blend"
GROUP = "安装 · 西南联方亭原位瓦顶"
OLD = ("Roof_000003__6a6d18a6", "Roof_000004__04eb42b4")


def add_paired_roofs(scene):
    if scene.get("v185_paired_hipped_roof"):
        raise ValueError("V185 联方亭屋面已经安装。")
    remain = []
    for name in OLD:
        obj = scene.objects.get(name)
        if obj is None or obj.type != "MESH" or len(obj.data.materials) != 1 or obj.data.materials[0].name != "red2":
            raise ValueError("原联方亭屋面不匹配。")
        obj.data.calc_loop_triangles()
        if len(obj.data.vertices) != 200 or len(obj.data.loop_triangles) != 396:
            raise ValueError("原联方亭屋面几何不匹配。")
        remain.append(obj)
    with bpy.data.libraries.load(str(ROOF), link=False) as (src, dst):
        if GROUP not in src.collections:
            raise ValueError("原位屋顶合集未找到。")
        dst.collections = [GROUP]
    new, = dst.collections
    if new is None or len(new.all_objects) != 41 or not all(o.type == "MESH" for o in new.all_objects):
        raise ValueError("原位屋面物件不完整。")
    if sum(len(o.data.polygons) for o in new.all_objects) != 25148:
        raise ValueError("原位屋面网格不完整。")
    scene.collection.children.link(new)
    for obj in remain:
        obj.hide_viewport = True
        obj.hide_render = True
    scene["v185_paired_hipped_roof"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V185安装脚本 -- 新V185.blend")
    source, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if target.exists() or source == target or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("目标必须是现有目录中新建的 Blender 文件。")
    v184 = run_path(str(V184))
    v183 = run_path(str(v184["V183"]))
    v182 = run_path(str(v183["V182"]))
    v181 = run_path(str(v182["V181"]))
    base = v181["base_helpers"]()
    if base["digest_file"](source) != base["SOURCE_SHA"]:
        raise ValueError("仅支持仓库原版 V180，不覆盖已编辑场景。")
    scene = bpy.context.scene
    base["add_exteriors"](scene)
    v181["add_foodhall_exteriors"](scene)
    v182["add_garden_exteriors"](scene)
    v183["add_v183_exteriors"](scene)
    v184["apply_v184_exteriors"](scene)
    add_paired_roofs(scene)
    scene["campus_visual_release"] = 185
    base["write_new_copy"](target)
    print("已生成 V185 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
