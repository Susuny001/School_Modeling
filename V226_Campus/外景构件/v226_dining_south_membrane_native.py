"""Reversible V226 gray roofing courses on the nine original south faces."""
from hashlib import sha256
from struct import pack
import bpy

STATE="v226_dining_south_membrane"
NAME="V226 · 食堂南翼灰色卷材屋面"
ASSET="食堂南翼原屋面灰色卷材_原位.blend"
D={'guard': {'name': 'HALL130__roof', 'n': 174, 'ni': 324, 'ph': 395684839, 'ih': 1158834296}, 'oldPbr': {'baseColorFactor': [0.3613067865371704, 0.34670406579971313, 0.30054378509521484, 1], 'metallicFactor': 0, 'roughnessFactor': 0.7400000095367432}, 'rows': [4, 13, 15, 26, 29, 30, 31, 32, 38], 'native': {'source': 'FlatWings__62424d77', 'oldMat': 'HALL130__roof', 'sha': '50564ba15cd92c0c3e211b2ccd18ad1ef270b2d09da8e7b5791034b67bef4901', 'parent': 'Roofs__fb3d1307', 'verts': 58, 'tri': 108, 'polygons': {'4': 25, '13': 28, '15': 31, '26': 27, '29': 33, '30': 32, '31': 29, '32': 30, '38': 26}, 'color': [0.3613067865371704, 0.34670406579971313, 0.30054378509521484, 1.0], 'nodeBase': [['Principled BSDF', [0.3613067865371704, 0.34670406579971313, 0.30054378509521484, 1.0], 0, 0.7400000095367432]]}, 'z': 11.4, 'phase': 0.29, 'period': 0.85, 'inner': 0.013, 'outer': 0.034, 'blend': 0.86, 'target': [0.178, 0.194, 0.2], 'seamDepth': 0.038, 'bandDepth': 0.007}
BASE=D['native']
AFFECTED=tuple(sorted(BASE['polygons'].values()))


def roof_membrane_shape(o):
    m=o.data
    m.calc_loop_triangles()
    sig=sha256()
    for v in m.vertices: sig.update(pack('<3f', *(o.matrix_world @ v.co)))
    for t in m.loop_triangles: sig.update(pack('<3I', *t.vertices))
    return sig.hexdigest(),len(m.vertices),len(m.loop_triangles)


def roof_membrane_guard(scene):
    if scene.get(STATE) or NAME in bpy.data.materials:
        raise ValueError("食堂南翼原坪饰面已经安装。")
    bpy.context.view_layer.update()
    o=scene.objects.get(BASE['source'])
    if (o is None or o.type!='MESH' or o.data.users!=1 or o.hide_viewport or o.hide_render or
        roof_membrane_shape(o)!=(BASE['sha'],BASE['verts'],BASE['tri'])):
        raise ValueError("食堂南翼原屋面网格未通过。")
    if len(o.data.materials)!=1 or o.data.materials[0].name!=BASE['oldMat'] or any(p.material_index for p in o.data.polygons):
        raise ValueError("食堂原屋面材料槽未通过。")
    mat=o.data.materials[0]
    sockets=[n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'] if mat.use_nodes else []
    if (len(sockets)!=1 or list(sockets[0].inputs['Base Color'].default_value)!=BASE['color'] or
        sockets[0].inputs['Base Color'].is_linked or abs(sockets[0].inputs['Roughness'].default_value-D['oldPbr']['roughnessFactor'])>1e-7):
        raise ValueError("食堂原屋面基础颜色未通过。")
    return o,mat


def _material(src):
    dest=src.copy();dest.name=NAME
    try:
        nt=dest.node_tree;ns=nt.nodes;ls=nt.links
        def socket(i,k,v):
            if hasattr(v,'node'):ls.new(v,i.inputs[k])
            else:i.inputs[k].default_value=v
        def math(op,a,b=None,label=None):
            n=ns.new('ShaderNodeMath'); n.operation=op
            if label:n.label=label
            socket(n,0,a)
            if b is not None:socket(n,1,b)
            return n.outputs[0]
        p=ns.new('ShaderNodeNewGeometry').outputs['Position']
        xyz=ns.new('ShaderNodeSeparateXYZ');ls.new(p,xyz.inputs[0])
        x,y,_=xyz.outputs
        u=math('MULTIPLY',math('ADD',x,y),.7071067812,'沿卷材方向')
        q=math('ADD',math('MULTIPLY',math('SUBTRACT',y,x),.7071067812/D['period']),D['phase'],'沿卷材条带')
        j=math('ABSOLUTE',math('SUBTRACT',math('FRACT',math('ADD',q,.5)),.5))
        z=ns.new('ShaderNodeMapRange');z.interpolation_type='SMOOTHSTEP';z.clamp=True
        ls.new(j,z.inputs['Value']);z.inputs['From Min'].default_value=D['inner'];z.inputs['From Max'].default_value=D['outer']
        z.inputs['To Min'].default_value=1.;z.inputs['To Max'].default_value=0.
        band=math('MULTIPLY',math('SINE',math('ADD',math('MULTIPLY',math('FLOOR',q),1.31),math('MULTIPLY',math('SINE',math('MULTIPLY',u,.59)),.33))),D['bandDepth'])
        bump=math('SUBTRACT',band,math('MULTIPLY',z.outputs[0],D['seamDepth']))
        out=ns.new('ShaderNodeCombineColor')
        for i,(c,old) in enumerate(zip(D['target'],BASE['color'])):
            ls.new(math('ADD',math('MULTIPLY',bump,D['blend']),D['blend']*c+(1-D['blend'])*old),out.inputs[i])
        bs=[n for n in ns if n.type=='BSDF_PRINCIPLED'][0];ls.new(out.outputs[0],bs.inputs['Base Color'])
        dest.diffuse_color=tuple(D['blend']*a+(1-D['blend'])*b for a,b in zip(D['target'],BASE['color']))+(1.,)
        return dest
    except BaseException:
        bpy.data.materials.remove(dest)
        raise


def add_v226_dining_south_membrane(scene,asset_dir=None):
    """Reuse original world coordinates and only reassign the signed faces."""
    o,src=roof_membrane_guard(scene);new=_material(src);m=o.data
    try:
        m.materials.append(new)
        for i in AFFECTED:m.polygons[i].material_index=1
        scene[STATE]=True
    except BaseException:
        for i in AFFECTED:m.polygons[i].material_index=0
        if len(m.materials)==2:m.materials.pop(index=1)
        if new.users==0:bpy.data.materials.remove(new)
        if STATE in scene:del scene[STATE]
        raise
    return o


def restore_v226_dining_south_membrane(scene):
    if scene.get(STATE) is not True:
        raise ValueError("食堂南屋面饰面尚未安装。")
    o=scene.objects.get(BASE['source'])
    if (o is None or o.type!='MESH' or len(o.data.materials)!=2 or
        o.data.materials[1].name!=NAME or tuple(p.index for p in o.data.polygons if p.material_index)!=AFFECTED):
        raise ValueError("食堂原位材料关系未通过。")
    m=o.data;new=m.materials[1]
    for i in AFFECTED:m.polygons[i].material_index=0
    m.materials.pop(index=1)
    del scene[STATE]
    if new.users==0:bpy.data.materials.remove(new)
    return o
