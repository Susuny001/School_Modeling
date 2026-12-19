"""Append the independently fitted opaque dome annex and one exterior garden lamp."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V209 = HERE.parent / "V209_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
GROUPS = {
    "安装 · 科学楼穹顶旁附房外壳与平顶": (
        "科学楼穹顶旁附房外壳与平顶_原位.blend", 3, 44, "科学楼 · 穹顶旁"),
    "安装 · 西南北组球台枝形庭院灯": (
        "西南北组球台枝形庭院灯_原位.blend", 16, 4024, "西南枝形灯 · "),
}
SOURCE = {
    "ContinuousWaterproofRoof__3208996f": (
        "roof",116,(60.4,-99.975464,17.535112),(76.8,37.459999,17.755112)),
    "GroundSurface_000001__b59cbc13": (
        "ground",49219,(-360.,-300.,-1.251177),(348.,430.,.24229)),
    "GroundSurface_000264__17a8def7": (
        "path_light",12,(-102.833763,43.49533,.09),(-5.99692,48.49533,.175)),
    "GroundSurface_000265__4d6b3614": (
        "curb",380,(-102.9338,43.39540,.065),(-5.8970,48.59540,.185)),
}
NEW_COLORS = {
    "V210 · 球罩旁附房暖炭灰顶",
    "V210 · 枝灯哑灰绿杆",
    "V210 · 枝灯浅银端座",
    "V210 · 枝灯米黄苞罩",
}


def need(scene, name, spec):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("缺少可见原位基准：" + name)
    mat,count,lo,hi=spec
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles) != count or [m.name for m in o.data.materials] != [mat]:
        raise ValueError("原位网格或饰面不匹配：" + name)
    xyz = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for f, val in ((min,lo),(max,hi)):
        if any(abs(f(v[k] for v in xyz)-val[k]) > 9e-5 for k in range(3)):
            raise ValueError("原位范围不匹配：" + name)


def add_v210_science_annex_and_garden_lamp(scene):
    if scene.get("v210_science_annex_and_garden_lamp"):
        raise ValueError("V210 穹顶旁附房外壳及西南庭灯已安装。")
    if not scene.get("v209_chem_roof_and_road"):
        raise ValueError("请先应用 V209 的正式装配。")
    bpy.context.view_layer.update()
    for name, spec in SOURCE.items():
        need(scene,name,spec)
    colors = {n: bpy.data.materials.get(n) for n in ("white","offwhite")}
    if None in colors.values() or NEW_COLORS.intersection(bpy.data.materials.keys()):
        raise ValueError("缺少原白墙材料或已载入新材料。")
    ready = []
    for group, (file, n, triangles, object_prefix) in GROUPS.items():
        with bpy.data.libraries.load(str(PARTS / file), link=False) as (a,d):
            if group not in a.collections:
                raise ValueError("局部快照缺少：" + group)
            d.collections = [group]
        c, = d.collections
        if c is None or c.name != group or len(c.all_objects) != n:
            raise ValueError("局部快照的数量不符：" + group)
        if (any(o.type != "MESH" or not o.name.startswith(object_prefix) for o in c.all_objects)
                or sum(len(o.data.polygons) for o in c.all_objects) != triangles):
            raise ValueError("网格、三角数或范围不符：" + group)
        for o in c.all_objects:
            for i, mat in enumerate(o.data.materials):
                label = mat.name
                if label in NEW_COLORS:
                    bs = next(b for b in mat.node_tree.nodes if b.type == "BSDF_PRINCIPLED")
                    if (mat.diffuse_color[3] != 1 or bs.inputs["Alpha"].default_value != 1
                            or bs.inputs["Transmission Weight"].default_value != 0
                            or any(bs.inputs[k].is_linked for k in ("Alpha","Transmission Weight","Emission Color"))):
                        raise ValueError("新外饰必须为不透明、非发光的实体。")
                else:
                    n = label.removeprefix("V210 · ")
                    if n not in colors or tuple(mat.diffuse_color) != tuple(colors[n].diffuse_color):
                        raise ValueError("附房浅墙的色层需与旧屋墙一致。")
                    o.data.materials[i] = colors[n]
        ready.append(c)
    for c in ready:
        scene.collection.children.link(c)
    scene["v210_science_annex_and_garden_lamp"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V210安装脚本 -- 新V210.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v209 = run_path(str(V209))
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
    add_v210_science_annex_and_garden_lamp(scene)
    scene["campus_visual_release"] = 210
    base["write_new_copy"](target)
    print("已生成 V210 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
