"""V224: reversible visibility only, two exact ornamental placeholder objects."""
import hashlib
import struct
import bpy

PLAN = {'base': 'V223 main 49f042d', 'method': 'visual-only original 24 triangles removed from the exterior draw, zero mesh additions', 'source': ['VegetationPart_000021__3a9a9f6f', 'VegetationPart_000022__1a42805c'], 'protectedSource': ['VegetationPart_000020__0f7ae072', 'VegetationPart_000023__778d5d30', 'GroundSurface_000254__96f0572f', 'GroundSurface_000210__54811bdd', 'GroundSurface_000231__67caa97b'], 'objects': {'VegetationPart_000021__3a9a9f6f': {'sha256': 'ffd24c39af28388c0f56343269e2ae33e1b23895569f62c151d1b000f8bb27d9', 'triangles': 12, 'verts': 8, 'bounds': [[-85.37440490722656, -28.997705459594727, 0.11999999731779099], [-84.87440490722656, -3.5137500762939453, 0.7400000095367432]], 'GLBTreeLeaf2Rows': [23100, 23101, 23102, 23103, 23104, 23105, 23106, 23107, 23108, 23109, 23110, 23111]}, 'VegetationPart_000022__1a42805c': {'sha256': 'c2d2658999899cf4c6ee0e79d90cca7188a8e8a9dbcf1a62b6cbd909c852e27f', 'triangles': 12, 'verts': 8, 'bounds': [[-80.89141082763672, -28.997705459594727, 0.11999999731779099], [-80.39141082763672, -3.5137500762939453, 0.7400000095367432]], 'GLBTreeLeaf2Rows': [23112, 23113, 23114, 23115, 23116, 23117, 23118, 23119, 23120, 23121, 23122, 23123]}, 'VegetationPart_000020__0f7ae072': {'sha256': 'f0c4343b268878192290d6d39efda2bf4683f94bc3e2560718beb4b6c7dfbbad', 'triangles': 12, 'verts': 8, 'bounds': [[-93.82766723632812, -28.997705459594727, 0.11999999731779099], [-93.32766723632812, -3.5137500762939453, 0.7400000095367432]]}, 'VegetationPart_000023__778d5d30': {'sha256': '2fddb9348f70ece849106d27ca07568bdac9268857aa18738538b2ad11c75818', 'triangles': 12, 'verts': 8, 'bounds': [[-72.43815612792969, -28.997705459594727, 0.11999999731779099], [-71.93815612792969, -3.5137500762939453, 0.7400000095367432]]}, 'GroundSurface_000254__96f0572f': {'sha256': 'e81698f6cde4a8ac04cb46226b367d9d13f94d6872ce50d7ef1f82fef4381c0f', 'triangles': 20, 'verts': 12, 'bounds': [[-96.69678497314453, -38.7314453125, 0.014999999664723873], [-40.43114471435547, -2.3644676208496094, 0.10000000149011612]]}, 'GroundSurface_000210__54811bdd': {'sha256': '9b15f3353252be3b364e3e4eaab430113b63e084ff22a382773ccb0e3c36c0e9', 'triangles': 12, 'verts': 8, 'bounds': [[-93.19766235351562, -28.847705841064453, 0.06499999761581421], [-85.50439453125, -3.6637496948242188, 0.16500000655651093]]}, 'GroundSurface_000231__67caa97b': {'sha256': '5f5b0f7f2cc5fe49f59b8bb6483aa241ba135c8118bfb4d4ef84436ef456ae11', 'triangles': 12, 'verts': 8, 'bounds': [[-80.26141357421875, -28.847705841064453, 0.06499999761581421], [-72.56814575195312, -3.6637496948242188, 0.16500000655651093]]}}, 'glbGuards': {'plaza_light': {'name': 'plaza_light', 'pos': 4182, 'ind': 7956, 'ph': 3882320710, 'ih': 2739965102}, 'tree_leaf2': {'name': 'tree_leaf2', 'pos': 81396, 'ind': 154836, 'ph': 1158417050, 'ih': 2223046838}, 'grass': {'name': 'grass', 'pos': 2340, 'ind': 4608, 'ph': 3291910762, 'ih': 2906715697}}, 'replacement': []}
STATE = 'v224_south_pad_false_green_strips'
SNAPSHOT = '西南南组球台内缘_原位.blend'


def _shape(o):
    m=o.data
    m.calc_loop_triangles()
    h=hashlib.sha256()
    for p in m.vertices: h.update(struct.pack('<3f', *(o.matrix_world @ p.co)))
    for t in m.loop_triangles: h.update(struct.pack('<3I', *t.vertices))
    return (h.hexdigest(),len(m.vertices),len(m.loop_triangles))


def guard_v224_pad_rails(scene):
    if scene.get(STATE): raise ValueError('西南南组球台饰面已安装。')
    bpy.context.view_layer.update()
    old=[]
    for k,s in PLAN['objects'].items():
        o=scene.objects.get(k)
        if o is None or o.type!='MESH' or o.hide_render or o.hide_viewport:
            raise ValueError(f'缺少可见原件: {k}')
        if _shape(o)!=(s['sha256'],s['verts'],s['triangles']):
            raise ValueError(f'原件几何未通过: {k}')
        if k in PLAN['source']:
            if [m.name for m in o.data.materials] != ['tree_leaf2']:
                raise ValueError(f'原装饰材质未通过: {k}')
            old.append(o)
    return old


def add_v224_pad_rails(scene, asset_dir=None):
    """Shape-guarded install; original display only. The optional snapshot is not imported."""
    old=guard_v224_pad_rails(scene)
    try:
        for o in old: o.hide_render=True; o.hide_viewport=True
        scene[STATE]=True
    except Exception:
        for o in old: o.hide_render=False; o.hide_viewport=False
        if STATE in scene: del scene[STATE]
        raise
    return tuple(o.name for o in old)


def restore_v224_pad_rails(scene):
    """Restore both prior original display flags; no geometry reconstruction."""
    if scene.get(STATE) is not True: raise ValueError('未安装。')
    old=[scene.objects.get(n) for n in PLAN['source']]
    if any(o is None or o.type!='MESH' or not (o.hide_render and o.hide_viewport) for o in old):
        raise ValueError('原装饰件不完整。')
    try:
        for o in old: o.hide_render=False; o.hide_viewport=False
        del scene[STATE]
    except Exception:
        for o in old: o.hide_render=True; o.hide_viewport=True
        scene[STATE]=True
        raise
    return tuple(o.name for o in old)
