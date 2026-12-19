"""Build a fresh V181 native campus copy from the exact V180 source and exterior overlays."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE=Path(__file__).resolve().parent
ROOF_WORK=HERE/"外景构件"/"食堂屋面_原位.blend"
BASE_TOOL=HERE.parent/"V180_Campus"/"外景构件"/"install_roofs.py"
GROUPS={"安装 · 食堂红坡顶立缝":137,"安装 · 食堂外张玻璃顶":384}
OBSOLETE={'HALL130__frame': ('Diagonal0_0__1e0feb31', 'Diagonal0_0__6c686735', 'Diagonal0_0__72f87143', 'Diagonal0_0__9cd93347', 'Diagonal0_1__4c3dcc3b', 'Diagonal0_1__83e114a2', 'Diagonal0_1__8c76e738', 'Diagonal0_1__a98e8ff1', 'Diagonal1_0__3f811565', 'Diagonal1_0__5858b720', 'Diagonal1_0__81528880', 'Diagonal1_0__d2155d87', 'Diagonal1_1__29eb5bf7', 'Diagonal1_1__2a511a7d', 'Diagonal1_1__5d5e08d4', 'Diagonal1_1__d0d11979', 'Diagonal2_0__3afba1cb', 'Diagonal2_0__3c6dbbaa', 'Diagonal2_0__91b98db0', 'Diagonal2_0__abfed31a', 'Diagonal2_1__1e77a3fa', 'Diagonal2_1__6c2c1d76', 'Diagonal2_1__ad8ff3e4', 'Diagonal2_1__e066d6f4', 'Diagonal3_0__7fcf6819', 'Diagonal3_0__8a1087f5', 'Diagonal3_0__eb49d56e', 'Diagonal3_0__ef4ce91e', 'Diagonal3_1__2d787ebd', 'Diagonal3_1__81d1b89c', 'Diagonal3_1__b0ae585e', 'Diagonal3_1__bfd2206e', 'FrameU0__0c84c155', 'FrameU0__4ba2cebb', 'FrameU0__9c83aba8', 'FrameU0__f1f3a060', 'FrameU1__1111f772', 'FrameU1__2e59fa5a', 'FrameU1__beaaa595', 'FrameU1__e2149fbf', 'FrameU2__0bc2b1cb', 'FrameU2__4ba431e6', 'FrameU2__62372f2f', 'FrameU2__c8fec642', 'FrameU3__0f607c6a', 'FrameU3__5077d2e0', 'FrameU3__6d238f32', 'FrameU3__d267d3ec', 'FrameU4__2f06230a', 'FrameU4__5b447e39', 'FrameU4__c641be32', 'FrameU4__d4f96564', 'FrameV0__3f3ff29e', 'FrameV0__42de10d5', 'FrameV0__94442df6', 'FrameV0__f567e4e7', 'FrameV1__249c4673', 'FrameV1__3870831b', 'FrameV1__4af87fe3', 'FrameV1__9f231d8d', 'FrameV2__99e54dbd', 'FrameV2__9c3eb86f', 'FrameV2__df332b4a', 'FrameV2__f2b32a13'), 'HALL130__clear_glass': ('SinglePlaneGlass__17581c1c', 'SinglePlaneGlass__6efa42dc', 'SinglePlaneGlass__99d07b57', 'SinglePlaneGlass__c325a210')}


def base_helpers():
    return run_path(str(BASE_TOOL))


def add_foodhall_exteriors(scene):
    if scene.get("v181_foodhall_finish"):
        raise ValueError("V181 食堂外饰已安装。")
    old=[]
    for material,names in OBSOLETE.items():
        for label in names:
            o=scene.objects.get(label)
            if o is None or o.type!="MESH" or len(o.data.materials)!=1 or o.data.materials[0].name!=material:
                raise ValueError("旧屋面罩顶的源物件不匹配，原件不变。")
            old.append(o)
    with bpy.data.libraries.load(str(ROOF_WORK),link=False) as (src,dst):
        if not all(n in src.collections for n in GROUPS):
            raise ValueError("V181 原位食堂集合缺失。")
        dst.collections=list(GROUPS)
    for col in dst.collections:
        if col is None or sum(o.type=="MESH" for o in col.all_objects)!=GROUPS.get(col.name):
            raise ValueError("V181 原位食堂集合不完整。")
    for col in dst.collections:
        scene.collection.children.link(col)
    for o in old:
        o.hide_render=True
        o.hide_viewport=True
    scene["v181_foodhall_finish"]=True


def main():
    opts=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if len(opts)!=1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P 安装脚本 -- 新V181.blend")
    source=Path(bpy.data.filepath).resolve()
    output=Path(opts[0]).resolve()
    if output==source or output.exists() or output.suffix.lower()!=".blend" or not output.parent.is_dir():
        raise ValueError("目标须为现有目录中的新 .blend 文件，不覆盖原件或已有结果。")
    base=base_helpers()
    if base["digest_file"](source)!=base["SOURCE_SHA"]:
        raise ValueError("请以仓库原版 V180 为底，已有手工修改的工程应单独追加外饰。")
    scene=bpy.context.scene
    base["add_exteriors"](scene)
    add_foodhall_exteriors(scene)
    scene["campus_visual_release"]=181
    base["write_new_copy"](output)
    print("V181 新副本：",output,flush=True)


if __name__=="__main__":
    main()
