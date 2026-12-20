"""Add a bounded procedural stone finish to original top faces; no geometry.
"""
import hashlib
from pathlib import Path
import struct
import bpy

STATE='v225_southwest_mosaic_existing_base'
ASSET='西南三环底铺碎石饰面_原位.blend'
IMAGE='V225 · 三环底铺无缝颗粒（线性）'
MAT='V225 · 西南三环原铺细碎石'
CONFIG={'center': [-48.25, -40.52], 'radii': [1.72, 2.1], 'inner': 0.5, 'strength': 0.66, 'topZ': 0.175, 'tileWorld': 0.5, 'GLB': {'name': 'path_cream', 'n': 35766, 'ni': 73536, 'ph': 2204450594, 'ih': 1709132388, 'exactTopIDs': [2631, 2637, 2641, 2642, 2649, 2653, 2654, 2661, 2665, 2666, 2673, 2677, 2678, 2685, 2689, 2690, 2697, 2701, 2702, 2709, 2713, 2714, 2721, 2725, 2726, 2733, 2737, 2738, 2745, 2749, 2750, 2757, 2761, 2762, 2769, 2773, 2777, 2778, 2785, 2789, 2790, 2797, 2801, 2802, 2809, 2813, 2814, 2821, 2825, 2826, 2833, 2837, 2838, 2845, 2849, 2850, 2857, 2861, 2862, 2869, 2873, 2874, 2881, 2885, 2886, 2893, 2897, 2898, 2905, 2909, 2910, 7912, 7928, 7929, 7930, 7931, 7933, 7942, 7944, 7945, 7946, 7947, 7948, 7949, 7950, 7954, 7956, 7971, 7975, 7979, 7987, 7991, 7992, 7993, 7994, 8005, 8009, 8010, 8011, 8024, 8028, 8032, 8037, 8039, 8044, 8051, 8747, 8753, 8754, 8759, 8765, 8766, 8771, 8777, 8778, 8783, 8789, 8790, 8795, 8801, 8802, 8807, 8813, 8814, 8819, 8825, 8826, 8831, 8837, 8838, 8843, 8849, 8850, 8855, 8861, 8862, 8867, 8873, 8874, 8879, 8885, 8886, 8891, 8897, 8898, 8900]}, 'keptRingTriangles': 4580, 'native': {'GroundSurface_000298__85d2e1e5': {'verts': 500, 'polys': 996, 'shape': 'e192ccd38659501bb8db127956ae5180995480c3587449311dfe18da3c169901', 'affected': [248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 409, 410, 411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 456, 457, 495], 'rows': [[7912, 248], [7928, 448], [7929, 449], [7930, 447], [7931, 450], [7933, 249], [7942, 452], [7944, 451], [7945, 250], [7946, 251], [7947, 252], [7948, 258], [7949, 253], [7950, 254], [7954, 255], [7956, 256], [7971, 259], [7975, 260], [7979, 261], [7987, 265], [7991, 264], [7992, 263], [7993, 262], [7994, 266], [8005, 267], [8009, 269], [8010, 268], [8011, 270], [8024, 274], [8028, 275], [8032, 495], [8037, 273], [8039, 271], [8044, 272], [8051, 257], [8747, 456], [8753, 457], [8754, 409], [8759, 410], [8765, 411], [8766, 412], [8771, 413], [8777, 414], [8778, 415], [8783, 416], [8789, 417], [8790, 418], [8795, 419], [8801, 420], [8802, 421], [8807, 422], [8813, 423], [8814, 424], [8819, 425], [8825, 426], [8826, 427], [8831, 428], [8837, 429], [8838, 430], [8843, 431], [8849, 432], [8850, 433], [8855, 434], [8861, 435], [8862, 436], [8867, 437], [8873, 438], [8874, 439], [8879, 440], [8885, 441], [8886, 442], [8891, 443], [8897, 444], [8898, 445], [8900, 446]]}, 'GroundSurface_000293__2d4d8df4': {'verts': 824, 'polys': 1644, 'shape': 'abddf9171539633a02a4120521e10b0cd40a2d806033927fad9016404220f07a', 'affected': [549, 550, 551, 552, 553, 554, 555, 556, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577, 578, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 611, 612, 613, 614, 615, 616, 617, 618, 619, 620, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741, 742, 743, 744, 745], 'rows': [[2631, 730], [2637, 731], [2641, 732], [2642, 733], [2649, 734], [2653, 735], [2654, 736], [2661, 737], [2665, 738], [2666, 739], [2673, 740], [2677, 741], [2678, 742], [2685, 743], [2689, 744], [2690, 745], [2697, 620], [2701, 619], [2702, 618], [2709, 617], [2713, 616], [2714, 615], [2721, 614], [2725, 613], [2726, 611], [2733, 612], [2737, 593], [2738, 592], [2745, 591], [2749, 590], [2750, 589], [2757, 588], [2761, 587], [2762, 586], [2769, 585], [2773, 584], [2777, 583], [2778, 582], [2785, 581], [2789, 580], [2790, 579], [2797, 578], [2801, 577], [2802, 576], [2809, 575], [2813, 574], [2814, 573], [2821, 572], [2825, 571], [2826, 570], [2833, 569], [2837, 568], [2838, 567], [2845, 566], [2849, 565], [2850, 564], [2857, 563], [2861, 562], [2862, 561], [2869, 560], [2873, 559], [2874, 558], [2881, 557], [2885, 556], [2886, 555], [2893, 554], [2897, 553], [2898, 552], [2905, 551], [2909, 550], [2910, 549]]}}, 'texture': {'name': '西南三环底铺_细碎石.png', 'sha256': 'b1538e5643f526e4ca9616912737ed305b1e5a21b2f2e957e5b7b492a24ddb2d', 'metadata': {'tileWorld': 0.5, 'origin': [-48.25, -40.52], 'repeat': 'RGB bytes linear; PNG rows reversed (bottom y=0, top y=1)', 'colorMin': [0.403921568627451, 0.3843137254901961, 0.34901960784313724], 'colorMax': [0.49411764705882355, 0.4588235294117647, 0.40784313725490196], 'colorMean': [0.4528149174708946, 0.4281461229511336, 0.3818893133425245], 'periodicError': 0.0, 'author': 'procedural no photography'}}, 'originalBase': [0.5028864741325378, 0.43415364623069763, 0.2788942754268646, 1.0]}


def _stem(name):
    a,b,c=name.rpartition('.')
    return a if b and c.isdecimal() else name


def _shape(o):
    h=hashlib.sha256()
    for v in o.data.vertices: h.update(struct.pack('<3f',*(o.matrix_world@v.co)))
    for p in o.data.polygons:
        h.update(struct.pack('<I',len(p.vertices)))
        h.update(struct.pack('<'+'I'*len(p.vertices),*p.vertices))
    return h.hexdigest()


def _base_node(m):
    if m.node_tree is None: raise ValueError('原面未有材质图。')
    n=m.node_tree.nodes.get('Principled BSDF')
    if n is None or n.bl_idname!='ShaderNodeBsdfPrincipled':raise ValueError('原基础颜色缺失。')
    return n.inputs['Base Color']


def _guard(scene):
    if scene.get(STATE) or any(_stem(x.name)==IMAGE for x in bpy.data.images) or any(_stem(x.name)==MAT for x in bpy.data.materials):
        raise ValueError('此西南细碎石饰面已装。')
    bpy.context.view_layer.update()
    os=[]
    for n,d in CONFIG['native'].items():
        o=scene.objects.get(n)
        if not o or o.type!='MESH' or o.hide_render or o.hide_viewport or o.modifiers or o.data.users!=1:
            raise ValueError('未找到独立原位硬铺：'+n)
        m=o.data
        if len(m.vertices)!=d['verts'] or len(m.polygons)!=d['polys'] or _shape(o)!=d['shape']:
            raise ValueError('原位顶面签名不匹配：'+n)
        if len(m.materials)!=1 or not m.materials[0] or _stem(m.materials[0].name)!='path_cream' or any(p.material_index!=0 for p in m.polygons):
            raise ValueError('原位铺面材质槽已更改：'+n)
        wire=_base_node(m.materials[0])
        if wire.is_linked or list(wire.default_value)!=CONFIG['originalBase']:
            raise ValueError('原位铺面颜色不是核验过的浅黄底：'+n)
        os.append(o)
    if len({o.data.materials[0] for o in os})!=1:
        raise ValueError('两个原位面未共享已核验的基础材质。')
    return os


def _verify_image(im):
    if (im is None or _stem(im.name)!=IMAGE or tuple(im.size)!=(256,256) or
        im.colorspace_settings.name!='Non-Color' or im.packed_file is None or
        hashlib.sha256(im.packed_file.data).hexdigest()!=CONFIG['texture']['sha256']):
        raise ValueError('原位快照内的程序纹理签名不符。')


def _material(m,im):
    p=m.copy();p.name=MAT;p.use_fake_user=False
    try:
        t=p.node_tree;L=t.links.new
        def node(typ,name,loc):
            a=t.nodes.new(typ);a.name=name;a.label=name;a.location=loc;return a
        geom=node('ShaderNodeNewGeometry','世界落点',(-970,330))
        subtract=node('ShaderNodeVectorMath','碎石座心偏移',(-780,330));subtract.operation='SUBTRACT'
        L(geom.outputs['Position'],subtract.inputs[0]);subtract.inputs[1].default_value=(*CONFIG['center'],CONFIG['topZ'])
        mask=node('ShaderNodeVectorMath','有限椭圆范围',(-570,330));mask.operation='DIVIDE'
        L(subtract.outputs['Vector'],mask.inputs[0]);mask.inputs[1].default_value=(*CONFIG['radii'],1.)
        length=node('ShaderNodeVectorMath','椭圆距离',(-350,330));length.operation='LENGTH';L(mask.outputs['Vector'],length.inputs[0])
        fade=node('ShaderNodeMapRange','软过渡，外围严格零',(-135,330));fade.clamp=True;fade.interpolation_type='SMOOTHSTEP'
        L(length.outputs['Value'],fade.inputs['Value'])
        for k,v in {'From Min':CONFIG['inner'],'From Max':1.,'To Min':CONFIG['strength'],'To Max':0.}.items(): fade.inputs[k].default_value=v
        scale=node('ShaderNodeVectorMath','碎石贴图周期',(-570,-70));scale.operation='SCALE';scale.inputs['Scale'].default_value=1/CONFIG['tileWorld']
        L(subtract.outputs['Vector'],scale.inputs[0])
        grain=node('ShaderNodeTexImage','线性无缝细碎石',(-345,-70));grain.image=im;grain.extension='REPEAT';grain.interpolation='Linear'
        L(scale.outputs['Vector'],grain.inputs['Vector'])
        dest=_base_node(p)
        mix=node('ShaderNodeMixRGB','保留底色、仅原顶混合',(75,230))
        mix.inputs[1].default_value=dest.default_value;L(fade.outputs['Result'],mix.inputs[0]);L(grain.outputs['Color'],mix.inputs[2])
        L(mix.outputs['Color'],dest)
        return p
    except BaseException:
        bpy.data.materials.remove(p,do_unlink=True);raise


def _commit(scene,objs,im):
    _verify_image(im);mat=None;changed=[]
    try:
        mat=_material(objs[0].data.materials[0],im)
        for o in objs:
            m=o.data;m.materials.append(mat);changed.append(o)
            for k in CONFIG['native'][o.name]['affected']:m.polygons[k].material_index=1
        scene[STATE]=True
        return mat
    except BaseException:
        if STATE in scene:del scene[STATE]
        for o in changed:
            for p in o.data.polygons:p.material_index=0
            o.data.materials.pop(index=1)
        if mat:bpy.data.materials.remove(mat,do_unlink=True)
        raise


def add_v225_southwest_mosaic_base(scene,asset_dir):
    objs=_guard(scene);im=None
    try:
        with bpy.data.libraries.load(str(Path(asset_dir)/ASSET),link=False) as (a,b):
            if IMAGE not in a.images:raise ValueError('V225 原位快照缺已核验纹理。')
            b.images=[IMAGE]
        im,=b.images
        return _commit(scene,objs,im)
    except BaseException:
        if im is not None:bpy.data.images.remove(im,do_unlink=True)
        raise


def restore_v225_southwest_mosaic_base(scene):
    if scene.get(STATE) is not True:raise ValueError('未安装 V225 底铺。')
    objs=[];mats=set()
    for n,d in CONFIG['native'].items():
        o=scene.objects.get(n)
        if o is None or o.type!='MESH' or len(o.data.materials)!=2 or _shape(o)!=d['shape']:
            raise ValueError('原位铺面已被编辑：'+n)
        if _stem(o.data.materials[0].name)!='path_cream' or _stem(o.data.materials[1].name)!=MAT:
            raise ValueError('原位材质已被编辑：'+n)
        if [p.index for p in o.data.polygons if p.material_index!=0]!=d['affected']:
            raise ValueError('复原会覆盖其它工作：'+n)
        objs.append(o);mats.add(o.data.materials[1])
    im=bpy.data.images.get(IMAGE)
    if len(mats)!=1 or im is None or next(iter(mats)).users!=len(objs) or im.users!=1:
        raise ValueError('有其它场景引用了此局部材质。')
    for o in objs:
        for p in o.data.polygons:p.material_index=0
        o.data.materials.pop(index=1)
    for mat in mats:bpy.data.materials.remove(mat,do_unlink=True)
    bpy.data.images.remove(im,do_unlink=True)
    del scene[STATE]
