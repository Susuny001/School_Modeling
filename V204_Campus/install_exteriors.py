"""Fit S2 and the two filmed arc-roof bays to the existing scene."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V203 = HERE.parent / "V203_Campus" / "install_exteriors.py"
ASSETS = {
    "安装 · S2 教学楼北屋沿内折": ("S2教学楼北屋沿内折_原位.blend", 5, 68),
    "安装 · 西弧屋面前两跨折肩": ("西侧弧顶前两跨折肩_原位.blend", 3, 4584),
}
ANCHORS = {
    'S2_F04_East_Roof_NorthRim': ('WEST_S2__offwhite', 12, (-0.475441, -53.464226, 13.72), (-0.298441, -50.738224, 14.145)),
    'S2_F04_East_Roof_MembraneWest': ('WEST_S2__roof', 12, (-0.298441, -53.464226, 13.72), (8.243127, -50.918224, 13.82)),
    'S2_F04_East_Roof_GalleryNorth': ('WEST_S2__red2', 12, (-0.511441, -53.464226, 13.67), (-0.475441, -50.738224, 14.01)),
    'S2_F04_East_Roof_GalleryFace0': ('WEST_S2__red2', 12, (-0.511441, -50.738224, 13.67), (1.068829, -50.702225, 14.01)),
    'S2_F04_East_Roof_EndRim': ('WEST_S2__offwhite', 12, (-0.298441, -50.918224, 13.72), (8.243127, -50.738224, 14.145)),
    'S2_F04_East_Roof_Gallery': ('WEST_S2__offwhite', 12, (-0.475441, -53.464226, 13.48), (8.420127, -50.738224, 13.72)),
    'S2_F04_East_Roof_CrownBacking': ('WEST_S2__brick3', 32, (1.085829, -50.738224, 13.55), (7.754127, -45.076, 15.35)),
    'StructurePlate__0b1ecdca': ('TEACHING_SKETCH135_ROOF__offwhite', 1300, (-32.97258, -97.800003, 13.49), (60.279999, -88.75, 13.72)),
    'RoofSkin__45a7893a': ('TEACHING_SKETCH135_ROOF__roof', 1300, (-32.97258, -97.800003, 13.72), (60.279999, -88.75, 13.795)),
    'OuterParapet__19b4ecd5': ('TEACHING_SKETCH135_ROOF__offwhite', 2212, (-32.97258, -97.800003, 13.795), (60.279999, -88.75, 14.245)),
}
OLD_EXTERIORS = (
    'S2_F04_East_Roof_NorthRim',
    'S2_F04_East_Roof_MembraneWest',
    'S2_F04_East_Roof_GalleryNorth',
    'S2_F04_East_Roof_GalleryFace0',
    'S2_F04_East_Roof_EndRim',
    'StructurePlate__0b1ecdca',
    'RoofSkin__45a7893a',
    'OuterParapet__19b4ecd5',
)
REUSE = {"WEST_S2__offwhite", "WEST_S2__roof", "WEST_S2__red2", "TEACHING_SKETCH135_ROOF__offwhite", "TEACHING_SKETCH135_ROOF__roof"}


def require_piece(scene, name, material, count, lower, upper):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("当前外壳原基准未找到：" + name)
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles) != count or [m.name for m in o.data.materials] != [material]:
        raise ValueError("当前外壳面数或材质不匹配：" + name)
    pts = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for fn, corner in ((min, lower), (max, upper)):
        if any(abs(fn(t[k] for t in pts) - corner[k]) > 8e-5 for k in range(3)):
            raise ValueError("当前外壳原位坐标不匹配：" + name)
    return o


def add_v204_teaching_roofs(scene):
    if scene.get("v204_teaching_roofs"):
        raise ValueError("V204 现有屋面外壳已安装。")
    if not scene.get("v203_roof_profiles"):
        raise ValueError("请先应用 V203 的整校装配。")
    bpy.context.view_layer.update()
    original = {name: require_piece(scene, name, *spec) for name, spec in ANCHORS.items()}
    colors = {name: bpy.data.materials.get(name) for name in REUSE}
    if None in colors.values():
        raise ValueError("缺少对应的原屋面或原外饰材质。")
    packs = []
    for group, (file, count, size) in ASSETS.items():
        with bpy.data.libraries.load(str(HERE / "外景构件" / file), link=False) as (a, d):
            if group not in a.collections:
                raise ValueError("未找到原位屋盖外壳：" + group)
            d.collections = [group]
        c, = d.collections
        if c is None or c.name != group or len(c.all_objects) != count:
            raise ValueError("屋盖构件数不符：" + group)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != size:
            raise ValueError("屋盖三角数不符：" + group)
        for o in c.all_objects:
            for i, mat in enumerate(o.data.materials):
                name = mat.name.removeprefix("V204 · ")
                if name not in colors:
                    raise ValueError("屋盖外饰材质不符：" + o.name)
                o.data.materials[i] = colors[name]
        packs.append(c)
    for c in packs:
        scene.collection.children.link(c)
    for name in OLD_EXTERIORS:
        o = original[name]
        o.hide_viewport = o.hide_render = True
    scene["v204_teaching_roofs"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V204安装脚本 -- 新V204.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v203 = run_path(str(V203))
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
    add_v204_teaching_roofs(scene)
    scene["campus_visual_release"] = 204
    base["write_new_copy"](target)
    print("已生成 V204 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
