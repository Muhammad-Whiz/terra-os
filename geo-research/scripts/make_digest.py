import json, re, html

data = json.load(open('/home/z/my-project/geo-research/research/search_results.json'))

def clean(s):
    s = html.unescape(s or '')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

lines = []
for key in sorted(data.keys()):
    entry = data[key]
    lines.append(f"\n{'='*100}")
    lines.append(f"QUERY [{key}]: {entry['query']}")
    lines.append('='*100)
    for i, r in enumerate(entry.get('results', [])[:8]):
        lines.append(f"[{i}] {clean(r.get('name',''))}")
        lines.append(f"    URL: {r.get('url','')}")
        lines.append(f"    {clean(r.get('snippet',''))[:600]}")

out = '\n'.join(lines)
open('/home/z/my-project/geo-research/research/search_digest.txt', 'w').write(out)
print(f"Digest written: {len(out)} chars, {len(data)} queries")
