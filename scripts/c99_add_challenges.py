#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-99: tambah 2 tantangan kualitatif pendamping atlas C-98
(chal-delta-sedimen Tantangan 23, chal-danau-cekungan Tantangan 24).
Schema mirror entri terakhir challenges.json; id unik; append-only byte-identik;
tanpa em dash/en dash; kualitatif tanpa angka data; dataset token tervalidasi."""
import json, copy

PATH = 'content/curated/challenges.json'
DATASETS_PATH = 'content/curated/datasets.json'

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

dataset_ids = {d['id'] for d in json.load(open(DATASETS_PATH, encoding='utf-8'))['datasets']}
assert {'big-demnas', 'osm'} <= dataset_ids

chal_delta = {
    "id": "chal-delta-sedimen",
    "title": "Tantangan 23: Pembacaan Dataran Muara dan Kerja Sedimen",
    "context": "Satu muara sungai besar pilihan Anda pada pesisir utara pulau Jawa, dengan basemap yang memperlihatkan aliran sungai bercabang cabang saat mendekati laut dangkal dan dataran yang melebar di sekelilingnya.",
    "problem": "Dataran muara adalah ruang temu antara sungai dan laut: sedimen yang dibawa dari hulu mengendap lapis demi lapis sehingga terbentuk daratan landai dengan jaringan aliran bercabang sebagaimana diuraikan entri atlas delta pada atlas ini. Tantangan ini meminta Anda membaca kerja sedimen itu secara kualitatif: pilih satu muara sungai besar pada basemap OpenStreetMap (openstreetmap.org), telusuri percabangan aliran dari hilir sampai laut, bagi dataran di sekelilingnya menjadi zona kualitatif berdasarkan kedekatan dengan muara seperti inti percabangan, dataran tengah, dan pinggiran yang menyentuh tanah lebih tinggi, lalu tandai ruang pertanian dan permukiman yang mengikuti dataran rendah sebagai satu kelompok tanda serta pinggiran rendah dekat laut sebagai kelompok perhatian banjir pesisir. Relief dataran dibaca kualitatif dari pola kontur dan DEMNAS pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL, tanpa mengutip angka luas, angka ketinggian, maupun klaim laju pertumbuhan daratan. Hasil akhir harus memisahkan pembacaan visual dari penetapan resmi dan setiap zona wajib dapat ditelusuri ke bentuk aliran serta kontur yang mendasarinya.",
    "objectives": [
        "Memilih satu muara sungai besar pada basemap dan menelusuri percabangan alirannya dari hilir sampai laut",
        "Membagi dataran di sekeliling muara menjadi zona kualitatif berdasarkan kedekatan dengan muara tanpa mengutip angka",
        "Menandai ruang pertanian dan permukiman yang mengikuti dataran rendah sebagai kelompok tanda dengan alasannya",
        "Menandai pinggiran rendah dekat laut sebagai kelompok perhatian banjir pesisir sebagaimana kerangka entri banjir pesisir",
        "Menyusun peta pembacaan muara dengan legenda zona, atribusi lengkap, dan catatan keterbatasan pembacaan visual"
    ],
    "datasets": [
        "big-demnas",
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Gambar batas zona secara bebas mengikuti pola percabangan aliran dan jarak relatif dari muara, lalu nyatakan ambang kualitatif yang Anda pakai",
        "Beri kode visual berbeda untuk inti percabangan, dataran tengah, dan pinggiran tanah lebih tinggi beserta alasannya pada legenda",
        "Baca DEMNAS secara kualitatif pada portal resminya untuk menguji apakah dataran benar-benar lebih rendah dari pinggirannya tanpa mengutip nilai angka",
        "Bandingkan muara pilihan Anda dengan satu muara sungai pegunungan yang lerengnya menjunam langsung ke laut untuk menajamkan pembacaan bentuk delta",
        "Tandai kelompok perhatian banjir pesisir dengan gaya pembeda dan catatan statusnya sebagai pembacaan risiko ruang, bukan penetapan zonasi resmi",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan DEMNAS, serta paragraf keterbatasan yang memisahkan pembacaan visual dari pengukuran resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas kerja sedimen, bukan penetapan batas delta resmi, bukan peta zonasi banjir, dan bukan ukuran luas daratan",
        "Dilarang mengutip angka luas delta, laju pertumbuhan daratan, ketinggian titik, atau status kawasan mana pun tanpa sitasi basisdata resmi yang dikutip apa adanya",
        "Zona yang pola alirannya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk zona tertentu",
        "Setiap zona wajib dapat ditelusuri ke bentuk aliran dan kontur yang mendasarinya sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi, DEMNAS wajib disertai atribusi BADAN INFORMASI GEOSPASIAL pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pembagian zona berdasarkan pola percabangan aliran dan kedekatan muara beserta alasannya",
        "Kekuatan penandaan ruang kerja lanskap hilir dan kelompok perhatian banjir pesisir",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan visual dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

chal_danau = {
    "id": "chal-danau-cekungan",
    "title": "Tantangan 24: Pembacaan Cekungan Air dan Kontur Danau",
    "context": "Satu danau besar pilihan Anda pada basemap topografi, dengan kontur yang naik ke segala arah mengelilingi permukaan air sehingga bentuk cekungannya terbaca jelas.",
    "problem": "Danau adalah permukaan air yang mengisi cekungan: hujan dan aliran lingkungannya berkumpul di titik terendah sehingga bentang air terbaca dikelilingi kontur yang naik ke segala arah sebagaimana diuraikan entri atlas danau pada atlas ini. Tantangan ini meminta Anda membaca cekungan itu secara kualitatif: pilih satu danau pada basemap OpenStreetMap (openstreetmap.org) dan basemap topografinya, gambar batas lingkungannya dari pola kontur, bagi tepiannya menjadi segmen berdasarkan karakter kontur seperti dinding terjal yang rapat dan tepian berangsur yang renggang, lalu susun hipotesis asal cekungannya: membulat dengan dinding seragam yang mengarah pada sisa tubuh gunung api, atau memanjang dengan tepian terjal berhadapan yang mengarah pada cekungan lembah besar, disertai alasan pembacaan Anda. Telusuri aliran yang masuk dan keluar dari danau untuk menempatkannya dalam kerangka jaringan sungai, dan tandai hubungannya dengan air bawah tanah sebagai catatan pembacaan. Relief tepian dibaca kualitatif dari pola kontur dan DEMNAS pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL, tanpa mengutip angka kedalaman, angka luas permukaan, maupun status kawasan. Hipotesis asal cekungan wajib tampil sebagai hipotesis ruang dan setiap segmen tepian wajib dapat ditelusuri ke kontur yang mendasarinya.",
    "objectives": [
        "Memilih satu danau pada basemap topografi dan menggambar batas lingkungannya dari pola kontur",
        "Membagi tepian cekungan menjadi segmen berdasarkan karakter kontur seperti dinding terjal dan tepian berangsur tanpa mengutip angka",
        "Menyusun hipotesis asal cekungan yang membulat atau memanjang beserta alasan pembacaannya sebagai hipotesis ruang",
        "Menelusuri aliran yang masuk dan keluar dari danau untuk menempatkannya dalam kerangka jaringan sungai",
        "Menyusun peta pembacaan cekungan dengan legenda segmen, atribusi lengkap, dan catatan keterbatasan pembacaan visual"
    ],
    "datasets": [
        "big-demnas",
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Gambar batas lingkungan cekungan mengikuti kontur tertinggi yang memayungi permukaan air, lalu nyatakan ambang kualitatif yang Anda pakai",
        "Beri kode visual berbeda untuk segmen dinding terjal dan tepian berangsur beserta alasannya pada legenda",
        "Bandingkan bentuk keseluruhan cekungan dengan dua pola ideal yaitu membulat seragam dan memanjang berhadapan untuk menilai hipotesis asalnya secara terbuka",
        "Telusuri aliran masuk dan keluar pada basemap dan tandai posisinya sebagai simpul perpindahan air dalam jaringan sungai",
        "Baca DEMNAS secara kualitatif pada portal resminya untuk menguji konsistensi karakter tepian tanpa mengutip nilai angka",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan DEMNAS, serta paragraf keterbatasan yang memisahkan hipotesis dari penetapan resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas cekungan air, bukan penetapan batas danau resmi, bukan pengukuran kedalaman, dan bukan penilaian status kawasan",
        "Dilarang mengutip angka kedalaman, luas permukaan, koordinat elevasi, atau status kawasan mana pun tanpa sitasi basisdata resmi yang dikutip apa adanya",
        "Segmen tepian yang konturnya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Hipotesis asal cekungan wajib tampil sebagai hipotesis yang menunggu verifikasi dan tidak boleh ditulis sebagai kesimpulan geologi yang sah; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi, DEMNAS wajib disertai atribusi BADAN INFORMASI GEOSPASIAL pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pembagian segmen tepian berdasarkan karakter kontur beserta alasannya",
        "Kekuatan hipotesis asal cekungan dan penelusuran aliran masuk keluar sebagai bagian jaringan sungai",
        "Kejujuran keterbatasan metodologis dan pemisahan hipotesis dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

for new in (chal_delta, chal_danau):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    assert set(new['datasets']) <= dataset_ids, f"dataset token tidak ada: {new['datasets']}"
    assert new['deadline'] is None and new['featuredSubmissions'] == []
    walk_no_dash(new, new['id'])

arr.append(chal_delta)
arr.append(chal_danau)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 24
print("OK: challenges 22 -> 24; id baru:", after[-2]['id'], ",", after[-1]['id'])
