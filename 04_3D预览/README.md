# 看五指怎么动

仓库内的 [五指轮奏.html](五指轮奏.html) 下载后可直接双击。轻量版包含 154 件手套和假手，离线运行，无需安装 CAD。完整版本解压 `R7C-Viewer.zip` 后双击 `R7C.html`，暂停后模型切到高精度显示。选择「食指」可单独观察一条传动链，完整版还可以选择「展示座」查看立放比例。

![R7C 整机及五块独立测试键](../docs/img/hero.webp)

左键自由翻转，右键平移，滚轮缩放。点选后可聚焦、隔离、隐藏和恢复。用「抬起」「按下」固定端点，拖动滑块观察中间姿态。演示不发送硬件指令。

`viewer.html` 是页面源文件，需配合离线包的 `source/` 目录使用。将它复制进该目录后，在该目录运行 `python -m http.server 8080 --bind 127.0.0.1`，浏览器打开 `http://127.0.0.1:8080/viewer.html`。日常查看直接打开打包好的 `R7C.html`。

## v9 历史预览

- **在线**：<https://raft.donghao.diy/artifacts/EgozVuc1DhhnvCekQJCqTb>（v9 整机 + 假手预览，可旋转、切图层、透明度）。
- **离线数据**：Releases → `v2.0` 的 `04_PianoGlove_v2_3D.zip`（约 16.7 MB），含 `index.html`、`meshes.bin.gz`、`review.gz`、`review.json`、`manifest.json`。解压后在浏览器打开 `index.html` 即可离线旋转查看（页面里指向 InMoov/审核页等相对链接在离线包里没有对应文件，需要时去 Release / artifact 看）。

下载：`python tools/fetch_release_assets.py`（会把 zip 放到本目录）。
打开 D版预览.html 可交互查看 D版实际 STL，页面不复用旧 R7C 动画。
