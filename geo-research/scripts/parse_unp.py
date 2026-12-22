import json, re

d = json.load(open('/home/z/my-project/geo-research/research/page_fetches.json'))
text = d['unp_geografi']['text']

# Split by semester markers
sems = re.split(r'SEMESTER\s+(\d)', text)
# sems: [before, '1', content1, '2', content2, ...]
curricula = {}
for i in range(1, len(sems) - 1, 2):
    num = sems[i]
    content = sems[i + 1]
    if num not in '12345678':
        continue
    # stop content at next TOTAL or next SEMESTER marker
    content = content.split('Total')[0]
    # course pattern: <num> GEO1.62.xxxx Name ( English ) SKS T P L ...
    courses = []
    # Match: digit(s) CODE NAME SKS ...
    pattern = re.compile(
        r'(\d{1,2})\s+([A-Z0-9]{3,4}\d\.\d{2}\.\d{4})\s+(.+?)\s+(\d)\s+\d\s+\d\s+\d')
    for m in pattern.finditer(content):
        no, code, name, sks = m.group(1), m.group(2), m.group(3), int(m.group(4))
        # clean name: strip trailing english translation in parentheses but keep
        courses.append({'no': int(no), 'code': code, 'name': name.strip(), 'sks': sks})
    curricula[num] = courses

for s in sorted(curricula):
    print(f"--- Semester {s}: {len(curricula[s])} courses, total SKS={sum(c['sks'] for c in curricula[s])}")
    for c in curricula[s]:
        print(f"   {c['no']:2d}. {c['name'][:60]} ({c['sks']} SKS) [{c['code']}]")

json.dump(curricula, open('/home/z/my-project/geo-research/data/unp_curriculum_parsed.json', 'w'), indent=1)
print('Saved unp_curriculum_parsed.json')
