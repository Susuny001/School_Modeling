"""V182 original-position exterior collections, installed into a new native copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V181 = HERE.parent / "V181_Campus" / "install_exteriors.py"
GARDEN = HERE / "外景构件" / "西南园林艺件_原位.blend"
GROUPS = {
    "安装 · 西南双檐六角亭": 55,
    "安装 · 园林单卷心拼石": 28,
    "安装 · 园林三瓣旋纹拼石": 264,
}
PAVILION = {'StructurePart_000035__c6f4c30a': 'red2', 'Wall_000070__4fef0975': 'red2', 'Wall_000071__32743025': 'red2', 'Wall_000072__ace5cc41': 'red2', 'Wall_000073__fb15fe69': 'red2', 'Wall_000074__a8fc1646': 'red2', 'Wall_000075__8f614fe1': 'red2', 'Wall_000076__abc800ae': 'red', 'Wall_000077__accad525': 'red', 'Wall_000078__e057e2e1': 'red', 'Wall_000079__27a7f7b7': 'red', 'Wall_000080__8b71bff2': 'red', 'Wall_000081__2bcccc1f': 'red'}


def add_garden_exteriors(scene):
    if scene.get("v182_garden_finish"):
        raise ValueError("V182 园林艺件已安装。")
    old = []
    for label, material in PAVILION.items():
        o = scene.objects.get(label)
        if o is None or o.type != "MESH" or len(o.data.materials) != 1 or o.data.materials[0].name != material:
            raise ValueError("原亭外饰和源文件不符，原件不变。")
        old.append(o)
    with bpy.data.libraries.load(str(GARDEN), link=False) as (src, dst):
        if not set(GROUPS).issubset(src.collections):
            raise ValueError("V182 园林合集缺失。")
        dst.collections = list(GROUPS)
    for col in dst.collections:
        if col is None or sum(o.type == "MESH" for o in col.all_objects) != GROUPS.get(col.name):
            raise ValueError("V182 园林合集不完整。")
    for col in dst.collections:
        scene.collection.children.link(col)
    for o in old:
        o.hide_render = True
        o.hide_viewport = True
    scene["v182_garden_finish"] = True


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(argv) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V182安装脚本 -- 新V182.blend")
    source, output = Path(bpy.data.filepath).resolve(), Path(argv[0]).resolve()
    if output == source or output.exists() or output.suffix.lower() != ".blend" or not output.parent.is_dir():
        raise ValueError("目标须为现有目录中的新 .blend 文件。")
    v181 = run_path(str(V181))
    base = v181["base_helpers"]()
    if base["digest_file"](source) != base["SOURCE_SHA"]:
        raise ValueError("请以原版 V180 为底；已编辑场景可手动追加安装集合。")
    scene = bpy.context.scene
    base["add_exteriors"](scene)
    v181["add_foodhall_exteriors"](scene)
    add_garden_exteriors(scene)
    scene["campus_visual_release"] = 182
    base["write_new_copy"](output)
    print("已生成 V182 全校副本：", output, flush=True)


if __name__ == "__main__":
    main()
