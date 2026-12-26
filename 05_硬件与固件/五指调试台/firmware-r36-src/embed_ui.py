"""Regenerate the embedded hotspot calibration page."""
from pathlib import Path
import gzip, re
Import('env')
root = Path(env['PROJECT_DIR'])
page = (root / 'host' / 'five-range.html').read_bytes()
packed = gzip.compress(page, 9, mtime=0)
header = root / 'src' / 'software_ui.h'
text = header.read_text(encoding='utf-8')
replacement = 'const uint8_t FIVE_RANGE_HTML_GZ[] PROGMEM={' + ','.join(map(str, packed)) + '};'
text, count = re.subn(r'const uint8_t FIVE_RANGE_HTML_GZ\[\].*?PROGMEM=\{.*?\};', replacement, text, count=1, flags=re.S)
if count != 1:
    raise SystemExit('FIVE_RANGE_HTML_GZ not found')
header.write_text(text, encoding='utf-8')
