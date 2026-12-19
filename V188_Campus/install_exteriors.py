"""Apply the V188 exterior finishes and high return to a new original-scene copy."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V187 = HERE.parent / "V187_Campus" / "install_exteriors.py"
ASSET = HERE / "外景构件" / "园林饰面与实验楼返墙_原位.blend"
GROUP = "安装 · 化学实验楼高位白返墙"
PAD_MATERIAL = "V188 · 暖灰混凝土"
SURFACES = {
    "GroundSurface_000168__671565f4": ("plaza_light", 12, 12, PAD_MATERIAL),
    "GroundSurface_000189__42b5db7e": ("plaza_light", 12, 12, PAD_MATERIAL),
    "GroundSurface_000210__54811bdd": ("plaza_light", 12, 12, PAD_MATERIAL),
    "GroundSurface_000231__67caa97b": ("plaza_light", 12, 12, PAD_MATERIAL),
    "Tree_000185__6e17e6f2": ("tree_leaf", 112, 80, "V188 · 园林冠层 1"),
    "Tree_000206__2929f1b0": ("tree_leaf3", 112, 80, "V188 · 园林冠层 2"),
    "Tree_000199__cb255d74": ("tree_leaf", 112, 80, "V188 · 园林冠层 3"),
}


def original_slot(object_, material):
    matches = []
    for i, m in enumerate(object_.data.materials):
        if m is None:
            continue
        base, dot, suffix = m.name.rpartition(".")
        name = base if dot and suffix.isdigit() else m.name
        if name == material:
            matches.append(i)
    if len(matches) != 1:
        raise ValueError("来源材质槽与校验版本不符：" + object_.name)
    return matches[0]


def apply_v188_exteriors(scene):
    if scene.get("v188_garden_and_return"):
        raise ValueError("V188 的园林饰面和返墙已安装。")

    changes = []
    for name, (old, all_faces, finish_faces, new) in SURFACES.items():
        o = scene.objects.get(name)
        if o is None or o.type != "MESH":
            raise ValueError("缺少原位饰面：" + name)
        index = original_slot(o, old)
        o.data.calc_loop_triangles()
        t = o.data.loop_triangles
        if len(t) != all_faces or sum(q.material_index == index for q in t) != finish_faces:
            raise ValueError("原网格饰面范围已变化：" + name)
        changes.append((o, index, new))

    needed = sorted({profile[3] for profile in SURFACES.values()})
    with bpy.data.libraries.load(str(ASSET), link=False) as (src, dst):
        if GROUP not in src.collections or not set(needed).issubset(src.materials):
            raise ValueError("原位返墙或饰面材质缺失。")
        dst.collections = [GROUP]
        dst.materials = needed[:]
    group, = dst.collections
    if group is None or group.name != GROUP or len(group.all_objects) != 2:
        raise ValueError("高位返墙原位件不全。")
    if any(m is None or m.name != name for name, m in zip(needed, dst.materials, strict=True)):
        raise ValueError("饰面材质已存在或无法读入。")
    materials = dict(zip(needed, dst.materials, strict=True))

    scene.collection.children.link(group)
    for o, index, name in changes:
        if o.data.users > 1:
            o.data = o.data.copy()
        o.data.materials[index] = materials[name]
    scene["v188_garden_and_return"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V188安装脚本 -- 新V188.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v187 = run_path(str(V187))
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
    apply_v188_exteriors(scene)
    scene["campus_visual_release"] = 188
    base["write_new_copy"](target)
    print("已生成 V188 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
