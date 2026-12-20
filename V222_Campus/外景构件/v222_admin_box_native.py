"""V222 exterior scope: reversibly hide one false rooftop block, keep the sealed original roof."""
import hashlib
import struct
import bpy

ADMIN222_BOX = 'StructurePart_000148__1997b119'
ADMIN222_ROOF = 'Roof_000001__864df941'
ADMIN222_STATE = 'v222_admin_false_roof_box_hidden'
ADMIN222_PREVIOUS = 'v221_east_stand_wall'
ADMIN222_ANCHORS = {
 ADMIN222_BOX: ('953c35c67713091c1fd69dbac762e7e652bb2c23175c427d8484b2baf8cdda87','V176_paint_gray_V176native',12),
 ADMIN222_ROOF: ('300eb046836bd8ba752cd4df86e1ee02de3e0e4fcf064f067ed33ad0bbc6ba89','roof_V176native',476),
}
ADMIN222_RGBA = {'V176_paint_gray_V176native': (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0), 'roof_V176native': (0.024157632142305374, 0.023153366521000862, 0.020288562402129173, 1.0)}
ADMIN222_SEAL = ((-25.36728858947754,30.247146606445312,19.191999435424805),
                 (-40.55315399169922,0.6457249522209167,19.191999435424805),
                 (-25.36728858947754,-28.45684814453125,19.191999435424805))


def admin222_shape(obj):
    h=hashlib.sha256()
    for v in obj.data.vertices:h.update(struct.pack('<3f',*(obj.matrix_world@v.co)))
    for q in obj.data.polygons:h.update(struct.pack(f'<{len(q.vertices)+1}I',*q.vertices,q.material_index))
    return h.hexdigest()


def admin222_stem(n):
    a,d,b=n.rpartition('.')
    return a if d and b.isdecimal() else n


def admin222_anchors(scene,allow_hidden_box=False):
    bpy.context.view_layer.update()
    got={}
    for name,(sha,material,num) in ADMIN222_ANCHORS.items():
        o=scene.objects.get(name)
        if not o or o.type!='MESH' or o.modifiers or ((o.hide_render or o.hide_viewport) and not(name==ADMIN222_BOX and allow_hidden_box)):
            raise ValueError('缺少可见原位行政楼构件：'+name)
        o.data.calc_loop_triangles()
        if len(o.data.loop_triangles)!=num or admin222_shape(o)!=sha or len(o.data.materials)!=1 or not o.data.materials[0] or admin222_stem(o.data.materials[0].name)!=material:
            raise ValueError('原位几何或原材签名不符：'+name)
        m=o.data.materials[0]
        if tuple(m.diffuse_color)!=ADMIN222_RGBA[material] or m.roughness!=.4000000059604645 or m.metallic!=0:
            raise ValueError('原位材质数值签名不符：'+name)
        got[name]=o
    r=got[ADMIN222_ROOF]
    f=r.data.loop_triangles[177]
    if tuple(tuple(r.matrix_world@r.data.vertices[k].co) for k in f.vertices)!=ADMIN222_SEAL:
        raise ValueError('原连续封闭顶面不在预期屋膜位置。')
    return got


def add_v222_admin_box_hide(scene, asset_dir=None):
    """Reversible omission only; execute after the formal V221 state is present."""
    if not scene.get(ADMIN222_PREVIOUS):
        raise ValueError('请先验证正式 V221 外饰。')
    if ADMIN222_STATE in scene:
        raise ValueError('行政楼屋顶假方盒已处理。')
    got=admin222_anchors(scene)
    o=got[ADMIN222_BOX]
    before=(o.hide_viewport,o.hide_render)
    try:
        o.hide_viewport=o.hide_render=True
        scene[ADMIN222_STATE]=True
        bpy.context.view_layer.update()
        if not(o.hide_viewport and o.hide_render) or got[ADMIN222_ROOF].hide_viewport or got[ADMIN222_ROOF].hide_render:
            raise ValueError('屋面可逆隐藏结果不符。')
        return o
    except BaseException:
        o.hide_viewport,o.hide_render=before
        if ADMIN222_STATE in scene:del scene[ADMIN222_STATE]
        bpy.context.view_layer.update()
        raise


def restore_v222_admin_box(scene):
    """Restore only the original; Blender defers a hidden object's world matrix on reopen."""
    if scene.get(ADMIN222_STATE) is not True:
        raise ValueError('本场景未安装 V222 对应的外观隐藏。')
    o=scene.objects.get(ADMIN222_BOX)
    if not o or not (o.hide_viewport and o.hide_render):
        raise ValueError('原方盒已经被其他更改。')
    try:
        o.hide_viewport=o.hide_render=False
        bpy.context.view_layer.update()
        admin222_anchors(scene)
        del scene[ADMIN222_STATE]
        return o
    except BaseException:
        o.hide_viewport=o.hide_render=True
        bpy.context.view_layer.update()
        raise
