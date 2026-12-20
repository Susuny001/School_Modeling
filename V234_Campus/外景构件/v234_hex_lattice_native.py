"""One independently reversible exterior lattice. Does not edit the old roof, motif surround or center grille."""
from pathlib import Path
import struct, hashlib
import bpy,bmesh
W=Path(__file__).resolve().parent
NAME='上檐格栅与彩枋 05'
PATCH='六角亭南面外格 · 折角与短接肋'
COL='安装 · 六角亭南面折角外格'
ASSET='六角亭南面折角外格_原位.blend'
TAG='v234_hex_south_lattice'
OLD='d4d2ecbaeb6bd012175e2ffae7afd7d4f96e185efad2b7bb9b2ccbb4e3689909'
NEW='fa185c7fd06324312f9885cfc363dd92b99658271caa3e56bdb677d11eeeea4e'
KEYS=('v234_old_mesh','v234_old_fake_user','v234_patched_shape')
PATCH_FACES={*range(82,96),*range(110,124)}
def _shape(o, mesh=None):
    mesh=o.data if mesh is None else mesh
    h=hashlib.sha256(); h.update(b'v234-hex-lattice:v1\0')
    for r in o.matrix_world:h.update(struct.pack('<4f',*r))
    h.update(struct.pack('<II',len(mesh.vertices),len(mesh.polygons)))
    for v in mesh.vertices:h.update(struct.pack('<3f',*v.co))
    for p in mesh.polygons:
        h.update(struct.pack('<II',p.material_index,len(p.vertices)))
        h.update(struct.pack('<'+'I'*len(p.vertices),*p.vertices))
    for m in mesh.materials:h.update(m.name.encode('utf8')+b'\0')
    return h.hexdigest()
def _mat(m,pbr=None):
    if not m or not m.use_nodes:return False
    n=m.node_tree.nodes.get('Principled BSDF')
    c=(.09530746936798096,.040915198624134064,.028426039963960648,1.)
    return bool(n and tuple(m.diffuse_color)==c and tuple(n.inputs['Base Color'].default_value)==c and abs(n.inputs['Roughness'].default_value-.73)<1e-6 and n.inputs['Metallic'].default_value==0)
def add_v234_hex_south_lattice(scene,asset_dir=None):
    old=scene.objects.get(NAME)
    if scene.get(TAG) or bpy.data.collections.get(COL) or bpy.data.objects.get(PATCH):raise ValueError('六角亭南面折格已经安装或存在同名件')
    if not scene.get('v182_garden_finish') or not scene.get('v200_landscape_ornaments') or not old or old.hide_viewport or old.hide_render or old.type!='MESH' or _shape(old)!=OLD or not _mat(old.data.materials[2]):raise ValueError('六角亭南面原格基准失配')
    if any(old.data.polygons[j].material_index!=2 for j in PATCH_FACES):raise ValueError('原格短筋定位失配')
    if any(k in old for k in KEYS):raise ValueError('六角亭南面旧格已含同名回退键')
    previous=old.data;fake=bool(previous.use_fake_user)
    coll=patched=None
    loaded_materials=set(bpy.data.materials)
    try:
        p=(Path(asset_dir) if asset_dir is not None else W)/ASSET
        with bpy.data.libraries.load(str(p),link=False) as(a,b):
            if COL not in a.collections:raise ValueError('独立折格合集缺失')
            b.collections=[COL]
        coll,=b.collections; new,=coll.objects
        if new.name!=PATCH or new.type!='MESH' or len(new.data.vertices)!=64 or len(new.data.polygons)!=112:raise ValueError('折格原位件失配')
        # Appended identical material may get a Blender numeric suffix while forming the scene.
        if not _mat(new.data.materials[0]):raise ValueError('折格原位材质失配')
        prior_mat=new.data.materials[0]; new.data.materials[0]=old.data.materials[2]
        if _shape(new)!=NEW:raise ValueError('折格原位件签名失配')
        if prior_mat not in loaded_materials and prior_mat.users==0:bpy.data.materials.remove(prior_mat)
        patched=old.data.copy();name=old.data.name
        bm=bmesh.new()
        try:
            bm.from_mesh(patched)
            bm.faces.ensure_lookup_table();bm.faces.index_update()
            bmesh.ops.delete(bm,geom=[bm.faces[j] for j in sorted(PATCH_FACES)],context='FACES_ONLY')
            bm.to_mesh(patched)
        finally:bm.free()
        if len(patched.polygons)!=len(old.data.polygons)-28:raise ValueError('原格仅可撤下指定局部短筋')
        committedShape=_shape(old,patched)
        scene.collection.children.link(coll)
        previous.use_fake_user=True;old.data=patched
        old['v234_old_mesh']=name
        old['v234_old_fake_user']=fake
        old['v234_patched_shape']=committedShape
        scene[TAG]=True
        return new
    except Exception:
        if old.data==patched:old.data=previous
        previous.use_fake_user=fake
        for key in KEYS:
            if key in old:del old[key]
        if TAG in scene:del scene[TAG]
        if coll is not None:
            for x in list(coll.objects):
                d=x.data;bpy.data.objects.remove(x,do_unlink=True)
                if d.users==0:bpy.data.meshes.remove(d)
            bpy.data.collections.remove(coll,do_unlink=True)
        if patched is not None and patched.users==0:bpy.data.meshes.remove(patched)
        for d in set(bpy.data.materials)-loaded_materials:
            if d.users==0:bpy.data.materials.remove(d)
        raise
def restore_v234_hex_south_lattice(scene):
    if not scene.get(TAG):return False
    old=scene.objects.get(NAME);new=scene.objects.get(PATCH);coll=bpy.data.collections.get(COL)
    before=bpy.data.meshes.get(old.get('v234_old_mesh','')) if old else None
    if old is None or new is None or coll is None or before is None:raise ValueError('独立回退缺少原格或折格')
    if any(k not in old for k in KEYS) or _shape(old,before)!=OLD or _shape(old)!=old['v234_patched_shape'] or _shape(new)!=NEW or not _mat(before.materials[2]) or new.data.materials[0] != before.materials[2]:
        raise ValueError('折格或原格在安装后有改动，拒绝自动丢弃。')
    fake=bool(old['v234_old_fake_user'])
    current=old.data;old.data=before
    for key in KEYS:del old[key]
    before.use_fake_user=fake
    d=new.data;bpy.data.objects.remove(new,do_unlink=True)
    bpy.data.collections.remove(coll,do_unlink=True)
    if d.users==0:bpy.data.meshes.remove(d)
    if current.users==0:bpy.data.meshes.remove(current)
    del scene[TAG]
    return True
