"""V232 restores only the purple-brown ornamental crown of one existing garden tree."""
from pathlib import Path
from hashlib import sha256
from struct import pack
import json,re
import bpy
from mathutils import Vector
D={'nativeOriginalName': 'Tree_000132__2b9a0b87', 'nativeOriginalShape': '03ead0f51766eddd7a8585bf0e1a57bb25c2b28889270e747f6bb93779e36877', 'nativeNewShape': 'ff40fbf7f50913577452e80f1939a100033cf5e0878bab54e03bb5d1ca70e73c', 'nativeOriginalSlots': ['tree_trunk', 'tree_leaf'], 'cFaces': [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111], 'tFaces': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], 'cVerts': [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59], 'tVerts': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17], 'snapshotSHA': '808923310d4bbb463fbdcf5af7165f671a8f95f3c9de320600ac4aa3f450ca92', 'factors': [[0.04100000113248825, 0.029999999329447746, 0.0364999994635582, 1.0], 0.8100000023841858, 0.0, 1.0, 0.0, 0.0]}
STATE='v232_west_inner_tree_crown'
ASSET='西南内园石盘旁紫褐窄树冠_原位.blend'
SNAP='V232 · 西南内园紫褐窄原树冠'
MAT='V232 · 内园暗紫褐叶'
MESH='V232 · 内园一株原树的窄冠'

def shape(m,matrix):
    h=sha256()
    for v in m.vertices:h.update(pack('<3f',*(matrix@v.co)))
    for p in m.polygons:
        h.update(pack('<I',len(p.vertices)))
        h.update(pack('<'+'I'*len(p.vertices),*p.vertices))
    return h.hexdigest()

def _base(old):
    bpy.context.view_layer.update()
    if not old or old.type!='MESH' or old.hide_render or old.hide_viewport or old.modifiers:
        raise ValueError('原树无可替换的可见冠部。')
    if (shape(old.data,old.matrix_world)!=D['nativeOriginalShape'] or old.data.users>2 or
        [re.sub(r'\.\d{3}$','',m.name) for m in old.data.materials]!=D['nativeOriginalSlots'] or
        any(old.data.polygons[i].material_index!=0 for i in D['tFaces']) or
        any(old.data.polygons[i].material_index!=1 for i in D['cFaces'])):
        raise ValueError('原树冠位置/网格/原叶干材质分区不一致。')
    return old.data

def _mat(m):
    n=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes else None
    if n is None:return None
    keys=('Base Color','Roughness','Metallic','Alpha','Transmission Weight','Emission Strength')
    if any(n.inputs[k].is_linked for k in keys):return None
    return [list(n.inputs[keys[0]].default_value),*[n.inputs[k].default_value for k in keys[1:]]]

def _verify(o):
    if (o is None or o.name!=SNAP or o.type!='MESH' or o.parent or o.constraints or o.modifiers or
        tuple(o.location)!=(0.,0.,0.) or tuple(o.rotation_euler)!=(0.,0.,0.) or tuple(o.scale)!=(1.,1.,1.) or
        tuple(o.delta_location)!=(0.,0.,0.) or tuple(o.delta_rotation_euler)!=(0.,0.,0.) or tuple(o.delta_scale)!=(1.,1.,1.) or
        shape(o.data,o.matrix_world)!=D['snapshotSHA'] or len(o.data.materials)!=1 or
        o.data.materials[0].name!=MAT or _mat(o.data.materials[0])!=D['factors']):
        raise ValueError('窄冠原位快照的位置、封闭网格或颜色已改。')

def add_v232_west_inner_tree_crown(scene,asset_dir=None):
    if STATE in scene or SNAP in bpy.data.objects or MAT in bpy.data.materials or MESH in bpy.data.meshes:
        raise ValueError('西南内园的这株树冠已安装。')
    t=scene.objects.get(D['nativeOriginalName']);old=_base(t)
    p=(Path(asset_dir)if asset_dir else Path(__file__).resolve().parent)/ASSET
    if not p.is_file():raise ValueError('缺少原位树冠 .blend。')
    with bpy.data.libraries.load(str(p),link=False) as (src,dst):
        if SNAP not in src.objects:raise ValueError('快照中没有已核实的树冠实体。')
        dst.objects=[SNAP]
    o,=dst.objects
    temp=None;om=o.data if o else None;mat=om.materials[0] if om and len(om.materials)==1 else None
    prev=bool(old.use_fake_user)
    try:
        _verify(o)
        temp=old.copy();temp.name=MESH;temp.use_fake_user=False
        transform=t.matrix_world.inverted()
        for i,j in enumerate(D['cVerts']):temp.vertices[j].co=transform @ o.data.vertices[i].co
        temp.materials.append(mat)
        for j in D['cFaces']:temp.polygons[j].material_index=2
        temp.update()
        if shape(temp,t.matrix_world)!=D['nativeNewShape'] or any(tuple(temp.vertices[j].co)!=tuple(old.vertices[j].co) for j in D['tVerts']):
            raise ValueError('既有树干与新冠无法原位重合。')
        old.use_fake_user=True;t.data=temp
        scene[STATE]=json.dumps({'old':old.name,'hadFakeUser':prev})
        return t
    except BaseException:
        if temp is not None and t.data==temp:t.data=old
        if STATE in scene:del scene[STATE]
        old.use_fake_user=prev
        if temp is not None and not temp.users:bpy.data.meshes.remove(temp)
        raise
    finally:
        if o is not None:bpy.data.objects.remove(o,do_unlink=True)
        if om is not None and not om.users:bpy.data.meshes.remove(om)
        if mat is not None and not mat.users:bpy.data.materials.remove(mat)

def restore_v232_west_inner_tree_crown(scene):
    if STATE not in scene: return False
    x=json.loads(scene[STATE]);old=bpy.data.meshes.get(x['old']);t=scene.objects.get(D['nativeOriginalName'])
    if old is None or t is None or t.type!='MESH' or t.data.name!=MESH or shape(old,t.matrix_world)!=D['nativeOriginalShape'] or shape(t.data,t.matrix_world)!=D['nativeNewShape']:
        raise ValueError('原树或现树冠已经另行编辑；不能安全自动还原。')
    m=t.data;mat=m.materials[2]
    if _mat(mat)!=D['factors'] or any(m.polygons[i].material_index!=2 for i in D['cFaces']) or any(m.polygons[i].material_index!=0 for i in D['tFaces']):
        raise ValueError('现树冠材质已经改变；不能安全自动还原。')
    t.data=old;old.use_fake_user=x['hadFakeUser'];del scene[STATE]
    if not m.users:bpy.data.meshes.remove(m)
    if mat and not mat.users:bpy.data.materials.remove(mat)
    return True
