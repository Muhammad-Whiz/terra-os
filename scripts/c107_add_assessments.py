#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-107: tambah 2 assessment pendamping atlas C-103 (quiz-atlas-karang, quiz-atlas-wallace).
Schema mirror entri terakhir assessments.json; id unik; append-only byte-identik;
tanpa em dash/en dash; seluruh soal berakar pada isi atlas-terumbu-karang dan
atlas-garis-wallace (legend, penjelasan ilmiah, batasan metode) tanpa URL atau angka baru."""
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
assert 'atlas-terumbu-karang' in atlas_ids and 'atlas-garis-wallace' in atlas_ids

A1 = atlas_by_id['atlas-terumbu-karang']
A2 = atlas_by_id['atlas-garis-wallace']
assert A1['title'] == "Terumbu Karang dan Garis Kehidupan Pesisir"
assert A2['title'] == "Garis Wallace dan Pembagian Dunia Satwa Nusantara"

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

quiz_karang = {
    "id": "quiz-atlas-karang",
    "title": "Kuis Atlas: Terumbu Karang dan Garis Kehidupan Pesisir",
    "description": "Kuis lima soal untuk entri atlas Terumbu Karang dan Garis Kehidupan Pesisir yang menguji terumbu sebagai jalur sempit pengiring pantai, perbedaan karang menempel pantai dan karang lepas pantai, peran pelindung bersama mangrove, karang sebagai penopang hidup pesisir, serta alasan kondisi kesehatan karang dan batas kawasan konservasi wajib dirujuk pada dokumen resmi.",
    "lessonId": "atlas-terumbu-karang",
    "subjectCode": None,
    "questions": [
        q("q1", "Terumbu sebagai jalur pengiring pantai",
          "Bagaimana terumbu karang terbaca pada basemap kawasan pesisir timur dan tengah menurut legenda entri?",
          ["Sebagai garis lurus panjang yang memisahkan dua laut besar secara tegak lurus pantai",
           "Sebagai jalur sempit yang mengiringi pantai dan pulau kecil pada kawasan pesisir",
           "Sebagai pola kotak kotak yang menutupi seluruh dasar laut lepas",
           "Sebagai tanda segitiga yang hanya muncul di muara sungai besar"],
          "B",
          "Legenda pertama dan penjelasan ilmiah entri menyatakan terumbu terbaca sebagai jalur sempit yang mengiringi garis pantai dan pulau kecil pada basemap kawasan pesisir timur dan tengah.",
          ("atlas-terumbu-karang", "Terumbu Karang dan Garis Kehidupan Pesisir")),
        q("q2", "Dua letak terumbu",
          "Apa perbedaan dua letak terumbu yang dibingkai legenda entri?",
          ["Karang menempel pantai tumbuh di laut dalam sedangkan karang lepas pantai tumbuh di puncak gunung api",
           "Karang menempel pantai hanya ada di kawasan barat sedangkan karang lepas pantai hanya ada di kawasan timur",
           "Karang menempel pantai dan karang lepas pantai selalu membentuk pola yang sama persis sehingga sulit dibedakan",
           "Ada karang yang menempel pada tepi pantai dan karang yang tumbuh terpisah dari daratan di laut dangkal sehingga wajah pesisirnya berbeda"],
          "D",
          "Legenda kedua entri menyatakan ada karang yang menempel pada tepi pantai dan karang yang tumbuh terpisah dari daratan di laut dangkal, dan keduanya membentuk wajah pesisir yang berbeda.",
          ("atlas-terumbu-karang", "Terumbu Karang dan Garis Kehidupan Pesisir")),
        q("q3", "Peran pelindung pesisir",
          "Bagaimana terumbu bekerja sebagai pelindung pantai menurut penjelasan ilmiah entri?",
          ["Terumbu menyerap seluruh air hujan sehingga pantai tidak pernah tergenang",
           "Terumbu mengangkat dasar laut setiap tahun sehingga gelombang tidak pernah terbentuk",
           "Terumbu yang utuh memecah gelombang laut sebelum menyentuh pantai sehingga pesisir di belakangnya lebih tenang",
           "Terumbu menghalang arah angin sehingga musim di pesisir berubah menjadi lebih sejuk"],
          "C",
          "Legenda ketiga dan penjelasan ilmiah entri menyatakan terumbu yang utuh memecah gelombang laut sebelum menyentuh pantai sehingga pesisir di belakangnya lebih tenang, bersama mangrove sebagaimana dibingkai entri atlas-coastal-mangrove sebagai dua lapis pelindung pesisir yang saling menyambung.",
          ("atlas-terumbu-karang", "Terumbu Karang dan Garis Kehidupan Pesisir")),
        q("q4", "Karang sebagai penopang hidup pesisir",
          "Apa peran terumbu bagi kehidupan masyarakat pesisir menurut entri?",
          ["Karang hanya menjadi tempat wisata musim panas tanpa hubungan dengan kehidupan sehari hari",
           "Kehidupan laut di sekitar terumbu menopang penangkapan ikan kecil pesisir sebagaimana mozaik pangan diuraikan entri lanskap pangan",
           "Karang menjadi sumber air tawar utama bagi permukiman pesisir",
           "Karang menggantikan peran pelabuhan sebagai simpul perdagangan antarpulau"],
          "B",
          "Legenda keempat dan penjelasan ilmiah entri menyatakan kehidupan laut di sekitar terumbu menopang penangkapan ikan kecil pesisir sebagaimana mozaik lanskap pangan diuraikan entri atlas-pangan-lokal, sehingga karang menjadi bagian dari penopang hidup pesisir.",
          ("atlas-terumbu-karang", "Terumbu Karang dan Garis Kehidupan Pesisir")),
        q("q5", "Batasan metode terumbu",
          "Mengapa kondisi kesehatan karang dan batas kawasan konservasi tidak dicantumkan pada entri ini?",
          ["Karena basemap OpenStreetMap tidak pernah memperlihatkan garis pantai apa pun",
           "Karena kesehatan karang tidak pernah berubah sejak terumbu pertama tumbuh",
           "Karena semua kawasan konservasi laut sudah tergambar lengkap pada basemap umum",
           "Karena penetapan status konservasi dan pengukuran kondisi karang merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya"],
          "D",
          "Sumber, legenda kelima, dan penjelasan ilmiah entri menegaskan penetapan status konservasi dan pengukuran kondisi karang adalah proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai karang sebagai lapisan pembacaan pesisir awal, bukan inventaris kawasan konservasi.",
          ("atlas-terumbu-karang", "Terumbu Karang dan Garis Kehidupan Pesisir")),
    ],
}

quiz_wallace = {
    "id": "quiz-atlas-wallace",
    "title": "Kuis Atlas: Garis Wallace dan Pembagian Dunia Satwa Nusantara",
    "description": "Kuis lima soal untuk entri atlas Garis Wallace dan Pembagian Dunia Satwa Nusantara yang menguji rentetan selat dalam sebagai petunjuk letak garis, dua wajah keluarga satwa barat dan timur, peran laut dalam sebagai penghalang lintasan, penautan pembagian dengan kerangka lempeng, serta alasan garis dibingkai sebagai pertanyaan alih alih batas sah.",
    "lessonId": "atlas-garis-wallace",
    "subjectCode": None,
    "questions": [
        q("q1", "Selat dalam sebagai petunjuk letak garis",
          "Mengapa rentetan selat dalam di antara pulau pulau tengah menjadi petunjuk letak garis pemisah dunia satwa menurut entri?",
          ["Karena selat dalam menjadi penghalang lintasan bagi banyak satwa darat sepanjang masa lalu",
           "Karena selat dalam menandai tempat berakhirnya seluruh kegiatan pemetaan",
           "Karena selat dalam berisi air tawar yang tidak bisa dilalui satwa mana pun",
           "Karena selat dalam hanya muncul pada peta lama dan tidak ada pada peta baru"],
          "A",
          "Legenda ketiga dan penjelasan ilmiah entri menyatakan laut dalam yang lebar di antara pulau pulau tengah menjadi penghalang lintasan bagi banyak satwa darat sepanjang masa lalu sehingga rentetan selat dalam mengiringi garis bayangan pembagian.",
          ("atlas-garis-wallace", "Garis Wallace dan Pembagian Dunia Satwa Nusantara")),
        q("q2", "Dua wajah keluarga satwa",
          "Bagaimana perbedaan dunia satwa pada kawasan barat dan timur Nusantara menurut entri?",
          ["Kawasan barat berbagi keluarga satwa dengan daratan Asia sedangkan kawasan timur berbagi keluarga satwa dengan Australia",
           "Kawasan barat berbagi keluarga satwa dengan Australia sedangkan kawasan timur berbagi keluarga satwa dengan daratan Asia",
           "Kedua kawasan memiliki keluarga satwa yang identik tanpa perbedaan apa pun",
           "Kedua kawasan sama sama tidak memiliki satwa darat sama sekali"],
          "A",
          "Legenda kedua dan penjelasan ilmiah entri menyatakan kawasan barat berbagi keluarga satwa dengan daratan Asia, sementara kawasan timur menunjukkan kekerabatan dengan Australia, tanpa daftar satwa dihafal.",
          ("atlas-garis-wallace", "Garis Wallace dan Pembagian Dunia Satwa Nusantara")),
        q("q3", "Penautan dengan kerangka lempeng",
          "Bagaimana pemahaman modern menautkan pembagian dunia satwa dengan kerangka lempeng menurut entri?",
          ["Lempeng menggeser seluruh satwa ke satu kawasan sehingga pembagian hilang",
           "Daratan barat dan timur Nusantara tumbuh pada kerak yang berbeda sehingga satwa daratnya mengikuti perjalanan daratan masing masing",
           "Kerangka lempeng hanya memengaruhi kegiatan manusia tanpa hubungan dengan sebaran satwa",
           "Lempeng menetapkan daftar satwa resmi untuk setiap pulau"],
          "B",
          "Penjelasan ilmiah entri menautkan pembagian dengan kerangka pertemuan lempeng sebagaimana diuraikan entri atlas-plate-tectonics: daratan barat dan timur Nusantara tumbuh pada kerak yang berbeda sehingga satwa daratnya mengikuti perjalanan daratan masing masing.",
          ("atlas-garis-wallace", "Garis Wallace dan Pembagian Dunia Satwa Nusantara")),
        q("q4", "Garis yang tidak tunggal",
          "Mengapa posisi garis Wallace tidak ada penetapan resmi tunggal menurut entri?",
          ["Karena garis itu hanya ada pada salah satu peta basemap dan hilang pada peta lain",
           "Karena tidak ada peneliti yang pernah mengkaji garis tersebut",
           "Karena peneliti berikutnya mengusulkan sejumlah garis alternatif karena perbedaan kemampuan lintas laut di antara jenis satwa",
           "Karena posisi garis ditetapkan pemerintah setiap tahun secara bergantian"],
          "C",
          "Penjelasan ilmiah dan legenda kelima entri menyatakan peneliti berikutnya mengusulkan sejumlah garis alternatif karena perbedaan kemampuan lintas laut di antara jenis satwa, sehingga pembacaan yang sehat menanggapinya sebagai payung pertanyaan, bukan batas sah.",
          ("atlas-garis-wallace", "Garis Wallace dan Pembagian Dunia Satwa Nusantara")),
        q("q5", "Pembagian tidak mengunci manusia",
          "Apa yang digarisbawahi entri tentang hubungan pembagian dunia satwa dengan kehidupan manusia?",
          ["Pembagian dunia satwa membatasi perpindahan manusia di kedua sisi garis",
           "Pembagian dunia satwa tidak berhenti pada batas bahasa dan kelompok etnik yang justru sangat beragam di kedua sisi",
           "Manusia dan satwa selalu berpindah mengikuti garis yang sama",
           "Bahasa dan kelompok etnik hanya ada pada satu sisi garis"],
          "B",
          "Legenda keempat dan penjelasan ilmiah entri menyatakan pembagian dunia satwa tidak mengunci manusia: keanekaragaman bahasa dan kelompok etnik sebagaimana dibingkai entri atlas-language-diversity justru sangat kaya di kedua sisi garis.",
          ("atlas-garis-wallace", "Garis Wallace dan Pembagian Dunia Satwa Nusantara")),
    ],
}

for new in (quiz_karang, quiz_wallace):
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

arr.append(quiz_karang)
arr.append(quiz_wallace)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 50
print("OK: assessments 48 -> 50; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
