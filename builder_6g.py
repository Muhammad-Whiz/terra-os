# -*- coding: utf-8 -*-
import importlib.util, json, os

SRC = '/home/z/my-project/geo-research/subjects/i_regional_j_research.py'
OUT = '/home/z/my-project/content/curated/modules_id'

spec = importlib.util.spec_from_file_location('x', SRC)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def build(code, nameId, descriptionId, deepIntroduction, objectivesId, prerequisitesId,
          conceptsId, theoriesId, applicationsId, indonesiaExamples, internationalExample,
          topicsContent, practicalExercises, evaluationQuestions, commonMistakes,
          conceptualSummary, competenciesId, finalCompetency):
    s = next(x for x in m.SUBJECTS if x['code'] == code)
    divMap = {
        'Regional and Development Geography': 'Geografi Regional dan Pembangunan',
        'Research and Professional Methods': 'Metode Penelitian',
    }
    topics = []
    for i, (titleId, introId, subs) in enumerate(topicsContent):
        src_subs = s['topics'][i]['subtopics']
        assert len(subs) == len(src_subs), f"{code} topic {i}: {len(subs)} subs != {len(src_subs)}"
        subtopics = []
        for j, (stitle, expl, mc) in enumerate(subs):
            subtopics.append({
                'id': f'{code}-t{i+1}-s{j+1}',
                'titleId': stitle,
                'explanationId': expl,
                'misconception': mc,
            })
        topics.append({
            'topic_id': f'{code}-t{i+1}',
            'titleId': titleId,
            'introId': introId,
            'subtopics': subtopics,
        })
    d = {
        'code': code,
        'title': s['title'],
        'nameId': nameId,
        'division': s['division'],
        'divisionId': divMap[s['division']],
        'level': s['level'],
        'semester': s['semester'],
        'credits': s['credits'],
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
        'textbooks': s['textbooks'],
        'software': s['software'],
        'competenciesId': competenciesId,
        'finalCompetency': finalCompetency,
    }
    raw = json.dumps(d, ensure_ascii=False, indent=2)
    assert '\u2014' not in raw, f'{code}: EM DASH FOUND'
    p = os.path.join(OUT, code + '.json')
    json.dump(json.loads(raw), open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(code, 'written:', p, len(raw), 'chars')
