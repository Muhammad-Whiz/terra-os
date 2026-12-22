import json, sys, re, os

SRC_DIR = '/home/z/my-project/.build_tmp/src_dump'
AUTH_DIR = '/home/z/my-project/.build_tmp/authored'
OUT_DIR = '/home/z/my-project/content/curated/modules_id'

DIV_ID = {
    'Foundations of Geography': 'Fondasi Ilmu Geografi',
    'Geology and Earth Sciences': 'Geologi dan Ilmu Kebumian',
}

def build(code):
    src = json.load(open(f'{SRC_DIR}/{code}.json'))
    auth = json.load(open(f'{AUTH_DIR}/{code}.json'))

    topics_out = []
    n_sub = 0
    for i, t in enumerate(src['topics'], start=1):
        tid = f"{code}-T{i:02d}"
        a = auth['topics'][i-1]
        assert a.get('titleId'), (code, tid)
        subs_out = []
        for j, s in enumerate(t['subtopics'], start=1):
            sid = f"{tid}-S{j:02d}"
            sa = a['subtopics'][j-1]
            subs_out.append({
                'id': sid,
                'titleId': sa['titleId'],
                'explanationId': sa['explanationId'],
                'misconception': sa.get('misconception'),
            })
            n_sub += 1
        assert len(subs_out) == len(t['subtopics'])
        topics_out.append({
            'topic_id': tid,
            'titleId': a['titleId'],
            'introId': a['introId'],
            'subtopics': subs_out,
        })
    assert len(topics_out) == len(src['topics'])

    doc = {
        'code': src['code'],
        'title': src['title'],
        'nameId': auth['nameId'],
        'division': src['division'],
        'divisionId': DIV_ID[src['division']],
        'level': src['level'],
        'semester': src['semester'],
        'credits': src['credits'],
        'descriptionId': auth['descriptionId'],
        'deepIntroduction': auth['deepIntroduction'],
        'objectivesId': auth['objectivesId'],
        'prerequisitesId': auth['prerequisitesId'],
        'conceptsId': auth['conceptsId'],
        'theoriesId': auth['theoriesId'],
        'applicationsId': auth['applicationsId'],
        'indonesiaExamples': auth['indonesiaExamples'],
        'internationalExample': auth['internationalExample'],
        'topics': topics_out,
        'practicalExercises': auth['practicalExercises'],
        'evaluationQuestions': auth['evaluationQuestions'],
        'commonMistakes': auth['commonMistakes'],
        'conceptualSummary': auth['conceptualSummary'],
        'textbooks': src['textbooks'],
        'software': src['software'],
        'competenciesId': auth['competenciesId'],
        'finalCompetency': auth['finalCompetency'],
    }

    out = json.dumps(doc, ensure_ascii=False, indent=1)
    assert '\u2014' not in out, 'EM DASH FOUND'
    assert '\u2013' not in out, 'EN DASH FOUND'
    path = f"{OUT_DIR}/{code}.json"
    with open(path, 'w') as f:
        f.write(out + '\n')
    json.load(open(path))
    print(f"OK {code}: topics={len(topics_out)} subtopics={n_sub} bytes={os.path.getsize(path)}")

if __name__ == '__main__':
    for code in sys.argv[1:]:
        build(code)
