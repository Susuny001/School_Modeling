"""Mount or remove the opaque facade header without replacing any source object."""
from pathlib import Path
import bpy,hashlib,json,struct,re
ASSET='科学楼正面中段外挑红檐_原位.blend'
COL='安装 · 科学楼正面中段外挑红檐'
STATE='v257_science_front_projecting_red_fascia'
OLD_GABLE='安装 · 科学楼双坡玻璃屋顶'
SPEC={'fixed': {'Science_LED_frame_left': ['1aeb55ae6dc4c4c4cb85b522a27fcee8db3d1a15aed19e337acdce1ed5505b2b', ['ScienceDetail_metal_trim'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], 'Science_LED_frame_lower': ['8b03f2d30d9cd67aea8e996809c3fc8485494e6c72a0864496a274bbfd273353', ['ScienceDetail_metal_trim'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b']}, 'gable': {'科学楼双坡 · 西侧衬底': ['70c4868f135af3276b9509d04b105b0aadc4dec15ed7b635640cc4478ba7dcca', ['V190 · 坡面薄衬'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 1-1': ['470af5d13feb119de4b728d1a9ae813d7a4e6148d625097c9f100c46842da25f', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 1-2': ['09e130bb6974baeb3686be80a04324d4031780e5b217dc43fc31b1b3ad901c00', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 1-3': ['162ba693d12399ed781bc5d9ce85472d5a5cacc5ff6c254aa4fec070297a8423', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 1-4': ['da49ce622d45847a62f77f24f49ffdf59cbe215a9d2c013a3831e82f1f286b48', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 2-1': ['45f421f31dc0956b891f6e2ad2400750f8b325a068847af3be12e61b0e685205', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 2-2': ['71991759fdb3d962bcd8dabdd6bd5f6ce0f3ec23f712bf0fba2e16d48add8c73', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 2-3': ['e5c8a61bfa52ee011b76469650a171e50398dd5fa0de8b6100bf4a9cd3997fc0', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 2-4': ['e0679d1c235c712e9df23b65bccf1365f549cab72b132128c8760c2d6e7ef190', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 3-1': ['6db22d5b8b3e57a311cd572f6f891633a7926b2a169d52e3b94ba4f191c40201', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 3-2': ['5bddef31aef7ef0ee0604a7f81917fba3ae6527d4ae3517e543162b39feb58f8', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 3-3': ['1865a1dd2a1a6b235a76e41e573fe031160376fb74826ed6203d0569232dd265', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 3-4': ['2a6d30a0384be4b8b54edd027d09be705cafa74c62ed83c3e12ac01a0bdacaaf', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 4-1': ['a1c9a83045d1eb41980fdacaae4ad7ad71962665bd78d9cfa037c6a0f272b70c', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 4-2': ['1473996e53fcfc77299a84aea949a40e782b21773bb5cb92afd54a367257234a', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 4-3': ['491d3ea29b013b15ac9da855bc95870f4518d3a1a75a9e80dbd3145702bc3f25', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡玻璃 4-4': ['57f8bfbefe937c6366ed93ecfd852a446165034aa14175fe10eefb9d8b7f3a8a', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡跨梃 1': ['712553e8c146b9f07c4f0d1195736bb865ee58fa724f68faa0ee4ab79ee9737c', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡跨梃 2': ['145267ae3d2ae58d8afac6957d94c2b2e1abb36065a6e659bf8eb36e72f9af23', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡跨梃 3': ['81de7cd20252c1eb7e2fdef80a51c86c5a0004805a51bb3fa2a6533057fcbbd5', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡跨梃 4': ['0c54a5869e6737418b4f470ad78e6e3ff5abc4105710e044d35bd473cb88d16b', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡跨梃 5': ['d2fcbb19a01e7778d3f502ac54fbe126ccf76e85a9226975663e210bb75bd3a4', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡纵梃 1': ['de3496b8ab3470cec596977d228bf77cafa27bef10dc725d17689f91f3da5e91', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡纵梃 2': ['4800a5fc1d40ecc4d334c9790a4c1bc7a3d2b42664cd7edc2cf95cf7847df979', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡纵梃 3': ['0eb0e21e9ae1fcf72e70d2e67cdea377f5a62fbec0d880cdc7fe69c8b42d7214', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西侧坡脚收边': ['53e43bdc708df935013019e55c364e1f4f95d1094e1b8b5b5aa387efd4cedd80', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东侧衬底': ['9bd3c9dce0b795a3f598c6eae26143369865eb48a785991bc3b79ddb268dbb7e', ['V190 · 坡面薄衬'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 1-1': ['b8579eebbc73dda66be7d1782af7d6a9a2ede0a53efe7bc18225ba1f54d9e9e0', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 1-2': ['e30c4e2878e5b66c53857a09ddc111bba981d6ea32f71301f89edbcd4a5d0022', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 1-3': ['55b0ac082cfa042a110c5dc5e15eacb883438228da207ab48fceefaebce24c59', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 1-4': ['0556258a4dbd9f8a21ac301e170f14c41ba8efde6889b2fb56f9072831f18fa4', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 2-1': ['2683a8b5c257e9b5eb1fa2e4487481fe87155ba03341ccb5be6314125315f3ab', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 2-2': ['8d592c342b412aefe4da6558e9d3bbf94d0f2f5dafd9158514718ae829ceba06', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 2-3': ['d5367b2a28cb18046879481af252f369e1a245e68467bf19ab6de979bb7f9712', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 2-4': ['3e3d9491ed0ce3f778e0938bb5eacea98cb3cd7d5ab0092e2e5811387baa1ed1', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 3-1': ['6b478a554713b8d6a5802f3e9b0fb055b529b86dae818f969b29e20d8ba1ffad', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 3-2': ['3c3bd619f12dbbdd62f035ac00a63c494cbfa8a27f1ebbad0002f6d8481e8fff', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 3-3': ['08904827c223d976f595021859b21ccbec5bd604babe28d5cf118ad07c68486b', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 3-4': ['0209d8772fd7b5d4f363dd84707e3c3842d27b0b79bb37549c1a8f99cea4766f', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 4-1': ['24559cbffce413532dde24f7abb8e3be1e8e9c452a08625695edb7afe89464bc', ['V190 · 青灰玻璃 4'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 4-2': ['1e4032278864a80230fe4652fc99d15c13158c25f68002cf788c94dcefdb2ab1', ['V190 · 青灰玻璃 3'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 4-3': ['42fff69be50d1c8d24fdfb3d35b2ca18e4f5dd332626b94da3a22c2a29a73cfe', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡玻璃 4-4': ['46bbb1c0baf1afa2d65398039611704737d52660d5d2082c910c20159dabc395', ['V190 · 青灰玻璃 1'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡跨梃 1': ['0bf7787d9c0e65d5d7e282affcab793dd780bcd743f77629c303993636f48f9d', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡跨梃 2': ['5e63672ef0ebfd73ff0432d4e897c2f02c46428f11a5e4be920757086665e042', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡跨梃 3': ['3bf038233cccc63a84189c3d80c6223cfac770730e8cb7c3c6ee247dbcec255e', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡跨梃 4': ['e469082f533e80e172bd812754373ed98dafb5179430fc36fe4dfef6d7fa25a0', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡跨梃 5': ['d0f9023288158dd08cd603afdd112f22a21ff2291ea32c7a1992b13cf2e7c395', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡纵梃 1': ['2130772059f541a626327aae466c8cc2b48dcc39bf45a11e7e43d8e1f86e4018', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡纵梃 2': ['068b48f2775675a52f4a9264f08103a5f4e18ff9ae7f68158a62d08c154dee07', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡纵梃 3': ['2970c6831d03a7e71421a3ede66b8fe6322a846d06196db279138dc0938e4d94', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东侧坡脚收边': ['7774001baf77bfdeed25623adb2309f0a53292a8e8cfdf236015ae9fe6c42a60', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 西坡山墙内接带': ['584d3e4d522ac8d31866e268bc2c7171571723a725022f6f4c530b8b1158570b', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 东坡山墙内接带': ['5871dde033004576d46898eb7c92a9bb16b0017d403f84d1ff6b6102a1a0c507', ['V190 · 青灰玻璃 2'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b'], '科学楼双坡 · 中脊压边': ['8b64584357f9ea45798fafb8380c7818937ad562dcab32a6d7ae637b840c897b', ['V190 · 灰蓝分格梃'], '15ec7bf0b50732b49f8228e07d24365338f9e3ab994b00af08e5a3bffe55fd8b']}, 'new': [['37e3769e1b8dcfbcc319faee22849df56e014a570a00eb00cbbf0cf73783ae96', ['V257 · 正面原红饰面', 'V257 · 正面红檐灰蓝薄压沿'], 'c52fc7de8919959ecc992ba9274c339aa92732f53c6ae7a3f4c863a2fbe99cf9'], 12, 20, [['V257 · 正面原红饰面', [0.19806931912899017, 0.021219009533524513, 0.020288562402129173, 1.0], 0.7400000095367432, 0.0, 1.0, [0.19806931912899017, 0.021219009533524513, 0.020288562402129173, 1.0]], ['V257 · 正面红檐灰蓝薄压沿', [0.0989999994635582, 0.12200000137090683, 0.13699999451637268, 1.0], 0.8299999833106995, 0.0, 1.0, [0.0989999994635582, 0.12200000137090683, 0.13699999451637268, 1.0]]]], 'name': 'V257 · 科学楼正面中段红檐', 'materialNames': ['V257 · 正面原红饰面', 'V257 · 正面红檐灰蓝薄压沿']}
def affine(o):
 if not o.parent:return o.matrix_basis
 if o.parent_type!='OBJECT':raise ValueError('原位物体母链不属于预期类型。')
 return affine(o.parent)@o.matrix_parent_inverse@o.matrix_basis
def meshshape(o):
 h=hashlib.sha256()
 M=affine(o);d=o.data
 h.update(struct.pack('<2I',len(d.vertices),len(d.polygons)))
 for v in d.vertices:h.update(struct.pack('<3f',*(M@v.co)))
 for f in d.polygons:h.update(struct.pack('<'+'I'*(len(f.vertices)+1),len(f.vertices),*f.vertices))
 return h.hexdigest()
def mname(m):return re.sub(r'\.\d{3}$','',m.name)if m else None
def witness(o):
 if not o or o.type!='MESH' or o.constraints or o.modifiers or o.hide_viewport or o.hide_render or o.hide_get():return None
 return [meshshape(o),[mname(m)for m in o.data.materials],hashlib.sha256(bytes(int(f.material_index)for f in o.data.polygons)).hexdigest()]
def material(m):
 if not m or not m.use_nodes:return None
 p=m.node_tree.nodes.get('Principled BSDF')
 if not p or any(p.inputs[k].is_linked for k in ('Base Color','Roughness','Metallic','Alpha')):return None
 return [m.name,list(p.inputs['Base Color'].default_value),p.inputs['Roughness'].default_value,p.inputs['Metallic'].default_value,
         p.inputs['Alpha'].default_value,list(m.diffuse_color)]
def norm(q):return json.dumps(q,ensure_ascii=False,separators=(',',':'))
def signature(o):
 w=witness(o)
 if w is None or o.parent or not o.visible_shadow:return None
 return [w,len(o.data.vertices),len(o.data.polygons),[material(m)for m in o.data.materials]]
def guards(scene):
 bpy.context.view_layer.update()
 for n,s in SPEC['fixed'].items():
  if witness(scene.objects.get(n))!=s:raise ValueError('科学楼已核对的原立面附着基准变更：'+n)
 g=scene.collection.children.get(OLD_GABLE)
 if not g or len(g.all_objects)!=55 or {o.name for o in g.all_objects}!=set(SPEC['gable']):
  raise ValueError('正面既有玻璃山墙与双坡定位基准不符。')
 for o in g.all_objects:
  if witness(o)!=SPEC['gable'][o.name]:raise ValueError('正面旧玻璃屋面定位已经改变：'+o.name)
def ready(c):
 return bool(c and c.name==COL and not c.children and len(c.objects)==1 and
  norm(signature(c.objects[0]))==norm(SPEC['new']) and c.objects[0].name==SPEC['name'])
def clear(c):
 if not c:return
 meshes=set();mats=set()
 for o in list(c.objects):
  if o.type=='MESH':
   meshes.add(o.data);mats.update(m for m in o.data.materials if m)
  if o.users_collection==(c,):bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.collections.remove(c)
 for m in meshes:
  if m.users==0:bpy.data.meshes.remove(m)
 for m in mats:
  if m.users==0 and m.name.startswith('V257 · '):bpy.data.materials.remove(m)
def add_v257_science_front_projecting_red_fascia(scene,asset_dir=None):
 guards(scene)
 if STATE in scene or COL in bpy.data.collections or SPEC['name'] in bpy.data.objects or any(m.name in SPEC['materialNames']for m in bpy.data.materials):
  raise ValueError('V257 红檐已安装或同名对象已存在。')
 c=None
 try:
  with bpy.data.libraries.load(str(Path(asset_dir or Path(__file__).resolve().parent)/ASSET),link=False)as(a,b):
   if COL not in a.collections:raise ValueError('找不到红檐安装合集。')
   b.collections=[COL]
  c=b.collections[0]
  if not ready(c):raise ValueError('红檐几何、朝向或饰面签名不符。')
  scene.collection.children.link(c);scene[STATE]=True
  return True
 except BaseException:
  if STATE in scene:del scene[STATE]
  clear(c);raise
def restore_v257_science_front_projecting_red_fascia(scene,asset_dir=None):
 if not scene.get(STATE):return False
 guards(scene)
 c=scene.collection.children.get(COL)
 if not ready(c) or c.objects[0].users_collection!=(c,):raise ValueError('红檐已被改过或另有引用，不自动覆盖修改。')
 clear(c);del scene[STATE];return True
