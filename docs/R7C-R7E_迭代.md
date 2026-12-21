# R7C–R7E 结构迭代记录

更新日期为 2026-12-21。资料包将 R7C 分体件、R7D 线束舵机导轨和 R7E 拇指快拆座放在同一个版本中。

## 包内内容

| 分组 | 内容 |
|---|---|
| Bambu_3MF | R7C 底座、活动指套、四排连杆，R7D 导轨，R7E 拇指底座 |
| CAD/R7C_Split | R7C 装配 STEP、分件 STEP、打印 STL 和装配说明 |
| CAD/R7D_Cable | 含线舵机总装和适配 STEP、导轨与线束 STL、安装说明 |
| CAD/R7E_Thumb | 拇指底座与整机 STEP、对应 STL 和紧固说明 |
| Interactive | R7C 五指轮奏、R7D 线束安装、R7E 拇指座三个交互页面 |
| Visuals | 打印摆放、层面、安装关系图 |

完整包在 [GitHub Release](https://github.com/cdh66666/piano-glove-v2/releases/download/r7c-study/R7C-R7E-bundle-2026-12-21.zip)。仓库中的 `assets.json` 保存大小与 SHA-256，下载后可用 `python tools/assets.py verify r7c_r7e` 校验。

## 结构图

![R7D 带线舵机导轨安装](img/r7d_install.png)

![R7D 导轨切层图](img/r7d_layers.png)

![R7E 拇指快拆座和舵机安装](img/r7e_install.png)

![R7E 拇指底座切层图](img/r7e_thumb_layers.png)

## 打印前检查

- Bambu 3MF 保留切片项目设置。打开后选定现场打印机，重新切片并检查耗材、平台、首层和支撑预览，再发送。
- R7C 分成底座、指套、连杆三盘。R6 一体活动假手已打印，用户反馈关节被动转动顺滑，可继续用于试装。
- R7D 的线束路径和螺丝位置需要结合手头舵机、电机线和批头实际确认。
- R7E 用于改善拇指舵机的固定与检修空间。是否能顺利拧紧仍要在打印后用实际工具检查。
- 网页动作、CAD 干涉检查和切片结果都是数字侧证据。它们没有覆盖打印公差、负载耐久、关节寿命和整机通电验收。
