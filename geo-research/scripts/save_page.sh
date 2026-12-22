#!/bin/bash
# Usage: save_page.sh <url> <output_dir> <output_name>
URL="$1"; DIR="$2"; NAME="$3"
mkdir -p "$DIR"
agent-browser open "$URL" --timeout 90000 2>&1 | head -2
sleep 6
agent-browser eval "document.documentElement.outerHTML" > "$DIR/${NAME}.html" 2>&1
agent-browser get title 2>&1 | sed 's/^/TITLE: /'
python3 - "$DIR/${NAME}.html" "$DIR/${NAME}.txt" << 'PYEOF'
import re, sys, html as H
raw = open(sys.argv[1], encoding='utf-8', errors='replace').read()
m = re.search(r'<html[\s\S]*</html>', raw, re.I)
if m:
    h = m.group(0)
else:
    h = raw
# unescape JSON-ish escapes commonly present
h2 = h.replace('\\"', '"').replace("\\'", "'")
open(sys.argv[1], 'w', encoding='utf-8').write(h2)
# visible text
text = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->', ' ', h2)
text = re.sub(r'<[^>]+>', '\n', text)
text = H.unescape(text)
text = re.sub(r'[ \t]+', ' ', text)
text = re.sub(r'\n\s*\n+', '\n', text)
open(sys.argv[2], 'w', encoding='utf-8').write(text)
print(f'HTML {len(h2)} bytes; TEXT {len(text)} chars')
PYEOF
