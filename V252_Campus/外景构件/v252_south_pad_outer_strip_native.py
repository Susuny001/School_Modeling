"""V252 opposite exterior of southern table pad: hide one independent original placeholder, no remodel."""
import bpy,hashlib,struct
D={'native': {'VegetationPart_000021__3a9a9f6f': {'sha256': 'ffd24c39af28388c0f56343269e2ae33e1b23895569f62c151d1b000f8bb27d9', 'triangles': 12, 'verts': 8, 'bounds': [[-85.37440490722656, -28.997705459594727, 0.11999999731779099], [-84.87440490722656, -3.5137500762939453, 0.7400000095367432]], 'GLBTreeLeaf2Rows': [23100, 23101, 23102, 23103, 23104, 23105, 23106, 23107, 23108, 23109, 23110, 23111]}, 'VegetationPart_000022__1a42805c': {'sha256': 'c2d2658999899cf4c6ee0e79d90cca7188a8e8a9dbcf1a62b6cbd909c852e27f', 'triangles': 12, 'verts': 8, 'bounds': [[-80.89141082763672, -28.997705459594727, 0.11999999731779099], [-80.39141082763672, -3.5137500762939453, 0.7400000095367432]], 'GLBTreeLeaf2Rows': [23112, 23113, 23114, 23115, 23116, 23117, 23118, 23119, 23120, 23121, 23122, 23123]}, 'VegetationPart_000020__0f7ae072': {'sha256': 'f0c4343b268878192290d6d39efda2bf4683f94bc3e2560718beb4b6c7dfbbad', 'triangles': 12, 'verts': 8, 'bounds': [[-93.82766723632812, -28.997705459594727, 0.11999999731779099], [-93.32766723632812, -3.5137500762939453, 0.7400000095367432]]}, 'VegetationPart_000023__778d5d30': {'sha256': '2fddb9348f70ece849106d27ca07568bdac9268857aa18738538b2ad11c75818', 'triangles': 12, 'verts': 8, 'bounds': [[-72.43815612792969, -28.997705459594727, 0.11999999731779099], [-71.93815612792969, -3.5137500762939453, 0.7400000095367432]]}, 'GroundSurface_000254__96f0572f': {'sha256': 'e81698f6cde4a8ac04cb46226b367d9d13f94d6872ce50d7ef1f82fef4381c0f', 'triangles': 20, 'verts': 12, 'bounds': [[-96.69678497314453, -38.7314453125, 0.014999999664723873], [-40.43114471435547, -2.3644676208496094, 0.10000000149011612]]}, 'GroundSurface_000210__54811bdd': {'sha256': '9b15f3353252be3b364e3e4eaab430113b63e084ff22a382773ccb0e3c36c0e9', 'triangles': 12, 'verts': 8, 'bounds': [[-93.19766235351562, -28.847705841064453, 0.06499999761581421], [-85.50439453125, -3.6637496948242188, 0.16500000655651093]]}, 'GroundSurface_000231__67caa97b': {'sha256': '5f5b0f7f2cc5fe49f59b8bb6483aa241ba135c8118bfb4d4ef84436ef456ae11', 'triangles': 12, 'verts': 8, 'bounds': [[-80.26141357421875, -28.847705841064453, 0.06499999761581421], [-72.56814575195312, -3.6637496948242188, 0.16500000655651093]]}}, 'target': 'VegetationPart_000020__0f7ae072', 'keeper': 'VegetationPart_000023__778d5d30', 'v224SameGroupHidden': ['VegetationPart_000021__3a9a9f6f', 'VegetationPart_000022__1a42805c'], 'alreadyHidden': ['VegetationPart_000021__3a9a9f6f', 'VegetationPart_000022__1a42805c', 'VegetationPart_000023__778d5d30']}
STATE='v252_south_pad_false_outer_strip'
PREV='v224_south_pad_false_green_strips'
ASSET='西南南组余一外侧假绿条_原位.blend'
def _matrix(o):
    if o.parent is None:return o.matrix_basis.copy()
    if o.parent_type!='OBJECT':raise ValueError('原件使用未知父形态')
    return _matrix(o.parent) @ o.matrix_parent_inverse @ o.matrix_basis
def _shape(o):
    m=o.data;m.calc_loop_triangles();h=hashlib.sha256()
    M=_matrix(o)
    for p in m.vertices:h.update(struct.pack('<3f',*(M@p.co)))
    for t in m.loop_triangles:h.update(struct.pack('<3I',*t.vertices))
    return h.hexdigest(),len(m.vertices),len(m.loop_triangles)
def _validate(scene,hidden):
    if not scene.get(PREV) or not scene.get('v236_south_pad_east_false_green') or not scene.get('v251_south_pad_grass'):raise ValueError('需保留 V224 两条原内条的停显。')
    bpy.context.view_layer.update()
    for name,s in D['native'].items():
        o=scene.objects.get(name)
        if not o or o.type!='MESH' or _shape(o)!=(s['sha256'],s['verts'],s['triangles']):raise ValueError('原位件与基准不符：'+name)
        should_hide=name in D['alreadyHidden'] or (hidden and name==D['target'])
        if (o.hide_render,o.hide_viewport)!=(should_hide,should_hide):raise ValueError('原位件显示状态已变：'+name)
        if name in (D['target'],D['keeper'],*D['v224SameGroupHidden'])and (len(o.data.materials)!=1 or not (o.data.materials[0].name=='tree_leaf2' or o.data.materials[0].name.startswith('tree_leaf2.') and o.data.materials[0].name.rsplit('.',1)[-1].isdigit())):raise ValueError('原装饰叶色身份不符：'+name)
    lawn=scene.objects.get('GroundSurface_000254__96f0572f')
    if lawn is None or len(lawn.data.materials)!=3 or lawn.data.polygons[4].material_index!=2 or lawn.data.polygons[5].material_index!=2 or lawn.data.polygons[6].material_index!=1:
        raise ValueError('原草坪已有两道独立范围的材质应保留')
    if lawn.data.materials[2].name!='V251 · 南组两旧坪间草面叶层' or not lawn.data.materials[1].name.startswith('V219'):
        raise ValueError('草面饰材层身份不符')
    return scene.objects[D['target']]
def add_v252_south_pad_outer_strip(scene,asset_dir=None):
    if scene.get(STATE):raise ValueError('本轮单件已停显。')
    o=_validate(scene,False)
    try:
        o.hide_viewport=True;o.hide_render=True;scene[STATE]=True
        return o.name
    except BaseException:
        o.hide_viewport=False;o.hide_render=False
        if STATE in scene:del scene[STATE]
        raise
def restore_v252_south_pad_outer_strip(scene,asset_dir=None):
    if not scene.get(STATE):return False
    o=_validate(scene,True)
    try:
        o.hide_viewport=False;o.hide_render=False;del scene[STATE]
        return True
    except BaseException:
        o.hide_viewport=True;o.hide_render=True;scene[STATE]=True
        raise
