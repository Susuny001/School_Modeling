"""Install the separately editable shallow stones in their existing lawn."""
from collections import Counter
from pathlib import Path
import bpy
import hashlib
import struct

STONE_ASSET = '西南草坡浅色踏石_原位.blend'
STONE_COLLECTION = '安装 · V222 西南草坡浅色踏石'
STONE_STATE = 'v222_southwest_lawn_shallow_stones'
STONE_PLAN = {'source': {'name': 'GroundSurface_000254__96f0572f', 'shapeOriginal': '89827d2068845fb74899a1a05a843cd46313313c215eaaec53e45d3b452c1ece', 'previousAssignedPolygons': [6], 'actualMatchedTopRows': [48, 50, 57, 58], 'originalMaterials': [['grass', [0.03688944876194, 0.09758734703063965, 0.03433980792760849, 1.0], 0.4000000059604645, 0.0]]}, 'palette': {'V222 · 浅石暖灰': {'rgba': [0.441, 0.416, 0.372, 1.0], 'roughness': 0.87, 'metallic': 0}, 'V222 · 浅石雾米': {'rgba': [0.48, 0.446, 0.388, 1.0], 'roughness': 0.89, 'metallic': 0}, 'V222 · 浅石中灰': {'rgba': [0.413, 0.395, 0.361, 1.0], 'roughness': 0.88, 'metallic': 0}, 'V222 · 石件埋边': {'rgba': [0.266, 0.245, 0.212, 1.0], 'roughness': 0.91, 'metallic': 0}}, 'objects': {'V222 · 西南草间浅石 01': {'shape': '181c3bc2a3c8e1c65454ecea31a1e0030d370b669d48ddcb425c1e6987a5d9cf', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 02': {'shape': 'e2c0fc703dc919f5999e2fc48ea280898b6e2f5884801f07445c23431c9b2e18', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 03': {'shape': '2485735ac74c7d1cd6a9a3ef19c8f4f7703030aa83f6b880f8dafbac5019f61e', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 04': {'shape': '11e8bf366a3d1dfe45395e659fa8e5370d9d141917487423f38f0e0ecd72f344', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 05': {'shape': 'd76af71ddd1337093852e47856a31c3c93627242d6a996f0107167ae73a2f99d', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 06': {'shape': '94f18b2a9f10ee97d29dd3cfb447d0439057716da156ab7fcadcd204ec2a5af1', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 07': {'shape': '305cae371fbf216650038431ee4fcf6059d6ee7e7cecd60de5d60f5498d664eb', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 08': {'shape': '8654e25c6d51baffdf4b84523cff2ae6997933052198a9ecfb426753ebabe2d4', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 09': {'shape': 'd9da023042265361d8760582b17abdb1a4938e040b4d59d0ceb1f553faaf741b', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 10': {'shape': 'da65af581bda91f064881a4fd8de629c05b607b4486d52722f8a68dcdef2b9ff', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 11': {'shape': 'e9bf971c53bf9dbd895fc0146c403fd89fc7c9b71cf6262e7435f2c90f7adb81', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 12': {'shape': 'c7b8ee1b65a0b44c81f0853604b34793158595af09e412c5e274411efa5daec0', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 13': {'shape': 'efd3e1afc8d8385a4aa4e55ccd108eefd95a47b6499ba946dfa5e00b1f94a4fc', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 14': {'shape': '2d5bbe09455b8332d2a61e44a805151c4860c89e1ed7e0f2d201bc8115bc6076', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 15': {'shape': '006aba3b6f424891699fb09167e7f343be5023f397ae8d15701097bf2b998c40', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 16': {'shape': '8d0815b9edb10abb6df544ec18b67e0785f3f20b44cfa1501176d1f8947cc8e1', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 17': {'shape': '711446f45c26969ae167afdff6e660ea76b02e051789e59f4820623ee690e4de', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 18': {'shape': 'adb6d123b5b60d271a9707993b854c9ee8d5e9e5f8616bd90131645b10964360', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 19': {'shape': 'a62bd1c6bc09304dfef6115caa003e1bd72a3c755a271f7c9a6b2fc4d52ece74', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 20': {'shape': '8bae7bea2bbf051c121d34729230b83ed57be2c3d29cc25d18c94c672e638f2f', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 21': {'shape': 'c10b81d5f77d79ab31d56bbc86a3abe018e98825bdf84dfff1b7dbfacf065f6b', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 22': {'shape': 'fdc9a9b41ee9eeda63eb938c73364546ff3b7a3b1b47a66dc21a3bc1b003ef2c', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 23': {'shape': '2829f4aeb9e4c048a9da8200cb85b6adb6783be522a79a00bcdda986af997fb9', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 24': {'shape': '9f7a7f1ae447671b8eb4a76dea56271e9923fb7b55e059300bfa59f6111ae551', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 26': {'shape': 'a864352c7162d6471ff642317b411a89fc62658ed1fb83144b99b11a16798489', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 27': {'shape': '4a306d8b9652a8ce8e59c77d8f391fcf5381e30903b933672765407fe9acf0b0', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 29': {'shape': 'c9d091982065924fa38b0369eef5f367adc68f2399c114474e32f3bb2395fbef', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 30': {'shape': '849c90cb4d6938d2c0d7921ec2025483a14c4493720bcc7e277e99c6acd7ed6a', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 31': {'shape': '75241cbaa9b5a6c157ee635cdab3fdb2f8927798d6f3ccc8a62d28d7ea98b5ea', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 32': {'shape': 'e5079253115be07a393aecdd76a0f8c86c00bc577ddf11d93fe059d2457ebf23', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 33': {'shape': 'acd579a88ba4d7a9104f358cb117166d0c0e03236ffbee5cff69eecbe1a9f16a', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 34': {'shape': '24d0026120297985fff1cfa5bf7a1f0d24f6c6c35c43b4224b2f38f0b042439a', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 36': {'shape': '4fa87cedf84f3ba70934ea95cc8f7163e7ae0642d72e51ed0988b290f37a09ff', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 37': {'shape': '6cd41b02ceb4f4bc67421fbfa8f2edf3e76e33817359231843b800e7d6e29549', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 38': {'shape': 'dda8178cd7c064bfdf39b03a0068ca21b5748287e032e84f2127b88e1f334362', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 39': {'shape': 'bbec607d5812818ac3e4f59320bf08ba728e8ff808f85c1abab62b4aaad3b76e', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 40': {'shape': '110a1988eb3003cde1d5a4ee5b0e5fd0ab8ae0be14f0aaf274219a050f006a85', 'triangles': 44, 'materials': ['V222 · 浅石雾米', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 41': {'shape': '07662a11023101e1ec965a00f8cd0baf3ec1f3730834bc26d552a88b8a3e58c2', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 42': {'shape': 'bc1f0d0ddfb99f73c2da1359ec6722616d1b873b9ec6cfe5d92970e7738ba76a', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 43': {'shape': 'd203d7b551c35018d78c53ac560fa604d88d6b5f7c61d5cb47adb734a813c320', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 44': {'shape': '79a0671b01759f90bc09e26f4fb6feb9205c3f555050fce8b03b5a9e83b5211c', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 45': {'shape': '6c80a429cb063856a39542f266d1ddbcaedc5d4a56896b29b90ea38f3ceb516c', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 46': {'shape': '2317e24e61436b99212d587e5b2830f42c86522e9637e1ff517b104fda959ecc', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 47': {'shape': '04c35b7e2a3f076d95ccb56e9d8c9b0ced28e35b001c3ac65fbf9ac3bdc68256', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 49': {'shape': 'e5e4e897942b65470f07c3682917c619ff32cc89fa7544029c412ca503e9fab1', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 50': {'shape': 'c199f3f7205b1673ace39189e2f0d515e9ea114be664cb31601ea589ac44be05', 'triangles': 44, 'materials': ['V222 · 浅石暖灰', 'V222 · 石件埋边']}, 'V222 · 西南草间浅石 51': {'shape': 'f7f3b31ade8f5fe1a17a8520b58896ae56cac0a8c14f4e5065f03188fb316546', 'triangles': 44, 'materials': ['V222 · 浅石中灰', 'V222 · 石件埋边']}}}
PRIOR = ('v219_garden_dry_bed_tone', 'v221_east_stand_wall')
PRIOR_COVER = 'V219 · 西南园林旧草间灰褐饰面'
DATA_KEYS = ('objects', 'collections', 'meshes', 'materials', 'node_groups', 'images')


def stone_stem(name):
    a, b, c = name.rpartition('.')
    return a if b and c.isdecimal() else name


def stone_shape(obj, restore_slots=()):
    h = hashlib.sha256()
    for p in obj.data.vertices:
        h.update(struct.pack('<3f', *(obj.matrix_world @ p.co)))
    for f in obj.data.polygons:
        i = 0 if f.index in restore_slots else f.material_index
        h.update(struct.pack('<' + 'I' * (len(f.vertices) + 1), *f.vertices, i))
    return h.hexdigest()


def stone_guard(scene):
    if not all(scene.get(x) is True for x in PRIOR):
        raise ValueError('请先装好现有 V221 和园林原草面。')
    data = STONE_PLAN['source']
    obj = scene.objects.get(data['name'])
    bpy.context.view_layer.update()
    if obj is None or obj.type != 'MESH' or obj.hide_viewport or obj.hide_render:
        raise ValueError('缺少原位西南草坡。')
    prior = tuple(data['previousAssignedPolygons'])
    names = tuple(stone_stem(m.name) for m in obj.data.materials)
    if names != ('grass', PRIOR_COVER) or tuple(f.index for f in obj.data.polygons if f.material_index) != prior:
        raise ValueError('旧草面首槽/原覆盖材质不符。')
    if stone_shape(obj, prior) != data['shapeOriginal']:
        raise ValueError('原草坡边界或高程已改变。')
    wanted = data['originalMaterials'][0]
    old = obj.data.materials[0]
    if list(old.diffuse_color) != wanted[1] or old.roughness != wanted[2] or old.metallic != wanted[3]:
        raise ValueError('原草面材质已改变。')
    return obj


def stone_check(obj, sig):
    if (obj.type != 'MESH' or obj.hide_viewport or obj.hide_render or obj.parent or obj.modifiers
            or obj.constraints or len(obj.data.polygons) != sig['triangles']):
        raise ValueError('浅石不是验证过的独立实体。')
    if stone_shape(obj) != sig['shape'] or tuple(stone_stem(m.name) for m in obj.data.materials) != tuple(sig['materials']):
        raise ValueError('浅石网格或材质顺序不符。')
    edges = Counter((a, b) for p in obj.data.polygons for a, b in zip(p.vertices, [*p.vertices[1:], p.vertices[0]]))
    if not edges or any(q != 1 or edges[b, a] != 1 for (a,b), q in edges.items()):
        raise ValueError('浅石必须闭合。')
    for mat in obj.data.materials:
        props = STONE_PLAN['palette'][stone_stem(mat.name)]
        if (any(abs(a-b)>1.e-6 for a, b in zip(mat.diffuse_color, props['rgba'], strict=True))
            or abs(mat.roughness-props['roughness'])>1.e-6 or abs(mat.metallic-props['metallic'])>1.e-6):
            raise ValueError('浅石哑光饰面签名不符。')
        n = mat.node_tree.nodes.get('Principled BSDF') if mat.node_tree else None
        if n is None or n.inputs['Alpha'].is_linked or n.inputs['Transmission Weight'].is_linked or n.inputs['Alpha'].default_value != 1 or n.inputs['Transmission Weight'].default_value != 0:
            raise ValueError('浅石饰面须保持实体。')


def stone_snapshot_ptrs():
    return {k: {x.as_pointer() for x in getattr(bpy.data, k)} for k in DATA_KEYS}


def stone_delete_new(old):
    for k, before in old.items():
        for x in list(getattr(bpy.data, k)):
            if x.as_pointer() not in before:
                getattr(bpy.data, k).remove(x, do_unlink=True)


def add_v222_southwest_lawn_stones(scene, asset_dir):
    objects = STONE_PLAN['objects']
    if scene.get(STONE_STATE) or STONE_COLLECTION in bpy.data.collections or any(n in bpy.data.objects for n in objects):
        raise ValueError('西南草坡浅石已安装。')
    stone_guard(scene)
    old = stone_snapshot_ptrs()
    p = Path(asset_dir) / STONE_ASSET
    if not p.is_file():
        raise ValueError('缺少西南草坡浅石原位资产。')
    try:
        with bpy.data.libraries.load(str(p), link=False) as (a,b):
            if set(a.objects) != set(objects) or STONE_COLLECTION not in a.collections:
                raise ValueError('浅石快照范围不符。')
            b.objects = list(objects)
        for n,o in zip(objects,b.objects,strict=True):
            if o is None or o.name != n:
                raise ValueError('缺少原位浅石 '+n)
            stone_check(o, objects[n])
        group = bpy.data.collections.new(STONE_COLLECTION)
        scene.collection.children.link(group)
        for o in b.objects:
            group.objects.link(o)
        scene[STONE_STATE] = True
        bpy.context.view_layer.update()
        return group
    except BaseException:
        if STONE_STATE in scene:
            del scene[STONE_STATE]
        stone_delete_new(old)
        bpy.context.view_layer.update()
        raise
