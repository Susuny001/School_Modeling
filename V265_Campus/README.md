# Campus V265

[整校 HTML](campus_unified_V265.html) 下载后可离线打开。部署入口为 `vpanel-campus-v180/htdocs/index.html`，可见界面仅更新版本号。[实拍对照和原位 Blender 快照](外景构件/README.md) 单独存放。

**操场跑道东弯的红铺外缘。** [原片 02.5](../视频素材/segment_02.5.mp4) `00:41.00 / 00:42.30` 显示红铺与外侧绿面的分界连续转弯，[原片 05](../视频素材/segment_05.mp4) `00:10.10 / 00:10.70` 从另一机位确认同一红绿弯。接顺旧模型在弯接直段处多出来的折角，只移动原红铺外缘和相连窄面上的局部顶点；不新增地面，保留原标高、内缘、V263 五条分道线、绿坪和其余场坪。弯势来自实拍对照，不是测绘半径。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V265_Campus/install_exteriors.py -- campus_unified_V265.blend
```
