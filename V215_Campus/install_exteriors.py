"""Install the southeast dining lintel and the local garden-road corrections."""
from pathlib import Path
from runpy import run_path
import base64
import hashlib
import json
import struct
import sys
import zlib
import bpy

HERE = Path(__file__).resolve().parent
V214 = HERE.parent / "V214_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
BEAM = "V215 · 食堂东南玻璃罩屋坪侧白梁"
BEAM_FILE = PARTS / "食堂东南玻璃罩屋坪侧白梁_原位.blend"
ROAD_FILE = PARTS / "西南北组球台旁硬路饰面与错位树_原位.blend"
COLLECTION = "安装 · V215 食堂东南玻璃罩白梁"
STATE = "v215_dining_se_lintel_and_garden_road"
PAINT = "V215 · 北组球台旁旧路暖灰"
PLAN = json.loads(zlib.decompress(base64.b64decode("eNrlkztv3DAMgP+L50tAii8xW6d2yFCg3YKDIVlSEjQvXC7oEOS/l06KNhcUbbcO9WALJGHy+yQ9Tne39/v76eRx+hiLIzr2+SjFa9Y6HD3JmmqX5/1+P51MudqoxKOw5SJkOqBmwQrUnbQalyU37OpMTbG1nHipGbAUsmGLTZvpplz36Hc2fXh3eooE8/y1XF1N2810XdZBzs7O4Ngck68vcVPRtPl1CBABszuyAZFt8Bi2EWd4ecQVWFkiBNvt0+Yn4jOhsMV40g8Im9WlDqRk0Ghk7JbQa0PhMjQBLpZ1UeY6rBTr0LJQgiDPTa1J/aeEgbjf9f68nZ9jMUdJjD/PCRiq93GA6kvRIS1QtAMwdyjJWuleNNp3iT3rrs0YXUpVYhmpC1gZaYys/Bp1bTvvdw83X6aXGearXga9gQY3yUYrCyi5Ps8tmOK8iBpHIwZaY0kTY0opatiTS/4t+Ob53+KCmEhzxFndI4WUmVAhq6kj8FpNLqxRFt9MMY3+8dT8MKk0z31JDVvJByareA290YuglZQpN1FG1ty710G+uLegTpVBeo3rAuatLx6ZWlr9P0yGyt1taau597vbh5v26WE3yvLdLc8zWsmtDztwO6wP6lgZdYzhbi2EDmxQG6SMOITjYEpczcrL0oxAclQAiocb76/d3pX9xXx1eX6xf6MzOCDAHG3VRLKqI8zBZ5YACI3yGkuxcUEn0TOySvkvLuTtXTRJG9o+fQNarWKs")))


def mesh_digest(o):
    h = hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack("<3f", *(o.matrix_world @ v.co)))
    for p in o.data.polygons:
        row = (*p.vertices, p.material_index)
        h.update(struct.pack(f"<{len(row)}I", *row))
    return h.hexdigest()


def previous(scene, name, t):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError(f"缺现有可见构件：{name}")
    mats = o.data.materials
    if len(mats) != len(t["names"]) or mesh_digest(o) != t["digest"]:
        raise ValueError(f"现有原位网格不符：{name}")
    for m, n, (c, r, z) in zip(mats, t["names"], t["mats"], strict=True):
        h, dot, suffix = m.name.rpartition(".")
        label = h if dot and suffix.isdecimal() else m.name
        if label != n or tuple(m.diffuse_color) != tuple(c) or m.roughness != r or m.metallic != z:
            raise ValueError(f"原位材质不符：{name}")
    return o


def add_v215_southeast_and_road(scene):
    if scene.get(STATE) or BEAM in bpy.data.objects or COLLECTION in bpy.data.collections:
        raise ValueError("本场景已包含 V215 外景。")
    if not scene.get("v214_dining_lintel_and_outer_paving"):
        raise ValueError("请先加载 V214 校园外景。")
    bpy.context.view_layer.update()
    supporting = [previous(scene, n, d) for n, d in PLAN["posts"].items()]
    trees = [previous(scene, n, d) for n, d in PLAN["trees"].items()]
    name, d = next(iter(PLAN["road"].items()))
    paving = previous(scene, name, d)
    faces = PLAN["top"]
    if len(supporting) != 2 or len(trees) != 2 or len(faces) != 2 or PAINT in bpy.data.materials:
        raise ValueError("检查东南白梁和庭园路面构件版本。")
    with bpy.data.libraries.load(str(BEAM_FILE), link=False) as (a, b):
        if BEAM not in a.objects:
            raise ValueError("食堂东南罩外梁缺失。")
        b.objects = [BEAM]
    (beam,) = b.objects
    if beam is None or beam.type != "MESH" or len(beam.data.vertices) != 8 or len(beam.data.polygons) != 12:
        raise ValueError("食堂东南罩外梁网格不完整。")
    with bpy.data.libraries.load(str(ROAD_FILE), link=False) as (a, b):
        if PAINT not in a.materials:
            raise ValueError("硬路饰材缺失。")
        b.materials = [PAINT]
    (coat,) = b.materials
    if coat is None or coat.name != PAINT:
        raise ValueError("硬路饰材追加失败。")
    if paving.data.users > 1:
        paving.data = paving.data.copy()
    paving.data.materials.append(coat)
    for i in faces:
        paving.data.polygons[i].material_index = 1
    for o in trees:
        o.hide_viewport = True
        o.hide_render = True
    beam.data.materials[0] = supporting[0].data.materials[0]
    c = bpy.data.collections.new(COLLECTION)
    scene.collection.children.link(c)
    c.objects.link(beam)
    scene[STATE] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V215安装脚本 -- 新V215.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v214 = run_path(str(V214))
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
    add_v215_southeast_and_road(scene)
    scene["campus_visual_release"] = 215
    base["write_new_copy"](target)
    print("已生成 V215 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
