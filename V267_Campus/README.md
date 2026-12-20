# Campus V267

[整校 HTML](campus_unified_V267.html) 下载后可离线打开。部署使用 `vpanel-campus-v180/htdocs/index.html`，首页界面只更新版本号。[前后对照和 Blender 原位件](外景构件/README.md) 独立存放。

**最北教学楼园侧二层。** 根据这次明确更正，把截图中原先显示为开敞栏杆的一跨二层外立面改为与原三、四层同样的闭合外观：白色墙面、沿用原样的红线和三组不透光灰蓝窗样。墙贴合原楼板和上方白色檐边。既有栏杆、楼板、玻璃、三四层与其他楼面没改；灰蓝窗样不是新开窗。原视频 [06](../视频素材/segment_06.mp4) `00:13.95–00:14.52` 和[照片 3](../图片素材/3.jpg)、[照片 4](../图片素材/4.jpg)只用于辨认楼面，二层样式以此次更正及 [V249 的三、四层外饰](../V249_Campus/README.md)为准，不把照片当作测绘尺寸。

```sh
blender -b V180_Campus/campus_unified_V180.blend --python-exit-code 1 -P V267_Campus/install_exteriors.py -- campus_unified_V267.blend
```
