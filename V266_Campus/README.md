# Campus V266

[整校 HTML](campus_unified_V266.html) 下载后可离线打开。部署入口为 `vpanel-campus-v180/htdocs/index.html`，可见界面仅更新版本号。[实拍对照和原位 Blender 快照](外景构件/README.md) 单独存放。

**行政楼三角山墙左半的两段斜杆。** [原片 01](../视频素材/segment_01.mp4) `00:23.10` 与 [02.5](../视频素材/segment_02.5.mp4) `00:26.00` 对得上同一座山墙和两侧屋盖，细杆方向以不同机位的[照片 1](../图片素材/1.jpg)和[照片 2](../图片素材/2.jpg)为准。把靠中央、原来朝外向下的两段改为朝中央向下，沿用金属杆厚和模型原外框落点。只改已确认的两段，原玻璃、竖框、右半、红灰两坡和现状灰墙保持原样。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V266_Campus/install_exteriors.py -- campus_unified_V266.blend
```
