# Campus V261

[整校 HTML](campus_unified_V261.html) 下载后可离线打开。部署入口是 `vpanel-campus-v180/htdocs/index.html`，界面仅更新版本号。[实拍前后对照与可编辑 Blender 快照](外景构件/README.md) 单独存放。

- **科学楼正面两扇中央大窗。** [照片 5](../图片素材/5.jpg)和[照片 6](../图片素材/6.jpg)都拍到三角玻璃正下方的同一对大窗。每扇用两竖、两横细框形成三列三行，沿用原窗框宽度；外框、原玻璃、邻窗和上下红檐保持原样。
- **中央广场彩带外浅石坪。** [原片 01](../视频素材/segment_01.mp4) `00:22.44` 可辨清密集直向石缝，[原片 02.5](../视频素材/segment_02.5.mp4) `00:24.80` 可核对同一块外坪，[照片 1](../图片素材/1.jpg)低角可见交错的石板拼缝。限于看得清的彩带外坪，停显错画的放射凸缝，在原石面上恢复低反差直向拼缝。原坪轮廓、标高、三角彩带和外侧白绘线保持不变。板缝方向有实拍依据，格宽和起缝只作视觉近似。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V261_Campus/install_exteriors.py -- campus_unified_V261.blend
```
