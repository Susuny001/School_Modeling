"""Apply the V217 pavilion ridge tips, outer dining lintel and garden stone."""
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
V216 = HERE.parent / "V216_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
PAVILION_FILE = PARTS / "六角亭双檐十二处卷梢_原位.blend"
HALL_FILE = PARTS / "食堂西南塔罩外侧白梁_原位.blend"
GARDEN_FILE = PARTS / "北组西球台草间独立矮石段_原位.blend"
HALL = "V217 · 食堂西南塔罩外侧白梁"
STONE = "V217 · 北组西球台草间独立矮石段"
STATE = "v217_double_hex_curls_dining_sw_lintel_garden_stone"
COLLECTIONS = ("安装 · V217 六角亭双檐十二处卷梢", "安装 · V217 食堂西南罩外梁", "安装 · V217 草间独立石饰段")
PLAN = json.loads(zlib.decompress(base64.b64decode("eNrtmU1vHEUQhv8K2vNm1fXZ1blxggMHJCQutmX1JyABtuwYDij/nXdsJbGlRBA7EDvySr3ezNbMdFU9U1Xv5q/dxS/jp3m5e/nX7vhKZ6rHV9aVj6+8lvTV8VVKLeNPXiOOr6IMfBOU6leJtlMuf67nc/dy12W60YrafVSlEXmV1ZicxLIJV8vcVFMhCsUXsThRz7PxWNbCd/vdq4v6++U6u/ht9/LoKB08Ryo5VIklNMk+HaSQFrycwiRx3o6l/YucD2bZi2iQqgmd7I9evN/6PRfFBYIORY08m5IlKTh/O36zcvB2lcKSkyezvR1I4Ii5Ry6c2e6Ypz0d0snJfncxfzv7A6E5IsIxIizGEizFMizHyliBVfbEsGPYMewYdgw7hh3DjmHHsGPYCewEdgI7gZ3ATmAnsBPYCew2J3avfjlHan5kyu/yCDfHmzzqrONNzrds41vJGZ+j8pbf/e46F+Aiz9G294qzsk6/YWC3Oc6iZskiSeBjpi0GphqIeE4Jsc/Zt2MIcDgnLlngjbhdB2oLMKftxeGUmIttxicnr/cfiSPfxtGKF+tSvUVtUfowab00spglOFfPPGwuZmzT65ZGBQGCnXBlGetBOAZiUoBitpCUcnw0joiJgzZchS0H8b/jkQoVM2D5hfLIT4tHuc1jidIAQM9Z6qy4cR02LEvL1HpMaZY0JckSLmuNKtRqxUmJsmV8fBCP5eC4um1+JiSY/ycev/T6KE+LR73N40DrnaNO9N5UjWim1nPlgbsb4kSjiA9Ky0ejDhAoSllVZ7QufQx+CI/AafMlh0WEZyrP7fpT4KhPC0e7jWNEnboVqM6cnDFLojXzCKBmRn1OU8ceVcpw9O40B7WUZ0reqmjxz1se5YCcu7CXpIzB47ldbzza0+LRb/PYMuqgk5nIagnRKqgbS0i7M+eeSnQMkMg4tI0hr5mGtoo9rw6ELD7v+Hg/Hr/0+uiPgsd2L3VdHEMiO7BMAYet44ZFUbWwqY6SNbv16brSikxaZ2Zp0lra6mUq0x7Eox8cfRqKCa6Cqvhv27UcGPGmklzMA2Dx0+exPV553e4lr4nW0AVtjU7coWfGohWWmublbpVjTs4NX2glHm6tiGLiXHX25u7rgb/2RMIBQwwKiq/cQ86gSBNK602BzM9APiJ93e6lrykNNGhro/XZAAWks1IMyWUUhmYhiGma5OjjI1gNmDZeXCemR+reH6hnEAv0T4siZpqfgfw0QMrTAvKOwM6TlFHrsO9ILfVsZUpDE12jQGeHNYrZh+fB2kPHtq3BlVr2umKOBwFJB4yunDSjZ2thfu7Yn4RHfVo83lHYFSz02gydW2LhwsiuG2VdliC6axVsNWHOiyot1GsHiA270LZGXfnzFkg5bNpEVJBG19BnIB+RxG73ktjaUKPUuzibsjbtA2GOyHlQjRxQ0o1n6nXw5MYK6Y1/AZTupSbhzztCPgPZHqHGBpGXV+fnZxevrv87+/uzy1cv5FBOXzDeTiGUwZr0OxQqQtF6YGzkqb5a1dnQqEtrPGoUlE0yAoM00ixo0ysH9ZWrWYXaSW/9/fbr775DlE9P/6y//nrtZC6I/PZmBZXWef/+Q5j80vbrOuFqsqXixkNNNy8rntT13SP31qlrnyCw6lzjzpNlNWnQookT3XlFTwywVVSlYAzOuM2cYzkrFFvC0wUgPa+50qjQ9/+/T99cnF39Pn64uli1z9MtsSanp8wY6fMqt31LfQYeumIyKKTjDni+Wu3Ltr7SOlMAGbWB/KxmXIfjcE66FJ1M3k2UP13Uy8trn5J4QC1oZKei255KtshbOxQ8sMWv94lHXUqk7RcyT6HlH3yCU+dIFDA8+iCGH8zlyeu/AZYo9fk=")))


def shape(o, world=False):
    h = hashlib.sha256()
    for v in o.data.vertices:
        p = o.matrix_world @ v.co if world else v.co
        h.update(struct.pack("<3f", *p))
    for f in o.data.polygons:
        q = (*f.vertices, f.material_index)
        h.update(struct.pack(f"<{len(q)}I", *q))
    return h.hexdigest()


def guard_old(scene, name, rule):
    o = scene.objects.get(name)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError(f"缺可见原位构件：{name}")
    world = "transform" not in rule
    if shape(o, world=world) != rule["shape"]:
        raise ValueError(f"原位网格不符：{name}")
    if not world and any(abs(x-y)>2.7e-5 for a,b in zip(o.matrix_world,rule["transform"],strict=True)
                         for x,y in zip(a,b,strict=True)):
        raise ValueError(f"原位摆放不符：{name}")
    if len(o.data.materials) != len(rule["m"]):
        raise ValueError(f"原位材质槽不符：{name}")
    for slot, (n, c, r, z) in zip(o.data.materials,rule["m"],strict=True):
        stem,dot,suffix=slot.name.rpartition(".")
        label=stem if dot and suffix.isdecimal() else slot.name
        if label!=n or tuple(slot.diffuse_color)!=tuple(c) or slot.roughness!=r or slot.metallic!=z:
            raise ValueError(f"原位材质不符：{name}")
    return o


def load_only(path,names):
    with bpy.data.libraries.load(str(path),link=False) as (a,b):
        if not set(names)<=set(a.objects):
            raise ValueError(f"缺本轮安装件：{path.name}")
        b.objects=list(names)
    o={obj.name:obj for obj in b.objects if obj is not None}
    if set(o)!=set(names) or any(v.type!="MESH" for v in o.values()):
        raise ValueError(f"安装件不可用：{path.name}")
    return o


def retained_ridge(old, name, skip):
    d=old.data
    if len(d.vertices)!=228 or len(d.polygons)!=140 or len(skip)!=30:
        raise ValueError(f"原檐梢面数不符：{old.name}")
    retain=[list(f.vertices) for f in d.polygons if f.index not in skip]
    if len(retain)!=110 or {i for p in retain for i in p}!=set(range(180)):
        raise ValueError(f"原脊身保留范围不符：{old.name}")
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata([v.co for v in list(d.vertices)[:180]],[],retain)
    mesh.update()
    for m in d.materials:
        mesh.materials.append(m)
    for a,b in zip(mesh.polygons,(f for f in d.polygons if f.index not in skip),strict=True):
        a.material_index=b.material_index
        a.use_smooth=b.use_smooth
    obj=bpy.data.objects.new(name,mesh)
    obj.matrix_world=old.matrix_world.copy()
    return obj


def add_v217_double_hex_curls_hall_and_stone(scene):
    if scene.get(STATE) or HALL in bpy.data.objects or STONE in bpy.data.objects or any(
            tag in bpy.data.collections for tag in COLLECTIONS):
        raise ValueError("本场景已包含 V217 外景。")
    if not (scene.get("v216_science_west_lip_and_main_turf") and scene.get("v213_hex_pavilion_finial_upper_tiles")):
        raise ValueError("请先安装 V216 校园外景。")
    bpy.context.view_layer.update()
    held={name:guard_old(scene,name,p) for name,p in PLAN["ridges"].items()}
    for name,p in PLAN["supports"].items():
        guard_old(scene,name,p)
    if len(held)!=12 or len(PLAN["supports"])!=3:
        raise ValueError("原支撑与檐脊范围不完整。")
    tips=load_only(PAVILION_FILE,[p["tip"] for p in PLAN["ridges"].values()])
    beam=load_only(HALL_FILE,[HALL])[HALL]
    stone=load_only(GARDEN_FILE,[STONE])[STONE]
    if (len(beam.data.vertices)!=8 or len(beam.data.polygons)!=12
        or len(stone.data.vertices)!=42 or len(stone.data.polygons)!=80 or len(stone.data.materials)!=2
        or any(len(o.data.polygons)!=992 for o in tips.values())):
        raise ValueError("V217 局部构件三角范围不符。")
    next_ridges={}
    for name,p in PLAN["ridges"].items():
        existing=held[name]
        n=f"V217 · 原脊身保留 · {name}"
        next_ridges[name]=retained_ridge(existing,n,set(p["remove"]))
        tips[p["tip"]].data.materials[0]=existing.data.materials[0]
    beam.data.materials[0]=scene.objects[PLAN["posts"][0]].data.materials[0]
    cs=[bpy.data.collections.new(n) for n in COLLECTIONS]
    for c in cs:
        scene.collection.children.link(c)
    for name in held:
        cs[0].objects.link(tips[PLAN["ridges"][name]["tip"]])
        cs[0].objects.link(next_ridges[name])
        held[name].hide_viewport=True
        held[name].hide_render=True
    cs[1].objects.link(beam)
    cs[2].objects.link(stone)
    scene[STATE]=True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V217安装脚本 -- 新V217.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v216 = run_path(str(V216))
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
    add_v217_double_hex_curls_hall_and_stone(scene)
    scene["campus_visual_release"] = 217
    base["write_new_copy"](target)
    print("已生成 V217 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
