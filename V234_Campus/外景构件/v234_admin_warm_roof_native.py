"""Rebuild the one blue-glazing roof casing against its original glass and sealed roof."""
from pathlib import Path
from hashlib import sha256
from struct import pack
from collections import Counter
import bpy

STATE='v234_admin_north_warm_roof'
PREVIOUS='v233_admin_south_dark_roof'
ASSET='行政楼北蓝幕上暖屋框_原位.blend'
GROUP='安装 · 行政楼北蓝幕上暖屋框'
CFG={'anchors': {'Roof_000001__864df941': ('97acb5970db1a3bd00ec2a3c36d6641fa61b94e6ef9c630f23f6f26f8bde935f',
                                       476,
                                       (('roof_V176native',
                                         (0.024157632142305374, 0.023153366521000862, 0.020288562402129173, 1.0),
                                         0.4000000059604645,
                                         0.0),),
                                       'Administration_Building'),
             'Window_000100__a49ef6c5': ('aae611acdc10fb025415849159569b833435209e6ceb969fce745381c239e5ad',
                                         156,
                                         (('V176_blue_glazing_V176native',
                                           (0.10000000149011612, 0.25, 0.3100000023841858, 0.44999998807907104),
                                           0.4000000059604645,
                                           0.0),
                                          ('ADMIN_CONFIRMED__admin_trim_V176native',
                                           (0.32314321398735046, 0.32314321398735046, 0.2961382567882538, 1.0),
                                           0.4000000059604645,
                                           0.0)),
                                         'Administration_Building.002')},
 'old': {'StructurePart_000147__91586553': ('889a537a0bbd58e6de6eaee05afa78a3e31429023a0cfb4a51c0958ddb5b2483',
                                            12,
                                            (('V176_paint_gray_V176native',
                                              (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                              0.4000000059604645,
                                              0.0),),
                                            'Administration_Building.004'),
         'Fixture_000033__3b460c58': ('f2e873347e23ed9a7c7911e12950551a998a5cd4cea6cc4d22f8d293a64905c7',
                                      40,
                                      (('metal_V176native',
                                        (0.13563333451747894, 0.14995978772640228, 0.1384316086769104, 1.0),
                                        0.4000000059604645,
                                        0.0),),
                                      'Administration_Building.004')},
 'parts': {'V234 · 行政楼北蓝幕上灰顶身': ('54a63a2b929918941d28d28eaa2d92d9480838b51444b468d346e5fb7a0d4c08',
                                 12,
                                 (('V233 · 现状灰漆',
                                   (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                   0.4000000059604645,
                                   0.0,
                                   (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                   0.4000000059604645,
                                   0.0,
                                   1.0,
                                   0.0),
                                  ('V233 · 暖灰石色内屋坪',
                                   (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                   0.8399999737739563,
                                   0.0,
                                   (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                   0.8399999737739563,
                                   0.0,
                                   1.0,
                                   0.0))),
           'V234 · 北蓝幕上暖屋坪与低围框': ('0bce1434facd1c484d219d43b61f08e647614f35ce044b2c6d8be7cd2c0684b9',
                                  28,
                                  (('V233 · 现状灰漆',
                                    (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                    0.4000000059604645,
                                    0.0,
                                    (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                    0.4000000059604645,
                                    0.0,
                                    1.0,
                                    0.0),
                                   ('V233 · 暖灰石色内屋坪',
                                    (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                    0.8399999737739563,
                                    0.0,
                                    (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                    0.8399999737739563,
                                    0.0,
                                    1.0,
                                    0.0))),
           'V234 · 暖屋坪朝山墙的高边': ('be9fe59ac03bbeb09a5d373323c505daba1840b1c6c783f9aed36934dd93e97e',
                                12,
                                (('V233 · 现状灰漆',
                                  (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                  0.4000000059604645,
                                  0.0,
                                  (0.23000000417232513, 0.2370000034570694, 0.22599999606609344, 1.0),
                                  0.4000000059604645,
                                  0.0,
                                  1.0,
                                  0.0),
                                 ('V233 · 暖灰石色内屋坪',
                                  (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                  0.8399999737739563,
                                  0.0,
                                  (0.1720000058412552, 0.14399999380111694, 0.1080000028014183, 1.0),
                                  0.8399999737739563,
                                  0.0,
                                  1.0,
                                  0.0)))}}


def _world(o):
    # A hidden object has no evaluated world transform after reopening the scene.
    if o.constraints or (o.parent and o.parent_type!='OBJECT'):
        raise ValueError('行政楼原构件层级发生变化：'+o.name)
    return (_world(o.parent) @ o.matrix_parent_inverse @ o.matrix_basis
            if o.parent else o.matrix_basis)


def _shape(o, M=None):
    mat=o.matrix_world if M is None else M
    h=sha256()
    for v in o.data.vertices:h.update(pack('<3f',*(mat@v.co)))
    for f in o.data.polygons:
        h.update(pack(f'<{len(f.vertices)+2}I',len(f.vertices),*f.vertices,f.material_index))
    return h.hexdigest()


def _materials(o,with_nodes=False):
    r=[]
    for m in o.data.materials:
        if m is None:raise ValueError('对象缺少原饰材：'+o.name)
        name=m.name.rsplit('.',1)
        stem=name[0] if len(name)>1 and name[1].isdigit() else m.name
        v=(stem,tuple(m.diffuse_color),m.roughness,m.metallic)
        if with_nodes:
            b=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
            keys=('Base Color','Roughness','Metallic','Alpha','Transmission Weight')
            if not b or any(b.inputs[k].is_linked for k in keys):raise ValueError('屋框饰材节点不符：'+m.name)
            v+=(tuple(b.inputs['Base Color'].default_value),*(b.inputs[k].default_value for k in keys[1:]))
        r.append(v)
    return tuple(r)


def _source(scene,hidden=False):
    bpy.context.view_layer.update()
    old=[]
    for name,cfg in {**CFG['anchors'],**CFG['old']}.items():
        marked=name in CFG['old']
        o=scene.objects.get(name)
        if (not o or o.type!='MESH' or o.modifiers or o.hide_viewport!=(marked and hidden) or
                o.hide_render!=(marked and hidden) or (marked and o.children)):
            raise ValueError('未找到在原位的行政楼外饰件：'+name)
        o.data.calc_loop_triangles()
        actual=(_shape(o,_world(o) if marked else None),len(o.data.loop_triangles),_materials(o),
                o.parent.name if o.parent else None)
        if actual!=cfg:raise ValueError('行政楼原屋膜、北蓝幕或弧背旧件不匹配：'+name)
        if marked:old.append(o)
    return old


def _new(c):
    if not c or c.children or set(CFG['parts'])!=set(c.objects.keys()):
        raise ValueError('北蓝幕上应有完整的独立灰顶身、暖屋框和一侧高边。')
    for n,(digest,nf,mats) in CFG['parts'].items():
        o=c.objects[n]
        if (o.type!='MESH' or o.parent or o.constraints or o.modifiers or o.hide_render or o.hide_viewport or
                len(o.data.polygons)!=nf or _shape(o)!=digest or _materials(o,True)!=mats):
            raise ValueError('北蓝幕屋框原位件改变：'+n)
        ed=Counter(tuple(sorted(e)) for f in o.data.polygons for e in f.edge_keys)
        if not ed or set(ed.values())!={2}:raise ValueError('屋框实体未闭合：'+n)
    return c


def _discard(c):
    meshes={o.data for o in c.objects if o.type=='MESH'}
    mats={m for mesh in meshes for m in mesh.materials if m}
    for o in list(c.objects):bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(c)
    for m in meshes:
        if not m.users:bpy.data.meshes.remove(m)
    for m in mats:
        if not m.users:bpy.data.materials.remove(m)


def add_v234_admin_warm_bayed_roof(scene, asset_dir=None):
    if scene.get(PREVIOUS) is not True:raise ValueError('请先验证 V233 整校外饰。')
    if STATE in scene or GROUP in bpy.data.collections or any(n in bpy.data.objects for n in CFG['parts']):
        raise ValueError('行政楼北蓝幕上暖屋框已安装。')
    old=_source(scene)
    q=(Path(asset_dir) if asset_dir else Path(__file__).resolve().parent)/ASSET
    with bpy.data.libraries.load(str(q),link=False) as (a,b):
        if GROUP not in a.collections:raise ValueError('原位快照没有完整安装组。')
        b.collections=[GROUP]
    c=b.collections[0]
    try:
        scene.collection.children.link(c);bpy.context.view_layer.update();_new(c)
        for o in old:o.hide_render=o.hide_viewport=True
        scene[STATE]=True;bpy.context.view_layer.update()
        return c
    except BaseException:
        for o in old:o.hide_render=o.hide_viewport=False
        _discard(c)
        if STATE in scene:del scene[STATE]
        bpy.context.view_layer.update();raise


def restore_v234_admin_warm_bayed_roof(scene):
    if scene.get(STATE) is not True:raise ValueError('本场景未安装行政楼北蓝幕上暖屋框。')
    c=scene.collection.children.get(GROUP)
    bpy.context.view_layer.update();_new(c);old=_source(scene,hidden=True)
    _discard(c)
    for o in old:o.hide_render=o.hide_viewport=False
    del scene[STATE];bpy.context.view_layer.update()
