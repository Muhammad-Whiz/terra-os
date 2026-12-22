import json, sys, re

sys.path.insert(0, '/home/z/my-project/geo-research/subjects')
import i_regional_j_research as SRC

OUT = '/home/z/my-project/content/curated/modules_id/'

DIV_MAP = {
    'Regional and Development Geography': ('Regional Geography and Development', 'Geografi Regional dan Pembangunan'),
    'Research and Professional Methods': ('Research Methods', 'Metode Penelitian'),
}

def em_dash_check(s):
    return ('—' in s) or ('–' in s) or ('\u2014' in s) or ('\u2013' in s)

def walk_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from walk_strings(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from walk_strings(v)

def build(code, d, write=True):
    src = next(s for s in SRC.SUBJECTS if s['code'] == code)
    title_en = src['title'].split(' (')[0].strip()
    name_id = re.search(r'\((.*)\)', src['title']).group(1).strip()

    # structural checks against source
    assert len(src['topics']) == len(d['topics']), f"{code}: topic count mismatch"
    n_src = n_out = 0
    for st_src, t_out in zip(src['topics'], d['topics']):
        n_src += len(st_src['subtopics'])
        n_out += len(t_out['subtopics'])
        assert len(st_src['subtopics']) == len(t_out['subtopics']), f"{code}: subtopic mismatch in '{st_src['title']}' ({len(st_src['subtopics'])} vs {len(t_out['subtopics'])})"
    assert 5 <= len(d['objectivesId']) <= 6, f"{code}: objectives count"
    assert 8 <= len(d['conceptsId']) <= 12, f"{code}: concepts count"
    assert len(src['competencies']) == len(d['competenciesId']), f"{code}: competencies count"
    assert 3 <= len(d['indonesiaExamples']) <= 4, f"{code}: indonesiaExamples count"
    assert len(d['evaluationQuestions']) == 5, f"{code}: eval questions count"
    assert len(d['commonMistakes']) == 5, f"{code}: commonMistakes count"
    assert 3 <= len(d['practicalExercises']) <= 4, f"{code}: practicalExercises count"
    for q in d['evaluationQuestions']:
        assert q['type'] in ('konsep', 'esai', 'numerik'), f"{code}: bad q type"
    for t in d['topics']:
        for s in t['subtopics']:
            assert 'misconception' in s, f"{code}: missing misconception key"
            if s['misconception'] is not None:
                assert isinstance(s['misconception'], str)

    division_en, division_id = DIV_MAP[src['division']]
    doc = {
        'code': code,
        'title': title_en,
        'nameId': name_id,
        'division': division_en,
        'divisionId': division_id,
        'level': src['level'],
        'semester': src['semester'],
        'credits': src['credits'],
        'descriptionId': d['descriptionId'],
        'deepIntroduction': d['deepIntroduction'],
        'objectivesId': d['objectivesId'],
        'prerequisitesId': d['prerequisitesId'],
        'conceptsId': d['conceptsId'],
        'theoriesId': d['theoriesId'],
        'applicationsId': d['applicationsId'],
        'indonesiaExamples': d['indonesiaExamples'],
        'internationalExample': d['internationalExample'],
        'topics': d['topics'],
        'practicalExercises': d['practicalExercises'],
        'evaluationQuestions': d['evaluationQuestions'],
        'commonMistakes': d['commonMistakes'],
        'conceptualSummary': d['conceptualSummary'],
        'textbooks': src['textbooks'],
        'software': src['software'],
        'competenciesId': d['competenciesId'],
        'finalCompetency': d['finalCompetency'],
    }
    text = json.dumps(doc, ensure_ascii=False, indent=1)
    bad = [s for s in walk_strings(doc) if em_dash_check(s)]
    assert not bad, f"{code}: em/en dash found in {len(bad)} strings, e.g. {bad[0][:80]}"
    paras = [p for p in d['deepIntroduction'].split('\n\n') if p.strip()]
    assert len(paras) == 2, f"{code}: deepIntroduction must be 2 paragraphs separated by blank line"
    if write:
        path = OUT + code + '.json'
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        json.load(open(path, encoding='utf-8'))
        print(f"WROTE {path} ({len(text)} bytes, {n_out} subtopics)")
    return doc
