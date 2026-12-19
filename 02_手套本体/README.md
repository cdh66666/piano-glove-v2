# 02_手套本体

五路直插手套本体的打印件与 CAD 参考。**全部在 Releases → `v2.0`**（大文件不进 git 树）：

| 附件 | 放回这里后文件名 | 说明 |
|---|---|---|
| `02_PianoGlove_5xSTS3032_Complete_STL.zip` | `PianoGlove_5xSTS3032_Complete_STL.zip` | 五路直插全套可切片 STL：原版四指指套+五连杆、4× STS3032 背板总成、1 舵机直插拇指、3D 打印 M3 替代拉杆（免买鱼眼）等，39 个 STL + 打印说明 md |
| `02_hand_exo_orig4_print_pack.zip` | `hand_exo_orig4_print_pack.zip` | 五指外骨骼原版四指打印包 + 打印 BOM 清单，32 个 STL |
| `02_hand_exo_thumb_cad_ref.zip` | `hand_exo_thumb_cad_ref.zip` | 拇指 CAD 参考（8 个 STL + 参考图 + HANDOFF_SPEC.md） |

下载：`python tools/fetch_release_assets.py`。

## 原生 STEP（在 `03_评审与物料/step/`）

- `Deck.step`：v8 背板（本体）。
- `ThumbMount.step`：v9 拇指侧架（与 `01_假手与总装/Mount9.zip` 内的是同一份）。

其余零件目前只有 STL，没有 Fusion 原生文件，也没有完整五指的装配 STEP。
