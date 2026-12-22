#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-112: tambah 2 assessment pendamping atlas C-108 (quiz-atlas-teluk, quiz-atlas-sabana).
Schema mirror entri terakhir assessments.json; id unik; append-only byte-identik;
tanpa em dash/en dash; seluruh soal berakar pada isi atlas-teluk-pelabuhan dan
atlas-sabana-timur (legend, penjelasan ilmiah, batasan metode) tanpa URL atau angka baru."""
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
assert 'atlas-teluk-pelabuhan' in atlas_ids and 'atlas-sabana-timur' in atlas_ids

A1 = atlas_by_id['atlas-teluk-pelabuhan']
A2 = atlas_by_id['atlas-sabana-timur']
assert A1['title'] == "Teluk Terlindung dan Pelabuhan Kecil Pesisir"
assert A2['title'] == "Bentang Padang Kering Kawasan Timur Nusantara"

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

quiz_teluk = {
    "id": "quiz-atlas-teluk",
    "title": "Kuis Atlas: Teluk Terlindung dan Pelabuhan Kecil Pesisir",
    "description": "Kuis lima soal untuk entri atlas Teluk Terlindung dan Pelabuhan Kecil Pesisir yang menguji teluk sebagai air berteduh, cara teluk lahir dari kerja bentang, kedudukan mangrove di kepala teluk, pergantian sandaran mengikuti angin musim, serta alasan klasifikasi dan status pelabuhan wajib dirujuk pada dokumen resmi.",
    "lessonId": "atlas-teluk-pelabuhan",
    "subjectCode": None,
    "questions": [
        q("q1", "Teluk sebagai air berteduh",
          "Mengapa teluk menjadi tempat berlabuh yang dicari perahu kecil menurut penjelasan ilmiah entri?",
          ["Karena teluk selalu berada dekat muara sungai besar yang airnya tenang sepanjang tahun",
           "Karena daratan yang mengelilinginya menutup datangnya angin dan gelombang dari banyak arah sehingga air di dalamnya jauh lebih tenang daripada laut lepas",
           "Karena teluk memiliki dasar laut yang dalam sehingga gelombang tidak pernah terbentuk",
           "Karena teluk terlindung oleh hujan sehingga angin tidak pernah bertiup di dalamnya"],
          "B",
          "Penjelasan ilmiah entri menyatakan teluk memberi perlindungan karena daratan yang mengelilinginya menutup datangnya angin dan gelombang dari banyak arah, sehingga air di dalamnya jauh lebih tenang daripada laut lepas dan perahu kecil dapat berlabuh lewat mulut teluk yang terbuka.",
          ("atlas-teluk-pelabuhan", "Teluk Terlindung dan Pelabuhan Kecil Pesisir")),
        q("q2", "Cara teluk lahir",
          "Bagaimana teluk lahir menurut penjelasan ilmiah entri?",
          ["Teluk selalu lahir dari ledakan gunung api yang meneluaskan bibirnya",
           "Teluk digali langsung oleh manusia sebagai pelabuhan buatan sejak masa lalu",
           "Teluk lahir dari kerja bentang yang beragam: batuan yang lebih lunak menyerah lebih dulu pada gerusan gelombang, lembah yang dahulu mengalir ke laut tenggelam oleh air laut, dan lekukan tepian karang mengiringi tepinya",
           "Teluk lahir dari pengendapan sedimen sungai yang mendorong daratan mundur"],
          "C",
          "Penjelasan ilmiah entri menguraikan bentuk teluk lahir dari kerja bentang yang beragam: batuan lunak menyerah lebih dulu pada gerusan gelombang, lembah yang dahulu mengalir ke laut tenggelam oleh air laut, dan lekukan tepian karang mengiringi tepi teluk, sehingga setiap teluk membawa cerita bentang yang berbeda.",
          ("atlas-teluk-pelabuhan", "Teluk Terlindung dan Pelabuhan Kecil Pesisir")),
        q("q3", "Mangrove di kepala teluk",
          "Di bagian mana teluk mangrove hidup menurut penjelasan ilmiah entri?",
          ["Di mulut teluk yang terbuka langsung ke gelombang laut lepas",
           "Di kepala teluk yang paling tenang dengan air payau sebagaimana dibingkai entri atlas-coastal-mangrove",
           "Di dasar teluk yang terlindung dari sinar matahari",
           "Di tepi teluk yang sibuk oleh dermaga dan bangunan padat"],
          "A",
          "Penjelasan ilmiah entri menyatakan di kepala teluk yang paling tenang, air yang payau dan tenang menjadi tempat hidup mangrove sebagaimana diuraikan entri atlas-coastal-mangrove.",
          ("atlas-teluk-pelabuhan", "Teluk Terlindung dan Pelabuhan Kecil Pesisir")),
        q("q4", "Sandaran perahu mengikuti musim",
          "Bagaimana sandaran perahu berubah sepanjang tahun menurut entri?",
          ["Sandaran perahu tetap di teluk yang sama karena airnya selalu tenang sepanjang tahun",
           "Sandaran perahu ditetapkan lembaga berwenang setiap awal musim",
           "Sandaran perahu berpindah mengikuti arus laut yang membalas arah setiap musim",
           "Arah angin musim berganti sebagaimana diuraikan entri atlas-angin-pelayaran sehingga teluk yang meneduhkan pada satu musim dapat berubah terbuka pada musim berikutnya"],
          "D",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan ketenangan teluk berubah sepanjang tahun: arah angin musim berganti sebagaimana diuraikan entri atlas-angin-pelayaran, sehingga teluk yang meneduhkan pada satu musim dapat berubah terbuka pada musim berikutnya dan nelayan memilih sandaran mengikuti musim.",
          ("atlas-teluk-pelabuhan", "Teluk Terlindung dan Pelabuhan Kecil Pesisir")),
        q("q5", "Batasan metode teluk",
          "Mengapa klasifikasi pelabuhan, kapasitas, dan status operasinya tidak dicantumkan pada entri ini?",
          ["Karena basemap OpenStreetMap tidak menampilkan garis pantai mana pun",
           "Karena semua teluk sudah memiliki pelabuhan besar yang sama besarnya",
           "Karena penetapan status dan pengukuran infrastruktur merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya",
           "Karena teluk kecil tidak pernah dipakai sebagai sandaran perahu"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan klasifikasi pelabuhan, kapasitas, dan status operasinya adalah hasil penilaian resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai teluk sebagai lapisan pembacaan pesisir awal, bukan inventaris infrastruktur pelabuhan.",
          ("atlas-teluk-pelabuhan", "Teluk Terlindung dan Pelabuhan Kecil Pesisir")),
    ],
}

quiz_sabana = {
    "id": "quiz-atlas-sabana",
    "title": "Kuis Atlas: Bentang Padang Kering Kawasan Timur Nusantara",
    "description": "Kuis lima soal untuk entri atlas Bentang Padang Kering Kawasan Timur Nusantara yang menguji bentang terbuka dan pola musim yang tegas, sungai musiman, penataan hidup masyarakat mengikuti irama musim, alasan pembacaan satu kali tidak cukup, serta alasan klasifikasi tutupan lahan wajib dirujuk pada peta resmi.",
    "lessonId": "atlas-sabana-timur",
    "subjectCode": None,
    "questions": [
        q("q1", "Bentang terbuka dan pola musim",
          "Mengapa bentang terbuka lebih mudah terbaca pada kawasan timur Nusantara menurut penjelasan ilmiah entri?",
          ["Karena kawasan timur mengikuti pola musim yang berbeda dari kawasan barat dan kemarau berjalan lebih tegas serta berpanjangan sehingga rumput lebih sering menguning",
           "Karena kawasan timur dilalui sungai besar yang membanjiri seluruh padangnya setiap tahun",
           "Karena kawasan timur tertutup hutan rimbun yang daunnya rontok serentak setiap bulan",
           "Karena kawasan timur tidak pernah dilalui angin sehingga pepohonan tumbuh tanpa hambatan"],
          "A",
          "Penjelasan ilmiah entri menyatakan kawasan timur Nusantara membentang lebih dekat ke arah Australia dan mengikuti pola musim yang berbeda dari kawasan barat: musim kemarau berjalan lebih tegas dan berpanjangan sebagaimana pola hujan musiman diuraikan entri atlas-monsoon-rain, sehingga bentang lahan lebih sering memperlihatkan rumput yang menguning.",
          ("atlas-sabana-timur", "Bentang Padang Kering Kawasan Timur Nusantara")),
        q("q2", "Sungai musiman",
          "Bagaimana wajah aliran air pada padang kering menurut entri?",
          ["Aliran air selalu deras sepanjang tahun karena bersumber dari salju pegunungan",
           "Aliran air hilang sepenuhnya dan tidak pernah terlihat pada basemap",
           "Aliran air ditahan bendung buatan yang mengatur lepasnya air setiap musim",
           "Aliran air hidup ketika hujan turun dan menyusut ketika kemarau berpanjangan sehingga kehidupan di atasnya mengikuti irama musim"],
          "D",
          "Penjelasan ilmiah dan legenda ketiga entri menyatakan tanahnya tidak menahan air selama lamanya: aliran sungai hidup ketika hujan turun dan menyusut ketika kemarau berpanjangan, sehingga kehidupan di atasnya mengikuti irama musim dan bukan irama air yang tetap.",
          ("atlas-sabana-timur", "Bentang Padang Kering Kawasan Timur Nusantara")),
        q("q3", "Penataan hidup masyarakat",
          "Bagaimana masyarakat menata hidupnya pada padang kering menurut entri?",
          ["Dengan berpindah mengikuti arah angin musim pelayaran yang diuraikan entri lain",
           "Dengan menanam padi sawah yang selalu tergenang air sepanjang tahun",
           "Dengan menggantungkan seluruh pangan pada hasil laut di pesisir",
           "Dengan menyesuaikan waktu tanam, merumput ternak pada padang terbuka, dan menjaga pangan lokal sebagaimana diuraikan entri atlas-pangan-lokal"],
          "D",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan masyarakat menata hidupnya dengan menyesuaikan waktu tanam, merumput ternak pada padang terbuka, dan menjaga pangan lokal sebagaimana diuraikan entri atlas-pangan-lokal, sementara kerawanan kemarau panjang terhadap pertanian dibingkai entri atlas-drought-agriculture.",
          ("atlas-sabana-timur", "Bentang Padang Kering Kawasan Timur Nusantara")),
        q("q4", "Pembacaan satu kali tidak cukup",
          "Mengapa pembacaan satu kali saja tidak cukup untuk padang kering menurut entri?",
          ["Karena basemap umum memperlihatkan bentang hanya pada saat pengambilan gambar dan tidak menetapkan jenis tutupan lahan secara resmi, sehingga wajahnya perlu dibandingkan dengan pemetaan tutupan lahan",
           "Karena basemap umum menampilkan seluruh kelas tutupan lahan secara resmi dan lengkap",
           "Karena padang kering tidak pernah mengalami perubahan antar musim",
           "Karena pembacaan satu kali sudah mewakili semua musim tanpa kekurangan"],
          "A",
          "Penjelasan ilmiah entri menyatakan wajah lanskap berganti musim membuat pembacaan satu kali tidak cukup: basemap umum memperlihatkan bentang pada saat pengambilan gambar dan tidak menetapkan jenis tutupan lahan secara resmi, sehingga pembacaan yang sehat membandingkannya dengan pemetaan tutupan lahan sebagaimana diuraikan entri atlas-landcover-worldcover.",
          ("atlas-sabana-timur", "Bentang Padang Kering Kawasan Timur Nusantara")),
        q("q5", "Batasan metode padang kering",
          "Mengapa jenis tutupan lahan, luasnya, dan batas kawasannya tidak digambar pada entri ini?",
          ["Karena kawasan sabana tidak pernah dipetakan oleh siapa pun di dunia",
           "Karena padang kering selalu berpindah tempat sehingga sulit digambar",
           "Karena pembacaan kualitatif ini berhenti sebelum klasifikasi dan hasil pemetaan resmi lembaga berwenang wajib dirujuk pada dokumennya",
           "Karena jenis tutupan lahan sudah tertulis jelas pada basemap umum"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum klasifikasi: jenis tutupan lahan, luasnya, dan batas kawasannya adalah hasil pemetaan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai padang kering sebagai lapisan pembacaan lanskap awal, bukan peta klasifikasi tutupan lahan.",
          ("atlas-sabana-timur", "Bentang Padang Kering Kawasan Timur Nusantara")),
    ],
}

for new in (quiz_teluk, quiz_sabana):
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

arr.append(quiz_teluk)
arr.append(quiz_sabana)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 52
print("OK: assessments 50 -> 52; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
