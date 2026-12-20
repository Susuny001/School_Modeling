"""Exterior-only match for the user-confirmed second-floor wall. Old objects remain unchanged."""
from pathlib import Path
import hashlib
import struct
import bpy

STATE="v267_north_teaching_second_floor_exterior"
COLLECTION="安装 · V267 北教学楼园侧二层闭合外饰"
UPPER="安装 · V249 S1园侧三四层封闭窗饰"
ASSET="北教学楼二层闭合外墙_原位.blend"
CHECKSUM="441542afab3f9025b18daa921a58777554a135932bb11ea133ab3a629dec5e38"
D={'source': {'NorthEnd__7dd91a83': {'shape': '0961eba9f359cd1f6c079c59b324bfd2285138e45c8c910dac1631301db59005', 'faces': 640, 'materials': ['TEACHING_SKETCH135_WRAPS__metal.001']}, 'WalkingSlab__070155fd': {'shape': '9bce35a2c621b0914cf3fccd6bd2fccc82261adc3e5eff1d245b4267799368e5', 'faces': 20, 'materials': ['TEACHING_SKETCH135_WRAPS__offwhite.001']}, 'WalkingSlab__c854f3dc': {'shape': '0d044b4c04723a8a7f51d4b9fa737cc2e7b864c95fdc00b8b8485f82dba80d27', 'faces': 20, 'materials': ['TEACHING_SKETCH135_WRAPS__offwhite']}}, 'upper': {'V249 · S1 园侧第3层闭合外白面': {'shape': 'a07c1ce242d2b99f7bc509ea4f4b25541a5f855b22a3876ca540f6df8fe01101', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · S1 园侧第3层原标高细红腰': {'shape': 'bca4e9e7c8b3659d26315d030f85d562ec26d679f883fdb58707f59840615720', 'faces': 12, 'materials': ['V249 · S1 原红腰线色']}, 'V249 · 3层窗外浅框1': {'shape': 'd1273037d79ae1a9a71b5517782c984f13634eaa9a2eef49feb1452709d360c7', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 3层窗浅槛1': {'shape': 'f0cb94a696e2533e3421f817a03d50cd4bea39e63ef40ddc4ef0cbb6ab6fe6be', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 3层窗1下反光外色（不透）': {'shape': '64dea5d87bf2c3abca5255c0258e146485f1f8dd09d6ba2f59fd345c1aa76a72', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 3层窗1上亮外色（不透）': {'shape': 'f938415c12d88797148dd54e259f7b51e22977e36dfde3c347d97eab46888a90', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}, 'V249 · 3层窗外浅框2': {'shape': '9355206873a43c0a9ba62b6ff69126b65f10fdf5ed9dd7e581b990adce9c0aa1', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 3层窗浅槛2': {'shape': 'aa3a1324e6b3a5bbf9fd031982219ce41637e6854d352b51c83301166ce030c4', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 3层窗2下反光外色（不透）': {'shape': '2afdb5264963df003fd701a55772e7d214f27e197bf260490c71210e15bd241d', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 3层窗2上亮外色（不透）': {'shape': '690f44054e3dd750cb903f84c514d52cfbb7448b2b1ae1d23feedaf8da93324e', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}, 'V249 · 3层窗外浅框3': {'shape': '6051537415d8e4b7389f8010d6e356346ae83f86b073551cbb90fa91efea39bc', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 3层窗浅槛3': {'shape': '369bb8ffa26e600583ed00f8f4e06e266758d17e7ba33d102daee6f0ffd1ddde', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 3层窗3下反光外色（不透）': {'shape': 'de7843e435352d3dbe4e514b655c037ae0d4ca4cac0562de9ad29cf5bb898ffe', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 3层窗3上亮外色（不透）': {'shape': 'b7d5a19386e215b460aba2bcd54523ca60a9a8c2bc032ef3b82f8691d91020a5', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}, 'V249 · S1 园侧第4层闭合外白面': {'shape': '015b95cebcd222184a2b0fd94c3bf3d00a48c766e908ef91f68e4d4ea1d674c3', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · S1 园侧第4层原标高细红腰': {'shape': '6266572a55cc3c6d235db25a2e0f67178f4c7d9592ebfe4ad6a160466df2a74a', 'faces': 12, 'materials': ['V249 · S1 原红腰线色']}, 'V249 · 4层窗外浅框1': {'shape': '5ee46805912cab6f700037c516f2a2d7ef4d6c731c37953dfc1595f2c447f7b4', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 4层窗浅槛1': {'shape': '7f8a634a4004ad37a1c94cb1555075b1cbfce8c02c1b3390871a7ebf63c1523e', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 4层窗1下反光外色（不透）': {'shape': '43637f1df694a1071727fb2d130bc633e324755750c216daff0f2fdd0286bc34', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 4层窗1上亮外色（不透）': {'shape': 'fa10c39507103119c0f81e6d78cbe4942891780c050a1bd17b042ee5cdcc0d32', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}, 'V249 · 4层窗外浅框2': {'shape': 'f992efa450f48773667ee5b942f48188c1daaba488ed224bdd412bd12624b074', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 4层窗浅槛2': {'shape': '1af22e2e2d31d87a99eb23f480857f990c1accb7274edd28ce9cc38c00173654', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 4层窗2下反光外色（不透）': {'shape': 'b27622c5b0fd9fea03383e93e57199d3e12d6338d7d9410c490a23847f335e6f', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 4层窗2上亮外色（不透）': {'shape': '0fb1a8579d39a7ad2a49e8a86fb51c81bdfadcf619c13004b767c442ff6380b7', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}, 'V249 · 4层窗外浅框3': {'shape': '7525a7081a5a9a983048ebf04402fa9f5d3bd4b44fc26db99214568b62663e81', 'faces': 12, 'materials': ['V249 · S1 浅框线']}, 'V249 · 4层窗浅槛3': {'shape': '5d482c7df9d770d4f5397633a62e47937fb7d0d438addddd6d06023fa61f6e13', 'faces': 12, 'materials': ['V249 · S1 旧色白墙闭合面']}, 'V249 · 4层窗3下反光外色（不透）': {'shape': '8fb50b9a3202054bfa0664c6c022a43a4cabf3f2a702bbd602a98354ef602f45', 'faces': 36, 'materials': ['V249 · S1 不透明灰蓝下窗色']}, 'V249 · 4层窗3上亮外色（不透）': {'shape': '33d1e1838e66b299cc3b3efbfda2a54071c8fdeed1feb8eef519c5998101cce3', 'faces': 36, 'materials': ['V249 · S1 不透明淡上亮色']}}, 'meshes': {'V267 · S1 园侧第2层闭合外白面': {'shape': 'c055f3ce77d3ee8482a63e7700938cd5b65cfbb81e3dc811124a3cccb89bde26', 'faces': 12, 'materials': ['V267 · S1 旧色白墙闭合面']}, 'V267 · S1 园侧第2层原标高细红腰': {'shape': 'f8b1abf3e093f4ca0a8cb2f858021898f4c366202ef16a20fc96a593ef44b815', 'faces': 12, 'materials': ['V267 · S1 原红腰线色']}, 'V267 · 2层窗外浅框1': {'shape': '6a66225d82d4ae0df9c20f66e6e4e43a4229a83df802eae4aac4d9bb1198f4e7', 'faces': 12, 'materials': ['V267 · S1 浅框线']}, 'V267 · 2层窗浅槛1': {'shape': '38bd180d2491c4f197e424d03aff1c8646890c4e6c98b9c832bee67f30e0ece9', 'faces': 12, 'materials': ['V267 · S1 旧色白墙闭合面']}, 'V267 · 2层窗1下反光外色（不透）': {'shape': 'cabe4fa37e67a1f6aab13cd9192c0f451765b0283e177c4e3d549b16afb0015c', 'faces': 36, 'materials': ['V267 · S1 不透明灰蓝下窗色']}, 'V267 · 2层窗1上亮外色（不透）': {'shape': 'ecc1d0c9af5ae4c722781949a5556865b8f6ddb6d8561217e079b4a0a3dbb51e', 'faces': 36, 'materials': ['V267 · S1 不透明淡上亮色']}, 'V267 · 2层窗外浅框2': {'shape': 'cf0c8e73cd4c8a93b1e26fbafdbf79c83607deff71324338ebeb8efbff6f1ea8', 'faces': 12, 'materials': ['V267 · S1 浅框线']}, 'V267 · 2层窗浅槛2': {'shape': '970e48c914c297c552511d2e6583ad335c28e9801504f00c5e4635d0719a4dd3', 'faces': 12, 'materials': ['V267 · S1 旧色白墙闭合面']}, 'V267 · 2层窗2下反光外色（不透）': {'shape': 'b8f7a0ced3230eab68457c5df37578163541fd43d3944df349685c0619e2f858', 'faces': 36, 'materials': ['V267 · S1 不透明灰蓝下窗色']}, 'V267 · 2层窗2上亮外色（不透）': {'shape': '44b55a5b6f98ee9bae0afb8fa1881255f7a4bb4de4115ecbb84383aa6ad0da85', 'faces': 36, 'materials': ['V267 · S1 不透明淡上亮色']}, 'V267 · 2层窗外浅框3': {'shape': 'c98d9cec4d141215860bbd282b77da85f8278e28967269b45b25c0c5213deb63', 'faces': 12, 'materials': ['V267 · S1 浅框线']}, 'V267 · 2层窗浅槛3': {'shape': '804e47ab9da19d74793c2a0d08fe6af57fbde71fe02c3768541bf3166338d5a9', 'faces': 12, 'materials': ['V267 · S1 旧色白墙闭合面']}, 'V267 · 2层窗3下反光外色（不透）': {'shape': '3c65fc90234011ec69b85ae6a7eed13b78d5abbcd5d4729db292054a7daf9c58', 'faces': 36, 'materials': ['V267 · S1 不透明灰蓝下窗色']}, 'V267 · 2层窗3上亮外色（不透）': {'shape': '9d64116f130a2f88831496b08fe49cd6c251b1b0e2833c271f317cc6d5d39f70', 'faces': 36, 'materials': ['V267 · S1 不透明淡上亮色']}}, 'palette': {'V267 · S1 旧色白墙闭合面': {'rgba': [0.7835378050804138, 0.7758222222328186, 0.68668532371521, 1], 'roughness': 0.74}, 'V267 · S1 浅框线': {'rgba': [0.595, 0.61, 0.58, 1], 'roughness': 0.73}, 'V267 · S1 不透明灰蓝下窗色': {'rgba': [0.137, 0.191, 0.204, 1], 'roughness': 0.73}, 'V267 · S1 不透明淡上亮色': {'rgba': [0.181, 0.224, 0.233, 1], 'roughness': 0.73}, 'V267 · S1 原红腰线色': {'rgba': [0.28314873576164246, 0.028426039963960648, 0.024157632142305374, 1], 'roughness': 0.74}}}

def digest(o):
    h=hashlib.sha256()
    for v in o.data.vertices:
        h.update(struct.pack("<3f",*(o.matrix_world@v.co)))
    for p in o.data.polygons:
        h.update(struct.pack("<"+"I"*(len(p.vertices)+1),*p.vertices,p.material_index))
    return h.hexdigest()

def assert_witness(o,n,spec):
    if (o is None or o.type!="MESH" or o.hide_render or o.hide_viewport or len(o.data.polygons)!=spec["faces"] or
        [m.name for m in o.data.materials]!=spec["materials"] or digest(o)!=spec["shape"]):
        raise ValueError("原外立面或支承已经改变："+n)
def existing(scene):
    bpy.context.view_layer.update()
    c=bpy.data.collections.get(UPPER)
    if not scene.get("v249_teaching_s1_opaque_garden_facade") or c is None or set(D["upper"])!={o.name for o in c.all_objects}:
        raise ValueError("既有的三、四层外饰基准未就绪")
    for n,v in D["upper"].items():assert_witness(scene.objects.get(n),n,v)
    for n,v in D["source"].items():assert_witness(scene.objects.get(n),n,v)

def asset_ok(asset_dir):
    p=Path(asset_dir or Path(__file__).resolve().parent)/ASSET
    return p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==CHECKSUM

def check_collection(c,installed=False):
    if not c or set(D["meshes"])!={o.name for o in c.all_objects} or c.children:
        raise ValueError("外墙原位件数量不符")
    for o in c.objects:
        n=o.name;v=D["meshes"][n]
        assert_witness(o,n,v)
        if o.parent or o.constraints or o.modifiers or not o.matrix_basis.is_identity or len(o.data.materials)!=1:
            raise ValueError("原位外墙另有变换")
        p=D["palette"][o.data.materials[0].name]
        m=o.data.materials[0];b=m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
        if (b is None or b.inputs["Base Color"].is_linked or b.inputs["Alpha"].is_linked or b.inputs["Transmission Weight"].is_linked or
            any(abs(x-y)>1.e-6 for x,y in zip(b.inputs["Base Color"].default_value,p["rgba"])) or
            abs(b.inputs["Roughness"].default_value-p["roughness"])>1.e-6 or b.inputs["Alpha"].default_value!=1 or
            b.inputs["Transmission Weight"].default_value!=0):
            raise ValueError("外墙或非透光窗样已被另改")
        if installed and (o.data.users!=1 or len(o.users_collection)!=1):
            raise ValueError("外墙样件已被引用到别处")

def add_v267_north_teaching_second_floor_exterior(scene,asset_dir=None):
    if scene.get(STATE) or bpy.data.collections.get(COLLECTION) or any(scene.objects.get(n) for n in D["meshes"]):
        raise ValueError("二层外墙已经安装或命名冲突")
    existing(scene)
    if not asset_ok(asset_dir):raise ValueError("二层外墙原位快照不符")
    p=Path(asset_dir or Path(__file__).resolve().parent)/ASSET
    db=(bpy.data.objects,bpy.data.collections,bpy.data.meshes,bpy.data.materials)
    before=[set(a)for a in db];marked=False
    try:
        with bpy.data.libraries.load(str(p),link=False) as (a,b):
            if COLLECTION not in a.collections:raise ValueError("原位合集缺失")
            b.collections=[COLLECTION]
        c=b.collections[0];check_collection(c)
        scene.collection.children.link(c)
        scene[STATE]=True;marked=True
        check_collection(c,True)
        return True
    except BaseException:
        if marked:del scene[STATE]
        for i,(a,s) in enumerate(zip(db,before,strict=True)):
            for x in [v for v in a if v not in s]:
                if i in (0,1):a.remove(x,do_unlink=True)
                elif not x.users:a.remove(x)
        raise

def restore_v267_north_teaching_second_floor_exterior(scene,asset_dir=None):
    if not scene.get(STATE):raise ValueError("未安装二层外墙")
    existing(scene)
    c=scene.collection.children.get(COLLECTION);check_collection(c,True)
    objs=list(c.objects);meshes=[o.data for o in objs];mats={m for a in meshes for m in a.materials}
    if any(m.users!=sum(m in a.materials[:]for a in meshes)for m in mats):
        raise ValueError("外墙色材被用户用于其他对象，不回滚")
    bpy.data.collections.remove(c,do_unlink=True)
    for o in objs:bpy.data.objects.remove(o,do_unlink=True)
    for m in meshes:bpy.data.meshes.remove(m)
    for m in mats:bpy.data.materials.remove(m)
    del scene[STATE]
    return True
