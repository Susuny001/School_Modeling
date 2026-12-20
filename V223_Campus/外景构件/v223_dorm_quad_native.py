"""Use the small-square paver finish on exactly the original courtyard top."""
from pathlib import Path
import hashlib
import json
import struct
import bpy

QUAD_ASSET = '宿舍方格庭院旧铺小方砖饰面_原位.blend'
QUAD_GROUP = 'V223 · 方庭浅砖与深点砖'
QUAD_MATERIAL = 'V223 · 折角宿舍方庭小方砖'
QUAD_STATE = 'v223_dorm_quad_existing_paver_finish'
QUAD_CONFIG = {'native': {'GroundSurface_000276__c399b882': {'sha': '3d93e6eafffcc6987053bbd4e32f6f020a280b7e057917291b14b67fd9fdb917', 'materials': [{'name': 'plaza_light', 'color': [0.7605245113372803, 0.7083757519721985, 0.5711248517036438, 1.0], 'roughness': 0.4000000059604645, 'metallic': 0.0}]}, 'GroundSurface_000277__3c684a66': {'sha': '9dac54bfe0454bb5d0a95e7a1f74c0a84f6faba362aec04f2187aeda931e0cf4', 'materials': [{'name': 'curb', 'color': [0.4969329833984375, 0.4793201684951782, 0.42869049310684204, 1.0], 'roughness': 0.4000000059604645, 'metallic': 0.0}]}}, 'object': 'GroundSurface_000276__c399b882', 'nativeTop': [3, 4, 5]}
QUAD_GROUP_SHA = '87be3c98fc087bedf7d4429c9ad74a17daae631ff2fc7a8cbc558139880ea9fc'
QUAD_PREVIOUS = ('v222_southwest_lawn_shallow_stones', 'v222_admin_false_roof_box_hidden')


def quad_stem(s):
    a,b,c=s.rpartition('.')
    return a if b and c.isdecimal() else s


def quad_world_shape(obj, norm=()):
    h=hashlib.sha256()
    for v in obj.data.vertices:h.update(struct.pack('<3f',*(obj.matrix_world@v.co)))
    for f in obj.data.polygons:h.update(struct.pack('<'+'I'*(len(f.vertices)+1),*f.vertices,0 if f.index in norm else f.material_index))
    return h.hexdigest()


def _val(q):
    if q is None or isinstance(q,(str,float,int,bool)):return q
    try:return list(q)
    except TypeError:return None


def quad_group_digest(t):
    data=[]
    for n in sorted(t.nodes,key=lambda n:n.name):
        vals={k:getattr(n,k) for k in ('operation','use_clamp','interpolation_type','clamp','blend_type') if hasattr(n,k)}
        inputs=[(s.identifier,_val(getattr(s,'default_value',None))) for s in n.inputs]
        data.append((n.name,n.bl_idname,vals,inputs))
    bs=[(x.name,x.in_out,x.socket_type,_val(getattr(x,'default_value',None))) for x in t.interface.items_tree if x.item_type=='SOCKET']
    links=sorted((e.from_node.name,e.from_socket.identifier,e.to_node.name,e.to_socket.identifier) for e in t.links)
    return hashlib.sha256(json.dumps([data,bs,links],ensure_ascii=False,separators=(',',':'),sort_keys=True).encode()).hexdigest()


def quad_guard(scene):
    if not all(scene.get(s) is True for s in QUAD_PREVIOUS):
        raise ValueError('请先加载 V222 原园景饰面。')
    S=QUAD_CONFIG
    bpy.context.view_layer.update()
    approved={}
    for key,d in S['native'].items():
        o=scene.objects.get(key)
        if o is None or o.type!='MESH' or o.hide_viewport or o.hide_render or o.modifiers:
            raise ValueError('原庭院铺面或路缘缺失：'+key)
        if quad_world_shape(o)!=d['sha'] or len(o.data.materials)!=len(d['materials']):
            raise ValueError('原庭院几何或材质槽不符：'+key)
        for m,r in zip(o.data.materials,d['materials'],strict=True):
            if (m is None or quad_stem(m.name)!=r['name'] or list(m.diffuse_color)!=r['color'] or
                m.metallic!=r['metallic'] or m.roughness!=r['roughness']):
                raise ValueError('原庭院铺面或路缘材质不符：'+key)
        approved[key]=o
    out=approved[S['object']]
    mat=out.data.materials[0]
    n=mat.node_tree.nodes.get('Principled BSDF') if mat.node_tree else None
    if n is None or n.inputs['Base Color'].is_linked:
        raise ValueError('原素铺色槽已接入其他效果。')
    return out


def quad_new_material(original,g):
    p=original.copy();p.name=QUAD_MATERIAL;p.use_fake_user=False
    try:
        t=p.node_tree;n=t.nodes['Principled BSDF']
        if n.inputs['Base Color'].is_linked:
            raise ValueError('原铺色槽不再是已核的常量。')
        c=t.nodes.new('ShaderNodeGroup');c.name='V223 · 小方砖颜色';c.label='仅庭院已铺顶面；无位移';c.node_tree=g;c.location=(70,290)
        t.links.new(c.outputs['砖面线性色'],n.inputs['Base Color'])
        return p
    except BaseException:
        bpy.data.materials.remove(p,do_unlink=True)
        raise


def add_v223_dorm_quad_pavers(scene, asset_dir):
    if scene.get(QUAD_STATE) or any(quad_stem(g.name)==QUAD_GROUP for g in bpy.data.node_groups) or any(quad_stem(m.name)==QUAD_MATERIAL for m in bpy.data.materials):
        raise ValueError('已安装 V223 方庭砖面。')
    o=quad_guard(scene);original=o.data.materials[0];top=QUAD_CONFIG['nativeTop'];slots=tuple(p.material_index for p in o.data.polygons)
    A=Path(asset_dir)/QUAD_ASSET;m=None;g=None
    try:
        with bpy.data.libraries.load(str(A),link=False) as (a,b):
            if QUAD_GROUP not in a.node_groups:
                raise ValueError('快照不含已核原位程序砖面。')
            b.node_groups=[QUAD_GROUP]
        g,=b.node_groups
        if g is None or quad_group_digest(g)!=QUAD_GROUP_SHA:
            raise ValueError('方砖材质组签名不符。')
        m=quad_new_material(original,g)
        o.data.materials.append(m)
        for j in top:o.data.polygons[j].material_index=1
        assert quad_world_shape(o,top)==QUAD_CONFIG['native'][o.name]['sha']
        scene[QUAD_STATE]=True
        return m
    except BaseException:
        if QUAD_STATE in scene:del scene[QUAD_STATE]
        for f,owner in zip(o.data.polygons,slots,strict=True):f.material_index=owner
        if len(o.data.materials)>1:o.data.materials.pop(index=1)
        if m is not None:bpy.data.materials.remove(m,do_unlink=True)
        if g is not None:bpy.data.node_groups.remove(g,do_unlink=True)
        raise


def restore_v223_dorm_quad_pavers(scene):
    """Restore the old material slots after a later install guard fails."""
    if scene.get(QUAD_STATE) is not True:
        raise ValueError('未安装 V223 方庭砖面。')
    S=QUAD_CONFIG
    o=scene.objects.get(S['object'])
    top=tuple(S['nativeTop'])
    d=o.data if o and o.type=='MESH' else None
    if d is None or len(d.materials)!=2 or quad_stem(d.materials[1].name)!=QUAD_MATERIAL:
        raise ValueError('当前方庭材质槽不再是 V223。')
    if tuple(f.index for f in d.polygons if f.material_index)!=top or quad_world_shape(o,top)!=S['native'][o.name]['sha']:
        raise ValueError('当前方庭原位顶面不再匹配。')
    m=d.materials[1];n=m.node_tree.nodes.get('V223 · 小方砖颜色');g=n.node_tree if n else None
    if g is None or quad_group_digest(g)!=QUAD_GROUP_SHA:
        raise ValueError('当前砖面节点组已被另行修改。')
    for k in top:d.polygons[k].material_index=0
    d.materials.pop(index=1)
    if m.users==0:bpy.data.materials.remove(m)
    g.use_fake_user=False
    if g.users==0:bpy.data.node_groups.remove(g)
    del scene[QUAD_STATE]
