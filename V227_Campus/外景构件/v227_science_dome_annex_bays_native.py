"""Install the dome-side annex's two modeled exterior window bays."""
from hashlib import sha256
from pathlib import Path
from struct import pack

import bpy

ASSET = "科学楼球旁附房双外窗_原位.blend"
GROUP = "安装 · 科学楼球旁附房双外窗"
PRIOR = "v210_science_annex_and_garden_lamp"
STATE = "v227_science_dome_annex_bays"
ORIGINAL = "科学楼 · 穹顶旁浅白闭合外壳"
OLD_GROUP = "安装 · 科学楼穹顶旁附房外壳与平顶"
SOURCES = {'科学楼 · 穹顶旁浅白闭合外壳': {'world': '615d78d2db2e876d8586e217d92ca04731927eba26c9a814f7ee8d3c8ff33d7e',
                     'materials': [['white',
                                    [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0],
                                    0.4000000059604645,
                                    0.0,
                                    [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0],
                                    0.7400000095367432,
                                    0.0,
                                    1.0,
                                    0.0,
                                    [1.0, 1.0, 1.0, 1.0],
                                    0.0]]},
 '科学楼 · 穹顶旁薄缘暖炭灰平顶': {'world': '1f210bc12e388f2bcc98a3c79eee61e94c24a38eb58f5f3b95495dd74d356d82',
                      'materials': [['offwhite',
                                     [0.6514056324958801, 0.6583748459815979, 0.5906188488006592, 1.0],
                                     0.4000000059604645,
                                     0.0,
                                     [0.6514056324958801, 0.6583748459815979, 0.5906188488006592, 1.0],
                                     0.7400000095367432,
                                     0.0,
                                     1.0,
                                     0.0,
                                     [1.0, 1.0, 1.0, 1.0],
                                     0.0],
                                    ['V210 · 球罩旁附房暖炭灰顶',
                                     [0.06800000369548798, 0.0560000017285347, 0.05900000035762787, 1.0],
                                     0.8600000143051147,
                                     0.0,
                                     [0.06800000369548798, 0.0560000017285347, 0.05900000035762787, 1.0],
                                     0.8600000143051147,
                                     0.0,
                                     1.0,
                                     0.0,
                                     [1.0, 1.0, 1.0, 1.0],
                                     0.0]]},
 '科学楼 · 穹顶旁两条可见低浅边': {'world': 'c92bdd24a89b19a89bbe132dfaa9245c0e5611936da9397a99a3da4309e7db5a',
                      'materials': [['offwhite',
                                     [0.6514056324958801, 0.6583748459815979, 0.5906188488006592, 1.0],
                                     0.4000000059604645,
                                     0.0,
                                     [0.6514056324958801, 0.6583748459815979, 0.5906188488006592, 1.0],
                                     0.7400000095367432,
                                     0.0,
                                     1.0,
                                     0.0,
                                     [1.0, 1.0, 1.0, 1.0],
                                     0.0]]}}
PATCH = {'V227 · 科学楼穹顶附房 · 有双窗的外壳': {'faces': 44,
                             'location': [65.65699768066406, -28.83799934387207, 19.261499404907227],
                             'world': 'ffaf4ac57dc63b23ca26f98d6e16c7a8a639cb9c810ae4011272e35d59da975d',
                             'materials': [['V227 · 附房旧白墙基色',
                                            [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0],
                                            0.4000000059604645,
                                            0.0,
                                            [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1.0],
                                            0.7400000095367432,
                                            0.0,
                                            1.0,
                                            0.0,
                                            [1.0, 1.0, 1.0, 1.0],
                                            0.0]]},
 'V227 · 科学楼穹顶附房 · 近球窗樘': {'faces': 132,
                           'location': [68.4489974975586, -31.306716918945312, 19.398263931274414],
                           'world': 'bc4dc6ff492f6b6b7f91eaea46fd60c3c8c9e05663f153176adae42a4203e33b',
                           'materials': [['V227 · 窗樘浅灰白',
                                          [0.6110000014305115, 0.6359999775886536, 0.6240000128746033, 1.0],
                                          0.4699999988079071,
                                          0.09000000357627869,
                                          [0.6110000014305115, 0.6359999775886536, 0.6240000128746033, 1.0],
                                          0.4699999988079071,
                                          0.09000000357627869,
                                          1.0,
                                          0.0,
                                          [1.0, 1.0, 1.0, 1.0],
                                          0.0]]},
 'V227 · 科学楼穹顶附房 · 近球玻片': {'faces': 96,
                           'location': [68.40299987792969, -31.306716918945312, 19.436511993408203],
                           'world': '41c1fe500ac1e4c2b657f6c45cea5ee63d423d6a22f38123a2186cc0a9dc7a3a',
                           'materials': [['V227 · 附房冷灰蓝窗片',
                                          [0.08399999886751175, 0.11299999803304672, 0.1340000033378601, 1.0],
                                          0.3100000023841858,
                                          0.1599999964237213,
                                          [0.08399999886751175, 0.11299999803304672, 0.1340000033378601, 1.0],
                                          0.3100000023841858,
                                          0.1599999964237213,
                                          1.0,
                                          0.0,
                                          [1.0, 1.0, 1.0, 1.0],
                                          0.0]]},
 'V227 · 科学楼穹顶附房 · 次窗樘': {'faces': 132,
                          'location': [68.4489974975586, -28.762588500976562, 19.398263931274414],
                          'world': 'd93947b31a52a459d3dd47f70ec6c0f08077ac3bc42d511d1750dd42e1a18c01',
                          'materials': [['V227 · 窗樘浅灰白',
                                         [0.6110000014305115, 0.6359999775886536, 0.6240000128746033, 1.0],
                                         0.4699999988079071,
                                         0.09000000357627869,
                                         [0.6110000014305115, 0.6359999775886536, 0.6240000128746033, 1.0],
                                         0.4699999988079071,
                                         0.09000000357627869,
                                         1.0,
                                         0.0,
                                         [1.0, 1.0, 1.0, 1.0],
                                         0.0]]},
 'V227 · 科学楼穹顶附房 · 次窗玻片': {'faces': 96,
                           'location': [68.40299987792969, -28.762588500976562, 19.436511993408203],
                           'world': 'e69031608158170cf31156014f15c1bcba2d32441c60c261b0c1b6a7637e5d97',
                           'materials': [['V227 · 附房冷灰蓝窗片',
                                          [0.08399999886751175, 0.11299999803304672, 0.1340000033378601, 1.0],
                                          0.3100000023841858,
                                          0.1599999964237213,
                                          [0.08399999886751175, 0.11299999803304672, 0.1340000033378601, 1.0],
                                          0.3100000023841858,
                                          0.1599999964237213,
                                          1.0,
                                          0.0,
                                          [1.0, 1.0, 1.0, 1.0],
                                          0.0]]}}


def _translation_only(obj):
    return (obj.parent is None and not obj.constraints and obj.rotation_mode == "XYZ"
            and tuple(obj.rotation_euler) == (0., 0., 0.) and tuple(obj.scale) == (1., 1., 1.)
            and tuple(obj.delta_location) == (0., 0., 0.) and tuple(obj.delta_rotation_euler) == (0., 0., 0.)
            and tuple(obj.delta_scale) == (1., 1., 1.))


def _object_shape(obj):
    h = sha256()
    for v in obj.data.vertices:
        h.update(pack("<3f", *(obj.location + v.co)))
    for p in obj.data.polygons:
        h.update(pack("<" + "I" * (len(p.vertices) + 2), len(p.vertices), *p.vertices, p.material_index))
    return h.hexdigest()


def _materials(obj):
    simple = []
    for mat in obj.data.materials:
        if mat is None or not mat.use_nodes:
            raise ValueError("附房需保留外墙、顶盖及窗件的原材料节点。")
        bs = mat.node_tree.nodes.get("Principled BSDF")
        if bs is None or any(bs.inputs[k].is_linked for k in
            ("Base Color", "Roughness", "Metallic", "Alpha", "Transmission Weight",
             "Emission Color", "Emission Strength")):
            raise ValueError("附房饰面缺少原始材质配置。")
        simple.append([mat.name, list(mat.diffuse_color), mat.roughness, mat.metallic,
            list(bs.inputs["Base Color"].default_value), bs.inputs["Roughness"].default_value,
            bs.inputs["Metallic"].default_value, bs.inputs["Alpha"].default_value,
            bs.inputs["Transmission Weight"].default_value,
            list(bs.inputs["Emission Color"].default_value), bs.inputs["Emission Strength"].default_value])
    return simple


def _carrier(scene, installed):
    if scene.get(PRIOR) is not True:
        raise ValueError("请先安装科学楼球旁附房的原位外壳与平顶。")
    bpy.context.view_layer.update()
    for name, spec in SOURCES.items():
        obj = scene.objects.get(name)
        hide = installed and name == ORIGINAL
        if (obj is None or obj.type != "MESH" or obj.hide_render != hide or obj.hide_viewport != hide
                or obj.modifiers or not _translation_only(obj) or tuple(c.name for c in obj.users_collection) != (OLD_GROUP,)
                or _object_shape(obj) != spec["world"] or _materials(obj) != spec["materials"]):
            raise ValueError("原位附房外壳或附属顶边基准不匹配：" + name)
    return scene.objects[ORIGINAL]


def _validate_new(collection):
    if collection is None or collection.name != GROUP or collection.children:
        raise ValueError("缺少原位双窗的可编辑构件集合。")
    if set(PATCH) != set(collection.objects.keys()):
        raise ValueError("附房双窗快照对象名单不一致。")
    for name, spec in PATCH.items():
        obj = collection.objects[name]
        if (obj.type != "MESH" or obj.modifiers or obj.parent or obj.hide_render or obj.hide_viewport
                or not _translation_only(obj)
                or list(obj.location) != spec["location"] or len(obj.data.polygons) != spec["faces"]):
            raise ValueError("原位外窗的网格或轴心已变：" + name)
        # A hidden mesh's matrix_world isn't necessarily evaluated after reopen.
        if _object_shape(obj) != spec["world"] or _materials(obj) != spec["materials"]:
            raise ValueError("原位外窗的精确几何或材质已变：" + name)


def _discard(collection):
    meshes, mats = {}, {}
    if collection is not None:
        for o in tuple(collection.objects):
            if o.type == "MESH":
                m = o.data
                meshes[m.name] = m
                mats.update({v.name: v for v in m.materials if v})
            bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(collection, do_unlink=True)
    for m in meshes.values():
        if m.users == 0:
            bpy.data.meshes.remove(m)
    for m in mats.values():
        if m.users == 0 and m.name.startswith("V227 · "):
            bpy.data.materials.remove(m)


def add_v227_science_dome_annex_bays(scene, asset_dir=None):
    if STATE in scene or GROUP in bpy.data.collections or set(PATCH).intersection(bpy.data.objects.keys()):
        raise ValueError("同名附房双外窗已在工程中。")
    source = _carrier(scene, False)
    home = Path(__file__).resolve().parent if asset_dir is None else Path(asset_dir)
    if not (home / ASSET).is_file():
        raise ValueError("缺少附房双外窗的原位 Blender 快照。")
    with bpy.data.libraries.load(str(home / ASSET), link=False) as (lib, out):
        if GROUP not in lib.collections:
            raise ValueError("快照缺少附房双窗安装集合。")
        out.collections = [GROUP]
    c, = out.collections
    try:
        _validate_new(c)
        solid = next(obj for obj in c.objects if obj.name.endswith("有双窗的外壳"))
        remap = solid.data.materials[0]
        # Reuse the exact established old off-white surface in the whole campus.
        solid.data.materials[0] = source.data.materials[0]
        if remap.users == 0:
            bpy.data.materials.remove(remap)
        scene.collection.children.link(c)
        source.hide_render = True
        source.hide_viewport = True
        scene[STATE] = True
    except BaseException:
        _discard(c)
        source.hide_viewport = source.hide_render = False
        if STATE in scene:
            del scene[STATE]
        raise


def restore_v227_science_dome_annex_bays(scene):
    c = bpy.data.collections.get(GROUP)
    if scene.get(STATE) is not True or c is None or GROUP not in scene.collection.children:
        raise ValueError("没有可复原的附房双外窗。")
    source = _carrier(scene, True)
    _discard(c)
    source.hide_viewport = source.hide_render = False
    del scene[STATE]
