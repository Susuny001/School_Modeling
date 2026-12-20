"""Install the archived square stone center and the mixed-surface east infield."""
from pathlib import Path
from runpy import run_path
import sys

import bpy

HERE = Path(__file__).resolve().parent
V230 = HERE.parent / "V230_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"


def add_v231_confirmed_exteriors(scene):
    flag = run_path(str(PARTS / "v231_center_stone_native.py"))
    east = run_path(str(PARTS / "v231_east_infield_native.py"))
    flag["add_v231_center_flag_square_stone"](scene, PARTS)
    try:
        east["add_v231_east_infield_red"](scene, PARTS)
    except BaseException:
        flag["restore_v231_center_flag_square_stone"](scene)
        raise


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V231安装脚本 -- 新V231.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v230 = run_path(str(V230))
    v229 = run_path(str(v230["V229"]))
    v228 = run_path(str(v229["V228"]))
    v227 = run_path(str(v228["V227"]))
    v226 = run_path(str(v227["V226"]))
    v225 = run_path(str(v226["V225"]))
    v224 = run_path(str(v225["V224"]))
    v223 = run_path(str(v224["V223"]))
    v222 = run_path(str(v223["V222"]))
    v221 = run_path(str(v222["V221"]))
    v220 = run_path(str(v221["V220"]))
    v219 = run_path(str(v220["V219"]))
    v218 = run_path(str(v219["V218"]))
    v217 = run_path(str(v218["V217"]))
    v216 = run_path(str(v217["V216"]))
    v215 = run_path(str(v216["V215"]))
    v214 = run_path(str(v215["V214"]))
    v213 = run_path(str(v214["V213"]))
    v212 = run_path(str(v213["V212"]))
    v211 = run_path(str(v212["V211"]))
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
    v212["add_v212_inner_plaza_and_north_annex"](scene)
    v213["add_v213_hex_roof"](scene)
    v214["add_v214_dining_and_outer_paving"](scene)
    v215["add_v215_southeast_and_road"](scene)
    v216["add_v216_science_lip_and_turf"](scene)
    v217["add_v217_double_hex_curls_hall_and_stone"](scene)
    v218["add_v218_confirmed_exteriors"](scene)
    v219["add_v219_confirmed_exteriors"](scene)
    v220["add_v220_confirmed_exteriors"](scene)
    v221["add_v221_confirmed_exteriors"](scene)
    v222["add_v222_confirmed_exteriors"](scene)
    v223["add_v223_confirmed_exteriors"](scene)
    v224["add_v224_confirmed_exteriors"](scene)
    v225["add_v225_confirmed_exteriors"](scene)
    v226["add_v226_confirmed_exteriors"](scene)
    v227["add_v227_confirmed_exteriors"](scene)
    v228["add_v228_confirmed_exteriors"](scene)
    v229["add_v229_confirmed_exteriors"](scene)
    v230["add_v230_confirmed_exteriors"](scene)
    add_v231_confirmed_exteriors(scene)
    scene["campus_visual_release"] = 231
    base["write_new_copy"](target)
    print("已生成 V231 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
