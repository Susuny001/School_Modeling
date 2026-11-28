1. 把原始校园网页改名为 index.html，放到 convert.bat 旁边。
2. 双击 convert.bat。它用 Windows 自带的 PowerShell，原始 index.html 会保留。
3. 生成的网页在 output/index_fixed.html，模型在 output/assets/。成功后再次运行会更新这两处。模型大于 9.5 MB 时，工具会自动拆成多个文件。
4. 要把它作为 VPanel 首页，把生成的 index_fixed.html 上传为 htdocs/index.html，并把 output/assets 整个放到 htdocs/assets。
5. 通过网站地址打开页面，浏览器需要通过 HTTP 或 HTTPS 请求模型。

此工具适用于使用 GLB_GZIP_B64 内嵌模型的校园 HTML。
