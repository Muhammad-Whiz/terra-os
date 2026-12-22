import importlib.util, json, os, sys

spec = importlib.util.spec_from_file_location('x', '/home/z/my-project/geo-research/subjects/g_rs_h_env.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SUBJECTS = m.SUBJECTS

OUT = '/home/z/my-project/content/curated/modules_id'

REQ_KEYS = ['code','title','nameId','division','divisionId','level','semester','credits',
 'descriptionId','deepIntroduction','objectivesId','prerequisitesId','conceptsId','theoriesId',
 'applicationsId','indonesiaExamples','internationalExample','topics','practicalExercises',
 'evaluationQuestions','commonMistakes','conceptualSummary','textbooks','software',
 'competenciesId','finalCompetency']

def audit(s, d):
    errs = []
    code = s['code']
    # em dash anywhere in serialized file
    fp = os.path.join(OUT, code + '.json')
    raw = open(fp, encoding='utf-8').read()
    if '\u2014' in raw:
        errs.append('EM DASH found')
    for k in REQ_KEYS:
        if k not in d: errs.append(f'missing key {k}')
    if d.get('code') != code: errs.append('code mismatch')
    if d.get('title') != s.get('title'): errs.append('title mismatch (must be original English)')
    if d.get('division') != s.get('division'): errs.append('division mismatch')
    dv = s.get('division')
    exp_dv = 'Penginderaan Jauh' if dv == 'Remote Sensing' else 'Geografi Lingkungan'
    if d.get('divisionId') != exp_dv: errs.append('divisionId mismatch')
    for k in ['level','semester','credits']:
        if d.get(k) != s.get(k): errs.append(f'{k} mismatch')
    # counts
    if not (5 <= len(d.get('objectivesId',[])) <= 6): errs.append(f"objectivesId n={len(d.get('objectivesId',[]))}")
    if not (8 <= len(d.get('conceptsId',[])) <= 12): errs.append(f"conceptsId n={len(d.get('conceptsId',[]))}")
    if not (4 <= len(d.get('theoriesId',[])) <= 6): errs.append(f"theoriesId n={len(d.get('theoriesId',[]))}")
    if not (4 <= len(d.get('applicationsId',[])) <= 5): errs.append(f"applicationsId n={len(d.get('applicationsId',[]))}")
    if not (3 <= len(d.get('indonesiaExamples',[])) <= 4): errs.append(f"indonesiaExamples n={len(d.get('indonesiaExamples',[]))}")
    if not (3 <= len(d.get('practicalExercises',[])) <= 4): errs.append(f"practicalExercises n={len(d.get('practicalExercises',[]))}")
    if len(d.get('evaluationQuestions',[])) != 5: errs.append(f"evaluationQuestions n={len(d.get('evaluationQuestions',[]))}")
    if len(d.get('commonMistakes',[])) != 5: errs.append(f"commonMistakes n={len(d.get('commonMistakes',[]))}")
    if len(d.get('competenciesId',[])) != 5: errs.append(f"competenciesId n={len(d.get('competenciesId',[]))}")
    # textbooks exact
    if d.get('textbooks') != s.get('textbooks'): errs.append('textbooks mismatch')
    # software subset of source
    sw_src = s.get('software',[])
    sw_dst = d.get('software',[])
    if not sw_dst or not all(x in sw_src for x in sw_dst): errs.append('software mismatch/not from source')
    # deepIntroduction 2 paragraphs
    di = d.get('deepIntroduction','')
    if di.count('\n\n') < 1 or len(di) < 400: errs.append('deepIntroduction not 2 paragraphs/too short')
    if len(d.get('descriptionId','')) < 250: errs.append('descriptionId too short')
    # topics coverage: every source topic title appears; every subtopic appears with explanationId
    st = s.get('topics',[])
    dt = d.get('topics',[])
    if len(dt) != len(st): errs.append(f'topics count {len(dt)} vs {len(st)}')
    for i, stt in enumerate(st):
        if i >= len(dt): break
        t = dt[i]
        if 'topic_id' not in t: errs.append(f'topic {i} missing topic_id')
        subs = t.get('subtopics',[])
        src_subs = stt.get('subtopics',[])
        if len(subs) != len(src_subs): errs.append(f'topic {i} subtopic count {len(subs)} vs {len(src_subs)}')
        for j, sub in enumerate(src_subs):
            if j >= len(subs): break
            ds = subs[j]
            if not ds.get('explanationId') or len(ds.get('explanationId','')) < 100:
                errs.append(f'topic {i} sub {j} explanationId missing/short')
            if not ds.get('titleId'): errs.append(f'topic {i} sub {j} titleId missing')
        if not t.get('introId'): errs.append(f'topic {i} introId missing')
        if not t.get('titleId'): errs.append(f'topic {i} titleId missing')
    # indonesiaExamples fields
    for ex in d.get('indonesiaExamples',[]):
        for k in ['title','location','detail']:
            if not ex.get(k): errs.append(f'indonesiaExample missing {k}')
    if not d.get('internationalExample'): errs.append('internationalExample missing')
    if not d.get('finalCompetency'): errs.append('finalCompetency missing')
    if not d.get('conceptualSummary'): errs.append('conceptualSummary missing')
    return errs

def main(codes):
    for s in SUBJECTS:
        code = s['code']
        if codes and code not in codes: continue
        fp = os.path.join(OUT, code + '.json')
        if not os.path.exists(fp):
            print(f'{code}: MISSING FILE'); continue
        try:
            d = json.load(open(fp, encoding='utf-8'))
        except Exception as e:
            print(f'{code}: INVALID JSON: {e}'); continue
        errs = audit(s, d)
        if errs:
            print(f'{code}: DEFICIENT')
            for e in errs: print(f'   - {e}')
        else:
            print(f'{code}: OK')

if __name__ == '__main__':
    main(sys.argv[1:] if len(sys.argv) > 1 else None)
