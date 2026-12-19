"""Apply the source-verified V184 exterior corrections in a new Blender copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V183 = HERE.parent / "V183_Campus" / "install_exteriors.py"
EAVES = {f"S{i}_F04_East_Roof_CrownBack": f"WEST_S{i}__offwhite" for i in (1, 2, 3)}
BRACES = (
    "End1_-1_3.600__4298ac45", "End1_-1_6.100__b2f4a628",
    "End1_-1_8.600__4230c73b", "End1_-1_11.400__32a00e1d",
    "End1_1_3.600__8405ead5", "End1_1_6.100__5d62e6cf",
    "End1_1_8.600__dfd2ea87", "End1_1_11.400__1bbbd0e6",
)


def verify(scene, name, material, triangle_count):
    obj = scene.objects.get(name)
    if obj is None or obj.type != "MESH" or len(obj.data.materials) != 1 or obj.data.materials[0].name != material:
        raise ValueError(f"原构件不匹配：{name}")
    obj.data.calc_loop_triangles()
    if len(obj.data.loop_triangles) != triangle_count:
        raise ValueError(f"原构件三角面不匹配：{name}")
    return obj


def apply_v184_exteriors(scene):
    if scene.get("v184_eaves_and_glazed_end"):
        raise ValueError("V184 外饰修正已安装。")
    eaves = []
    for name, paint in EAVES.items():
        obj = verify(scene, name, "East__redtile", 12)
        material = bpy.data.materials.get(paint)
        if material is None or len(obj.data.vertices) != 8:
            raise ValueError("缺少原白饰面或原横檐。")
        eaves.append((obj, material))
    braces = [verify(scene, name, "HALL130__frame", 48) for name in BRACES]
    for obj, material in eaves:
        if obj.data.users > 1:
            obj.data = obj.data.copy()
        obj.data.materials[0] = material
    for obj in braces:
        obj.hide_render = True
        obj.hide_viewport = True
    scene["v184_eaves_and_glazed_end"] = True


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(argv) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V184安装脚本 -- 新V184.blend")
    source, output = Path(bpy.data.filepath).resolve(), Path(argv[0]).resolve()
    if output == source or output.exists() or output.suffix.lower() != ".blend" or not output.parent.is_dir():
        raise ValueError("目标须为现有目录中的新 .blend 文件。")
    v183 = run_path(str(V183))
    v182 = run_path(str(v183["V182"]))
    v181 = run_path(str(v182["V181"]))
    base = v181["base_helpers"]()
    if base["digest_file"](source) != base["SOURCE_SHA"]:
        raise ValueError("请以原版 V180 为底；其它模型应分别核对构件。")
    scene = bpy.context.scene
    base["add_exteriors"](scene)
    v181["add_foodhall_exteriors"](scene)
    v182["add_garden_exteriors"](scene)
    v183["add_v183_exteriors"](scene)
    apply_v184_exteriors(scene)
    scene["campus_visual_release"] = 184
    base["write_new_copy"](output)
    print("已生成 V184 全校副本：", output, flush=True)


if __name__ == "__main__":
    main()
