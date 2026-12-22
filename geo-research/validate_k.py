#!/usr/bin/env python3
"""Reusable validator for curated Indonesian module JSON files (division K)."""
import importlib.util, json, sys, os

SRC = '/home/z/my-project/geo-research/subjects/k_advanced.py'
OUT = '/home/z/my-project/content/curated/modules_id'

spec = importlib.util.spec_from_file_location('kadv', SRC)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SOURCES = {s['code']: s for s in m.SUBJECTS}

REQ = ['code','title','nameId','division','divisionId','level','semester','credits',
       'descriptionId','deepIntroduction','objectivesId','prerequisitesId','conceptsId',
       'theoriesId','applicationsId','indonesiaExamples','internationalExample','topics',
       'practicalExercises','evaluationQuestions','commonMistakes','conceptualSummary',
       'textbooks','software','competenciesId','finalCompetency']

def check(code, verbose=False):
    path = os.path.join(OUT, code + '.json')
    problems = []
    if not os.path.exists(path):
        return ['MISSING FILE']
    try:
        d = json.load(open(path))
    except Exception as e:
        return ['INVALID JSON: %s' % e]
    raw = open(path, encoding='utf-8').read()
    if '\u2014' in raw:
        problems.append('EM DASH FOUND')
    if '\u2013' in raw:
        problems.append('EN DASH FOUND')
    for k in REQ:
        if k not in d:
            problems.append('missing key: ' + k)
    src = SOURCES[code]
    # textbook fidelity
    if d.get('textbooks') != src['textbooks']:
        problems.append('textbooks differ from source')
    # subtopic coverage
    src_subs = [len(t['subtopics']) for t in src['topics']]
    if len(d['topics']) != len(src['topics']):
        problems.append('topic count %d != %d' % (len(d['topics']), len(src['topics'])))
    else:
        for i, t in enumerate(d['topics']):
            st = t.get('subtopics', [])
            if len(st) != src_subs[i]:
                problems.append('topic %d subtopic count %d != %d' % (i+1, len(st), src_subs[i]))
            ids = set()
            for s in st:
                if not s.get('id'): problems.append('subtopic without id in topic %d' % (i+1))
                elif s['id'] in ids: problems.append('duplicate id ' + s['id'])
                ids.add(s['id'])
                ex = s.get('explanationId','')
                if not ex or len(ex) < 80:
                    problems.append('weak explanation topic %d sub %s' % (i+1, s.get('id')))
                if 'misconception' not in s:
                    problems.append('no misconception key topic %d sub %s' % (i+1, s.get('id')))
            if len(ids) != len(st):
                pass  # duplicates already flagged
    # ranges
    if not (8 <= len(d['conceptsId']) <= 12): problems.append('conceptsId count %d' % len(d['conceptsId']))
    if not (4 <= len(d['theoriesId']) <= 6): problems.append('theoriesId count %d' % len(d['theoriesId']))
    if not (4 <= len(d['applicationsId']) <= 5): problems.append('applicationsId count %d' % len(d['applicationsId']))
    if not (3 <= len(d['indonesiaExamples']) <= 4): problems.append('indonesiaExamples count %d' % len(d['indonesiaExamples']))
    if not (5 <= len(d['objectivesId']) <= 6): problems.append('objectivesId count %d' % len(d['objectivesId']))
    if not (3 <= len(d['practicalExercises']) <= 4): problems.append('practicalExercises count %d' % len(d['practicalExercises']))
    if len(d['evaluationQuestions']) != 5: problems.append('evaluationQuestions count %d' % len(d['evaluationQuestions']))
    if len(d['commonMistakes']) != 5: problems.append('commonMistakes count %d' % len(d['commonMistakes']))
    if len(d['competenciesId']) != 5: problems.append('competenciesId count %d' % len(d['competenciesId']))
    if d.get('division') != 'Advanced Geography': problems.append('division mismatch')
    if d.get('divisionId') != 'Geografi Lanjut': problems.append('divisionId mismatch')
    if d.get('level') != src['level']: problems.append('level mismatch')
    if d.get('semester') != src['semester']: problems.append('semester mismatch')
    if d.get('credits') != src['credits']: problems.append('credits mismatch')
    if d.get('software') != src['software']: problems.append('software mismatch')
    for ex in d['indonesiaExamples']:
        if not all(k in ex for k in ('title','location','detail')) or len(ex['detail']) < 100:
            problems.append('bad indonesiaExample: ' + ex.get('title','?'))
    if not (2 <= len(d['deepIntroduction'].split('\n\n')) <= 4):
        problems.append('deepIntroduction paragraph count %d' % len(d['deepIntroduction'].split('\n\n')))
    return problems

if __name__ == '__main__':
    codes = sys.argv[1:] or sorted(SOURCES)
    ok = True
    for c in codes:
        p = check(c)
        if p:
            ok = False
            print(c, 'ISSUES:', p)
        else:
            print(c, 'OK')
    sys.exit(0 if ok else 1)
