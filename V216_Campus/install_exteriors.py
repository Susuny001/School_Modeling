"""Install the V216 west curtain canopy lip and the football-turf finish."""
from pathlib import Path
from runpy import run_path
import base64
import bpy
import hashlib
import json
import struct
import sys
import zlib

HERE = Path(__file__).resolve().parent
V215 = HERE.parent / "V215_Campus" / "install_exteriors.py"
PARTS = HERE / "外景构件"
LIP = "V216 · 科学楼西蓝幕上沿浅色前唇"
LIP_FILE = PARTS / "科学楼西蓝幕上沿浅色前唇_原位.blend"
TURF_FILE = PARTS / "主足球场二十六条草带饰面_原位.blend"
COLLECTION = "安装 · V216 科学楼西蓝幕上沿浅色前唇"
STATE = "v216_science_west_lip_and_main_turf"
MAT = {"field": "V216 · 主足球场草带 · 原底场", "field2": "V216 · 主足球场草带 · 原叠色层"}
PLAN = json.loads(zlib.decompress(base64.b64decode("eNrNlltro0cMhv+Lr00YaUbSTG7DUnpTSvdyCR9z0OwanKT40LIs+e99v6Q0ptluy0IhxthYnoMe6ZX0fdnsd78ux0PfXH/ZvO87v+++tP3Zl9/9eFp+88Np1+t+CVcm65Ljp7q53lRTGUV9chvSCmWvlaknCaPnYN3c1XvtYbrobDzVOlsII6sE5brZbu7q6bi5/rB5f/Pju59u3pHy8nTvx4N/Xur+fLe7353vlnmod7653W7q6XRYN3z4EK5iDDFF48jFiAqlLWwlEuMdghYJMcOUYsxWhFPSEk10S1fhdrWH55cUDUmTwBRubx+33+bnC/4ehnriqFYFp2mMsQtbFIAmz210nAtHSGrnOYZaaDMMbKExa51vlP/nT5+PK+3N+XCqu/tlIaYSZqVL8hyoGM+WBV/CbQpSnkpsotl6lm7c4GCXUH20SDJIZpmw4P/8FXIJz+TLx309HrHge0ISJJWnl63uqZmCiuOzLWkUybCvcfqTPoopW7ZvBmX7f0b7l4eHebN/OJ4PvizTcjcE9yXSYrO4lWEz0hi5DkmzB4nUc2InUXXxMgM2VWnGdVVXj9xdOpSpF5E+4KZXAeNECEFkgo5xrK1YAUwSsVmY4HJWfjIGzlmUU2DiQhb/BQ1sp/Nhrig/HB7O9+M9flXUVVjDZcuiRUdiuPgXbLJQxJmQnZp8JhkNaz0i7MNRRzidukJ7WCipMTUelZpWd8mWLmU1d74fr2kRNA3Qg0Y4q2nNGBG8CYA1AaCBCwtTQNVSAXpavdH0bdjt5uh7XEJhS7Ql3hKigz2yZvgr9HlZYk8965gv9MQSOlxrXdPIcxadWSHR4KUV73O41zGxQFnAb+i1yUZogzKqLrW/0/MrfOg3QqcEqQqzrWklySDJMVESSaDaPlVRyoENrZqyrEX0n+B5G/8BtyyLDZdJdqnsWlGUwrOQy4i9NrhSRpfZvKpTqGKsUvPaT3u0tYtolaoZyyXYW8XFMcguS5291BdcKy236mQ2GO0xR8xOaBEqhrIdZUAJA0LMq8/cSorkobvlWQJXovl2cWlZ0PsFFXMxITxngoRL7oVDlqipe2s+ZojMpaKBhMI1OHcgukaIfsiA7pvr5MJvFxfjKOqoNqJfZDelQCFlixQNk9+8q2F0JTfoAD2twkk0VRVMQq3ILA2N03ugyqmlt4sbgesYCMMvxNxCcYz5EPCZGHcjcYWhWI7T5iBwmkvC808voyqeE6UJ96nc6oQe3gTu4+MfoQndbg==")))


def digest(o):
    h = hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack("<3f", *(o.matrix_world @ v.co)))
    for p in o.data.polygons:
        q = (*p.vertices, p.material_index)
        h.update(struct.pack(f"<{len(q)}I", *q))
    return h.hexdigest()


def check_old(scene, n, spec):
    o = scene.objects.get(n)
    if o is None or o.type != "MESH" or o.hide_viewport or o.hide_render:
        raise ValueError(f"缺原有可见构件：{n}")
    if digest(o) != spec["sha"] or len(o.data.materials) != len(spec["mats"]):
        raise ValueError(f"原位构件网格不符：{n}")
    for m, k, (c, r, z) in zip(o.data.materials, spec["mats"], spec["attrs"], strict=True):
        base, dot, suffix = m.name.rpartition(".")
        label = base if dot and suffix.isdecimal() else m.name
        if label != k or tuple(m.diffuse_color) != tuple(c) or m.roughness != r or m.metallic != z:
            raise ValueError(f"原位构件材质不符：{n}")
    return o


def add_v216_science_lip_and_turf(scene):
    if scene.get(STATE) or LIP in bpy.data.objects or COLLECTION in bpy.data.collections:
        raise ValueError("本场景已包含 V216 外景。")
    if not scene.get("v215_dining_se_lintel_and_garden_road"):
        raise ValueError("请先加载 V215 校园外景。")
    bpy.context.view_layer.update()
    for name, spec in PLAN["lip_src"].items():
        check_old(scene, name, spec)
    targets = []
    for name, spec in PLAN["turf"].items():
        turf = check_old(scene, name, spec)
        typ, = spec["mats"]
        ids = spec["sel"]
        if not ids or any(i < 0 or i >= len(turf.data.polygons) for i in ids):
            raise ValueError(f"原球场顶面范围不符：{name}")
        targets.append((turf, typ, ids))
    if len(targets) != 7 or sum(len(ids) for _, _, ids in targets) != 18 or any(n in bpy.data.materials for n in MAT.values()):
        raise ValueError("草面色带安装范围不完整。")
    with bpy.data.libraries.load(str(LIP_FILE), link=False) as (a, b):
        if LIP not in a.objects:
            raise ValueError("科学楼西蓝幕上沿前唇缺失。")
        b.objects = [LIP]
    lip, = b.objects
    if lip is None or lip.type != "MESH" or len(lip.data.vertices) != 18 or len(lip.data.polygons) != 32:
        raise ValueError("科学楼西蓝幕上沿前唇网格不完整。")
    with bpy.data.libraries.load(str(TURF_FILE), link=False) as (a, b):
        if not set(MAT.values()) <= set(a.materials):
            raise ValueError("草面饰材缺失。")
        b.materials = list(MAT.values())
    variants = {m.name: m for m in b.materials if m is not None}
    if set(variants) != set(MAT.values()) or any(not m.use_nodes for m in variants.values()):
        raise ValueError("草面饰材追加失败。")
    for obj, typ, faces in targets:
        if obj.data.users > 1:
            obj.data = obj.data.copy()
        obj.data.materials.append(variants[MAT[typ]])
        for i in faces:
            obj.data.polygons[i].material_index = 1
    c = bpy.data.collections.new(COLLECTION)
    scene.collection.children.link(c)
    c.objects.link(lip)
    scene[STATE] = True


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or not bpy.data.filepath:
        raise SystemExit("用法：blender -b 原V180.blend --python-exit-code 1 -P V216安装脚本 -- 新V216.blend")
    src, target = Path(bpy.data.filepath).resolve(), Path(args[0]).resolve()
    if src == target or target.exists() or not target.parent.is_dir() or target.suffix.lower() != ".blend":
        raise ValueError("请选择现有目录中不存在的 Blender 输出文件。")
    v215 = run_path(str(V215))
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
    add_v216_science_lip_and_turf(scene)
    scene["campus_visual_release"] = 216
    base["write_new_copy"](target)
    print("已生成 V216 全校副本：", target, flush=True)


if __name__ == "__main__":
    main()
