"""Two original supplemental ornamental gable braces, reoriented without changing the outer shell."""
from pathlib import Path
import hashlib
import json
import struct
import bpy
from mathutils import Vector

STATE="v266_admin_gable_left_inward_braces"
ASSET="行政楼山墙左两斜杆_原位.blend"
ASSET_SHA="c6372df5848d39edc7eb08e388c7d16517128e80f9d4275bf4ed5c76545cbf4c"
D={'原位斜撑 · 左1-2': {'before': 'e0479f87cbceb3e662ee8c4452c3ad2558ac50b2eeeb212fa9a4d13887b84e5e', 'after': '56d4ffc89ac5ea74896b4b505f0b0af1a1d0bdbdbd474bb8735b9a39352ca296', 'parent': '行政楼 · 原位山墙饰件', 'mat': ('斜撑 · 暖灰金属', [0.09084171056747437, 0.10224173218011856, 0.09084171056747437, 1.0], 0.6200000047683716, 0.30000001192092896, True), 'after_positions': [[-24.596784591674805, 0.8824580311775208, 20.575382232666016], [-24.517786026000977, 0.8824580311775208, 20.575382232666016], [-24.517786026000977, 0.9078415036201477, 20.647016525268555], [-24.596784591674805, 0.9078415036201477, 20.647016525268555], [-24.596784591674805, -1.5775419473648071, 21.44706153869629], [-24.517786026000977, -1.5775419473648071, 21.44706153869629], [-24.517786026000977, -1.5521584749221802, 21.51869773864746], [-24.596784591674805, -1.5521584749221802, 21.51869773864746]]}, '原位斜撑 · 左2-2': {'before': '01d354c845c2d6a01a07fc7c7efc60b4fabd322ba7d421d837d7db1fe0822450', 'after': 'd08dee9c16e087ca3b51586790d36ca568b0d145a54874b44f6ad832877bc960', 'parent': '行政楼 · 原位山墙饰件', 'mat': ('斜撑 · 暖灰金属', [0.09084171056747437, 0.10224173218011856, 0.09084171056747437, 1.0], 0.6200000047683716, 0.30000001192092896, True), 'after_positions': [[-24.596784591674805, -1.5776411294937134, 19.461816787719727], [-24.517786026000977, -1.5776411294937134, 19.461816787719727], [-24.517786026000977, -1.5520591735839844, 19.533382415771484], [-24.596784591674805, -1.5520591735839844, 19.533382415771484], [-24.596784591674805, -4.0376410484313965, 20.341176986694336], [-24.517786026000977, -4.0376410484313965, 20.341176986694336], [-24.517786026000977, -4.012059211730957, 20.412742614746094], [-24.596784591674805, -4.012059211730957, 20.412742614746094]]}}

def matrix(o):
    return matrix(o.parent)@o.matrix_parent_inverse@o.matrix_basis if o.parent else o.matrix_basis.copy()

def geometry(o,m=None):
    m=o.data if m is None else m
    T=matrix(o);h=hashlib.sha256()
    h.update(struct.pack("<2I",len(m.vertices),len(m.polygons)))
    for v in m.vertices:h.update(struct.pack("<3f",*(T@v.co)))
    for p in m.polygons:
        h.update(struct.pack("<"+"I"*(len(p.vertices)+3),len(p.vertices),int(p.use_smooth),p.material_index,*p.vertices))
    return h.hexdigest()

def mat(m):
    if len(m.materials)!=1 or any(p.material_index for p in m.polygons):
        raise ValueError("山墙左斜杆原材质槽已改变")
    a=m.materials[0]
    return (a.name,list(a.diffuse_color[:]),float(a.roughness),float(a.metallic),bool(a.use_nodes))

def asset_ok(asset_dir):
    p=Path(asset_dir or Path(__file__).resolve().parent)/ASSET
    return p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==ASSET_SHA

def verify(scene,active):
    if bool(scene.get(STATE))!=active or "安装 · 行政楼山墙饰件" not in bpy.data.collections:
        raise ValueError("原山墙饰件或安装状态不一致")
    state=json.loads(scene[STATE])if active else {}
    if active and set(state)!=set(D):
        raise ValueError("原位斜杆的安装记录不全")
    result=[]
    for n,q in D.items():
        o=scene.objects.get(n)
        if (o is None or o.type!="MESH" or o.hide_render or o.hide_viewport or o.modifiers or o.constraints or
           o.data.users!=1 or not o.parent or o.parent.name!=q["parent"] or mat(o.data)!=q["mat"]):
            raise ValueError("原斜杆对象或材质已改变："+n)
        base=bpy.data.meshes.get(state[n]["base"])if active else o.data
        if base is None or len(base.polygons)!=6 or geometry(o,base)!=q["before"] or mat(base)!=q["mat"]:
            raise ValueError("原斜杆几何已改变："+n)
        if active and (geometry(o)!=q["after"] or o.data.name!=state[n]["current"]):
            raise ValueError("新版斜杆有手改，保留："+n)
        result.append((o,base,q))
    return result,state

def add_v266_admin_gable_left_inward_braces(scene,asset_dir=None):
    entries,_=verify(scene,False)
    if not asset_ok(asset_dir):
        raise ValueError("斜杆原位快照已改或缺失")
    meshes=[];swapped=[];marked=False
    try:
        for o,base,q in entries:
            new=base.copy();meshes.append(new);new.name=base.name+" · V266 左斜杆方向";new.use_fake_user=False
            T=matrix(o);inv=T.inverted()
            for i,next_p in enumerate(q["after_positions"]):
                new.vertices[i].co=inv@Vector(next_p)
            new.update()
            if geometry(o,new)!=q["after"]:raise ValueError("新杆的原位网格未匹配")
        state={}
        for (o,base,q),new in zip(entries,meshes,strict=True):
            keep=base.use_fake_user;state[o.name]=dict(base=base.name,current=new.name,fake=keep)
            swapped.append((o,base,keep));base.use_fake_user=True;o.data=new
        scene[STATE]=json.dumps(state,sort_keys=True);marked=True
        verify(scene,True);return True
    except BaseException:
        if marked:del scene[STATE]
        for o,m,flag in reversed(swapped):
            o.data=m;m.use_fake_user=flag
        for m in meshes:
            if not m.users:bpy.data.meshes.remove(m)
        raise

def restore_v266_admin_gable_left_inward_braces(scene,asset_dir=None):
    entries,meta=verify(scene,True)
    for o,base,unused in entries:
        new=o.data;o.data=base;base.use_fake_user=meta[o.name]["fake"]
        if not new.users:bpy.data.meshes.remove(new)
    del scene[STATE];verify(scene,False);return True
