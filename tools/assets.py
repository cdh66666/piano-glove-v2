"""R7C attachment manager. Uses only Python's standard library."""
import argparse
import hashlib
import json
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def verify(file, item):
    if not file.is_file() or file.stat().st_size != item["bytes"]:
        return False
    digest = hashlib.sha256()
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    if digest.hexdigest() != item["sha256"]:
        return False
    with zipfile.ZipFile(file) as archive:
        return archive.testzip() is None

def main():
    parser = argparse.ArgumentParser(description="按需获取 R7C 附件，校验大小、SHA-256 和 ZIP 完整性")
    parser.add_argument("command", choices=["list", "get", "verify"])
    parser.add_argument("groups", nargs="*")
    parser.add_argument("--source", type=Path, help="从本地附件目录复制")
    parser.add_argument("--output", type=Path, default=ROOT/"downloads")
    args = parser.parse_args()
    manifest = json.loads((ROOT/"assets.json").read_text(encoding="utf8"))
    files = manifest["files"]
    for key in args.groups:
        if key not in files:
            parser.error("没有此分组，请先运行 list")
    if args.command == "get" and not args.groups:
        parser.error("请明确选择需要的分组，如 get viewer")
    for key in args.groups or files:
        item = files[key]
        name = item["file"]
        if Path(name).name != name or not name.endswith(".zip"):
            parser.error("附件名异常")
        file = args.output/name
        if args.command == "list":
            print(f"{key:8} {item['bytes']/1e6:6.2f} MB  {name}")
            continue
        if verify(file, item):
            print(f"OK  {file}")
            continue
        if args.command == "verify" or file.exists():
            raise SystemExit(f"文件缺失或校验失败，未覆盖任何已有文件：{file}")
        args.output.mkdir(parents=True, exist_ok=True)
        if args.source:
            source = (args.source/name).open("rb")
        else:
            url = f"https://github.com/cdh66666/piano-glove-v2/releases/download/{manifest['tag']}/{name}"
            try:
                source = urllib.request.urlopen(url,timeout=60)
            except OSError as exc:
                raise SystemExit(f"无法读取 {url}。可用 --source 指定本地附件目录。{exc}")
        with source, tempfile.TemporaryDirectory(dir=args.output) as folder:
            tmp = Path(folder)/name
            with tmp.open("wb") as dest:
                shutil.copyfileobj(source, dest)
            if not verify(tmp, item):
                raise SystemExit(f"校验失败：{name}")
            tmp.rename(file)
        print(f"OK  {file}")

if __name__ == "__main__":
    main()
