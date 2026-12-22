#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-102: tambah 2 assessment pendamping atlas C-98 (quiz-atlas-delta, quiz-atlas-danau).
Schema mirror entri terakhir assessments.json; id unik; append-only byte-identik;
tanpa em dash/en dash; seluruh soal berakar pada isi atlas-delta-muara dan
atlas-danau-cekungan (legend, penjelasan ilmiah, batasan metode) tanpa URL atau angka baru."""
import json, copy

PATH = 'content/curated/assessments.json'
ATLAS_PATH = 'content/curated/atlas.json'

def walk_no_dash(obj, path='root'):
    if isinstance(obj, str):
        assert '\u2014' not in obj, f"EM DASH di {path}"
        assert '\u2013' not in obj, f"EN DASH di {path}"
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_no_dash(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_no_dash(v, f"{path}[{i}]")

data = json.load(open(PATH, encoding='utf-8'))
key = list(data.keys())[0]
arr = data[key]
model = copy.deepcopy(arr[-1])
MODEL_KEYS = list(model.keys())
print("MODEL:", model['id'], "| keys:", MODEL_KEYS)
before_dump = json.dumps(arr, ensure_ascii=False)

atlas_data = json.load(open(ATLAS_PATH, encoding='utf-8'))
atlas_key = list(atlas_data.keys())[0]
atlases = atlas_data[atlas_key]
atlas_ids = {a['id'] for a in atlases}
atlas_by_id = {a['id']: a for a in atlases}
assert 'atlas-delta-muara' in atlas_ids and 'atlas-danau-cekungan' in atlas_ids

A1 = atlas_by_id['atlas-delta-muara']
A2 = atlas_by_id['atlas-danau-cekungan']
assert A1['title'] == "Dataran Delta Muara dan Kerja Sedimen Sungai"
assert A2['title'] == "Danau Besar dan Cekungan Air Indonesia"

def q(qid, concept, question, choices, answer, explain, prereq):
    return {
        "id": qid,
        "concept": concept,
        "question": question,
        "choices": choices,
        "answer": answer,
        "explain": explain,
        "prereq": {"lessonId": prereq[0], "title": prereq[1]},
    }

quiz_delta = {
    "id": "quiz-atlas-delta",
    "title": "Kuis Atlas: Dataran Delta Muara dan Kerja Sedimen Sungai",
    "description": "Kuis lima soal untuk entri atlas Dataran Delta Muara dan Kerja Sedimen Sungai yang menguji pengendapan sedimen sebagai pembentuk dataran muara, cara membaca bentuk delta pada basemap, delta sebagai ruang pertanian dan permukiman, wajah risiko banjir pesisir dan rob, serta alasan batas dan luas delta wajib dirujuk pada pengukuran resmi.",
    "lessonId": "atlas-delta-muara",
    "subjectCode": None,
    "questions": [
        q("q1", "Pengendapan sedimen pembentuk dataran muara",
          "Mengapa dataran muara di hilir sungai besar cenderung landai dan rendah menurut penjelasan ilmiah entri?",
          ["Karena laut menarik daratan turun setiap tahun sehingga dataran makin dalam",
           "Karena dataran muara awalnya dasar laut yang diangkat oleh gempa secara berulang",
           "Karena sedimen yang dibawa sungai mengendap lapis demi lapis saat arus melambat di muara sehingga daratan landai melebar ke arah laut",
           "Karena angin pantai meniup pasir laut ke daratan membentuk dataran yang landai"],
          "C",
          "Penjelasan ilmiah entri menyatakan delta adalah dataran yang dibangun sungai di tempat temuannya dengan laut: muatan sedimen hasil pelapukan tanah dan erosi lereng mengendap lapis demi lapis saat arus melambat sehingga daratan landai melebar ke arah laut.",
          ("atlas-delta-muara", "Dataran Delta Muara dan Kerja Sedimen Sungai")),
        q("q2", "Bentuk delta pada basemap",
          "Bagaimana bentuk delta terbaca pada basemap menurut legenda entri?",
          ["Aliran sungai yang bercabang cabang dan melebar saat mendekati laut di atas dataran muara yang landai",
           "Aliran sungai yang lurus sempit sampai tepi laut tanpa percabangan sama sekali",
           "Aliran yang menghilang pada kaki pegunungan sebelum pernah mencapai laut",
           "Aliran yang mengelilingi bukit bulat pada bagian hilir sungai"],
          "A",
          "Legenda pertama entri menyatakan bentuk delta pada basemap terbaca sebagai aliran sungai yang bercabang cabang dan melebar saat mendekati laut di atas dataran muara yang landai.",
          ("atlas-delta-muara", "Dataran Delta Muara dan Kerja Sedimen Sungai")),
        q("q3", "Delta sebagai lanskap kerja",
          "Mengapa delta menjadi ruang hilir yang paling sibuk menurut entri?",
          ["Karena tanahnya batuan keras yang cocok untuk bangunan tinggi",
           "Karena berada jauh dari jalur perjalanan sehingga jarang dikunjungi",
           "Karena tanah sedimentasi yang subur menjadikan delta ruang pertanian dan permukiman yang sibuk",
           "Karena iklimnya lebih sejuk dibanding seluruh daerah di sekitarnya"],
          "C",
          "Penjelasan ilmiah entri menguraikan kesuburan tanah sedimentasi menjadikan delta ruang pertanian dan permukiman yang sibuk sebagaimana mozaik lanskap pangan diuraikan entri atlas-pangan-lokal, dengan simpul jalan yang mengikuti dataran rendah.",
          ("atlas-delta-muara", "Dataran Delta Muara dan Kerja Sedimen Sungai")),
        q("q4", "Dua wajah risiko pesisir",
          "Apa wajah risiko yang menyertai daratan delta yang rendah dekat muka laut menurut entri?",
          ["Longsor lereng curam pada bagian hulu daerah aliran sungai",
           "Kekeringan berkepanjangan pada puncak musim hujan",
           "Gempa tektonik yang membalik arah seluruh sungai",
           "Banjir pesisir dan rob sebagaimana dibingkai entri atlas-coastal-flood"],
          "D",
          "Penjelasan ilmiah entri menyatakan ketinggian yang rendah dekat muka laut membuat delta menghadapi risiko banjir pesisir dan rob sebagaimana dibingkai entri atlas-coastal-flood, sehingga kepadatan dan kerentanan tumbuh berdampingan di ruang yang sama.",
          ("atlas-delta-muara", "Dataran Delta Muara dan Kerja Sedimen Sungai")),
        q("q5", "Batasan metode delta",
          "Mengapa batas delta, luasnya, dan laju pertumbuhan daratannya tidak digambar pada entri ini?",
          ["Karena basemap OpenStreetMap tidak pernah diperbarui oleh komunitas",
           "Karena nilai itu berubah melalui pengukuran berkala lembaga berwenang sehingga wajib dirujuk pada dokumennya",
           "Karena bentuk delta tidak pernah berubah sejak pertama kali terbentuk",
           "Karena pengukuran delta hanya boleh dilakukan oleh negara tetangga"],
          "B",
          "Sumber dan penjelasan ilmiah entri menegaskan batas delta, luasnya, dan laju pertumbuhan daratannya berubah melalui pengukuran berkala lembaga berwenang, sehingga entri menyiapkan cara membaca kerja sedimen dan pertanyaannya, bukan tabel pengukurannya.",
          ("atlas-delta-muara", "Dataran Delta Muara dan Kerja Sedimen Sungai")),
    ],
}

quiz_danau = {
    "id": "quiz-atlas-danau",
    "title": "Kuis Atlas: Danau Besar dan Cekungan Air Indonesia",
    "description": "Kuis lima soal untuk entri atlas Danau Besar dan Cekungan Air Indonesia yang menguji danau sebagai permukaan air pada cekungan, perbedaan asal cekungan kerak dan kaldera, kedudukan danau dalam jaringan sungai, hubungan permukaan danau dengan air bawah tanah, serta alasan kedalaman dan batas danau wajib dirujuk pada pengukuran resmi.",
    "lessonId": "atlas-danau-cekungan",
    "subjectCode": None,
    "questions": [
        q("q1", "Danau sebagai permukaan air pada cekungan",
          "Mengapa danau dapat dibaca sebagai permukaan air pada cekungan menurut penjelasan ilmiah entri?",
          ["Karena danau selalu terletak di puncak gunung yang tertutup es",
           "Karena hujan dan aliran lingkungan berkumpul di titik terendah cekungan sehingga bentang air terbaca dikelilingi kontur yang naik ke segala arah",
           "Karena garis kontur digambar langsung dari pengukuran kedalaman resmi",
           "Karena air danau sepenuhnya berasal dari saluran buatan manusia"],
          "B",
          "Penjelasan ilmiah entri menyatakan danau lahir ketika permukaan tanah pada suatu cekungan berada di bawah ketinggian air yang mengisinya: hujan dan aliran lingkungan berkumpul di titik terendah sehingga bentang air terbaca dikelilingi kontur yang naik ke segala arah.",
          ("atlas-danau-cekungan", "Danau Besar dan Cekungan Air Indonesia")),
        q("q2", "Dua asal cekungan",
          "Bagaimana wajah danau pada cekungan hasil penekukan kerak dibanding danau pada sisa tubuh gunung api menurut entri?",
          ["Keduanya selalu membulat seragam sehingga sulit untuk dibedakan",
           "Cekungan kerak selalu dangkal sedangkan kaldera selalu luas tanpa tebing",
           "Keduanya selalu memanjang sempit dengan tepian berhadapan",
           "Cekungan kerak dapat menghasilkan danau memanjang yang dalam dengan tepian terjal, sedangkan kaldera menghasilkan cekungan bulat yang dikelilingi dinding bekas gunungnya"],
          "D",
          "Penjelasan ilmiah entri menyatakan kerak yang tertekuk dan menjorok sebagaimana kerangka entri atlas-plate-tectonics dapat menghasilkan cekungan memanjang yang dalam dengan tepian terjal, sedangkan tubuh gunung api yang tersisa kalderanya sebagaimana entri atlas-volcanoes menghasilkan cekungan bulat yang dikelilingi dinding bekas gunungnya.",
          ("atlas-danau-cekungan", "Danau Besar dan Cekungan Air Indonesia")),
        q("q3", "Danau dalam jaringan sungai",
          "Apa kedudukan danau dalam kerangka jaringan sungai menurut entri?",
          ["Danau menerima aliran dari lingkungannya dan mengeluarkannya lewat sungai sehingga menjadi penampung dan penyeimbang aliran",
           "Danau tertutup sepenuhnya sehingga tidak pernah menerima aliran apa pun",
           "Danau hanya menjadi muatan sungai tanpa peran dalam daerah aliran sungai",
           "Danau menggantikan seluruh sungai yang ada di lingkungannya"],
          "A",
          "Penjelasan ilmiah dan legenda ketiga entri menyatakan danau menerima aliran dari DAS lingkungannya dan mengeluarkannya lewat sungai, sehingga kedudukannya dalam kerangka entri atlas-das-major membuat danau menjadi penampung dan penyeimbang aliran.",
          ("atlas-danau-cekungan", "Danau Besar dan Cekungan Air Indonesia")),
        q("q4", "Hubungan dengan air bawah tanah",
          "Bagaimana hubungan permukaan danau dengan air bawah tanah menurut entri?",
          ["Keduanya tidak pernah berhubungan karena terpisah oleh batuan keras",
           "Air tanah mengisi danau tanpa batas sehingga permukaan danau tidak pernah turun",
           "Permukaan danau berhubungan dengan akuifer di bawahnya sehingga perubahannya turut mengikuti cadangan air di bawah tanah",
           "Akuifer hanya ada di kawasan pesisir dan tidak pernah berdekatan dengan danau"],
          "C",
          "Penjelasan ilmiah dan legenda keempat entri menguraikan hubungan danau dengan air bawah tanah sebagaimana entri atlas-groundwater-aquifer: permukaan danau berhubungan dengan akuifer sehingga perubahannya turut mengikuti cadangan air di bawah tanah.",
          ("atlas-danau-cekungan", "Danau Besar dan Cekungan Air Indonesia")),
        q("q5", "Batasan metode danau",
          "Mengapa kedalaman, luas permukaan, dan batas danau tidak dicantumkan pada entri ini?",
          ["Karena nilai itu ditutup oleh lembaga pemetaan di seluruh dunia",
           "Karena basemap topografi menolak menampilkan bentang air beserta konturnya",
           "Karena permukaan danau tidak pernah mengalami perubahan musiman",
           "Karena nilai itu berubah melalui pengukuran hidrografi lembaga berwenang sehingga wajib dirujuk pada dokumennya"],
          "D",
          "Legenda kelima dan penjelasan ilmiah entri menegaskan kedalaman, luas permukaan, dan batas danau berubah melalui pengukuran hidrografi lembaga berwenang, sehingga entri membingkai danau sebagai cara membaca cekungan air dan pertanyaannya, bukan daftar pengukurannya.",
          ("atlas-danau-cekungan", "Danau Besar dan Cekungan Air Indonesia")),
    ],
}

for new in (quiz_delta, quiz_danau):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    assert len(new['questions']) == 5
    for qq in new['questions']:
        assert list(qq.keys()) == list(model['questions'][0].keys()), f"Q KEY ORDER MISMATCH {new['id']}/{qq['id']}"
        assert len(qq['choices']) == 4
        assert qq['answer'] in ('A', 'B', 'C', 'D')
        assert qq['prereq']['lessonId'] == new['lessonId']
        assert qq['prereq']['lessonId'] in atlas_ids
        assert qq['prereq']['title'] == atlas_by_id[new['lessonId']]['title']
    walk_no_dash(new, new['id'])

arr.append(quiz_delta)
arr.append(quiz_danau)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 48
print("OK: assessments 46 -> 48; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
