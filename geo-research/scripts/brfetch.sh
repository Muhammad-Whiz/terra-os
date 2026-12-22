#!/bin/bash
# Usage: brfetch.sh <pdf_url> <output_path>  (requires an open page on same origin)
URL="$1"; OUT="$2"
LEN=$(agent-browser eval "fetch('$URL').then(r => r.arrayBuffer()).then(b => { var u = new Uint8Array(b); var s = ''; for (var i = 0; i < u.length; i += 8192) { s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); } window.__pdfB64 = btoa(s); return window.__pdfB64.length; })" 2>/dev/null | tail -1 | python3 -c "import sys,json; print(json.load(sys.stdin))")
echo "base64 length: $LEN"
CHUNK=20000
rm -f /tmp/_brpart_*
N=0
while [ $N -lt $LEN ]; do
  P=$((N / CHUNK))
  agent-browser eval "window.__pdfB64.substring($N, $((N + CHUNK)))" 2>/dev/null | tail -1 | python3 -c "import sys,json; sys.stdout.write(json.load(sys.stdin))" >> /tmp/_brpart_$P 2>/dev/null
  N=$((N + CHUNK))
done
cat /tmp/_brpart_* > /tmp/_br_b64.txt
python3 -c "
import base64
b = open('/tmp/_br_b64.txt').read().strip()
d = base64.b64decode(b)
open('$OUT','wb').write(d)
print('written', len(d), 'bytes')
"
file "$OUT"
