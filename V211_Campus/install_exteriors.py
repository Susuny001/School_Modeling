"""Fit the independently observed S3 high rim and thin the existing north-stand banner."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V210 = HERE.parent / "V210_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
GROUPS = {
    "安装 · S3 教学楼东端屋沿内折": ("S3教学楼东端屋沿内折_原位.blend", 5, 68, "S3 东端 · "),
    "安装 · 北看台原跨薄红幅": ("北看台原跨薄红幅_原位.blend", 1, 12, "北看台 · "),
}
ANCHORS = {'S3_F04_East_Roof_NorthRim': ('WEST_S3__offwhite',
                               12,
                               (30.101606, -53.212715, 13.72),
                               (30.278606, -50.486713, 14.145)),
 'S3_F04_East_Roof_MembraneWest': ('WEST_S3__roof',
                                   12,
                                   (30.278606, -53.212715, 13.72),
                                   (37.749752, -50.666714, 13.82)),
 'S3_F04_East_Roof_GalleryNorth': ('WEST_S3__red2',
                                   12,
                                   (30.065607, -53.212715, 13.67),
                                   (30.101606, -50.486713, 14.01)),
 'S3_F04_East_Roof_GalleryFace0': ('WEST_S3__red2',
                                   12,
                                   (30.065607, -50.486713, 13.67),
                                   (31.420017, -50.450714, 14.01)),
 'S3_F04_East_Roof_EndRim': ('WEST_S3__offwhite',
                             12,
                             (30.278606, -50.666714, 13.72),
                             (37.749752, -50.486713, 14.145)),
 'StructurePart_000047__7d1819e8': ('red', 12, (-4.5, 326.025024, 6.24), (34.5, 326.375, 6.86)),
 'S3_F04_East_Roof_Gallery': ('WEST_S3__offwhite',
                              12,
                              (30.101606, -53.212715, 13.48),
                              (37.92675, -50.486713, 13.72)),
 'S3_F04_East_Roof_CrownBacking': ('WEST_S3__brick3',
                                   32,
                                   (31.437017, -50.486713, 13.55),
                                   (37.26075, -44.806, 15.35)),
 # V184 paints this sole pre-existing back eave white; it must stay white.
 'S3_F04_East_Roof_CrownBack': ('WEST_S3__offwhite',
                                12,
                                (31.437017, -50.503716, 14.145),
                                (37.26075, -50.486713, 15.35)),
 'S3_F04_East_Roof_SouthRim': ('WEST_S3__offwhite',
                               12,
                               (37.749752, -53.212715, 13.72),
                               (37.92675, -50.486713, 14.145))}
HIDE = ('S3_F04_East_Roof_NorthRim',
 'S3_F04_East_Roof_MembraneWest',
 'S3_F04_East_Roof_GalleryNorth',
 'S3_F04_East_Roof_GalleryFace0',
 'S3_F04_East_Roof_EndRim',
 'StructurePart_000047__7d1819e8')
REUSE = {"WEST_S3__offwhite","WEST_S3__roof","WEST_S3__red2","red"}


def original(scene,name,spec):
    mat,n,lo,hi=spec
    o=scene.objects.get(name)
    if o is None or o.type!="MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("原外观件未准备好："+name)
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles)!=n or [m.name for m in o.data.materials]!=[mat]:
        raise ValueError("原面数或材质不匹配："+name)
    xyz=[tuple(o.matrix_world@v.co) for v in o.data.vertices]
    for f,c in ((min,lo),(max,hi)):
        if any(abs(f(p[k] for p in xyz)-c[k])>8e-5 for k in range(3)):
            raise ValueError("原部件位置不匹配："+name)
    return o


def add_v211_s3_rim_and_thin_banner(scene):
    if scene.get("v211_s3_rim_and_banner"):
        raise ValueError("V211 屋沿及薄幅已装配。")
    if not scene.get("v210_science_annex_and_garden_lamp"):
        raise ValueError("请先应用 V210 整校装配。")
    bpy.context.view_layer.update()
    exists={n:original(scene,n,q) for n,q in ANCHORS.items()}
    colors={n:bpy.data.materials.get(n) for n in REUSE}
    if None in colors.values():
        raise ValueError("原墙面、屋面、红饰或幅面颜色不全。")
    ready=[]
    for group,(file,n,faces,prefix) in GROUPS.items():
        with bpy.data.libraries.load(str(PARTS/file),link=False) as (a,d):
            if group not in a.collections:
                raise ValueError("缺少局部可编辑件："+group)
            d.collections=[group]
        c,=d.collections
        if c is None or c.name!=group or len(c.all_objects)!=n:
            raise ValueError("新外观件数量不符："+group)
        if (any(o.type!="MESH" or not o.name.startswith(prefix) for o in c.all_objects)
                or sum(len(o.data.polygons) for o in c.all_objects)!=faces):
            raise ValueError("新外观件网格或范围不符："+group)
        for o in c.all_objects:
            for i,m in enumerate(o.data.materials):
                label=m.name.removeprefix("V211 · ")
                if label not in colors or tuple(m.diffuse_color)!=tuple(colors[label].diffuse_color):
                    raise ValueError("新外观必须延用对应原饰面："+o.name)
                o.data.materials[i]=colors[label]
        ready.append(c)
    for c in ready:
        scene.collection.children.link(c)
    for name in HIDE:
        exists[name].hide_viewport=exists[name].hide_render=True
    scene["v211_s3_rim_and_banner"]=True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V211安装脚本 -- 新V211.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v210 = run_path(str(V210))
    v209 = run_path(str(v210["V209"]))
    v208 = run_path(str(v209["V208"]))
    v207 = run_path(str(v208["V207"]))
    v206 = run_path(str(v207["V206"]))
    v205 = run_path(str(v206["V205"]))
    v204 = run_path(str(v205["V204"]))
    v203 = run_path(str(v204["V203"]))
    v202 = run_path(str(v203["V202"]))
    v201 = run_path(str(v202["V201"]))
    v200 = run_path(str(v201["V200"]))
    v199 = run_path(str(v200["V199"]))
    v198 = run_path(str(v199["V198"]))
    v197 = run_path(str(v198["V197"]))
    v196 = run_path(str(v197["V196"]))
    v195 = run_path(str(v196["V195"]))
    v194 = run_path(str(v195["V194"]))
    v193 = run_path(str(v194["V193"]))
    v192 = run_path(str(v193["V192"]))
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
    v193["add_v193_science_drum_and_eave"](scene)
    v194["add_v194_east_court_paint_and_short_eave"](scene)
    v195["add_v195_rear_science_window_details"](scene)
    v196["add_v196_dorm_rect_roofs"](scene)
    v197["add_v197_stones_and_outer_roof"](scene)
    v198["add_v198_exterior_grilles_and_north_coping"](scene)
    v199["add_v199_science_upper_windows"](scene)
    v200["add_v200_landscape_ornaments"](scene)
    v201["add_v201_roof_exteriors"](scene)
    v202["add_v202_surface_edges"](scene)
    v203["add_v203_roof_profiles"](scene)
    v204["add_v204_teaching_roofs"](scene)
    v205["add_v205_local_exteriors"](scene)
    v206["add_v206_science_roof"](scene)
    v207["add_v207_exterior_finishes"](scene)
    v208["add_v208_admin_roof"](scene)
    v209["add_v209_roof_and_surface_finish"](scene)
    v210["add_v210_science_annex_and_garden_lamp"](scene)
    add_v211_s3_rim_and_thin_banner(scene)
    scene["campus_visual_release"] = 211
    base["write_new_copy"](target)
    print("已生成 V211 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
