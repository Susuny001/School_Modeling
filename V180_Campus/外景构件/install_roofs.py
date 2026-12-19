"""Blender 5: apply the exterior roof collections to a NEW copy of V180."""
from pathlib import Path
import hashlib
from runpy import run_path
import os
import shutil
import sys
import tempfile

import bpy

SOURCE_SHA = "56f2678727238601ad0aa21c11f688711c73ad56270db62fdd2afe933d9eda0a"
DOME_NAMES_SHA = "c0ec55e076a869cb0433b3f6f7dd1b7b13bef321b940b438539162c617d82f8f"
INSTALL_GROUPS = {
    "两座屋面_原位.blend": {"安装 · 科学楼外观穹顶": 1087, "安装 · 行政楼山墙饰件": 33},
    "看台S形顶棚_原位.blend": {"安装 · 看台曲面顶棚": 1455},
}
SKINS = (
    (("dome", "dome_dark"), 1891, DOME_NAMES_SHA),
    (("STADIUM_CANOPY__canopy_roof",), 1, "ae8a10e45b7d5542a862ed93374577dc820cb04ee8e23fecbdd712f0127999e5"),
    (("STADIUM_CANOPY__canopy_tube",), 1420, "75cbb57b172188d04c61ec316ec30adc662e22360c8428da6017b676a63cf183"),
)
COLLECTIONS = {name: count for groups in INSTALL_GROUPS.values() for name,count in groups.items()}
VERSION_MARK = "v180_exterior_roofs_installed"


def digest_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def add_exteriors(scene):
    if scene.get(VERSION_MARK) or any(bpy.data.collections.get(n) for n in COLLECTIONS):
        raise ValueError("屋面已安装；未重复叠加。")
    old = []
    for materials, count, fingerprint in SKINS:
        mats = {bpy.data.materials.get(n) for n in materials}
        if None in mats:
            raise ValueError("原屋面批次缺失，停止。")
        matched = [o for o in scene.objects if o.type == 'MESH'
                   and len(o.data.materials) == 1 and o.data.materials[0] in mats]
        names = sorted(o.name.encode("utf-8") for o in matched)
        if len(matched) != count or hashlib.sha256(b"\0".join(names)).hexdigest() != fingerprint:
            raise ValueError("原屋面几何与仓库原版 V180 不符，停止。")
        old.extend(matched)
    additions = []
    for path, groups in INSTALL_GROUPS.items():
        with bpy.data.libraries.load(str(Path(__file__).resolve().with_name(path)), link=False) as (src, dest):
            if not all(n in src.collections for n in groups):
                raise ValueError("缺少原位屋面集合。")
            dest.collections = list(groups)
        for col in dest.collections:
            if col is None or sum(o.type == 'MESH' for o in col.all_objects) != groups.get(col.name):
                raise ValueError("新屋面不完整；未写入文件。")
            additions.append(col)
    for col in additions:
        scene.collection.children.link(col)
    for obj in old:
        # Only the superseded exterior skin is hidden. It remains editable in the copy.
        obj.hide_viewport = True
        obj.hide_render = True
    dormant_coat = bpy.data.materials.get("V177_dorm_gray_coat")
    if dormant_coat is not None:
        path = Path(__file__).resolve().parents[2] / "Scripts/python/panel_finish.py"
        run_path(str(path))["add_panel_finish"](dormant_coat)
    scene[VERSION_MARK] = True


def write_new_copy(target):
    if target.suffix.lower() != ".blend" or target.exists() or not target.parent.is_dir():
        raise ValueError("请指定现有目录中尚不存在的 .blend 文件；不会覆盖任何文件。")
    fd, name = tempfile.mkstemp(prefix=".roof-", suffix=".blend", dir=target.parent)
    os.close(fd)
    stage = Path(name)
    prefs = bpy.context.preferences.filepaths
    saved_policy = prefs.save_version
    try:
        prefs.save_version = 0
        ok = bpy.ops.wm.save_as_mainfile(filepath=str(stage), copy=True, compress=True,
                                        check_existing=False, relative_remap=True)
        if 'FINISHED' not in ok or stage.stat().st_size < 500000:
            raise RuntimeError("Blender 未能保存完整副本。")
        # Same target directory preserves relative asset paths. Exclusive create
        # also refuses a target created by another process during the save.
        with target.open("xb") as out:
            try:
                with stage.open("rb") as src:
                    shutil.copyfileobj(src, out, 1024 * 1024)
            except BaseException:
                out.close()
                target.unlink(missing_ok=True)
                raise
    finally:
        prefs.save_version = saved_policy
        stage.unlink(missing_ok=True)


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P install_roofs.py -- 新副本.blend")
    source, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if target.exists() or source == target:
        raise ValueError("目标必须是新文件；不会覆盖原件或既有结果。")
    if digest_file(source) != SOURCE_SHA:
        raise ValueError("仅支持仓库原版 V180；为保护已有编辑，已停止。")
    add_exteriors(bpy.context.scene)
    write_new_copy(target)
    print("已保存带新屋面的可编辑全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
