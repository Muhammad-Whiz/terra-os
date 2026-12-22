#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-97: tambah 2 assessment pendamping atlas C-93 (quiz-atlas-terasering, quiz-atlas-barisan).
Schema mirror entri terakhir assessments.json; id unik; append-only byte-identik;
tanpa em dash/en dash; seluruh soal berakar pada isi atlas-terasering-sawah dan
atlas-bukit-barisan (legend, penjelasan ilmiah, batasan metode) tanpa URL atau angka baru."""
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
assert 'atlas-terasering-sawah' in atlas_ids and 'atlas-bukit-barisan' in atlas_ids

A1 = atlas_by_id['atlas-terasering-sawah']
A2 = atlas_by_id['atlas-bukit-barisan']
assert A1['title'] == "Sawah Terasering dan Mosaik Lereng"
assert A2['title'] == "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat"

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

quiz_terasering = {
    "id": "quiz-atlas-terasering",
    "title": "Kuis Atlas: Sawah Terasering dan Mosaik Lereng",
    "description": "Kuis lima soal untuk entri atlas Sawah Terasering dan Mosaik Lereng yang menguji lengkungan sejajar kontur sebagai petunjuk awal terasering, batasan petunjuk visual terhadap konfirmasi lanjutan, keterkaitan terasering dengan kesuburan tanah vulkanik dan tata air komunal, alasan entri tidak mencantumkan daftar kawasan resmi beserta angka luas, serta peran pemeliharaan bibir teras dan saluran sebagai bagian lanskap.",
    "lessonId": "atlas-terasering-sawah",
    "subjectCode": None,
    "questions": [
        q("q1", "Lengkungan sejajar kontur sebagai petunjuk terasering",
          "Mengapa lengkungan sejajar kontur yang rapat dan berulang pada basemap topografi dapat menjadi petunjuk awal sawah terasering menurut entri atlas?",
          ["Karena bibir petak terasering mengikuti garis kontur sehingga pola petak berjenjang terbaca sebagai lengkungan yang sejajar kontur",
           "Karena basemap topografi memberi warna khusus pada sawah aktif di setiap lereng",
           "Karena garis kontur digambar langsung dari peta administrasi petak sawah",
           "Karena kontur hanya muncul pada lahan yang terdaftar resmi sebagai warisan"],
          "A",
          "Legenda pertama dan penjelasan ilmiah entri menyatakan bibir petak mengikuti garis kontur sehingga lengkungan sejajar kontur yang rapat dan berulang pada lereng terbaca sebagai jejak terasering; pembacaan ini konseptual dan berhenti sebelum status resmi.",
          ("atlas-terasering-sawah", "Sawah Terasering dan Mosaik Lereng")),
        q("q2", "Batasan petunjuk visual",
          "Kapan petunjuk visual pola berjenjang pada basemap perlu dikonfirmasi lebih lanjut sebelum menyebutnya sawah?",
          ["Ketika pola muncul pada lereng vulkanik yang konturnya rapat",
           "Ketika garis berjenjang juga mungkin berasal dari penutupan lahan lain sehingga konfirmasi lapangan atau citra lebih tajam dibutuhkan",
           "Ketika pola terbaca di kaki lereng dekat saluran pembawa air",
           "Ketika zoom peta meningkat sehingga skala peta ikut berubah"],
          "B",
          "Legenda kelima entri menyatakan batasan metode: garis berjenjang juga bisa berasal dari penutupan lahan lain sehingga konfirmasi lapangan atau citra lebih tajam dibutuhkan sebelum menyebutnya sawah.",
          ("atlas-terasering-sawah", "Sawah Terasering dan Mosaik Lereng")),
        q("q3", "Sistem terasering, kesuburan, dan tata air",
          "Bagaimana terasering, kesuburan tanah vulkanik, dan tata air komunal saling menopang menurut penjelasan ilmiah entri?",
          ["Terasering menggantikan sepenuhnya peran saluran air sehingga tata air komunal tidak diperlukan lagi",
           "Kesuburan tanah membuat pembagian air menjadi otomatis adil tanpa kelembagaan apa pun",
           "Terasering menahan dan membagi air berjenjang antar petak, tanah vulkanik yang subur menopang keberlanjutan perawatan petak, dan tata air komunal membagi air secara adil lewat saluran dan giliran",
           "Ketiganya berdiri sendiri dan tidak memiliki keterkaitan dalam satu lanskap"],
          "C",
          "Penjelasan ilmiah entri menguraikan terasering menuntut tata air yang dibagi adil lewat saluran dan giliran sebagaimana entri atlas-irigasi-tata-air, serta bentuknya paling jelas pada lereng vulkanik yang subur sebagaimana entri atlas-volcanic-soil.",
          ("atlas-terasering-sawah", "Sawah Terasering dan Mosaik Lereng")),
        q("q4", "Alasan tanpa daftar kawasan resmi",
          "Mengapa entri atlas ini tidak mencantumkan daftar kawasan terasering yang diakui resmi beserta angka luasnya?",
          ["Karena daftar kawasan itu ditutup untuk kepentingan kartografi",
           "Karena basemap topografi tidak mendukung tampilan poligon kawasan",
           "Karena daftar kawasan hanya boleh dihafal tanpa dirujuk ke dokumen",
           "Karena penetapan status kawasan merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya dan berubah melalui penilaian"],
          "D",
          "Sumber dan penjelasan ilmiah entri menegaskan penetapan kawasan warisan pertanian, angka luas, dan peringkat produktivitas adalah hasil proses lembaga berwenang yang berubah melalui penilaian sehingga entri menyiapkan cara melihat pola berjenjang dan pertanyaannya, bukan daftar kawasannya.",
          ("atlas-terasering-sawah", "Sawah Terasering dan Mosaik Lereng")),
        q("q5", "Pemeliharaan sebagai bagian lanskap",
          "Pernyataan yang tepat tentang pemeliharaan lanskap terasering menurut legenda entri adalah:",
          ["Bibir teras dan saluran pembawa air tidak memerlukan perhatian karena terbentuk secara alami",
           "Bibir teras, saluran pembawa air, dan jalur antarpetak adalah bagian lanskap yang membutuhkan perawatan bersama sebagaimana tata air komunal",
           "Perawatan cukup dilakukan satu kali pada saat petak pertama dibentuk",
           "Pemeliharaan sepenuhnya menjadi tanggung jawab pihak luar tanpa keterlibatan masyarakat pengelola"],
          "B",
          "Legenda keempat entri menyatakan pemeliharaan sebagai bagian bentang alam: bibir teras, saluran pembawa air, dan jalur antarpetak adalah bagian lanskap yang membutuhkan perawatan bersama sebagaimana tata air komunal.",
          ("atlas-terasering-sawah", "Sawah Terasering dan Mosaik Lereng")),
    ],
}

quiz_barisan = {
    "id": "quiz-atlas-barisan",
    "title": "Kuis Atlas: Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat",
    "description": "Kuis lima soal untuk entri atlas Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat yang menguji perbedaan wajah pesisir di kedua sisi barisan, kaitan pembentukan pegunungan lipat dengan kerangka lempeng, peran barisan sebagai pemisah aliran air, alasan angka ketinggian wajib dirujuk pada basisdata resmi, serta perbedaan pembacaan lereng pada sisi landai dan sisi terjal.",
    "lessonId": "atlas-bukit-barisan",
    "subjectCode": None,
    "questions": [
        q("q1", "Dua wajah pesisir di kedua sisi barisan",
          "Bagaimana wajah pesisir di kedua sisi barisan menurut legenda dan penjelasan ilmiah entri?",
          ["Kedua pesisir sama sama lebar dan landai karena barisan berada tepat di tengah pulau",
           "Pesisir barat sempit dengan lereng yang cepat menjunam ke laut, sedangkan pesisir timur memiliki dataran lebih lebar menuju laut dangkal",
           "Pesisir barat berupa dataran luas sedangkan pesisir timur terjal menjunam ke laut dalam",
           "Kedua pesisir ditutup rangkaian bukit karang sehingga tidak memiliki dataran"],
          "B",
          "Legenda kedua dan penjelasan ilmiah entri menyatakan tangga lanskap dari dua arah: pesisir barat yang sempit dengan lereng cepat menjunam ke laut dan pesisir timur dengan dataran lebih lebar menuju laut dangkal.",
          ("atlas-bukit-barisan", "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat")),
        q("q2", "Pembentukan pegunungan lipat",
          "Bagaimana pembentukan barisan pegunungan dihubungkan dengan kerangka lempeng menurut penjelasan ilmiah entri?",
          ["Kerak yang tertekuk dan terangkat pada pertemuan lempeng membangun rangkaian pegunungan lipat disertai jalur vulkanik di sepanjang barisan",
           "Barisan terbentuk dari endapan pasir pantai yang memadat lama kelamaan menjadi bukit",
           "Barisan merupakan sisa galian tambang kuno yang kemudian tertutup vegetasi",
           "Barisan timbul dari pengangkatan dasar laut oleh arus tanpa kaitan dengan lempeng"],
          "A",
          "Penjelasan ilmiah entri selaras dengan kerangka entri atlas-plate-tectonics: kerak yang tertekuk dan terangkat membangun rangkaian pegunungan lipat, sementara jalur vulkanik menghadirkan puncak gunung api sebagaimana keluarga barisan vulkanik pada entri atlas-volcanoes.",
          ("atlas-bukit-barisan", "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat")),
        q("q3", "Barisan sebagai pemisah aliran air",
          "Apa peran barisan sebagai pemisah aliran air beserta akibatnya pada pola lanskap menurut entri?",
          ["Barisan membalik arah seluruh sungai menuju satu pesisir sehingga sisi lain kekurangan air",
           "Barisan tidak memengaruhi aliran air karena hujan jatuh merata di semua tempat",
           "Barisan menjadi batas air yang membagi aliran sungai menuju dua pesisir sehingga pola permukiman dan lahan di kedua sisi berkembang dengan irama berbeda",
           "Barisan menampung seluruh air hujan tanpa membuangnya ke sungai mana pun"],
          "C",
          "Legenda keempat dan penjelasan ilmiah entri menyatakan barisan bekerja sebagai pemisah air: curah hujan yang jatuh di punggungnya terbagi ke daerah aliran sungai yang berujung di dua pesisir sebagaimana kerangka entri atlas-das-major.",
          ("atlas-bukit-barisan", "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat")),
        q("q4", "Alasan tanpa angka ketinggian",
          "Mengapa entri ini tidak mencantumkan angka ketinggian puncak maupun status kawasan lindung?",
          ["Karena angka ketinggian tidak pernah berubah sehingga tidak penting untuk dicantumkan",
           "Karena barisan belum pernah dipetakan oleh lembaga geospasial mana pun",
           "Karena peta konseptual melarang segala bilangan pada basemap tanpa kecuali",
           "Karena ketinggian puncak, koordinat titik, dan status kawasan wajib dirujuk pada basisdata resmi lembaga geospasial yang diperbarui berkala"],
          "D",
          "Sumber, legenda kelima, dan penjelasan ilmiah entri menegaskan pembacaan kualitatif berhenti sebelum angka: data elevasi titik dan status kawasan wajib dirujuk pada basisdata resmi yang diperbarui lembaga berwenang, termasuk DEM nasional DEMNAS pada portal resminya untuk kebutuhan pembacaan elevasi akademik.",
          ("atlas-bukit-barisan", "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat")),
        q("q5", "Perbedaan pembacaan lereng",
          "Mengapa pembacaan lereng sebagaimana dibingkai entri atlas-lereng-longsor perlu dibedakan di kedua sisi barisan menurut penjelasan ilmiah entri?",
          ["Karena kemiringan di kedua sisi selalu identik sehingga pembacaan boleh disamakan begitu saja",
           "Karena kemiringan kedua sisi berbeda sehingga pembacaan perlu dibedakan antara sisi yang landai dan sisi yang terjal",
           "Karena risiko lereng hanya muncul pada sisi yang menghadap utara",
           "Karena barisan tidak memiliki hubungan apa pun dengan pembacaan risiko lereng"],
          "B",
          "Penjelasan ilmiah entri menyatakan perbedaan kemiringan di kedua sisi berarti pembacaan lereng perlu dibedakan antara sisi yang landai dan sisi yang terjal agar penilaian risikonya tidak keliru.",
          ("atlas-bukit-barisan", "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat")),
    ],
}

for new in (quiz_terasering, quiz_barisan):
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

arr.append(quiz_terasering)
arr.append(quiz_barisan)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 46
print("OK: assessments 44 -> 46; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
