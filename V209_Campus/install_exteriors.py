"""Append the supported low chemistry roof and finish two existing west pavement triangles."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V208 = HERE.parent / "V208_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
GROUP = "安装 · 化学实验楼直翼白屏内低屋盖"
ROAD_FILE = "西南横路深浅拼铺材质_原位.blend"
ROAD_MAT = "V209 · 西南横路深浅拼铺"
ROOF_MAT = "V209 · 化学楼低盖深灰"
ROAD = ("GroundSurface_000261__d4e1b515", "path_light", 12,
        (-105.148972, .476484, .09), (-40.166096, 5.476484, .175))
LOWER = ("LowerBearing__a5c985ce", "offwhite", 12,
         (97.893509, -23.217543, .22), (106.148941, -22.897543, 3.405668))
COPING = ("BottomCoping__7abebdf8", "offwhite", 12,
          (97.863510, -23.317543, 3.345668), (106.178955, -22.917543, 3.465668))
RETURN = ("化学实验楼_北返墙墙身", "V188返墙 · white", 12,
          (100.888000, -27.312901, 3.466000), (101.127998, -23.218100, 4.778000))
BASE_COLORS = {
    "path_light": (.46207699179649353, .31854677200317383, .23074005544185638, 1.0),
    "V188返墙 · white": (.7835378050804138, .7758222222328186, .68668532371521, 1.0),
    "offwhite": (.6514056324958801, .6583748459815979, .5906188488006592, 1.0),
}
ROOF_OBJECTS = {
    "化学实验楼 · 白屏内低屋盖": (12, [ROOF_MAT, "V209 · offwhite"]),
    "化学实验楼 · 低盖接原高返短板": (20, ["V209 · white"]),
}


def source_color(slot, label):
    if slot is None:
        return False
    base, dot, suffix = slot.name.rpartition(".")
    name = base if dot and suffix.isdecimal() else slot.name
    return name == label and tuple(slot.diffuse_color) == BASE_COLORS[label]


def piece(scene, spec):
    n, material, triangles, lo, hi = spec
    ob = scene.objects.get(n)
    if ob is None or ob.type != "MESH" or ob.hide_viewport or ob.hide_render:
        raise ValueError("缺少未遮挡的原位面：" + n)
    ob.data.calc_loop_triangles()
    if (len(ob.data.loop_triangles) != triangles or len(ob.data.materials) != 1
            or not source_color(ob.data.materials[0], material)):
        raise ValueError("原网格或饰面不匹配：" + n)
    p = [tuple(ob.matrix_world @ v.co) for v in ob.data.vertices]
    for f, b in ((min, lo), (max, hi)):
        if any(abs(f(q[k] for q in p)-b[k]) > 8e-5 for k in range(3)):
            raise ValueError("原位坐标不匹配：" + n)
    return ob, p


def add_v209_roof_and_surface_finish(scene):
    if scene.get("v209_chem_roof_and_road"):
        raise ValueError("V209 的低屋盖和横路饰面已安装。")
    if not scene.get("v208_admin_roof"):
        raise ValueError("请先应用 V208 整校装配。")
    bpy.context.view_layer.update()
    road, coords = piece(scene, ROAD)
    cope, _ = piece(scene, COPING)
    piece(scene, LOWER)
    old_return, _ = piece(scene, RETURN)
    tops = {p.index for p in road.data.polygons if all(abs(coords[v][2]-.175)<1e-5 for v in p.vertices)}
    if sum(p.polygon_index in tops for p in road.data.loop_triangles) != 2:
        raise ValueError("横路必须恰有两块原位上表面三角。")
    orig = road.data.materials[0]
    old = {"white": old_return.data.materials[0], "offwhite": cope.data.materials[0]}
    if None in old.values() or {ROAD_MAT, ROOF_MAT}.intersection(bpy.data.materials.keys()):
        raise ValueError("原墙材质或新饰面载入状态不符。")

    with bpy.data.libraries.load(str(PARTS / "化学实验楼直翼白屏内低屋盖_原位.blend"), link=False) as (a, d):
        if GROUP not in a.collections:
            raise ValueError("缺少局部屋盖快照。")
        d.collections = [GROUP]
    c, = d.collections
    if c is None or {o.name for o in c.all_objects} != ROOF_OBJECTS.keys():
        raise ValueError("低屋盖快照内的部件不符。")
    for o in c.all_objects:
        f, mats = ROOF_OBJECTS[o.name]
        if o.type != "MESH" or len(o.data.polygons) != f or [m.name for m in o.data.materials] != mats:
            raise ValueError("低屋盖网格或饰面不符。")
        for i, m in enumerate(o.data.materials):
            if m.name == ROOF_MAT:
                b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
                if b.inputs["Alpha"].default_value != 1 or b.inputs["Transmission Weight"].default_value != 0:
                    raise ValueError("低屋盖不是不透明实体。")
            else:
                n = m.name.removeprefix("V209 · ")
                if n not in old or tuple(m.diffuse_color) != tuple(old[n].diffuse_color):
                    raise ValueError("短接或檐边原墙色不一致。")
                o.data.materials[i] = old[n]

    with bpy.data.libraries.load(str(PARTS / ROAD_FILE), link=False) as (a, d):
        if ROAD_MAT not in a.materials:
            raise ValueError("缺少原路颜色用的拼铺材质。")
        d.materials = [ROAD_MAT]
    mat, = d.materials
    if (mat is None or mat.name != ROAD_MAT or not mat.use_nodes
            or mat.roughness != orig.roughness or tuple(mat.diffuse_color) != tuple(orig.diffuse_color)):
        raise ValueError("原路材质底色及粗糙度不符。")
    textures = [x for x in mat.node_tree.nodes if x.type == "TEX_IMAGE"]
    outputs = [x for x in mat.node_tree.nodes if x.type == "OUTPUT_MATERIAL"]
    if (len(textures) != 1 or textures[0].image is None or not textures[0].image.packed_file
            or textures[0].extension != "CLIP"
            or len(outputs) != 1 or any(i.is_linked for i in outputs[0].inputs if i.name in ("Displacement", "Volume"))):
        raise ValueError("路面只允许原位、无置换的内嵌饰面。")

    scene.collection.children.link(c)
    if road.data.users > 1:
        road.data = road.data.copy()
    road.data.materials.append(mat)
    for i in tops:
        road.data.polygons[i].material_index = 1
    scene["v209_chem_roof_and_road"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V209安装脚本 -- 新V209.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v208 = run_path(str(V208))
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
    add_v209_roof_and_surface_finish(scene)
    scene["campus_visual_release"] = 209
    base["write_new_copy"](target)
    print("已生成 V209 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
