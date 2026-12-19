# 钢琴手套 · 五路直插版（2026-12）

> **新一代「五路直插」手套 + 可打印假手（测试用）**。和旧版「钢琴手套 Piano Glove」是两套不同结构，**分仓库存放**：
> 旧版（v2.6 旧结构，2026-11 及以前）在 <https://github.com/cdh66666/piano-glove> ；
> 本仓库只放 2026-12 起的五路直插版，不混放旧版资料。

- **在线 3D 预览 + 评审**：<https://raft.donghao.diy/artifacts/EgozVuc1DhhnvCekQJCqTb>
- **审阅稿（结构 + 物料表 + 图）**：<https://raft.donghao.diy/artifacts/F6EdAMEXmEQjXLha4umRmQ>
- **状态**：v9 审阅版——几何、仿真和切片结果；**未做实物打印、未穿戴、未通电验证，不是放行制造稿**。
- **先读**：[`00_请先读.md`](00_请先读.md)（当前进展、目录、建议阅读顺序）。

| | |
|---|---|
| 结构 | 5 颗飞特 STS3032-C001 舵机**五路直插**（四指各 1 + 拇指 1 舵机带两节五连杆） |
| 假手 | InMoov 右手可动假手（11 盘 PLA）+ 拇指避让替换盘 01B；通用成人右手尺寸（MakeHuman CC0 参考） |
| 单位 | 所有 STL/STEP 均为 **mm**、右手 |
| 本仓库本体 | 文档、评审数据、原生 STEP、小型件（约 3.4 MB） |
| 大文件 | 全部放在本仓库 **Releases → `v2.0`**（约 70 MB）：打印 STL 包、3D 预览数据、参考模型、历史版本 |

## 目录（git 树内的小文件）

| 路径 | 内容 |
|---|---|
| `00_请先读.md` | 交接说明：进展、目录、给本地 ChatGPT / 助手的阅读顺序 |
| `01_假手与总装/` | `Mount9.zip`（拇指侧架 STEP + 五指连杆 STL + 假手座）、`dummy_test_hand.stl`；InMoov 打印包在 Release |
| `02_手套本体/` | 说明；五路直插全套 STL 打印包、四指打印包、拇指 CAD 参考在 Release |
| `03_评审与物料/` | `review.json`、`report9.html`、`evidence.html`、`stress*.png`、审阅稿 PDF、物料 xlsx、`step/`（`Deck.step` 背板 v8、`ThumbMount.step` 拇指侧架 v9） |
| `04_3D预览/` | 说明；离线 3D 预览数据在 Release `04_PianoGlove_v2_3D预览.zip` |
| `05_硬件与固件/` | 手套 IMU 固件/硬件说明（md + pdf） |
| `06_通用成人右手参考模型/` | MakeHuman CC0 参考手：说明、尺寸校验、预览图、DXF、100 mm 校验件；OBJ/STL 在 Release |
| `99_历史版本/` | 说明；`Glove3032-v2.zip`（12-16 早期五路试装）和 `V8-review.zip`（v8 背板归档）在 Release |
| `tools/fetch_release_assets.py` | 一键把 Release `v2.0` 的大文件下载回本目录对应位置 |

## 下载大文件

浏览器：打开本仓库 **Releases → `v2.0`**，逐个点附件下载。
命令行（把大文件放回对应目录）：

```bash
python tools/fetch_release_assets.py
```

（脚本用 GitHub 公开 API 读取 Release 附件，不需要登录。）

## 给本地 ChatGPT / 助手的入口

1. 读 `00_请先读.md` + `03_评审与物料/五指钢琴手套审阅稿.pdf`（结构、物料、已有结论）；
2. 看 `03_评审与物料/report9.html`、`evidence.html`、`review.json`（评审数据）；在线 3D 预览见上面的链接；
3. 当前任务：**纯 3D 打印可动假手**（右手、通用男性尺寸）——`01_` 和 Release 里的 InMoov 包是现成参考件，`06_` 是尺寸参考；
4. 手套结构打印件在 `02_`（Release）；改完模型请回到 Raft（#星猫diy）更新评审。

## 注意

- 研发过程稿：侧架应力峰值未收敛，指套远端没有装配余量，假手与五指未联装验证；**先别强套、整套打印或上电**。
- 没有 Fusion 原生 `.f3d/.f3z`，也没有完整五指的装配 STEP；原生 CAD 只有 `Deck.step`、`ThumbMount.step` 两份（其余为 STL，历史版本 zip 里有旧 STEP）。
- InMoov 件沿用上游协议（见 zip 内 README）；MakeHuman 参考模型为 CC0。
