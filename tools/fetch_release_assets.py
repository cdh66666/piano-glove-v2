#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 GitHub Releases (tag v2.0) 里的大文件下载回本仓库对应的目录。

用法（在仓库根目录）：
    python tools/fetch_release_assets.py            # 下载全部缺的附件
    python tools/fetch_release_assets.py --force    # 已存在也重新下载
    python tools/fetch_release_assets.py --list     # 只列出附件和大小

只用 GitHub 公开 API，不需要登录；网络需要能访问 api.github.com / github.com。
"""
import json
import os
import sys
import urllib.request
import zipfile

REPO = "cdh66666/piano-glove-v2"
TAG = "v2.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Release 附件名 -> 放回本仓库的相对路径
MAP = {
    "01_InMoov_11plates.zip": "01_假手与总装/InMoov_11plates.zip",
    "01_InMoov_RightHand_Printable_STL.zip": "01_假手与总装/InMoov_RightHand_Printable_STL.zip",
    "01_right_hand_forearm_printable.stl": "01_假手与总装/right_hand_forearm_printable.stl",
    "02_PianoGlove_5xSTS3032_Complete_STL.zip": "02_手套本体/PianoGlove_5xSTS3032_Complete_STL.zip",
    "02_hand_exo_orig4_print_pack.zip": "02_手套本体/hand_exo_orig4_print_pack.zip",
    "02_hand_exo_thumb_cad_ref.zip": "02_手套本体/hand_exo_thumb_cad_ref.zip",
    "04_PianoGlove_v2_3D预览.zip": "04_3D预览/PianoGlove_v2_3D预览.zip",
    "06_right_hand_forearm_mm.obj": "06_通用成人右手参考模型/right_hand_forearm_mm.obj",
    "06_right_hand_forearm_mm.stl": "06_通用成人右手参考模型/right_hand_forearm_mm.stl",
    "99_Glove3032-v2.zip": "99_历史版本/Glove3032-v2.zip",
    "99_V8-review.zip": "99_历史版本/V8-review.zip",
}


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "piano-glove-v2-fetch"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    args = sys.argv[1:]
    force = "--force" in args
    rel = get_json("https://api.github.com/repos/%s/releases/tags/%s" % (REPO, TAG))
    assets = {a["name"]: a for a in rel.get("assets", [])}
    if "--list" in args:
        for name, asset in sorted(assets.items()):
            print("%10.2f MB  %s -> %s" % (asset["size"] / 1e6, name, MAP.get(name, "(无映射)")))
        return 0
    missing = [n for n in assets if n not in MAP]
    if missing:
        print("Release 里有未映射的附件（跳过，请手动下载）：", ", ".join(missing))
    ok = 0
    for name, asset in sorted(assets.items()):
        if name not in MAP:
            continue
        dest = os.path.join(ROOT, MAP[name])
        if os.path.exists(dest) and os.path.getsize(dest) == asset["size"] and not force:
            print("已有，跳过  %s" % MAP[name])
            ok += 1
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        print("下载 %8.2f MB  %s" % (asset["size"] / 1e6, name))
        req = urllib.request.Request(asset["browser_download_url"], headers={"User-Agent": "piano-glove-v2-fetch"})
        with urllib.request.urlopen(req, timeout=600) as r, open(dest + ".part", "wb") as f:
            while True:
                buf = r.read(1 << 20)
                if not buf:
                    break
                f.write(buf)
        os.replace(dest + ".part", dest)
        if os.path.getsize(dest) != asset["size"]:
            print("  大小不符！应为 %d，实际 %d" % (asset["size"], os.path.getsize(dest)))
            return 1
        ok += 1
    # 解压 3D 预览包，解压后可直接浏览器打开 04_3D预览/index.html
    pv = os.path.join(ROOT, "04_3D预览", "PianoGlove_v2_3D预览.zip")
    if os.path.exists(pv):
        with zipfile.ZipFile(pv) as z:
            z.extractall(os.path.join(ROOT, "04_3D预览", ".."))
        print("已解压 3D 预览包（打开 04_3D预览/index.html）")
    print("完成：%d 个附件在本地。" % ok)
    return 0


if __name__ == "__main__":
    sys.exit(main())
