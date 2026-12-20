# Campus V262

[整校 HTML](campus_unified_V262.html) 下载后可离线打开。部署入口是 `vpanel-campus-v180/htdocs/index.html`，界面仅更新版本号。[实拍前后对照与可编辑 Blender 快照](外景构件/README.md) 单独存放。

**中央广场彩三角之内的浅米石环。** [原片 01](../视频素材/segment_01.mp4) `00:22.44` 的俯视和[原片 10](../视频素材/segment_10.mp4) `00:11.80 / 00:12.15` 的低角都可见浅米石板上的细短拼缝。停显旧模型错画的三道深色凸圈，把放射状亮缝收成轻微的接缝，并以程序材质恢复浅米石的细拼纹理。拼缝尺寸和起缝按可见比例近似。原标高、红星绿圆、邻接灰圈的色带和边界、彩三角，以及外侧浅石坪和白绘线都保留。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V262_Campus/install_exteriors.py -- campus_unified_V262.blend
```
