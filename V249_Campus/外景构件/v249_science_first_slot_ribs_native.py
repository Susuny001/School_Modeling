"""Exact signed additions to the existing sealed first roof slot's exterior floor."""
from pathlib import Path
import bpy,hashlib,struct
ASSET="科学楼首槽北段两道横肋_原位.blend"
COL="V249 · 科学楼首槽北段两道横肋"
STATE="v249_science_first_slot_ribs"
PARTS={'source': {'name': 'V219 · 原科学楼连续屋面与首段封底槽', 'sha': '701f4ceea6cedd0094ed55002638154b9cb5aa46f9c4142179b8ea3a3f6e96ca', 'mat': ['roof', 'V239 · 科学楼既有长屋面灰卷材饰面']}, 'parts': {'V249_ScienceFirstSlotPaleRib': {'p': [[73.15499877929688, -30.4375, 16.599849700927734], [76.4540023803711, -30.4375, 16.599849700927734], [76.4540023803711, -30.24250030517578, 16.599849700927734], [73.15499877929688, -30.24250030517578, 16.599849700927734], [73.15499877929688, -30.4375, 16.851999282836914], [76.4540023803711, -30.4375, 16.820999145507812], [76.4540023803711, -30.24250030517578, 16.820999145507812], [73.15499877929688, -30.24250030517578, 16.851999282836914]], 't': [[0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], 'mat': 'V249_ScienceFirstSlotPaleRib · original-roof-tone'}, 'V249_ScienceFirstSlotDarkRib': {'p': [[73.15499877929688, -33.441001892089844, 16.599849700927734], [76.4540023803711, -33.441001892089844, 16.599849700927734], [76.4540023803711, -33.319000244140625, 16.599849700927734], [73.15499877929688, -33.319000244140625, 16.599849700927734], [73.15499877929688, -33.441001892089844, 16.820999145507812], [76.4540023803711, -33.441001892089844, 16.788999557495117], [76.4540023803711, -33.319000244140625, 16.788999557495117], [73.15499877929688, -33.319000244140625, 16.820999145507812]], 't': [[0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], 'mat': 'V249_ScienceFirstSlotDarkRib · original-roof-tone'}}, 'materials': {'V249_ScienceFirstSlotPaleRib · original-roof-tone': {'rgba': [0.176, 0.167, 0.141, 1], 'roughness': 0.78}, 'V249_ScienceFirstSlotDarkRib · original-roof-tone': {'rgba': [0.049, 0.045, 0.037, 1], 'roughness': 0.83}}}
def _sig(o):
    h=hashlib.sha256()
    for v in o.data.vertices:h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
    for f in o.data.polygons:h.update(struct.pack(f'<{len(f.vertices)+1}I',*f.vertices,f.material_index))
    return h.hexdigest()
def _source(scene):
    s=PARTS['source'];o=scene.objects.get(s['name'])
    if (not all(scene.get(k) is True for k in ('v219_science_long_slot_roof','v239_science_long_roof_wear','v248_science_dome_short_bend'))
        or not o or o.type!='MESH' or o.hide_render or o.hide_viewport or _sig(o)!=s['sha']
        or [v.name for v in o.data.materials]!=s['mat']):
        raise ValueError('已经核实的封闭槽底或其既有饰面不匹配。')
def _valid(c):
    if not c or c.hide_render or c.hide_viewport or c.children or set(c.objects.keys())!=PARTS['parts'].keys():return False
    for o in c.objects:
        q=PARTS['parts'][o.name]
        if o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or o.parent or not o.matrix_basis.is_identity:return False
        if [list(v.co)for v in o.data.vertices]!=q['p'] or [list(v.vertices)for v in o.data.polygons]!=q['t'] or len(o.data.materials)!=1:return False
        m=o.data.materials[0]; d=PARTS['materials'][q['mat']]; node=m.node_tree.nodes.get('Principled BSDF')if m.node_tree else None
        if not node or any(node.inputs[k].is_linked for k in ('Base Color','Roughness','Metallic')):return False
        if m.name!=q['mat'] or any(abs(a-b)>1e-6 for a,b in zip(m.diffuse_color,d['rgba'])) or any(abs(a-b)>1e-6 for a,b in zip(node.inputs['Base Color'].default_value,d['rgba'])):return False
        if not (abs(node.inputs['Roughness'].default_value-d['roughness'])<1e-6 and node.inputs['Metallic'].default_value==0):return False
    return True
def _remove(c):
    ms=[];ts=set()
    for o in list(c.objects):
        m=o.data
        if m:ms.append(m);ts.update(m.materials)
        bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(c)
    for m in ms:
        if not m.users:bpy.data.meshes.remove(m)
    for m in ts:
        if m and not m.users and m.name.startswith('V249_ScienceFirstSlot'):bpy.data.materials.remove(m)
def add_v249_science_first_slot_ribs(scene,asset_dir=None):
    bpy.context.view_layer.update(); _source(scene)
    if scene.get(STATE) or bpy.data.collections.get(COL) or any(n in bpy.data.objects for n in PARTS['parts']):return False
    for o in scene.objects:
        if o.type!='MESH':continue
        pts=[o.matrix_world@v.co for v in o.data.vertices] if len(o.data.vertices)<=24 else []
        if not pts:continue
        lo=[min(p[i]for p in pts)for i in range(3)];hi=[max(p[i]for p in pts)for i in range(3)]
        if (lo[0]>72.8 and hi[0]<76.8 and hi[0]-lo[0]>2.2 and lo[2]>16.45 and hi[2]<17.05 and
            any(lo[1]>y-.48 and hi[1]<y+.48 for y in (-30.34,-33.38))):
            return False
    p=Path(asset_dir)if asset_dir is not None else Path(__file__).resolve().parent
    c=None
    try:
        with bpy.data.libraries.load(str(p/ASSET),link=False)as(a,b):
            if COL not in a.collections:raise ValueError('缺少原位屋面件。')
            b.collections=[COL]
        c=b.collections[0]
        if not _valid(c):raise ValueError('屋面件偏离签名。')
        scene.collection.children.link(c);scene[STATE]=True
        return True
    except BaseException:
        if c:_remove(c)
        raise
def restore_v249_science_first_slot_ribs(scene,asset_dir=None):
    bpy.context.view_layer.update();_source(scene)
    c=scene.collection.children.get(COL)
    if not scene.get(STATE) or not _valid(c) or any(len(o.users_collection)!=1 or o.data.users!=1 or o.data.materials[0].users!=1 for o in c.objects):
        return False
    _remove(c);del scene[STATE];return True
