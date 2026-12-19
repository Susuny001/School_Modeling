"""Install the missing north gable slope and the supported inner coping return."""
from pathlib import Path
from runpy import run_path
import sys
import bpy

HERE = Path(__file__).resolve().parent
V207 = HERE.parent / "V207_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
ASSETS = {
    "安装 · 行政楼山墙灰蓝北坡": ("行政楼山墙灰蓝北坡_原位.blend", 14, 2896),
    "安装 · 行政楼背弧南段内返短台": ("行政楼背弧南段内返短台_原位.blend", 1, 1284),
}
SOURCE_ROOF = ('Roof_000001__864df941', 'roof_V176native', 476, (-40.553154, -28.456848, 18.92), (-25.367289, 30.247147, 19.191999))
NORTH_SHORT_COVER = {
    '原位红坡顶 · 右': ('屋面 · 暗红金属板', 12, (-27.747284, 0.89515, 18.875), (-24.702286, 9.09515, 22.799999)),
    '原位坡向立缝 · 右01': ('屋面 · 暗红立缝', 12, (-25.044422, 0.884123, 18.966454), (-24.997421, 9.106176, 22.853546)),
    '原位坡向立缝 · 右02': ('屋面 · 暗红立缝', 12, (-25.308058, 0.884123, 18.966454), (-25.261057, 9.106176, 22.853546)),
    '原位坡向立缝 · 右03': ('屋面 · 暗红立缝', 12, (-25.571695, 0.884123, 18.966454), (-25.524694, 9.106176, 22.853546)),
    '原位坡向立缝 · 右04': ('屋面 · 暗红立缝', 12, (-25.835331, 0.884123, 18.966454), (-25.78833, 9.106176, 22.853546)),
    '原位坡向立缝 · 右05': ('屋面 · 暗红立缝', 12, (-26.098969, 0.884123, 18.966454), (-26.051968, 9.106176, 22.853546)),
    '原位坡向立缝 · 右06': ('屋面 · 暗红立缝', 12, (-26.362604, 0.884123, 18.966454), (-26.315603, 9.106176, 22.853546)),
    '原位坡向立缝 · 右07': ('屋面 · 暗红立缝', 12, (-26.62624, 0.884123, 18.966454), (-26.579239, 9.106176, 22.853546)),
    '原位坡向立缝 · 右08': ('屋面 · 暗红立缝', 12, (-26.889877, 0.884123, 18.966454), (-26.842876, 9.106176, 22.853546)),
    '原位坡向立缝 · 右09': ('屋面 · 暗红立缝', 12, (-27.153513, 0.884123, 18.966454), (-27.106512, 9.106176, 22.853546)),
    '原位坡向立缝 · 右10': ('屋面 · 暗红立缝', 12, (-27.41715, 0.884123, 18.966454), (-27.37015, 9.106176, 22.853546)),
}
REUSE = {"ADMIN_CONFIRMED__admin_light_V176native", "V176_paint_gray_V176native"}
OPAQUE = {"V208 · 北坡浅灰蓝实板", "V208 · 北坡分格暗铝"}


def require_piece(scene, name, mat, n, lo, hi):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError("缺少原位屋盖基准：" + name)
    o.data.calc_loop_triangles()
    if len(o.data.loop_triangles) != n or [m.name for m in o.data.materials] != [mat]:
        raise ValueError("原位屋盖网格或饰面不符：" + name)
    p = [tuple(o.matrix_world @ v.co) for v in o.data.vertices]
    for f, corner in ((min, lo), (max, hi)):
        if any(abs(f(x[k] for x in p) - corner[k]) > 8e-5 for k in range(3)):
            raise ValueError("原位屋盖坐标不符：" + name)
    return o


def add_v208_admin_roof(scene):
    if scene.get("v208_admin_roof"):
        raise ValueError("V208 的两处行政楼屋面件已安装。")
    if not scene.get("v207_facade_and_plinth"):
        raise ValueError("请先应用 V207 整校装配。")
    bpy.context.view_layer.update()
    require_piece(scene, *SOURCE_ROOF)
    old_cover = [require_piece(scene, name, *spec) for name, spec in NORTH_SHORT_COVER.items()]
    old_gable = bpy.data.collections.get("安装 · 行政楼山墙饰件")
    if old_gable is None or sum(o.type == "MESH" for o in old_gable.all_objects) != 33:
        raise ValueError("原 33 件山墙饰件合集不完整。")
    if not all(o.name in old_gable.all_objects for o in old_cover):
        raise ValueError("北短盖不属于预期的原山墙饰件。")
    colors = {n: bpy.data.materials.get(n) for n in REUSE}
    if None in colors.values() or OPAQUE.intersection(bpy.data.materials.keys()):
        raise ValueError("原灰漆或新北坡材质载入状态不符。")
    ready = []
    for group, (file, n, f) in ASSETS.items():
        with bpy.data.libraries.load(str(PARTS / file), link=False) as (a, d):
            if group not in a.collections:
                raise ValueError("缺少原位件合集：" + group)
            d.collections = [group]
        c, = d.collections
        if c is None or c.name != group or len(c.all_objects) != n:
            raise ValueError("原位件数量不足：" + group)
        if any(o.type != "MESH" for o in c.all_objects) or sum(len(o.data.polygons) for o in c.all_objects) != f:
            raise ValueError("原位件三角数不符：" + group)
        for o in c.all_objects:
            for i, mat in enumerate(o.data.materials):
                if mat.name in OPAQUE:
                    bs = next(a for a in mat.node_tree.nodes if a.type == "BSDF_PRINCIPLED")
                    if (mat.diffuse_color[3] != 1 or bs.inputs["Alpha"].default_value != 1
                            or bs.inputs["Transmission Weight"].default_value != 0):
                        raise ValueError("北坡应为实面。")
                    continue
                n = mat.name.removeprefix("V208 · ")
                if n not in colors or any(abs(x-y)>1.e-6 for x,y in zip(mat.diffuse_color,colors[n].diffuse_color,strict=True)):
                    raise ValueError("原屋沿灰漆颜色不一致。")
                o.data.materials[i] = colors[n]
        ready.append(c)
    for c in ready:
        scene.collection.children.link(c)
    for o in old_cover:
        o.hide_viewport = o.hide_render = True
    scene["v208_admin_roof"] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V208安装脚本 -- 新V208.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v207 = run_path(str(V207))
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
    add_v208_admin_roof(scene)
    scene["campus_visual_release"] = 208
    base["write_new_copy"](target)
    print("已生成 V208 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
