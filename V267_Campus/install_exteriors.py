"""Add independently source-checked exterior parts to the unmodified source archive."""
from pathlib import Path
from runpy import run_path
import sys

import bpy

HERE = Path(__file__).resolve().parent
V246 = HERE.parent / "V246_Campus" / "install_exteriors.py"
V247 = HERE.parent / "V247_Campus" / "install_exteriors.py"
V248 = HERE.parent / "V248_Campus" / "install_exteriors.py"
V249 = HERE.parent / "V249_Campus" / "install_exteriors.py"
V250 = HERE.parent / "V250_Campus" / "install_exteriors.py"
V251 = HERE.parent / "V251_Campus" / "install_exteriors.py"
V252 = HERE.parent / "V252_Campus" / "install_exteriors.py"
V253 = HERE.parent / "V253_Campus" / "install_exteriors.py"
V254 = HERE.parent / "V254_Campus" / "install_exteriors.py"
V255 = HERE.parent / "V255_Campus" / "install_exteriors.py"
V256 = HERE.parent / "V256_Campus" / "install_exteriors.py"
V259 = HERE.parent / "V259_Campus" / "install_exteriors.py"
V260 = HERE.parent / "V260_Campus" / "install_exteriors.py"
V261 = HERE.parent / "V261_Campus" / "install_exteriors.py"
V262 = HERE.parent / "V262_Campus" / "install_exteriors.py"
V263 = HERE.parent / "V263_Campus" / "install_exteriors.py"
V264 = HERE.parent / "V264_Campus" / "install_exteriors.py"
V265 = HERE.parent / "V265_Campus" / "install_exteriors.py"
V266 = HERE.parent / "V266_Campus" / "install_exteriors.py"
V258 = HERE.parent / "V258_Campus" / "install_exteriors.py"
V257 = HERE.parent / "V257_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"


def add_v267_confirmed_exteriors(scene):
    patches = (
        ('v267_north_teaching_second_floor_exterior_native.py', 'v267_north_teaching_second_floor_exterior'),
    )
    done = []
    try:
        for file, tag in patches:
            lib = run_path(str(PARTS / file))
            if not lib["add_" + tag](scene, PARTS):
                raise ValueError("新版外饰原位不符或已有修改：" + tag)
            done.append((lib, tag))
    except BaseException:
        all_ok = True
        for lib, tag in reversed(done):
            try:
                all_ok = lib["restore_" + tag](scene, PARTS) and all_ok
            except Exception:
                all_ok = False
        if not all_ok:
            raise RuntimeError("新版外饰未完整撤回。")
        raise
    return True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V267安装脚本 -- 新V267.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v246 = run_path(str(V246))
    v245 = run_path(str(v246["V245"]))
    v244 = run_path(str(v245["V244"]))
    v243 = run_path(str(v244["V243"]))
    v242 = run_path(str(v243["V242"]))
    v241 = run_path(str(v242["V241"]))
    v240 = run_path(str(v241["V240"]))
    v239 = run_path(str(v240["V239"]))
    v238 = run_path(str(v239["V238"]))
    v237 = run_path(str(v238["V237"]))
    v236 = run_path(str(v237["V236"]))
    v235 = run_path(str(v236["V235"]))
    v234 = run_path(str(v235["V234"]))
    v233 = run_path(str(v234["V233"]))
    v232 = run_path(str(v233["V232"]))
    v231 = run_path(str(v232["V231"]))
    v230 = run_path(str(v231["V230"]))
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
    v231["add_v231_confirmed_exteriors"](scene)
    v232["add_v232_confirmed_exteriors"](scene)
    v233["add_v233_confirmed_exteriors"](scene)
    v234["add_v234_confirmed_exteriors"](scene)
    v235["add_v235_confirmed_exteriors"](scene)
    v236["add_v236_confirmed_exteriors"](scene)
    v237["add_v237_confirmed_exteriors"](scene)
    v238["add_v238_confirmed_exteriors"](scene)
    v239["add_v239_confirmed_exteriors"](scene)
    v240["add_v240_confirmed_exteriors"](scene)
    v241["add_v241_confirmed_exteriors"](scene)
    v242["add_v242_confirmed_exteriors"](scene)
    v243["add_v243_confirmed_exteriors"](scene)
    v244["add_v244_confirmed_exteriors"](scene)
    v245["add_v245_confirmed_exteriors"](scene)
    paint = run_path(str(v246["PARTS"] / "v246_west_first_training_outline_native.py"))
    paint["add_v246_west_first_training_outline"](scene, v246["PARTS"])
    v247 = run_path(str(V247))
    v247["add_v247_confirmed_exteriors"](scene)
    v248 = run_path(str(V248))
    v248["add_v248_confirmed_exteriors"](scene)
    v249 = run_path(str(V249))
    v249["add_v249_confirmed_exteriors"](scene)
    v250 = run_path(str(V250))
    v250["add_v250_confirmed_exteriors"](scene)
    v251 = run_path(str(V251))
    v251["add_v251_confirmed_exteriors"](scene)
    v252 = run_path(str(V252))
    v252["add_v252_confirmed_exteriors"](scene)
    v253 = run_path(str(V253))
    v253["add_v253_confirmed_exteriors"](scene)
    v254 = run_path(str(V254))
    v254["add_v254_confirmed_exteriors"](scene)
    v255 = run_path(str(V255))
    v255["add_v255_confirmed_exteriors"](scene)
    v256 = run_path(str(V256))
    v256["add_v256_confirmed_exteriors"](scene)
    v257 = run_path(str(V257))
    v257["add_v257_confirmed_exteriors"](scene)
    v258 = run_path(str(V258))
    v258["add_v258_confirmed_exteriors"](scene)
    v259 = run_path(str(V259))
    v259["add_v259_confirmed_exteriors"](scene)
    v260 = run_path(str(V260))
    v260["add_v260_confirmed_exteriors"](scene)
    v261 = run_path(str(V261))
    v261["add_v261_confirmed_exteriors"](scene)
    v262 = run_path(str(V262))
    v262["add_v262_confirmed_exteriors"](scene)
    v263 = run_path(str(V263))
    v263["add_v263_confirmed_exteriors"](scene)
    v264 = run_path(str(V264))
    v264["add_v264_confirmed_exteriors"](scene)
    v265 = run_path(str(V265))
    v265["add_v265_confirmed_exteriors"](scene)
    v266 = run_path(str(V266))
    v266["add_v266_confirmed_exteriors"](scene)
    add_v267_confirmed_exteriors(scene)
    scene["campus_visual_release"] = 267
    base["write_new_copy"](target)
    print("已生成 V267 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
