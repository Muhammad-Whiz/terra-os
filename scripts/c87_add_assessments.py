#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-87: tambah 2 assessment pendamping atlas C-83 (quiz-atlas-lereng, quiz-atlas-irigasi).
Aturan: schema mirror entri model terakhir assessments.json, id unik, append-only byte-identik,
tanpa em dash (U+2014) maupun en dash (U+2013), tanpa URL/angka baru."""
import json, re, sys, copy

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
print("MODEL:", model['id'], "KEYS:", MODEL_KEYS)
before_dump = json.dumps(arr, ensure_ascii=False)

atlas = json.load(open(ATLAS_PATH, encoding='utf-8'))[list(json.load(open(ATLAS_PATH, encoding='utf-8')).keys())[0]]
atlas_ids = {a['id'] for a in atlas}
atlas_by_id = {a['id']: a for a in atlas}
assert 'atlas-lereng-longsor' in atlas_ids and 'atlas-irigasi-tata-air' in atlas_ids

lereng = atlas_by_id['atlas-lereng-longsor']
irigasi = atlas_by_id['atlas-irigasi-tata-air']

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

quiz_lereng = {
    "id": "quiz-atlas-lereng",
    "title": "Kuis Atlas: Lanskap Lereng dan Pembacaan Risiko Longsor",
    "description": "Kuis lima soal untuk entri atlas Lanskap Lereng dan Pembacaan Risiko Longsor yang menguji pembacaan kepadatan garis kontur sebagai petunjuk kemiringan, keluarga lanskap lereng Indonesia, batasan kemiringan terhadap status rawan longsor, peran perhitungan kemiringan dari DEM nasional untuk kajian akademik, serta alasan entri tidak menggambar zonasi resmi di atas peta.",
    "lessonId": "atlas-lereng-longsor",
    "subjectCode": None,
    "questions": [
        q("q1", "Kontur rapat sebagai petunjuk kemiringan",
          "Pada basemap topografi entri atlas, garis tinggi yang tampak paling rapat menandakan kondisi permukaan yang bagaimana?",
          ["Permukaan landai yang cocok untuk pemukiman padat",
           "Lereng terjal sehingga petunjuk visual menandai kemiringan besar",
           "Dataran aluvial dengan sedikit perubahan tinggi",
           "Puncak gunung yang pasti rawan longsor"],
          "B",
          "Legenda entri atlas menyatakan kepadatan garis kontur sebagai petunjuk mata: garis tinggi yang rapat memperlihatkan lereng terjal dan garis yang renggang memperlihatkan permukaan landai pada basemap topografi secara konseptual.",
          ("atlas-lereng-longsor", "Lanskap Lereng dan Pembacaan Risiko Longsor")),
        q("q2", "Batas kemiringan terhadap status rawan",
          "Menurut entri atlas, mengapa kemiringan saja tidak cukup untuk menyatakan suatu lokasi rawan longsor?",
          ["Karena kemiringan hanya terbaca pada basemap dan tidak dapat dihitung sama sekali",
           "Karena longsor hanya terjadi di dataran sehingga kemiringan tidak relevan",
           "Karena penetapan rawan longsor menuntut penilaian resmi lintas faktor oleh lembaga berwenang",
           "Karena garis kontur tidak pernah akurat pada peta skala kecil"],
          "C",
          "Legenda entri atlas menegaskan perbedaan lereng dengan risiko: kemiringan hanyalah salah satu faktor pembacaan, sementara penetapan rawan longsor menuntut penilaian resmi lintas faktor dan lembaga berwenang sebagai batasan metode.",
          ("atlas-lereng-longsor", "Lanskap Lereng dan Pembacaan Risiko Longsor")),
        q("q3", "Keluarga lanskap lereng Indonesia",
          "Kelompok bentang alam mana yang dalam entri atlas disebut sebagai keluarga lanskap lereng pembentuk tangga lanskap Indonesia?",
          ["Tepian pegunungan lipat, dinding kaldera dan kawah, bahu perbukitan gunung api, serta escarpment pataan",
           "Muara berteluk, laguna, tombolo, dan spit pasir di pesisir utama",
           "Sawah bertingkat, kebun campuran, tegalan, dan padang rumput subalpin",
           "Karst tower, polje, uvala, dan gua vertikal di kawasan batugamping"],
          "A",
          "Legenda entri atlas memuat keluarga lanskap lereng: tepian pegunungan lipat, dinding kaldera dan kawah, bahu perbukitan gundukan gunung api, serta escarpment pataan yang membentuk tangga lanskap Indonesia secara konseptual.",
          ("atlas-lereng-longsor", "Lanskap Lereng dan Pembacaan Risiko Longsor")),
        q("q4", "Peran perhitungan kemiringan dari DEM",
          "Apa kedudukan perhitungan kemiringan dari DEM nasional pada CRS meter menurut entri atlas?",
          ["Menggantikan peta zonasi rawan longsor resmi pada dokumen penataan ruang",
           "Menjadi dasar penetapan zona bahaya oleh pembaca peta secara mandiri",
           "Menolak kebutuhan penilaian lembaga berwenang karena lebih presisi",
           "Mendukung kajian akademik tanpa menggantikan penilaian resmi dan tanpa menghapus keterbatasannya"],
          "D",
          "Legenda entri atlas menyatakan DEM sebagai pintu masuk ukuran: produk DEM nasional memungkinkan perhitungan kemiringan pada CRS meter untuk kebutuhan akademik tanpa menggantikan penilaian resmi, dan hal ini dirangkum pula pada penjelasan ilmiah entri.",
          ("atlas-lereng-longsor", "Lanskap Lereng dan Pembacaan Risiko Longsor")),
        q("q5", "Alasan tanpa zonasi resmi pada peta",
          "Mengapa entri atlas ini tidak mencantumkan peta zonasi rawan longsor resmi di atas basemapnya?",
          ["Karena data zonasi resmi berbayar sehingga tidak boleh disebut",
           "Karena penetapan zona bahaya adalah proses resmi yang wajib dirujuk pada dokumen penataan ruang dan lembaga berwenang",
           "Karena zonasi rawan longsor tidak pernah dibuat untuk wilayah Indonesia",
           "Karena basemap topografi menolak penumpukan lapisan apa pun di atasnya"],
          "B",
          "Sumber entri atlas menyatakan alasan eksplisit: penetapan zona bahaya merupakan proses resmi yang wajib dirujuk pada dokumen penataan ruang dan lembaga berwenang, sehingga entri membingkai lereng sebagai lapisan pembacaan awal bukan poligon penetapan bahaya.",
          ("atlas-lereng-longsor", "Lanskap Lereng dan Pembacaan Risiko Longsor")),
    ],
}

quiz_irigasi = {
    "id": "quiz-atlas-irigasi",
    "title": "Kuis Atlas: Irigasi Tradisional dan Tata Air Masyarakat",
    "description": "Kuis lima soal untuk entri atlas Irigasi Tradisional dan Tata Air Masyarakat yang menguji sisi kelembagaan irigasi komunal, perbedaan sistem tata air dataran tinggi dan dataran rendah, peran musim bagi irama pengairan, keharusan merujuk portal resmi untuk pengakuan lanskap budaya, serta batas basemap OpenStreetMap dalam menggambar saluran irigasi.",
    "lessonId": "atlas-irigasi-tata-air",
    "subjectCode": None,
    "questions": [
        q("q1", "Irigasi sebagai sistem sosial",
          "Mengapa entri atlas menggambarkan irigasi tradisional bukan hanya sebagai sistem teknik?",
          ["Karena saluran irigasi selalu dibangun oleh kontraktor resmi kementerian",
           "Karena pembagian adil air memerlukan aturan giliran, penjagaan saluran bersama, dan penyelesaian sengketa",
           "Karena air tidak pernah dibagi di antara petani pada sistem komunal",
           "Karena ritual tidak memiliki peran apa pun dalam tata ruang lanskap"],
          "B",
          "Penjelasan ilmiah entri atlas menyatakan tata air masyarakat bukan hanya urusan teknik tetapi urusan kelembagaan: pembagian adil air memerlukan aturan giliran, penjagaan saluran bersama, dan penyelesaian sengketa, sehingga sistem ini juga merupakan sistem sosial yang terbaca pada lanskap.",
          ("atlas-irigasi-tata-air", "Irigasi Tradisional dan Tata Air Masyarakat")),
        q("q2", "Tata air atas dan bawah",
          "Bagaimana entri atlas membedakan sistem tata air pada lereng vulkanik dan pada dataran?",
          ["Kedua wilayah menyadap aliran pegunungan dengan cara yang sama persis",
           "Sistem lereng vulkanik menyadap aliran pegunungan untuk sawah bertingkat, sedangkan sistem dataran mengikuti alur sungai dan muara",
           "Sistem dataran mengandalkan hujan langsung tanpa saluran sedikit pun",
           "Sistem lereng vulkanik memompa air laut untuk sawah bertingkat"],
          "A",
          "Legenda entri atlas tentang tata air atas dan bawah menyatakan sistem di lereng vulkanik menyadap aliran pegunungan untuk sawah bertingkat, sementara sistem dataran mengikuti alur sungai dan muara secara konseptual.",
          ("atlas-irigasi-tata-air", "Irigasi Tradisional dan Tata Air Masyarakat")),
        q("q3", "Musim sebagai irama pengairan",
          "Menurut entri atlas, apa yang mengatur jadwal pengisian saluran dan giliran tanam pada irigasi tradisional?",
          ["Kalimat panen nasional yang sama untuk seluruh pulau",
           "Ketinggian air laut yang naik turun setiap hari",
           "Pergantian musim hujan dan kemarau sebagai irama musiman",
           "Putaran mesin pompa yang dijadwalkan kelompok petani"],
          "C",
          "Legenda entri atlas menyatakan musim sebagai irama: pergantian musim hujan dan kemarau mengatur jadwal pengisian saluran dan giliran tanam sebagaimana konteks musiman yang dirujuk secara kualitatif pada sumber iklim nasional.",
          ("atlas-irigasi-tata-air", "Irigasi Tradisional dan Tata Air Masyarakat")),
        q("q4", "Pengakuan resmi dan daftar yang sah",
          "Mengapa entri atlas tidak mencantumkan daftar kawasan lanskap budaya yang diakui, dan bagaimana cara merujuknya yang sah?",
          ["Karena daftar tersebut rahasia negara dan tidak boleh disebar",
           "Karena tidak pernah ada pengakuan resmi atas lanskap budaya di Indonesia",
           "Karena daftar hanya berlaku di luar negeri sehingga tidak relevan",
           "Karena daftar sah selalu berubah melalui proses penilaian resmi sehingga wajib dirujuk pada portal resminya"],
          "D",
          "Sumber dan penjelasan ilmiah entri atlas menyatakan pengakuan atas lanskap budaya bekerja melalui proses penilaian resmi yang daftarnya selalu berubah, sehingga wajib dirujuk pada portal resmi dan tidak digambar atau dihafal bebas pada peta.",
          ("atlas-irigasi-tata-air", "Irigasi Tradisional dan Tata Air Masyarakat")),
        q("q5", "Batas basemap untuk saluran irigasi",
          "Batas apa yang disadari entri atlas ketika membaca tata air masyarakat di atas basemap OpenStreetMap?",
          ["Basemap OpenStreetMap melarang penumpukan lapisan tema apa pun di atasnya",
           "Saluran irigasi tidak selengkapnya tergambar sehingga entri membingkai tata air sebagai lapisan pemikiran, bukan poligon jaringan resmi",
           "Basemap OpenStreetMap hanya menampilkan wilayah kota besar tanpa pedesaan",
           "Saluran irigasi selalu tergambar lengkap dengan nama pemiliknya di basemap"],
          "B",
          "Proyeksi entri atlas menyatakan saluran irigasi tidak selengkapnya tergambar pada basemap sehingga entri membingkai tata air masyarakat sebagai lapisan pemikiran di atas peta umum, bukan poligon jaringan resmi, dan pembacaan harus membedakan warisan komunal dari jaringan resmi yang terdokumentasi.",
          ("atlas-irigasi-tata-air", "Irigasi Tradisional dan Tata Air Masyarakat")),
    ],
}

for new in (quiz_lereng, quiz_irigasi):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}: {list(new.keys())} vs {MODEL_KEYS}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID DUPlikat: {new['id']}"
    assert len(new['questions']) == 5
    for qq in new['questions']:
        assert list(qq.keys()) == list(model['questions'][0].keys()), f"Q KEY ORDER MISMATCH {new['id']}/{qq['id']}"
        assert len(qq['choices']) == 4
        assert qq['answer'] in ('A', 'B', 'C', 'D')
        assert qq['prereq']['lessonId'] == new['lessonId']
    walk_no_dash(new, new['id'])

arr.append(quiz_lereng)
arr.append(quiz_irigasi)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 42
print("OK: assessments 40 -> 42; id baru:", after[-2]['id'], after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
