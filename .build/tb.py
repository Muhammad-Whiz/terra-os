import sys, json, re
sys.path.insert(0, '/home/z/my-project/geo-research/subjects')
import e_carto_f_gis as SRC

OUT = '/home/z/my-project/content/curated/modules_id'
DIV_ID = {
    'Cartography and Map Science': 'Kartografi',
    'GIS and Geospatial Technology': 'Sistem Informasi Geografis',
}

def slug(s):
    s = s.replace("'", '').replace('(', ' ').replace(')', ' ')
    s = s.lower()
    s = re.sub(r'[^a-z0-9]+', '-', s)
    return s.strip('-')

def validate(o, src):
    full = json.dumps(o, ensure_ascii=False)
    for bad in ['\u2014', '\u2013', '\u2212']:
        assert bad not in full, 'forbidden dash found'
    assert o['division'] == src['division']
    assert o['divisionId'] == DIV_ID[src['division']]
    assert o['title'] == src['title']
    assert o['textbooks'] == src['textbooks'], 'textbooks altered'
    assert o['software'] == src['software']
    assert o['level'] == src['level'] and o['semester'] == src['semester'] and o['credits'] == src['credits']
    dcount = len([x for x in re.split(r'[.!?]', o['descriptionId']) if x.strip()])
    assert 4 <= dcount <= 7, ('desc sentences', dcount)
    assert 5 <= len(o['objectivesId']) <= 6
    assert 8 <= len(o['conceptsId']) <= 12
    for c in o['conceptsId']:
        assert set(c) == {'term', 'en', 'def'}
        assert c['def'] and c['term'] and c['en']
    assert 3 <= len(o['indonesiaExamples']) <= 4
    for ex in o['indonesiaExamples']:
        assert set(ex) == {'title', 'location', 'detail'}
    assert isinstance(o['internationalExample'], str) and o['internationalExample']
    assert 3 <= len(o['practicalExercises']) <= 4
    for p in o['practicalExercises']:
        assert set(p) == {'title', 'task'}
    assert len(o['evaluationQuestions']) == 5
    for q in o['evaluationQuestions']:
        assert set(q) == {'q', 'type'} and q['type'] in ('konsep', 'esai', 'numerik')
    assert len(o['commonMistakes']) == 5
    assert len(o['competenciesId']) == 5
    assert '\n\n' in o['deepIntroduction']
    assert o['conceptualSummary'].count('.') >= 4
    assert len(o['topics']) == len(src['topics'])

def build(code, nameId, descriptionId, deepIntroduction, objectivesId,
          prerequisitesId, conceptsId, theoriesId, applicationsId,
          indonesiaExamples, internationalExample, topicsContent,
          practicalExercises, evaluationQuestions, commonMistakes,
          conceptualSummary, competenciesId, finalCompetency):
    src = next(s for s in SRC.SUBJECTS if s['code'] == code)
    assert len(topicsContent) == len(src['topics']), (code, 'topic count mismatch')
    topics = []
    for t, c in zip(src['topics'], topicsContent):
        assert len(c['subtopics']) == len(t['subtopics']), (code, t['title'], 'subtopic count mismatch')
        subs = []
        for st, sc in zip(t['subtopics'], c['subtopics']):
            subs.append({
                'id': slug(st),
                'titleId': sc['titleId'],
                'explanationId': sc['explanationId'],
                'misconception': sc.get('misconception'),
            })
        topics.append({
            'topic_id': slug(t['title']),
            'titleId': c['titleId'],
            'introId': c['introId'],
            'subtopics': subs,
        })
    obj = {
        'code': code,
        'title': src['title'],
        'nameId': nameId,
        'division': src['division'],
        'divisionId': DIV_ID[src['division']],
        'level': src['level'],
        'semester': src['semester'],
        'credits': src['credits'],
        'descriptionId': descriptionId,
        'deepIntroduction': deepIntroduction,
        'objectivesId': objectivesId,
        'prerequisitesId': prerequisitesId,
        'conceptsId': conceptsId,
        'theoriesId': theoriesId,
        'applicationsId': applicationsId,
        'indonesiaExamples': indonesiaExamples,
        'internationalExample': internationalExample,
        'topics': topics,
        'practicalExercises': practicalExercises,
        'evaluationQuestions': evaluationQuestions,
        'commonMistakes': commonMistakes,
        'conceptualSummary': conceptualSummary,
        'textbooks': src['textbooks'],
        'software': src['software'],
        'competenciesId': competenciesId,
        'finalCompetency': finalCompetency,
    }
    validate(obj, src)
    path = f'{OUT}/{code}.json'
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    with open(path, encoding='utf-8') as f:
        json.load(f)
    n = sum(len(t['subtopics']) for t in topics)
    print(f'WROTE {code}.json topics={len(topics)} subtopics={n}')
