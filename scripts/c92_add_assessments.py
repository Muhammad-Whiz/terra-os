#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-92: tambah 2 assessment pendamping lab C-88 (quiz-lab-popup-hover, quiz-lab-graduated).
Schema mirror entri terakhir assessments.json; id unik; append-only byte-identik;
tanpa em dash/en dash; seluruh soal berakar pada isi lab maplibre-03-popup-hover
dan qgis-graduated-simbologi tanpa URL atau angka baru."""
import json, copy

PATH = 'content/curated/assessments.json'
LABS_PATH = 'content/curated/labs.json'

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

labs = json.load(open(LABS_PATH, encoding='utf-8'))[list(json.load(open(LABS_PATH, encoding='utf-8')).keys())[0]]
lab_ids = {a['id'] for a in labs}
lab_by_id = {a['id']: a for a in labs}
assert 'maplibre-03-popup-hover' in lab_ids and 'qgis-graduated-simbologi' in lab_ids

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

L1 = lab_by_id['maplibre-03-popup-hover']
L2 = lab_by_id['qgis-graduated-simbologi']

quiz_popup = {
    "id": "quiz-lab-popup-hover",
    "title": "Kuis Lab: Popup dan Interaksi Hover pada Peta MapLibre GL JS",
    "description": "Kuis lima soal untuk lab Popup dan Interaksi Hover pada Peta MapLibre GL JS yang menguji rantai metode kelas Popup, makna opsi closeButton dan closeOnClick, alasan contoh resmi memakai mousemove dengan variabel penjaga pada penanda bertumpuk, pembersihan popup pada mouseleave, serta makna penyesuaian bujur 360 derajat pada peta dunia.",
    "lessonId": "maplibre-03-popup-hover",
    "subjectCode": None,
    "questions": [
        q("q1", "Rantai metode kelas Popup",
          "Urutan pemanggilan yang tepat untuk memasang popup berisi teks pada sebuah koordinat menurut lab adalah:",
          ["addTo terlebih dahulu, lalu setLngLat, lalu setHTML agar popup langsung terpasang",
           "setLngLat untuk menetapkan posisi, lalu setHTML atau setDOMContent untuk isi, lalu addTo untuk memasang pada peta",
           "setHTML terlebih dahulu, lalu addTo, lalu setLngLat untuk menggeser posisi",
           "remove terlebih dahulu, lalu setLngLat, lalu setHTML tanpa addTo sama sekali"],
          "B",
          "Langkah ketiga lab menyajikan pola resmi Display a popup yaitu new maplibregl.Popup dengan closeOnClick false lalu rantai setLngLat menetapkan posisi, setHTML menetapkan isi, dan addTo memasang popup pada peta; penjelasan ilmiah lab merangkum pola rantai ini.",
          ("maplibre-03-popup-hover", "Popup dan Interaksi Hover pada Peta MapLibre GL JS")),
        q("q2", "Opsi closeOnClick",
          "Apa yang terjadi ketika sebuah popup dibuat dengan opsi closeOnClick false sebagaimana contoh resmi Display a popup?",
          ["Popup tidak bisa dihapus sama sekali karena tombol tutup juga hilang",
           "Popup hanya tampil setelah pengguna mengeklik dua kali pada titik yang sama",
           "Popup tetap terbuka saat pengguna mengeklik tempat lain di peta",
           "Popup menutup sendiri setelah satu detik tanpa interaksi"],
          "C",
          "Langkah ketiga lab menyuruh mengamati bahwa popup tetap terbuka saat peta dieklik di tempat lain karena opsi closeOnClick diatur false; opsi closeButton yang berbeda justru tetap tersedia untuk tombol tutup pada contoh hover.",
          ("maplibre-03-popup-hover", "Popup dan Interaksi Hover pada Peta MapLibre GL JS")),
        q("q3", "Pola hover persist dengan mousemove",
          "Mengapa contoh resmi on hover memakai event mousemove dengan variabel penjaga koordinat alih alih mouseenter?",
          ["Karena mouseenter tidak pernah aktif pada layer titik sehingga harus diganti",
           "Karena mousemove dengan variabel penjaga mendeteksi perpindahan pointer di antara penanda yang bertumpuk",
           "Karena mousemove lebih hemat daya dibanding mouseenter pada semua peramban",
           "Karena mouseenter tidak bisa memanggil setHTML sehingga isi popup selalu kosong"],
          "A",
          "Langkah kedelapan lab mengikuti catatan contoh resmi on hover yang memakai mousemove bukan mouseenter agar pergantian di antara penanda yang bertumpuk tetap terdeteksi, dengan variabel penjaga koordinat fitur saat ini sebagai pembeda.",
          ("maplibre-03-popup-hover", "Popup dan Interaksi Hover pada Peta MapLibre GL JS")),
        q("q4", "Pembersihan saat mouseleave",
          "Penanganan yang benar pada map.on('mouseleave', 'lokasi') menurut lab adalah:",
          ["Menambah satu instansi Popup baru agar popup siap untuk kunjungan berikutnya",
           "Memanggil addTo sekali lagi agar popup menempel permanen di layar",
           "Menghapus layer dari peta agar pointer tidak pernah kembali",
           "Memanggil popup.remove, mengosongkan variabel penjaga, dan mengembalikan kursor menjadi string kosong"],
          "D",
          "Langkah kesembilan lab menyatakan mouseleave memanggil popup.remove, mengosongkan variabel penjaga, dan mengembalikan kursor, sehingga popup hover muncul saat kursor melayang dan hilang saat kursor pergi.",
          ("maplibre-03-popup-hover", "Popup dan Interaksi Hover pada Peta MapLibre GL JS")),
        q("q5", "Penyesuaian bujur 360 derajat",
          "Apa makna blok while yang menggeser bujur sebesar 360 derajat ketika selisih dengan e.lngLat lebih dari 180 pada contoh resmi on click?",
          ["Menormalkan zoom agar skala peta sama di kedua belahan dunia",
           "Memastikan popup muncul di atas salinan fitur yang sedang ditunjuk saat peta memperlihatkan kedua sisi meridian",
           "Mengonversi koordinat dari derajat ke meter untuk perhitungan jarak",
           "Mencegah pengguna mengeklik dua fitur dalam satu klik yang sama"],
          "B",
          "Langkah kelima lab menyalin blok penyesuaian dari contoh resmi Display a popup on click yang menggeser bujur sebesar 360 derajat agar popup muncul di atas salinan fitur yang sedang ditunjuk, dan penjelasan ilmiah lab menguraikan maknanya pada peta dunia.",
          ("maplibre-03-popup-hover", "Popup dan Interaksi Hover pada Peta MapLibre GL JS")),
    ],
}

quiz_graduated = {
    "id": "quiz-lab-graduated",
    "title": "Kuis Lab: Simbologi Graduated untuk Peta Tematik di QGIS",
    "description": "Kuis lima soal untuk lab Simbologi Graduated untuk Peta Tematik di QGIS yang menguji cara kerja renderer Graduated beserta Value dan Method, makna Mode klasifikasi sebagaimana daftar resmi QGIS, peran tab Histogram interaktif, akibat lupa menekan tombol Classify, serta bahaya menonaktifkan kelas lewat kotak centang tanpa mengaktifkannya kembali.",
    "lessonId": "qgis-graduated-simbologi",
    "subjectCode": None,
    "questions": [
        q("q1", "Cara kerja renderer Graduated",
          "Definisi yang tepat untuk renderer Graduated menurut lab adalah:",
          ["Renderer yang memberi satu warna acak berbeda pada tiap fitur tanpa memandang atribut",
           "Renderer yang merender seluruh fitur dengan simbol yang warna atau ukurannya mencerminkan penempatan nilai atribut terpilih ke dalam kelas",
           "Renderer yang hanya menampilkan fitur yang memenuhi satu ekspresi filter tertentu",
           "Renderer yang menggambar titik tumpang tindih sebagai satu lingkaran gabungan"],
          "A",
          "Penjelasan ilmiah lab menyatakan renderer Graduated merender seluruh fitur layer dengan simbol yang warna atau ukurannya mencerminkan penempatan nilai atribut terpilih ke dalam kelas, dengan Value berupa field atau ekspresi.",
          ("qgis-graduated-simbologi", "Simbologi Graduated untuk Peta Tematik di QGIS")),
        q("q2", "Mode klasifikasi Equal Count (Quantile)",
          "Mode klasifikasi yang menjamin tiap kelas berisi jumlah elemen yang sama adalah:",
          ["Equal Interval",
           "Equal Count (Quantile)",
           "Fixed Interval",
           "Pretty Breaks"],
          "B",
          "Langkah kelima dan penjelasan ilmiah lab mengutip daftar resmi QGIS: Equal Count (Quantile) membuat tiap kelas berisi jumlah elemen yang sama, sedangkan Equal Interval yang menjamin lebar rentang sama dan Fixed Interval memakai rentang nilai tetap.",
          ("qgis-graduated-simbologi", "Simbologi Graduated untuk Peta Tematik di QGIS")),
        q("q3", "Natural Breaks (Jenks)",
          "Perilaku Mode Natural Breaks (Jenks) menurut daftar resmi yang dikutip lab adalah:",
          ["Membagi rentang nilai menjadi interval yang selalu sama lebar tanpa memandang sebaran",
           "Memilih nilai batas yang merupakan 1, 2, atau 5 kali pangkat sepuluh agar legenda terlihat rapi",
           "Meminimalkan varians di dalam kelas sementara memaksimalkan varians antar kelas",
           "Membangun kelas berdasarkan simpangan baku nilai di sekitar rata rata"],
          "C",
          "Penjelasan ilmiah lab mengutip dokumentasi resmi bahwa Natural Breaks (Jenks) meminimalkan varians di dalam kelas sementara memaksimalkan varians antar kelas; pilihan pertama adalah Equal Interval, pilihan kedua adalah Pretty Breaks, dan pilihan keempat adalah Standard Deviation.",
          ("qgis-graduated-simbologi", "Simbologi Graduated untuk Peta Tematik di QGIS")),
        q("q4", "Peran tab Histogram",
          "Fungsi tab Histogram pada panel Graduated menurut lab adalah:",
          ["Menampilkan tabel atribut lengkap beserta nilai field lain yang tidak dipakai klasifikasi",
           "Menyimpan gaya layer ke berkas berekstensi khusus untuk dibagikan ke rekan satu tim",
           "Menghitung statistik deskriptif lengkap lalu mengganti kelas secara otomatis tanpa persetujuan",
           "Menampilkan distribusi nilai secara interaktif sehingga batas kelas dapat digeser mengikuti bentuk sebaran"],
          "D",
          "Langkah kedelapan lab memakai tab Histogram yang menampilkan histogram interaktif nilai field terpilih, menggeser satu garis batas kelas, lalu mengamati rentang kelas berubah sebagaimana dokumentasi resmi menyatakan class breaks dapat dipindah atau ditambah lewat widget histogram.",
          ("qgis-graduated-simbologi", "Simbologi Graduated untuk Peta Tematik di QGIS")),
        q("q5", "Lupa menekan tombol Classify",
          "Apa akibat mengubah renderer menjadi Graduated tetapi lupa menekan tombol Classify menurut daftar kesalahan umum lab?",
          ["QGIS menolak menyimpan proyek sampai tombol Classify ditekan",
           "Daftar kelas kosong dan peta tetap tampak satu simbol",
           "Seluruh fitur otomatis masuk satu kelas terakhir sehingga peta jadi satu warna gelap",
           "Kelas terbentuk tetapi tanpa warna sehingga semua fitur transparan"],
          "B",
          "Kesalahan umum pertama lab menyatakan daftar kelas kosong dan peta tetap tampak satu simbol bila lupa menekan Classify, dan langkah keenam lab menempatkan tombol Classify sebagai pemicu terbentuknya daftar kelas dengan rentang, label, dan simbol.",
          ("qgis-graduated-simbologi", "Simbologi Graduated untuk Peta Tematik di QGIS")),
    ],
}

for new in (quiz_popup, quiz_graduated):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    assert len(new['questions']) == 5
    for qq in new['questions']:
        assert list(qq.keys()) == list(model['questions'][0].keys()), f"Q KEY ORDER MISMATCH {new['id']}/{qq['id']}"
        assert len(qq['choices']) == 4
        assert qq['answer'] in ('A', 'B', 'C', 'D')
        assert qq['prereq']['lessonId'] == new['lessonId']
        assert qq['prereq']['lessonId'] in lab_ids
    walk_no_dash(new, new['id'])

arr.append(quiz_popup)
arr.append(quiz_graduated)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 44
print("OK: assessments 42 -> 44; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Distribusi answer:", [qq['answer'] for qq in after[-2]['questions']], [qq['answer'] for qq in after[-1]['questions']])
