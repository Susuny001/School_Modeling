# Campus V263

[整校 HTML](campus_unified_V263.html) 下载后可离线打开。部署入口为 `vpanel-campus-v180/htdocs/index.html`，可见界面仅更新版本号。[实拍对照和原位 Blender 快照](外景构件/README.md) 单独存放。

**操场跑道东弯接直段。** [原片 02.5](../视频素材/segment_02.5.mp4) `00:41.00 / 00:42.30` 可以看见分道线顺着弯道接到直段，并非旧模型的连续反折。[原片 05](../视频素材/segment_05.mp4) `00:10.10 / 00:10.70` 及 [04](../视频素材/segment_04.mp4) `00:16.23 / 00:16.37` 从另外的机位确认同一红弯和连续线的外观。

仅接顺模型原有五道分道漆的这一段，保留两端原线、原漆面颜色和标高。没有补认不清的线、重画红铺边界或改邻接场坪和草地。弧形按可见外观拟合，不是测绘半径或实际道数认定。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V263_Campus/install_exteriors.py -- campus_unified_V263.blend
```
