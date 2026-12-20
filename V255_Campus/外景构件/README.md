# V255 外景构件快照

[整校 HTML](../campus_unified_V255.html) · [原片和同机位前后](对照/南排西一全场白线_实拍与前后对照.jpg)

[南排西一全场白线 · Blender 原位快照](南排西一全场白线_原位.blend)。包含十件可独立编辑的白线：两条宽外弧、两端的三边罚球区、两罚球短弧和两篮下短弧，以及东端两组短标。快照中的原球坪和原框线仅供对照。

正式场景核验旧白线和原水泥的签名，再停显这块全场的两条窄弧与六段旧罚球区线。保留中线中圈、周界、球架及水泥。使用 [整校安装器](../install_exteriors.py) 将原 V180 写入一个不存在的 `.blend` 路径。单件可用[安装脚本](v255_south_westmost_court_markings_native.py)里的 `add_v255_south_westmost_court_markings(scene)` 加载及 `restore_v255_south_westmost_court_markings(scene)` 撤回。
