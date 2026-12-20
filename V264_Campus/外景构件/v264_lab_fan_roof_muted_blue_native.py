"""Reversible finish on the signed, original upper faces of the laboratory fan roof."""
from pathlib import Path
import hashlib
import struct
import bpy

STATE="v264_lab_fan_roof_muted_blue"
NAME="V264 · 实验楼扇顶灰蓝饰面"
ASSET="实验楼蓝扇顶灰蓝饰面_原位.blend"
SHA="793d04e3663fa9f135620b6022d29a7bd4359f06032201dfb30b2860f648ce57"
D={'object': 'BlueRoofFinish__c9f9622d', 'sig': '245f7e8e3415dee962303bb791cb1b05dc9163724ea37933c9e9b1f5822f0e3c', 'material': 'SCIENCE_SOUTH163__blue_roof', 'old': ([0.1873166710138321, 0.4200332760810852, 0.5382355451583862, 1.0], 0.6600000262260437, 0.05000000074505806), 'new': ([0.2160000056028366, 0.30300000309944153, 0.3790000081062317, 1.0], 0.6600000262260437, 0.05000000074505806), 'faces': (0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140, 142, 144, 146, 148, 150, 152, 154, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176, 178, 180, 182, 184, 186, 188, 190, 192, 194, 196, 198, 200, 202, 204, 206, 208, 210, 212, 214, 216, 218, 220, 222, 224, 226, 228, 230, 232, 234), 'area': 296.3210531434306}

def mat_shape(mat):
    if not mat or not mat.use_nodes:
        raise ValueError("原蓝漆素材缺失")
    a=[n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED"]
    if len(a)!=1:raise ValueError("原蓝漆节点不一致")
    p=a[0].inputs
    s=[p[k]for k in ("Base Color","Roughness","Metallic")]
    if any(x.is_linked for x in s):raise ValueError("蓝漆饰面已有新节点")
    return (list(s[0].default_value),float(s[1].default_value),float(s[2].default_value))

def matrix(o):
    return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis.copy()

def seal(o):
    h=hashlib.sha256()
    me=o.data;T=matrix(o)
    h.update(struct.pack("<II",len(me.vertices),len(me.polygons)))
    for v in me.vertices:h.update(struct.pack("<3f",*(T@v.co)))
    for q in me.polygons:
        h.update(struct.pack("<"+"I"*(len(q.vertices)+2),len(q.vertices),int(q.use_smooth),*q.vertices))
    return h.hexdigest()

def asset_ok(p):
    f=Path(p or Path(__file__).resolve().parent)/ASSET
    return f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==SHA

def guard(scene,active):
    if bool(scene.get(STATE))!=active:raise ValueError("原蓝扇顶安装状态不符")
    ob=scene.objects.get(D["object"])
    if (not ob or ob.type!="MESH" or ob.hide_render or ob.hide_viewport or ob.modifiers or ob.constraints or
            ob.data.users!=1 or seal(ob)!=D["sig"]):
        raise ValueError("原蓝扇顶外形不符")
    ms=ob.data.materials
    if len(ms)!=(2 if active else 1) or [v.link for v in ob.material_slots]!=["DATA"]*len(ms):
        raise ValueError("原蓝扇顶材质槽不符")
    if ms[0].name!=D["material"] or mat_shape(ms[0])!=D["old"]:
        raise ValueError("原蓝漆槽或表面值不符")
    selected=tuple(p.index for p in ob.data.polygons if p.material_index)
    if selected!=(D["faces"] if active else ()) or any(p.material_index>1 for p in ob.data.polygons):
        raise ValueError("非目标屋面面槽已变化")
    if active:
        if ms[1].name!=NAME or ms[1].users!=1 or mat_shape(ms[1])!=D["new"]:
            raise ValueError("V264 屋面已被编辑，不覆盖")
    elif bpy.data.materials.get(NAME):
        raise ValueError("其他蓝屋面已使用此材质名")
    return ob

def add_v264_lab_fan_roof_muted_blue(scene,asset_dir=None):
    o=guard(scene,False)
    if not asset_ok(asset_dir):raise ValueError("原位蓝扇顶快照校验失败")
    m=o.data;new=m.materials[0].copy();changed=[];marked=False
    try:
        new.name=NAME;new.use_fake_user=False
        p=next(n for n in new.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
        p.inputs["Base Color"].default_value=D["new"][0];new.diffuse_color=D["new"][0]
        if mat_shape(new)!=D["new"]:raise ValueError("新灰蓝饰面校验失败")
        m.materials.append(new)
        for i in D["faces"]:
            m.polygons[i].material_index=1;changed.append(i)
        scene[STATE]=True;marked=True
        guard(scene,True)
        return True
    except BaseException:
        for i in changed:m.polygons[i].material_index=0
        if len(m.materials)>1 and m.materials[1]==new:m.materials.pop(index=1)
        if new.users==0:bpy.data.materials.remove(new)
        if marked:del scene[STATE]
        raise

def restore_v264_lab_fan_roof_muted_blue(scene,asset_dir=None):
    o=guard(scene,True)
    m=o.data;dst=m.materials[1]
    for i in D["faces"]:m.polygons[i].material_index=0
    m.materials.pop(index=1);del scene[STATE]
    if dst.users==0:bpy.data.materials.remove(dst)
    guard(scene,False)
    return True
