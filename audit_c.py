import importlib.util, json, sys, os

BASE = '/home/z/my-project/content/curated/modules_id'
spec = importlib.util.spec_from_file_location('x', '/home/z/my-project/geo-research/subjects/c_human.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

REQUIRED_KEYS = ["code","title","nameId","division","divisionId","level","semester","credits",
"descriptionId","deepIntroduction","objectivesId","prerequisitesId","conceptsId","theoriesId",
"applicationsId","indonesiaExamples","internationalExample","topics","practicalExercises",
"evaluationQuestions","commonMistakes","conceptualSummary","textbooks","software","competenciesId","finalCompetency"]

def audit(s):
    code = s['code']
    path = os.path.join(BASE, code + '.json')
    problems = []
    if not os.path.exists(path):
        return code, ['MISSING FILE']
    try:
        d = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        return code, ['JSON PARSE ERROR: %s' % e]
    # em dash check on whole file text
    raw = open(path, encoding='utf-8').read()
    if '\u2014' in raw:
        problems.append('EM DASH present')
    # keys
    for k in REQUIRED_KEYS:
        if k not in d:
            problems.append('missing key: ' + k)
    # identity
    if d.get('code') != code: problems.append('code mismatch')
    en_title = s.get('title','').split('(')[0].strip()
    id_name = s.get('title','').split('(')[-1].rstrip(')').strip() if '(' in s.get('title','') else ''
    if d.get('title') != en_title: problems.append('title mismatch: %r vs %r' % (d.get('title'), en_title))
    if d.get('nameId') != id_name: problems.append('nameId mismatch: %r vs %r' % (d.get('nameId'), id_name))
    if d.get('division') != 'Human Geography': problems.append('division wrong')
    if d.get('divisionId') != 'Geografi Manusia': problems.append('divisionId wrong')
    if d.get('level') != s.get('level'): problems.append('level mismatch')
    if d.get('semester') != s.get('semester'): problems.append('semester mismatch')
    if d.get('credits') != s.get('credits'): problems.append('credits mismatch')
    if d.get('textbooks') != s.get('textbooks'): problems.append('textbooks NOT exact')
    if d.get('software') != s.get('software'): problems.append('software mismatch')
    # counts
    c = d.get('conceptsId', [])
    if not (8 <= len(c) <= 12): problems.append('conceptsId count %d' % len(c))
    for item in c:
        if not all(k in item for k in ('term','en','def')): problems.append('concept missing fields')
    t = d.get('theoriesId', [])
    if not (4 <= len(t) <= 6): problems.append('theoriesId count %d' % len(t))
    a = d.get('applicationsId', [])
    if not (4 <= len(a) <= 5): problems.append('applicationsId count %d' % len(a))
    ie = d.get('indonesiaExamples', [])
    if not (3 <= len(ie) <= 4): problems.append('indonesiaExamples count %d' % len(ie))
    for item in ie:
        if not all(k in item for k in ('title','location','detail')): problems.append('indonesiaExample missing fields')
    pe = d.get('practicalExercises', [])
    if not (3 <= len(pe) <= 4): problems.append('practicalExercises count %d' % len(pe))
    eq = d.get('evaluationQuestions', [])
    if len(eq) != 5: problems.append('evaluationQuestions count %d' % len(eq))
    for item in eq:
        if item.get('type') not in ('konsep','esai','numerik'): problems.append('eval type bad: %r' % item.get('type'))
    cm = d.get('commonMistakes', [])
    if len(cm) != 5: problems.append('commonMistakes count %d' % len(cm))
    co = d.get('competenciesId', [])
    if len(co) != 5: problems.append('competenciesId count %d' % len(co))
    # description / intro / summary length checks (rough)
    if len(d.get('descriptionId','').split('.')) < 3: problems.append('descriptionId too short?')
    if d.get('deepIntroduction','').count('\n\n') < 1 and len(d.get('deepIntroduction','')) < 400: problems.append('deepIntroduction not 2 paragraphs?')
    # subtopic coverage: derive deterministic ids from source order
    code = s['code']
    cnum = 'C' + code.split('-')[1]
    src_subs = []
    src_topic_map = {}
    for i, t in enumerate(s.get('topics', []), start=1):
        tid = '%s-T%d' % (cnum, i)
        src_topic_map[tid] = {'title': t['title'], 'subs': ['%s-S%d' % (tid, j) for j, stt in enumerate(t.get('subtopics', []), start=1)]}
        for j, stt in enumerate(t.get('subtopics', []), start=1):
            src_subs.append((tid, '%s-S%d' % (tid, j), stt))
    out_topics = {t.get('topic_id'): t for t in d.get('topics', [])}
    for tid in src_topic_map:
        if tid not in out_topics: problems.append('topic missing: ' + tid)
    for tid, sid, srctitle in src_subs:
        tt = out_topics.get(tid)
        if not tt: continue
        subs = {st.get('id'): st for st in tt.get('subtopics', [])}
        if sid not in subs:
            problems.append('subtopic missing: %s/%s' % (tid, sid))
        else:
            st = subs[sid]
            if not st.get('explanationId') or len(st.get('explanationId','').strip()) < 40:
                problems.append('subtopic weak explanation: %s/%s' % (tid, sid))
            if not st.get('titleId'):
                problems.append('subtopic no titleId: %s/%s' % (tid, sid))
    # extra topics/subtopics that are not in source
    for tid, tt in out_topics.items():
        if tid not in src_topic_map:
            problems.append('EXTRA topic not in source: %s' % tid)
        else:
            valid = set(src_topic_map[tid]['subs'])
            for st in tt.get('subtopics', []):
                if st.get('id') not in valid:
                    problems.append('EXTRA subtopic: %s/%s' % (tid, st.get('id')))
    return code, problems

codes = sys.argv[1:] if len(sys.argv) > 1 else [s['code'] for s in m.SUBJECTS]
print('Audit convention: topic_id=<CODE2>-Tn, subtopic id=<CODE2>-Tn-Sm')
fail = 0
for s in m.SUBJECTS:
    if s['code'] not in codes: continue
    code, probs = audit(s)
    nsubs = sum(len(t.get('subtopics', [])) for t in s.get('topics', []))
    if probs:
        fail += 1
        print('%s: %d PROBLEMS (source subtopics=%d)' % (code, len(probs), nsubs))
        for p in probs: print('   -', p)
    else:
        print('%s: OK (source subtopics=%d)' % (code, nsubs))
print('FAIL:', fail)
