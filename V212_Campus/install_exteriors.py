"""Update only the original inner-ring top colors and one south gable face."""
from pathlib import Path
from runpy import run_path
from math import hypot
import sys
import bpy

HERE = Path(__file__).resolve().parent
V211 = HERE.parent / "V211_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
RING_FILE = "中央浅米宽环原石面饰材_原位.blend"
ANNEX_FILE = "食堂北侧红顶小屋原南山墙饰材_原位.blend"
RING_MATS = {"plaza_light": "V212 · 宽环浅米 A", "plaza": "V212 · 宽环浅米 B", "stone_warm": "V212 · 宽环浅米 C"}
GABLE_MAT = "V212 · 原南山墙浅白与红窄边"
ANNEX = ("Roof_000002__93c574f5", "red2", 6,
         (39.189877, 144.691833, 4.5), (49.189877, 165.691833, 6.7))
SOUTH_WALL = ("Wall_000091__a006f3d0", "white", 2,
              (39.689877, 145.191833, .05), (48.689877, 145.191833, 4.45))
RING = (('GroundSurface_000038__531e4292',
  'plaza_light',
  52,
  (7.0179186, 0.0274539, 0.158),
  (15.3498869, 2.9368072, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000039__6ce89bb4',
  'plaza',
  52,
  (5.960216, 2.7615309, 0.158),
  (14.1588898, 8.4789333, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000040__d0f86d8d',
  'plaza_light',
  52,
  (5.0751896, 3.9951248, 0.158),
  (12.7302189, 10.8123322, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000041__c882dd28',
  'plaza',
  52,
  (2.7615309, 5.960216, 0.158),
  (8.4789333, 14.1588898, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000042__481ab3aa',
  'plaza_light',
  52,
  (1.4218121, 6.6161966, 0.158),
  (5.819694, 15.0434446, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000043__90a86c67',
  'plaza',
  52,
  (-2.9368072, 7.0179186, 0.158),
  (-0.0274539, 15.3498869, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000044__51343d52',
  'plaza_light',
  52,
  (-5.819694, 6.6161966, 0.158),
  (-1.4218121, 15.0434446, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000045__642e2303',
  'plaza',
  52,
  (-10.8123322, 5.0751896, 0.158),
  (-3.9951248, 12.7302189, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000046__65d5c529',
  'plaza_light',
  52,
  (-12.7302189, 3.9951248, 0.158),
  (-5.0751896, 10.8123322, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000047__a7bc3d66',
  'plaza',
  52,
  (-15.0434446, 1.4218121, 0.158),
  (-6.6161966, 5.819694, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000048__5f57a12d',
  'plaza_light',
  52,
  (-15.3498869, 0.0274539, 0.158),
  (-7.0179186, 2.9368072, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000049__6d9939df',
  'plaza',
  52,
  (-15.0434446, -5.819694, 0.158),
  (-6.6161966, -1.4218121, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000050__2170abc8',
  'plaza_light',
  52,
  (-14.1588898, -8.4789333, 0.158),
  (-5.960216, -2.7615309, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000051__9ffe86e7',
  'plaza',
  52,
  (-10.8123322, -12.7302189, 0.158),
  (-3.9951248, -5.0751896, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000052__e4a89880',
  'plaza_light',
  52,
  (-8.4789333, -14.1588898, 0.158),
  (-2.7615309, -5.960216, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000053__3cbe1291',
  'plaza',
  52,
  (-2.9368072, -15.3498869, 0.158),
  (-0.0274539, -7.0179186, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000054__cb08b682',
  'plaza_light',
  52,
  (0.0274539, -15.3498869, 0.158),
  (2.9368072, -7.0179186, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000055__fc86ed9f',
  'plaza',
  52,
  (2.7615309, -14.1588898, 0.158),
  (8.4789333, -5.960216, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000056__78b266d0',
  'plaza_light',
  52,
  (3.9951248, -12.7302189, 0.158),
  (10.8123322, -5.0751896, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000057__b05377e0',
  'plaza',
  52,
  (5.960216, -8.4789333, 0.158),
  (14.1588898, -2.7615309, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('GroundSurface_000058__2a1faceb',
  'plaza_light',
  52,
  (6.6161966, -5.819694, 0.158),
  (15.0434446, -1.4218121, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000017__58a99850',
  'stone_warm',
  52,
  (6.6161966, 1.4218121, 0.158),
  (15.0434446, 5.819694, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000018__b1f20783',
  'stone_warm',
  52,
  (3.9951248, 5.0751896, 0.158),
  (10.8123322, 12.7302189, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000019__59138d76',
  'stone_warm',
  52,
  (0.0274539, 7.0179186, 0.158),
  (2.9368072, 15.3498869, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000020__ce9582a2',
  'stone_warm',
  52,
  (-8.4789333, 5.960216, 0.158),
  (-2.7615309, 14.1588898, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000021__e58ebde7',
  'stone_warm',
  52,
  (-14.1588898, 2.7615309, 0.158),
  (-5.960216, 8.4789333, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000022__a04eb57b',
  'stone_warm',
  52,
  (-15.3498869, -2.9368072, 0.158),
  (-7.0179186, -0.0274539, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000023__ae337cde',
  'stone_warm',
  52,
  (-12.7302189, -10.8123322, 0.158),
  (-5.0751896, -3.9951248, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000024__b145a194',
  'stone_warm',
  52,
  (-5.819694, -15.0434446, 0.158),
  (-1.4218121, -6.6161966, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000025__51b021e2',
  'stone_warm',
  52,
  (1.4218121, -15.0434446, 0.158),
  (5.819694, -6.6161966, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000026__7f46abf4',
  'stone_warm',
  52,
  (5.0751896, -10.8123322, 0.158),
  (12.7302189, -3.9951248, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)),
 ('Slab_000027__8924ddd0',
  'stone_warm',
  52,
  (7.0179186, -2.9368072, 0.158),
  (15.3498869, -0.0274539, 0.168),
  (12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)))
TARGET_GABLE_XYZ = ((39.1898766, 144.6918335, 4.5), (44.1898766, 144.6918335, 6.6999998), (49.1898766, 144.6918335, 4.5))


def guarded(scene, spec):
    name, material, count, lo, hi = spec
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_render or o.hide_viewport:
        raise ValueError("原表面不存在或不可见：" + name)
    o.data.calc_loop_triangles()
    native_slot = o.data.materials[0] if len(o.data.materials) == 1 else None
    verified_roof_copy = (name == ANNEX[0] and native_slot is not None
        and native_slot.name.startswith("red2.") and native_slot.name.split(".")[-1].isdecimal()
        and all(abs(a-b)<2.e-7 for a,b in zip(native_slot.diffuse_color,
            (.28314873576164246,.028426039963960648,.024157632142305374,1.0),strict=True)))
    if (len(o.data.loop_triangles) != count or native_slot is None
            or (native_slot.name != material and not verified_roof_copy)):
        raise ValueError("原网格或饰面不符：" + name)
    points = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for fn, edge in ((min,lo),(max,hi)):
        if any(abs(fn(v[k] for v in points)-edge[k]) > 8e-5 for k in range(3)):
            raise ValueError("原网格位置不符：" + name)
    return o, points


def read_materials(file, names):
    with bpy.data.libraries.load(str(PARTS / file), link=False) as (a,d):
        if not set(names).issubset(a.materials):
            raise ValueError("缺少可编辑饰材快照：" + file)
        d.materials = list(names)
    m = dict(zip(names,d.materials,strict=True))
    if any(v is None or n != v.name or not v.use_nodes for n,v in m.items()):
        raise ValueError("饰材范围或数据不符：" + file)
    for v in m.values():
        out = next(n for n in v.node_tree.nodes if n.type == "OUTPUT_MATERIAL")
        bs = next(n for n in v.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        if (any(i.is_linked for i in out.inputs if i.name in ("Volume","Displacement")) or
                bs.inputs["Alpha"].default_value != 1 or bs.inputs["Transmission Weight"].default_value != 0):
            raise ValueError("修订仅使用不透明表色，无置换或体材质：" + v.name)
    return m


def add_v212_inner_plaza_and_north_annex(scene):
    if scene.get("v212_inner_plaza_and_north_annex"):
        raise ValueError("V212 宽环及小屋饰面已安装。")
    if not scene.get("v211_s3_rim_and_banner"):
        raise ValueError("请先应用 V211 整校装配。")
    if set(RING_MATS.values()).intersection(bpy.data.materials.keys()) or GABLE_MAT in bpy.data.materials:
        raise ValueError("新局部饰材已载入，或原件来源不完整。")
    bpy.context.view_layer.update()
    changes = []
    count = {n:0 for n in RING_MATS}
    for spec in RING:
        o, q = guarded(scene,spec[:5])
        top = set(spec[5])
        # A position check prevents the shared stone slots being repainted
        # on the outer ring, skirt faces, or raised mortar joints.
        actual = {p.index for p in o.data.polygons
                  if all(abs(q[j][2]-.168)<1e-6 and 7.14992<hypot(q[j][0],q[j][1])<15.35008 for j in p.vertices)}
        if actual != top:
            raise ValueError("原宽环顶面不符：" + o.name)
        count[spec[1]] += sum(p.polygon_index in top for p in o.data.loop_triangles)
        changes.append((o,top,spec[1]))
    if len(changes)!=32 or count!={"plaza_light":132,"plaza":120,"stone_warm":132}:
        raise ValueError("浅米宽环三组片数不符。")

    roof, q = guarded(scene,ANNEX)
    wall, _ = guarded(scene,SOUTH_WALL)
    face = roof.data.polygons[4]
    actual = sorted(q[i] for i in face.vertices)
    if len(actual)!=3 or any(abs(a-b)>8e-5 for p,t in zip(actual, TARGET_GABLE_XYZ,strict=True) for a,b in zip(p,t,strict=True)):
        raise ValueError("只允许替换原南山墙的色层。")
    ring = read_materials(RING_FILE,list(RING_MATS.values()))
    gable = read_materials(ANNEX_FILE,[GABLE_MAT])[GABLE_MAT]
    if tuple(gable.diffuse_color)!=tuple(wall.data.materials[0].diffuse_color) or gable.roughness!=wall.data.materials[0].roughness:
        raise ValueError("南山墙浅色应延用原白墙。")
    for o,_,source in changes:
        if o.data.materials[0].roughness!=ring[RING_MATS[source]].roughness:
            raise ValueError("宽环应保留原石面粗糙度。")
    for o,indices,source in changes:
        if o.data.users>1:
            o.data=o.data.copy()
        o.data.materials.append(ring[RING_MATS[source]])
        for i in indices:
            o.data.polygons[i].material_index=1
    if roof.data.users>1:
        roof.data=roof.data.copy()
    roof.data.materials.append(gable)
    roof.data.polygons[4].material_index=1
    scene["v212_inner_plaza_and_north_annex"]=True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V212安装脚本 -- 新V212.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v211 = run_path(str(V211))
    v210 = run_path(str(v211["V210"]))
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
    v211["add_v211_s3_rim_and_thin_banner"](scene)
    add_v212_inner_plaza_and_north_annex(scene)
    scene["campus_visual_release"] = 212
    base["write_new_copy"](target)
    print("已生成 V212 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
