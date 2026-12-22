import importlib.util, json, os

SRC = '/home/z/my-project/geo-research/subjects/i_regional_j_research.py'
OUT = '/home/z/my-project/content/curated/modules_id'

spec = importlib.util.spec_from_file_location('x', SRC)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
SUBJECTS = m.SUBJECTS

DIV_MAP = {
    'Regional and Development Geography': 'Geografi Regional dan Pembangunan',
    'Research and Professional Methods': 'Metode Penelitian',
}

REQ_FIELDS = ['code','title','nameId','division','divisionId','level','semester','credits',
    'descriptionId','deepIntroduction','objectivesId','prerequisitesId','conceptsId',
    'theoriesId','applicationsId','indonesiaExamples','internationalExample','topics',
    'practicalExercises','evaluationQuestions','commonMistakes','conceptualSummary',
    'textbooks','software','competenciesId','finalCompetency']

def audit(s):
    code = s['code']
    path = os.path.join(OUT, code + '.json')
    if not os.path.exists(path):
        return [f'{code}: MISSING FILE']
    raw = open(path, encoding='utf-8').read()
    errs = []
    if '\u2014' in raw:
        errs.append(f'{code}: EM DASH present ({raw.count(chr(0x2014))}x)')
    try:
        d = json.loads(raw)
    except Exception as e:
        return [f'{code}: INVALID JSON: {e}']
    if d.get('code') != code: errs.append(f'{code}: code mismatch')
    for f in REQ_FIELDS:
        if f not in d: errs.append(f'{code}: missing field {f}')
    if d.get('title') != s.get('title'): errs.append(f'{code}: title mismatch: {d.get("title")!r}')
    if d.get('division') != s.get('division'): errs.append(f'{code}: division mismatch: {d.get("division")!r}')
    if d.get('divisionId') != DIV_MAP.get(s.get('division')): errs.append(f'{code}: divisionId wrong: {d.get("divisionId")!r}')
    for f in ['level','semester','credits']:
        if str(d.get(f)) != str(s.get(f)): errs.append(f'{code}: {f} mismatch: {d.get(f)!r}')
    if d.get('textbooks') != s.get('textbooks'): errs.append(f'{code}: textbooks NOT identical')
    if d.get('software') != s.get('software'): errs.append(f'{code}: software mismatch')

    if not (5 <= len(d.get('objectivesId',[])) <= 6): errs.append(f'{code}: objectivesId count {len(d.get("objectivesId",[]))}')
    if not (8 <= len(d.get('conceptsId',[])) <= 12): errs.append(f'{code}: conceptsId count {len(d.get("conceptsId",[]))}')
    for c in d.get('conceptsId',[]):
        if not all(k in c and c[k] for k in ['term','en','def']): errs.append(f'{code}: concept bad {c}')
    if not (4 <= len(d.get('theoriesId',[])) <= 6): errs.append(f'{code}: theoriesId count {len(d.get("theoriesId",[]))}')
    if not (4 <= len(d.get('applicationsId',[])) <= 5): errs.append(f'{code}: applicationsId count {len(d.get("applicationsId",[]))}')
    if not (3 <= len(d.get('indonesiaExamples',[])) <= 4): errs.append(f'{code}: indonesiaExamples count {len(d.get("indonesiaExamples",[]))}')
    for ex in d.get('indonesiaExamples',[]):
        for k in ['title','location','detail']:
            if not ex.get(k): errs.append(f'{code}: indonesiaExamples missing {k}')
    if len(d.get('internationalExample','')) < 80: errs.append(f'{code}: internationalExample too short')
    if not (3 <= len(d.get('practicalExercises',[])) <= 4): errs.append(f'{code}: practicalExercises count {len(d.get("practicalExercises",[]))}')
    if len(d.get('evaluationQuestions',[])) != 5: errs.append(f'{code}: evaluationQuestions count {len(d.get("evaluationQuestions",[]))}')
    for q in d.get('evaluationQuestions',[]):
        if q.get('type') not in ('konsep','esai','numerik'): errs.append(f'{code}: eval q bad type {q.get("type")!r}')
    if len(d.get('commonMistakes',[])) != 5: errs.append(f'{code}: commonMistakes count {len(d.get("commonMistakes",[]))}')
    if len(d.get('competenciesId',[])) != 5: errs.append(f'{code}: competenciesId count {len(d.get("competenciesId",[]))}')
    if len(d.get('finalCompetency','')) < 40: errs.append(f'{code}: finalCompetency too short')
    if d.get('descriptionId','').count('.') < 3: errs.append(f'{code}: descriptionId too short')
    if len(d.get('deepIntroduction','')) < 400: errs.append(f'{code}: deepIntroduction too short ({len(d.get("deepIntroduction",""))})')

    src_topics = s.get('topics', [])
    d_topics = d.get('topics', [])
    if len(d_topics) != len(src_topics): errs.append(f'{code}: topic count {len(d_topics)} != {len(src_topics)}')
    for i, st in enumerate(src_topics):
        dt = d_topics[i] if i < len(d_topics) else {}
        tid = dt.get('topic_id')
        if not tid: errs.append(f'{code}: topic[{i}] missing topic_id')
        for k in ['titleId','introId']:
            if not dt.get(k): errs.append(f'{code}: topic[{i}] missing {k}')
        src_subs = st.get('subtopics', [])
        d_subs = dt.get('subtopics', [])
        if len(d_subs) != len(src_subs): errs.append(f'{code}: topic[{i}] sub count {len(d_subs)} != {len(src_subs)}')
        for j, ss in enumerate(src_subs):
            dsb = d_subs[j] if j < len(d_subs) else {}
            if not dsb.get('id'): errs.append(f'{code}: topic[{i}] sub[{j}] missing id')
            if not dsb.get('titleId'): errs.append(f'{code}: topic[{i}] sub[{j}] missing titleId')
            ex = dsb.get('explanationId') or ''
            if len(ex) < 100: errs.append(f'{code}: topic[{i}] sub[{j}] expl too short ({len(ex)})')
            if 'misconception' not in dsb: errs.append(f'{code}: topic[{i}] sub[{j}] missing misconception key')
    return errs

all_errs = []
for s in SUBJECTS:
    all_errs += audit(s)
if all_errs:
    print(f'ERRORS ({len(all_errs)}):')
    for e in all_errs: print(' -', e)
else:
    print('ALL 22 FILES PASS AUDIT')
