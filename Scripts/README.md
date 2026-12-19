# 接续共用代码：什么时候调用

接手续改使用已有 `.blend`。本目录保留多轮实际重复使用的功能代码；旧文件名的新旧不作为筛选标准。没有版本 seed、建筑修补入口、课堂翻向、树木替换、迁移、收尾、临时测试或模型文件。各版本实际建模、导出和检查结果记录在对应版本目录，不能以脚本存在代替实际运行。

## 按任务找脚本

| 要做的事 / 何时调用 | 脚本与函数 | 输入和调用方式 |
|---|---|---|
| 要从多边形、带孔轮廓做真实厚墙、楼板、弧边实体 | `python/geometry_prism.py` → `closed_prism(poly,height,z,delta=...)` | Python 导入函数，传 Shapely 多边形、厚度/高度、底面Z；返回 Trimesh。已包含浮点导出后闭合/绕序检查。修改实体轮廓时用，不是每次打开工程都调用。 |
| 要读取未压缩的材料批次 GLB，分析顶点/面，取出某物件的面段 | `python/glb_mmap.py` → `ActualGLB(path)`；`python/mesh_parts.py` → `getparts(row,G)` | `g=ActualGLB(path)`，用 `g.G` 的材料顶点/面数组配合物件清单 `row`。它不支持 Meshopt、任意交错属性；**不能直接喂当前压缩 GLB**。普通 Blender 编辑不需要调用。 |
| 修墙洞/板边时，要只切掉指定平面或包围盒内三角面 | `python/mesh_parts.py` → `flat_cut(parts,axis,plane,cut)` / `subtract_volume(parts,lower,upper)` | parts 是 `(材料名,顶点数组,三角面数组)` 列表；传裁切多边形或三维范围。它们切三角面，不自动补洞侧壁；需要实体闭合时配合上面的棱柱函数。 |
| 程序生成了材料合批网格，需要还原逐窗/逐门等独立对象和父级 | `python/semantic_native.py` → `build_semantic_native(data,acc,materials,manifest_path,glb_path,...,inventory_path=...)` | 在 Blender Python 中调用；传对应 GLB 数据、读取函数、Blender材质和**同一份网格的准确 face_runs 物件清单**。不在 import 时修改场景；调用会重建物件，使用工程副本。直接编辑当前 `.blend` 不必调用。**旧174清单不能套回已重排索引的175压缩GLB。** |
| 新一轮要按语义物件导出并核对独立 FBX | `python/fbx_export.py` → `export_campus_fbx(native,glb,fbx,audit,inventory_path)` | 先在 Blender 打开相应已保存工程，传同一版原生、查看GLB、目标FBX、核验输出及新物件清单。保留实际多轮用过的层级、退化面处理、透明兼容和核对核心；清单路径改为参数。普通手动 FBX 导出可直接用 Blender 菜单，无需强行使用这套清单流程。 |
| 新做了查看用 GLB，需要减小传输体积 | `glb/encode.mjs` | `node glb/encode.mjs 未压缩查看模型.glb 压缩查看模型.glb`。保留实际编码/焊接/重排/即时解码检查核心，去掉175专用输入、恢复旧材质和输出路径；不简化三角面，不量化位置。只接受本项目未压缩、POSITION、Uint32索引、三角面批次。源文件不能已经是 Meshopt。Node 18+，所需编码库已附，不需联网安装。 |
| 修改模型后，需要新的离线预览 HTML；或修改移动/光影/控制方式 | `viewer/embed_model.py` 与 `viewer/campus.template.html` | `python viewer/embed_model.py 新查看模型.glb 打开地图.html`。前者抽出146—174多轮相同的gzip/Base64嵌入步骤；后者是现用查看器去掉模型数据后的源码。改控制/着色/快捷相机时改模板；只换模型时调用嵌入脚本。输出要求新文件，不覆盖输入。 |
| 渲染检查时调整观察位置，或套用已经求得的原视频相机 | `python/camera_tools.py` → `camera(cam,pos,target,ortho=False)` / `calibrated(scene,cam,c)` | 在 Blender Python 中调用，传当前场景/相机；c 含 `size,K,R,t,C`。第二个函数沿用项目无畸变、同焦距的相机约定，并比较CV投影与Blender投影；不是自动标定视频的工具。这里只放相机核心，不带旧机位列表、重建场景或渲染任务入口。 |
| Unity 中只改一个物件的材质，避免同类物件一起变 | `unity/Editor/CampusIndependentMaterial175.cs` | 放进接手工程 Assets 下的 Editor 文件夹，场景中选物件，点 `Campus/V175/选中物件独立材质`。当前 unitypackage 已含同名脚本，有了就不要重复安装。名字保留175，但复制材质/重新绑定的核心在174、175实际复用，后续仍适用。 |

将 htdocs 的当前外景改动一并内嵌为可双击的单文件：`python viewer/embed_model.py --from-deployment 部署包/htdocs 新预览.html`。正式整校的查看界面只更新版本号，原有操作项照旧；改动快照从对应版本目录访问，不在首页或单文件里另设入口。原部署入口和模型文件不变，输出须是新文件。

Blender 的 `python/panel_finish.py` 提供 `add_panel_finish(材质, width, height, seam)`，为现有 Principled 饰面添加窄分缝。不改网格、底色或现有凹凸输入；重复调用不叠加。

## 接续主线

### 新增共用工具

- `bump_version.py`：在仓库根目录运行 `python3 Scripts/bump_version.py`，仅把 README 的“当前版本”和“当前进度”加 1，不改历史记录。可用 `--dry-run` 预览；两处版本不一致时拒绝写入。
- `python/architecture.py`：Blender Python 中可调用的独立可编辑建筑构件。`wall` 生成带真实贯通洞口和洞口侧壁的厚墙；`solid` 生成带楼梯孔洞的楼板；`window` 分别生成薄玻璃和框；`u_stair` 生成双跑踏步、承重斜板、平台与扶手，返回需要从上层楼板扣除的孔洞范围。所有长度单位为米。调用者负责用现场依据确定位置，并检查楼板孔洞及出入口连通。
- `python/export_viewer_glb.py`：在已打开的 Blender 场景中调用 `export_viewer_glb(新输出路径)`，将当前原生场景的世界坐标几何导出为查看器需要的 POSITION/Uint32 材质批次。它不会合并或改写原生对象，不做三角面简化，也不会覆盖已有文件。随后使用 `glb/encode.mjs` 和 `viewer/embed_model.py`。当前适用于无待应用几何修改器的场景；有修改器时须先在工程副本中应用并核验。

### V177 查看器改动与复查

材质可通过 Blender 自定义属性 `viewer_smooth_shading=True` 选择查看器平滑法线；导出器将其写入材质 `extras.campus_smooth_shading`。当前只有孔子像三个铜材质使用，树冠不使用，不新增树叶或模型三角面。仅需外观平面着色的材料保持默认。

查看器上传 GPU 后解除 CPU 端解码副本的引用，允许浏览器回收；相机、视场、光影和画布尺寸未变化时不重复绘制整座校园。按键移动、拖动、预设视角、视场设置、光影开关和窗口缩放仍触发绘制。首次画面 GPU 完成后才显示“模型已载入”。这些改动不改变内嵌模型几何。

以上显示调度改动位于共用模板，下次导出 HTML 时生效；本次未替换已发布的 V177 HTML 或原生模型。`embed_model.py` 会先检查模板，遇到 Git 冲突标记或内嵌模型声明数量不为 1 时拒绝生成，保留输出路径原状。

用户这次提供的 23,528,704 字节 V177 HTML 含 `<<<<<<< HEAD` / `=======` / `>>>>>>> fe41435…`，两侧分别完整对应旧 V177 和重传 V177。两份模型数据使文件接近翻倍，冲突标记直接导致 JavaScript 语法错误。拉取后检查 `git status`，解决合并冲突后再打开；只删除标记却留下两个 `GLB_GZIP_B64` 声明也会报错。不要把含冲突的文件当作成功合并的版本。

导出 HTML 后须按普通运行方式实际打开并点击、移动和调整设置，检查首帧、持续交互、错误及上下文丢失。不能只暂停渲染后截图就认定交互通过。云端策略若阻止 `file://`，必须如实记录未验证直接文件打开；HTTP 或断网供给主文档通过不能替代用户实际打开方式的验证。HTML 上限为 30,000,000 字节；原生 `.blend` 与内嵌模型必须对应同一次修改。

当前云环境可用 `/workspace/venvs/blender45/bin/python` 执行 Blender Python；该目录内运行时为 bpy 5.0.1，目录名保留自环境安装阶段。系统 `/usr/bin/blender` 4.3.2 会对当前工程发出新版文件警告，不用于覆盖保存。

手工继续建模：打开现有 `.blend` → 修改并另存 → 需要时导出/预览。**不要为了接手续改先运行语义重建函数**；它服务于程序网格流水线。

程序继续建模：几何/裁切核心 → 同步生成物件清单 → 需要时用语义重建及核验导出核心 → 查看GLB压缩 → 嵌入HTML。物件清单必须与当前网格面索引对应，不能拿旧数据顶替。

FBX 不必另传：Blender 接手续改有当前 `.blend` 即可；Unity 接续可给现有 `.unitypackage`，里面已有同一份 FBX。当前 GLB 是合批预览，不是逐物件编辑主文件。

## 复用依据和保留判断

- 棱柱函数虽源名带143，后续150科学楼外墙与174墙洞/楼板仍调用，保留。
- GLB内存映射读取器源名带146，150、174、175等生成/核对流程持续导入，保留。
- 按面段还原独立物件的主体来自144，经过160父级原点处理，173/174仍沿用；提取运行中实际采用的处理，不带160那次移动试验，保留。
- 三角面裁切/取物件面段跨多次窗洞、墙板修订复用；剥离建筑坐标和修补名单，保留。
- FBX函数主体149、169、174、175反复用于实际导出；保留最新透明兼容，去掉版本清单路径绑定，保留。
- 相机核心来自持续被后续渲染入口引用的144公共渲染代码；保留定位/投影函数，去掉整场景加载、灯光试验和具体渲染清单。
- 查看器及gzip嵌入跨多版本沿用；保留现用核心。GLB编码是近期新增但已用于有/无光影两种实际输出，后续每轮控制查看文件大小仍直接需要，保留编码核心，不传175那次植物替换或材质修复入口。
- Unity独立材质复制逻辑在174和175实际导入/编辑核验中复用；继续做Unity微调仍有用，保留。

这些是共用功能的提取，参数化只替换硬编码路径或原先依赖的全局变量；没有为交接另写一套模型生成器。复用的函数体出处在 `来源.json` 中。

## 依赖与范围

Python几何/网格模块使用 NumPy、Trimesh、Shapely 2.1+；Blender模块使用其自带 bpy/mathutils/NumPy，外部包须匹配该 Blender 的 Python 版本，不把其它 Python 的二进制包直接混进来。查看器/嵌入脚本不需要 Python 第三方包。Meshoptimizer 1.3.0 的必要运行文件。
