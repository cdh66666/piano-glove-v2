# 钢琴手套 v2 最新交付

本页当前以五指 D 版和 r36 固件为准。旧版 R7C–R7E 资料仍保留在下方，不能代替本次五指版本。

## 直接查看

- [D 版真实 STL 交互预览](04_3D预览/D版预览.html)　打开后可旋转、缩放并查看假手和五只前环
- [五指调试台](05_硬件与固件/五指调试台/mini-five.html)　连接台式机桥接服务后做状态读取、中心位保存、逐指抬起/按下和五指轮奏
- [D 版复核记录](05_硬件与固件/五指调试台/五指测试记录/五指调试与D版复核.md)
- [r36 固件源码](05_硬件与固件/五指调试台/firmware-r36-src/)　版本 `2.2.5-r36.0`，保留安全卸力和反馈校核

## 动图和短视频

| 内容 | 预览 |
|---|---|
| 五指轮奏动图 | ![五指轮奏](docs/img/play.webp) |
| 逐指抬起与归位 | [MP4](docs/evidence/逐指抬起归位.mp4) |
| 反置五指测试与节奏段 | [MP4](docs/evidence/反置五指测试与节奏段.mp4) |
| D 版关节对照 | ![D版假手关节对照](docs/evidence/D版假手关节对照.png) |
| 结构安装动图 | ![安装动图](docs/img/r7d_install.png) |

视频已压缩到适合网页查看的大小。动图和视频只证明本次演示动作，不能替代实戴、连续负载和长期耐久验收。

## 当前实机对应模型

[当前实机 R7C54 交互预览](04_3D预览/当前实机R7C54/) 已补入 STEP、四板打印包、静态图和实机视频。

## 两套指套版本

- [小号指套版](02_手套本体/小号指套版/)：原始小指套基线
- [大号 D 版](02_手套本体/大号D版/)：五指加宽、四指去台阶
- [版本总览](02_手套本体/)

## 本次模型改动

D 版清除了四指前环内壁的台阶，保留原孔位和轴线，并把假手关节、指套和五指控制页放在同一版本目录。打印包和大体积加工资料不直接塞进仓库，仓库保留轻量预览、源码、记录和演示证据。

---
# 钢琴手套 · 五路直插 R7C

五台 STS3032-C001 分别驱动右手五指。四指用五根连杆带动近、远两个指套，拇指用球头杆直连斜耳。先在可动假手上检查按下、抬起和卡滞。

## 当前结构迭代 R7C–R7E

R7C 分体底座、活动指套和四排连杆，R7D 带线舵机导轨，以及 R7E 拇指快拆座已整理成一套可下载资料。完整包包含 Bambu 3MF、STEP/STL、安装图和三个可交互预览。现阶段仍需逐件打印并做实物试装。

**下载完整包**　[R7C-R7E-bundle-2026-12-21.zip](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-R7E-bundle-2026-12-21.zip)
文件大小和 SHA-256 见 [附件清单](assets.json)，也可运行 `python tools/assets.py get r7c_r7e` 下载并校验。

| R7C 分体底座 | R7C 活动指套 | R7C 四排连杆 |
|:---:|:---:|:---:|
| ![R7C 分体底座](docs/img/01_R7C_Split.webp) | ![R7C 活动指套](docs/img/02_R7C_Cuffs.webp) | ![R7C 四排连杆](docs/img/03_R7C_Links.webp) |

| R7D 线束导轨安装 | R7E 拇指快拆座安装 |
|:---:|:---:|
| ![R7D 线束导轨安装](docs/img/r7d_install.png) | ![R7E 拇指快拆座安装](docs/img/r7e_install.png) |

详细分件、打印注意和验证边界见 [R7C–R7E 结构迭代记录](docs/R7C-R7E_迭代.md)。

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




