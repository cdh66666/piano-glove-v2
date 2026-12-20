# 钢琴手套 · 五路直插 R7C

五台 STS3032-C001 分别驱动右手五指。四指用五根连杆带动近、远两个指套，拇指用球头杆直连斜耳。先在可动假手上检查按下、抬起和卡滞。

| 五指轮奏 | 桌面展示方案 |
|:---:|:---:|
| ![R7C 五指依次按动独立测试键](docs/img/play.webp) | ![粘接式小臂、原主控盒和手套](docs/img/stand.webp) |
| [轻量三维演示](04_3D预览/五指轮奏.html) · 下载后双击 | [看掌根、绑带和盒底怎么配合](docs/展示座.md) |

**进度**　R6 一体假手已实打，手指可被动活动。R7C 已分三盘切片，整机仍在试装阶段。图中的 9 mm 按键行程来自几何轨迹，回程、带载和五路通电待测。

## 先选需要的文件

只看手套运动时，克隆后直接双击 `04_3D预览/五指轮奏.html`。这个轻量版可以离线播放。需要展示座或高精度分件时，再按[预览说明](04_3D预览/README.md)取完整版。

| 目的 | 文件包 | 内容 |
|---|---|---|
| 看动作 | [R7C-Viewer.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-Viewer.zip) | 解压后双击 `R7C.html`，也可直接看短视频 |
| 改结构 | [R7C-CAD.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-CAD.zip) | 139 件手套 STEP、154 件含假手 STEP、上板和底座 |
| 打手套 | [R7C-Print.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-Print.zip) | 三盘 3MF、对应 STL、销轴尺寸及安装说明 |
| 做测试手 | [R6-Hand.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R6-Hand.zip) | 一体活动右手和关节试样，已有 R6 可跳过 |
| 做桌面展示 | [R7C-Stand-Study.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-Stand-Study.zip) | 小臂、旧版原盒、粘接与绑带试片、试切文件 |

大文件按包管理。[附件清单](assets.json)记录每包的大小和 SHA-256。[下载工具](tools/assets.py)支持从本地附件目录或 [GitHub Releases](https://github.com/cdh66666/piano-glove-v2/releases/tag/r7c-study) 取单包。先用 `python tools/assets.py list` 查看清单，也可以[离线导入](docs/维护.md)。`v2.0` 的附件对应旧版 v9，不用于本版装配。

## 看清装配关系

| 手背布置 | 上板固定 | 一体活动指套 |
|:---:|:---:|:---:|
| ![五路拉杆与五台舵机](docs/img/back.webp) | ![三颗沉头螺丝与可拆上板](docs/img/mount.webp) | ![指套锥轴](docs/img/cuff.webp) |
| 四路竖装，拇指侧装 | 三颗 M3×12，从上往下装 | 两段同打，保留轴间隙 |

| 抬起 | 按下 |
|:---:|:---:|
| ![食指抬起](docs/img/index.webp) | ![食指按下](docs/img/index-down.webp) |

单指图隐藏了底座和相邻手指，便于观察金色拉杆、绿色连杆和蓝色指套。五块白色测试键各自运动，间距按假手指尖布置。

[打印与装配](docs/装配.md) · [尺寸和验证范围](docs/验证.md) · [资料导航与版本对应](00_请先读.md) · [旧版主控盒来源](https://github.com/cdh66666/piano-glove/releases/tag/v2.6)
