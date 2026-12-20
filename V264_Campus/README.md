# Campus V264

[整校 HTML](campus_unified_V264.html) 下载后可离线打开。部署文件为 `vpanel-campus-v180/htdocs/index.html`，可见界面仅更新版本号。[实拍对照和可编辑 Blender 快照](外景构件/README.md) 单独存放。

**化学实验楼扇形蓝屋面。** [原片 02.5](../视频素材/segment_02.5.mp4) `00:54.90 / 00:55.05` 与独立 [原片 06](../视频素材/segment_06.mp4) `00:04.85 / 00:05.00` 可见蓝顶是低饱和的灰蓝，而非旧模型的亮青。按两处画面共同的色调调整原顶面，不套用更早照片中的棕顶颜色；颜色是外观拟合，非实地色号。扇形轮廓、原瓦缝、白压顶、侧边、下部墙面和已修小盖保持原样。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V264_Campus/install_exteriors.py -- campus_unified_V264.blend
```
