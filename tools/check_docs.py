"""Check local documentation links, attachment names and the size of the R7C gallery."""
from pathlib import Path
import json
import re
from urllib.parse import unquote
root=Path(__file__).resolve().parents[1]
docs=[root/'README.md',root/'00_请先读.md',*root.glob('*/README.md'),*root.glob('docs/*.md')]
for doc in docs:
    for target in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
        if '://' in target or target.startswith('#'):
            continue
        assert (doc.parent/unquote(target.split('#')[0])).exists(),(doc,target)
files=json.loads((root/'assets.json').read_text(encoding='utf8'))['files']
assert set(files)=={'viewer','print','cad','hand','stand','r7c_r7e'}
for item in files.values():
    assert item['file'] in (root/'README.md').read_text(encoding='utf8')
    assert len(item['sha256'])==64 and item['bytes']>0
imgs=list((root/'docs/img').glob('*'))
print(len(docs),'documents,',len(imgs),'images,',sum(x.stat().st_size for x in imgs),'bytes')
