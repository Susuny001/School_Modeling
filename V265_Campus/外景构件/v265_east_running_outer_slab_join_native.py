"""Reversible reshape of the original outer eastern track slab; no new slab or ground."""
from pathlib import Path
import hashlib
import json
import struct
import bpy
from mathutils import Vector

STATE="v265_east_running_outer_slab_join"
ASSET="跑道东弯原红铺外缘_原位.blend"
ASSET_SHA="9d21c14024b2f7728139ca59ca9a09034d10d8d433fb450707c4f1ca7d53cd84"
SPEC={'track': 'GroundSurface_000691__9d653a63', 'before': '29f29d25e78d4881dfd12034b82e9a0375b5377372c89d4516a0c7f8bb177b23', 'after': 'a4e74b7991694ea4160e43724707e794d7afbf8c94cce94ad3b2c7f13a318236', 'mat': ('track', [0.2158605009317398, 0.03688944876194, 0.0423114113509655, 1.0], 0.7400000095367432, 0.0), 'edits': [[404, 64.69999694824219, 247.0, 0.019999999552965164, 247.27273559570312], [405, 64.69999694824219, 247.0, 0.020961537957191467, 247.27273559570312], [406, 64.69999694824219, 247.0, 0.11999998986721039, 247.27273559570312], [407, 64.69999694824219, 247.08172607421875, 0.019999999552965164, 247.35179138183594], [408, 64.69999694824219, 247.08172607421875, 0.11999998986721039, 247.35179138183594], [420, 64.88182067871094, 247.0, 0.019999999552965164, 247.3126220703125], [421, 64.88182067871094, 247.0, 0.11999998986721039, 247.3126220703125], [432, 65.10787963867188, 247.0203399658203, 0.019999999552965164, 247.36573791503906], [433, 65.10787963867188, 247.0203399658203, 0.11999998986721039, 247.36573791503906], [440, 65.33369445800781, 247.08135986328125, 0.019999999552965164, 247.4226531982422], [441, 65.33369445800781, 247.08135986328125, 0.11999998986721039, 247.4226531982422], [448, 65.55902862548828, 247.1829833984375, 0.019999999552965164, 247.48321533203125], [449, 65.55902862548828, 247.1829833984375, 0.11999998986721039, 247.48321533203125], [460, 65.78363800048828, 247.32508850097656, 0.019999999552965164, 247.54727172851562], [461, 65.78363800048828, 247.32508850097656, 0.11999998986721039, 247.54727172851562], [464, 65.9000015258789, 247.42002868652344, 0.019999999552965164, 247.58189392089844], [465, 65.9000015258789, 247.42002868652344, 0.06796851754188538, 247.58189392089844], [466, 65.9000015258789, 247.42002868652344, 0.11999998986721039, 247.58189392089844], [486, 66.01978302001953, 247.50755310058594, 0.019999999552965164, 247.6185302734375], [487, 66.01978302001953, 247.50755310058594, 0.11999998986721039, 247.6185302734375], [494, 66.26814270019531, 247.73016357421875, 0.019999999552965164, 247.69769287109375], [495, 66.26814270019531, 247.73016357421875, 0.11999998986721039, 247.69769287109375], [506, 66.514892578125, 247.99267578125, 0.019999999552965164, 247.78054809570312], [507, 66.514892578125, 247.99267578125, 0.11999998986721039, 247.78054809570312], [514, 66.75975799560547, 248.29481506347656, 0.019999999552965164, 247.86683654785156], [515, 66.75975799560547, 248.29481506347656, 0.11999998986721039, 247.86683654785156], [522, 67.00249481201172, 248.63626098632812, 0.019999999552965164, 247.956298828125], [523, 67.00249481201172, 248.63626098632812, 0.11999998986721039, 247.956298828125], [534, 67.24283599853516, 249.01666259765625, 0.019999999552965164, 248.0486297607422], [535, 67.24283599853516, 249.01666259765625, 0.11999998986721039, 248.0486297607422], [538, 67.25, 249.029296875, 0.019999999552965164, 248.0514373779297], [539, 67.25, 249.029296875, 0.11698485910892487, 248.0514373779297], [540, 67.25, 249.029296875, 0.11999998986721039, 248.0514373779297], [578, 68.385498046875, 249.43557739257812, 0.019999999552965164, 248.536376953125], [579, 68.385498046875, 249.43557739257812, 0.11999998986721039, 248.536376953125], [586, 69.5419692993164, 249.892578125, 0.019999999552965164, 249.10565185546875], [587, 69.5419692993164, 249.892578125, 0.11999998986721039, 249.10565185546875], [598, 70.68286895751953, 250.38717651367188, 0.019999999552965164, 249.7333221435547], [599, 70.68286895751953, 250.38717651367188, 0.11999998986721039, 249.7333221435547], [606, 71.80696868896484, 250.91883850097656, 0.019999999552965164, 250.40768432617188], [607, 71.80696868896484, 250.91883850097656, 0.11999998986721039, 250.40768432617188], [614, 72.91307830810547, 251.48699951171875, 0.019999999552965164, 251.11758422851562], [615, 72.91307830810547, 251.48699951171875, 0.11999998986721039, 251.11758422851562], [626, 74.0, 252.09103393554688, 0.019999999552965164, 251.85244750976562], [627, 74.0, 252.09103393554688, 0.11999998986721039, 251.85244750976562], [634, 75.06658172607422, 252.73031616210938, 0.019999999552965164, 252.60243225097656], [635, 75.06658172607422, 252.73031616210938, 0.11999998986721039, 252.60243225097656], [646, 76.1116714477539, 253.40415954589844, 0.019999999552965164, 253.3583526611328], [647, 76.1116714477539, 253.40415954589844, 0.11999998986721039, 253.3583526611328]], 'support': {'ground': {'object': 'GroundSurface_000001__b59cbc13', 'faces': 49219, 'rows': [23619, 23620, 23621, 23622, 23623, 23624, 23625, 23626, 23627, 23628, 23629, 23631, 23632, 23633, 23634, 23635, 23636, 23637, 23638, 23639, 23640, 23641, 23642, 23643, 23644, 23645, 23646, 23650, 23651, 23652, 23653, 23654, 23655], 'seal': '1fe26333df8201734f94e5ed8ad0335258752d46d47cd31b8f6f054ddabb249c'}, 'track_apron': {'object': 'GroundSurface_000690__945ded86', 'faces': 76, 'rows': [], 'seal': '3b656218a48946127bd8de2e2f650e48e633bdb59b2b838d3843feb0452d50f7'}}}

def matrix(o):
    return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis.copy()

def geom_sig(o,m=None):
    m=o.data if m is None else m
    T=matrix(o)
    h=hashlib.sha256()
    h.update(struct.pack("<II",len(m.vertices),len(m.polygons)))
    for v in m.vertices:h.update(struct.pack("<3f",*(T@v.co)))
    for q in m.polygons:
        h.update(struct.pack("<"+"I"*(len(q.vertices)+2),len(q.vertices),int(q.use_smooth),*q.vertices))
    return h.hexdigest()

def shape_material(m):
    if len(m.materials)!=1 or any(q.material_index for q in m.polygons):
        raise ValueError("外缘原材质槽已改变")
    v=m.materials[0]
    if not v.use_nodes:raise ValueError("原路面未用既有材质")
    p=[n for n in v.node_tree.nodes if n.type=="BSDF_PRINCIPLED"]
    if len(p)!=1:raise ValueError("原路面已有新节点")
    s=[p[0].inputs[k]for k in ("Base Color","Roughness","Metallic")]
    if any(x.is_linked for x in s):raise ValueError("原路面已有新输入")
    return (v.name,list(s[0].default_value),float(s[1].default_value),float(s[2].default_value))

def witness_sig(o,key):
    if key=="ground":
        # The corresponding original receiver faces; ignore unrelated whole-campus terrain.
        h=hashlib.sha256();ma=matrix(o)
        for i in SPEC["support"][key]["rows"]:
            p=o.data.polygons[i]
            h.update(struct.pack("<II",i,len(p.vertices)))
            for j in p.vertices:h.update(struct.pack("<3f",*(ma@o.data.vertices[j].co)))
        return h.hexdigest()
    return geom_sig(o)

def asset_ok(dir):
    a=Path(dir or Path(__file__).resolve().parent)/ASSET
    return a.is_file() and hashlib.sha256(a.read_bytes()).hexdigest()==ASSET_SHA

def setup(scene,active):
    if bool(scene.get(STATE))!=active or not scene.get("v263_east_running_lane_paint_join") or not scene.get("v202_surface_edges"):
        raise ValueError("既有场坪、漆线或安装标记未就绪")
    o=scene.objects.get(SPEC["track"])
    if (o is None or o.type!="MESH" or o.hide_render or o.hide_viewport or o.data.users!=1 or o.modifiers or o.constraints or
            [m.link for m in o.material_slots]!=["DATA"] or shape_material(o.data)!=SPEC["mat"]):
        raise ValueError("原跑道对象或配色不符")
    for k,q in SPEC["support"].items():
        w=scene.objects.get(q["object"])
        if not w or w.type!="MESH" or w.hide_render or w.hide_viewport or len(w.data.polygons)!=q["faces"] or witness_sig(w,k)!=q["seal"]:
            raise ValueError("绿坪或原地面承托已变化")
    before=json.loads(scene[STATE])if active else {}
    old=bpy.data.meshes.get(before["source"])if active else o.data
    if old is None or len(old.polygons)!=1724 or geom_sig(o,old)!=SPEC["before"]:
        raise ValueError("原红铺网格已另改")
    if active and (geom_sig(o)!=SPEC["after"] or o.data.name!=before["patch"] or shape_material(old)!=SPEC["mat"]):
        raise ValueError("现红边已经被编辑，不覆盖")
    return o,old,before

def add_v265_east_running_outer_slab_join(scene,asset_dir=None):
    o,original,unused=setup(scene,False)
    if not asset_ok(asset_dir):raise ValueError("外缘原位快照不符")
    new=original.copy();swapped=False;marked=False;fake=original.use_fake_user
    try:
        new.name=original.name+" · V265 原红铺外缘";new.use_fake_user=False
        mat=matrix(o);inv=mat.inverted()
        for i,x,y,z,ny in SPEC["edits"]:
            v=new.vertices[i]
            if max(abs(j-k)for j,k in zip(mat@v.co,(x,y,z)))>2.e-6:
                raise ValueError("原红边顶点不符")
            v.co=inv@Vector((x,ny,z))
        new.update()
        if geom_sig(o,new)!=SPEC["after"]:raise ValueError("新外缘的网格检查失败")
        original.use_fake_user=True;o.data=new;swapped=True
        scene[STATE]=json.dumps(dict(source=original.name,patch=new.name,fake=fake),sort_keys=True);marked=True
        setup(scene,True)
        return True
    except BaseException:
        if marked:del scene[STATE]
        if swapped:o.data=original
        original.use_fake_user=fake
        if not new.users:bpy.data.meshes.remove(new)
        raise

def restore_v265_east_running_outer_slab_join(scene,asset_dir=None):
    o,original,n=setup(scene,True)
    latest=o.data;o.data=original;original.use_fake_user=n["fake"]
    if not latest.users:bpy.data.meshes.remove(latest)
    del scene[STATE];setup(scene,False)
    return True
