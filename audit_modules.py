import importlib.util, json, os, sys

SPEC = importlib.util.spec_from_file_location('x','/home/z/my-project/geo-research/subjects/i_regional_j_research.py')
MOD = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(MOD)
OUTDIR = '/home/z/my-project/content/curated/modules_id'

REQUIRED_KEYS = ["code","title","nameId","division","divisionId","level","semester","credits",
    "descriptionId","deepIntroduction","objectivesId","prerequisitesId","conceptsId","theoriesId",
    "applicationsId","indonesiaExamples","internationalExample","topics","practicalExercises",
    "evaluationQuestions","commonMistakes","conceptualSummary","textbooks","software",
    "competenciesId","finalCompetency"]

def audit(s):
    code = s['code']
    path = os.path.join(OUTDIR, code + '.json')
    issues = []
    if not os.path.exists(path):
        return ['MISSING FILE']
    try:
        d = json.load(open(path))
    except Exception as e:
        return ['JSON PARSE ERROR: ' + str(e)]
    if '—' in json.dumps(d, ensure_ascii=False):
        issues.append('EM DASH PRESENT')
    for k in REQUIRED_KEYS:
        if k not in d:
            issues.append('missing key: ' + k)
    if issues and any(('EM DASH' in i or 'JSON' in i or 'missing key' in i) for i in issues):
        return issues
    if d.get('code') != code: issues.append('code mismatch')
    # accepted title: full source title, or English part before parenthetical (nameId carries Indonesian)
    en_part = s['title'].split(' (')[0].strip()
    id_part = s['title'][s['title'].find('(')+1:s['title'].rfind(')')].strip() if '(' in s['title'] else ''
    if d.get('title') not in (s['title'], en_part): issues.append('title mismatch')
    if id_part and d.get('nameId') != id_part: issues.append('nameId mismatch: %r' % d.get('nameId'))
    if d.get('textbooks') != s.get('textbooks'): issues.append('textbooks not exact')
    if d.get('software') != s.get('software'): issues.append('software mismatch')
    exp_div = 'Research Methods' if code.startswith('J') else 'Regional Geography and Development'
    if d.get('division') != exp_div: issues.append('division mismatch: %r' % d.get('division'))
    # topics/subtopics coverage (match by order, source topics have title+subtopics strings)
    src_topics = s.get('topics', [])
    got_topics = d.get('topics', [])
    if len(got_topics) != len(src_topics):
        issues.append('topic count %d != source %d' % (len(got_topics), len(src_topics)))
    for i, t in enumerate(src_topics):
        if i >= len(got_topics): break
        tt = got_topics[i]
        tid = tt.get('topic_id', 't%d' % (i+1))
        if not tt.get('titleId'): issues.append('topic %d missing titleId' % i)
        if not tt.get('introId'): issues.append('topic %d missing introId' % i)
        src_subs = t.get('subtopics', [])
        got_subs = tt.get('subtopics', [])
        if len(got_subs) != len(src_subs):
            issues.append('topic %s: subtopic count %d != source %d' % (tid, len(got_subs), len(src_subs)))
        for j in range(min(len(got_subs), len(src_subs))):
            g = got_subs[j]
            if not g.get('id'): issues.append('topic %s sub %d missing id' % (tid, j))
            if not g.get('titleId'): issues.append('topic %s sub %d missing titleId' % (tid, j))
            expl = g.get('explanationId') or ''
            if len(expl) < 60: issues.append('topic %s sub %d explanationId too short (%d)' % (tid, j, len(expl)))
            if g.get('misconception') is not None and not isinstance(g.get('misconception'), str):
                issues.append('topic %s sub %d bad misconception type' % (tid, j))
    # count checks
    n_obj = len(d.get('objectivesId', []))
    if not (5 <= n_obj <= 6): issues.append('objectivesId count %d' % n_obj)
    n_con = len(d.get('conceptsId', []))
    if not (8 <= n_con <= 12): issues.append('conceptsId count %d' % n_con)
    n_the = len(d.get('theoriesId', []))
    if not (4 <= n_the <= 6): issues.append('theoriesId count %d' % n_the)
    if not (4 <= len(d.get('applicationsId', [])) <= 5): issues.append('applicationsId count')
    n_ie = len(d.get('indonesiaExamples', []))
    if not (3 <= n_ie <= 4): issues.append('indonesiaExamples count %d' % n_ie)
    if not (3 <= len(d.get('practicalExercises', [])) <= 4): issues.append('practicalExercises count')
    if len(d.get('evaluationQuestions', [])) != 5: issues.append('evaluationQuestions count')
    if len(d.get('commonMistakes', [])) != 5: issues.append('commonMistakes count')
    if len(d.get('competenciesId', [])) != 5: issues.append('competenciesId count')
    for ie in d.get('indonesiaExamples', []):
        if not all(k in ie and ie[k] for k in ('title','location','detail')):
            issues.append('indonesiaExample missing fields')
    for q in d.get('evaluationQuestions', []):
        if q.get('type') not in ('konsep','esai','numerik'): issues.append('bad eval type: %r' % q.get('type'))
    for c in d.get('conceptsId', []):
        if not all(k in c and c[k] for k in ('term','en','def')): issues.append('concept missing fields')
    if not d.get('divisionId'): issues.append('divisionId missing')
    return issues

codes = sys.argv[1:] if len(sys.argv) > 1 else [s['code'] for s in MOD.SUBJECTS]
sm = {s['code']: s for s in MOD.SUBJECTS}
total_bad = 0
for c in codes:
    s = sm[c]
    iss = audit(s)
    status = 'OK' if not iss else 'ISSUES'
    if iss: total_bad += 1
    print(c, status)
    for i in iss: print('   -', i)
print('---')
print('files with issues:', total_bad, '/', len(codes))
