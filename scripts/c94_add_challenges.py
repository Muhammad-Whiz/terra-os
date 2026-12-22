#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-94: tambah 2 tantangan kualitatif (Tantangan 21 chal-contour-terrace,
Tantangan 22 chal-barisan-transect). Schema mirror entri terakhir challenges.json;
id unik; append-only byte-identik; tanpa em dash/en dash; tanpa angka;
token dataset wajib ada di datasets.json."""
import json, copy

PATH = 'content/curated/challenges.json'
DS_PATH = 'content/curated/datasets.json'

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
print("MODEL:", model['id'], "| n keys:", len(MODEL_KEYS))
before_dump = json.dumps(arr, ensure_ascii=False)

ds = json.load(open(DS_PATH, encoding='utf-8'))
ds_key = list(ds.keys())[0]
ds_tokens = {x['id'] for x in ds[ds_key]}

chal21 = {
    "id": "chal-contour-terrace",
    "title": "Tantangan 21: Pembacaan Pola Berjenjang Lereng Kualitatif",
    "context": "Satu kawasan perbukitan atau lereng vulkanik pilihan Anda yang kontur dan pola petaknya terbaca pada basemap topografi, dengan tutupan lahan yang beragam sehingga pola berjenjang tidak semuanya sawah.",
    "problem": "Lereng yang diolah masyarakat memperlihatkan pola berjenjang yang mengikuti kelengkungan kontur, tetapi garis berjenjang di atas lereng tidak selalu sawah terasering: bisa berupa kebun campuran, terasering kering, atau pola tutupan lain yang kebetulan sejajar kontur. Tantangan ini meminta Anda membaca pola itu secara kualitatif dari basemap topografi dan elevasi nasional tanpa klaim luas: tandai lengkungan sejajar kontur yang berulang pada basemap OpenStreetMap (openstreetmap.org) dan basemap topografinya, bandingkan dengan pembacaan kemiringan kualitatif dari DEMNAS pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL, lalu kelompokkan pola menjadi kandidat terasering fungsional, kandidat pola lain, dan kawasan lereng tanpa pola berjenjang. Setiap kandidat wajib menyertakan alasan visualnya dan statusnya sebagai hipotesis yang menunggu konfirmasi lapangan atau citra lebih tajam, karena garis kontur hanya petunjuk awal sebagaimana diuraikan entri atlas terasering pada atlas ini.",
    "objectives": [
        "Membaca lengkungan sejajar kontur yang berulang pada basemap topografi sebagai petunjuk awal pola berjenjang lereng",
        "Membandingkan pola petak dengan kemiringan kualitatif dari DEMNAS untuk memilah lereng landai, menengah, dan terjal tanpa menghitung angka",
        "Mengelompokkan pola berjenjang menjadi kandidat terasering fungsional, kandidat pola lain, dan lereng tanpa pola berjenjang beserta alasan visualnya",
        "Menyusun peta kualitatif zona pola berjenjang dengan legenda yang memisahkan kandidat dari kesimpulan",
        "Menyatakan batasan bahwa petunjuk visual kontur wajib dikonfirmasi lapangan atau citra lebih tajam sebelum disebut sawah terasering"
    ],
    "datasets": ["big-demnas", "osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Pilih satu lereng dengan kontur terbaca jelas pada basemap topografi, lalu tangkap tangkapan layar sebelum dan sesudah penandaan sebagai jejak kerja",
        "Tandai lengkungan berjenjang sebagai garis konseptual mengikuti kelengkungan kontur dengan gaya berbeda untuk tiap dugaan kelas pola",
        "Baca DEMNAS secara kualitatif pada portal resminya untuk menilai karakter kemiringan tiap zona tanpa mengutip nilai angka sel-sel elevasi",
        "Bandingkan zona kandidat dengan zona lereng polos yang berdekatan agar pembedaan pola makin jelas pada satu kawasan yang sama",
        "Periksa beberapa zona kandidat pada citra satelit basemap untuk menguji konsistensi pola petak dengan garis konseptual yang Anda gambar",
        "Susun peta final dengan legenda zona kandidat, atribusi OpenStreetMap ODbL dan DEMNAS, serta catatan keterbatasan pembacaan visual"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: keluaran ini hipotesis visual dari pola kontur dan petak terpetakan, bukan inventaris sawah terasering dan bukan penetapan kawasan resmi",
        "Dilarang mengutip angka luas, angka elevasi sel, peringkat kawasan, atau daftar kawasan warisan mana pun tanpa sitasi resmi yang dikutip apa adanya",
        "Zona yang tidak memperlihatkan pola berjenjang pada basemap tidak boleh disimpulkan tidak memiliki terasering sama sekali; kelengkapan basemap bergantung sumbernya dan kondisi ini wajib dicatat",
        "Setiap zona kandidat wajib dapat ditelusuri ke petunjuk visual yang mendasarinya sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi, DEMNAS wajib disertai atribusi BADAN INFORMASI GEOSPASIAL pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pembacaan lengkungan sejajar kontur sebagai petunjuk pola berjenjang",
        "Kekuatan pembedaan kandidat terasering fungsional dari pola lereng lain beserta alasannya",
        "Kejujuran keterbatasan metodologis dan pemisahan hipotesis visual dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

chal22 = {
    "id": "chal-barisan-transect",
    "title": "Tantangan 22: Profil Lintas Barisan Kualitatif",
    "context": "Satu jalur lintas pulau pilihan Anda yang membentang dari pesisir barat menuju pesisir timur dan melintasi tulang punggung pegunungan, dengan basemap topografi yang konturnya terbaca jelas di sepanjang jalur.",
    "problem": "Barisan pegunungan di bagian barat pulau terbesar barat bekerja sebagai pemisah air dan pemisah wajah pesisir: satu sisi sempit dan terjal, sisi lain lebih lebar dan landai sebagaimana diuraikan entri atlas barisan pada atlas ini. Tantangan ini meminta Anda membaca perbedaan itu secara kualitatif dengan menyusun profil lintas konseptual: tarik satu garis jalur dari pesisir barat ke pesisir timur pada basemap OpenStreetMap (openstreetmap.org) dan basemap topografinya, bagi jalur itu menjadi segmen berdasarkan karakter kontur seperti rapat terjal, berangsur, dan renggang landai, tandai bagian yang konturnya menandai puncak vulkanik sebagai titik perhatian, lalu tandai perkiraan pembagian aliran air di sepanjang punggung barisan sebagai hipotesis ruang. Kemiringan dibaca kualitatif dari pola kontur dan DEMNAS pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL, tanpa mengutip angka ketinggian mana pun. Profil akhir harus memisahkan pembacaan visual dari penetapan resmi dan setiap segmen wajib dapat ditelusuri ke kontur yang mendasarinya.",
    "objectives": [
        "Menarik satu garis jalur lintas pulau dari pesisir barat ke pesisir timur yang melintasi tulang punggung pegunungan",
        "Membagi jalur menjadi segmen berdasarkan karakter kontur seperti rapat terjal, berangsur, dan renggang landai tanpa mengutip angka",
        "Menandai bagian jalur yang konturnya menandai puncak vulkanik sebagai titik perhatian sebagaimana keluarga barisan vulkanik",
        "Menandai perkiraan pembagian aliran air di punggung barisan sebagai hipotesis ruang yang menunggu verifikasi",
        "Menyusun profil lintas kualitatif dengan legenda segmen, atribusi lengkap, dan catatan keterbatasan pembacaan visual"
    ],
    "datasets": ["big-demnas", "osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Gambar garis jalur pada wilayah yang konturnya terbaca jelas di basemap topografi, lalu potong menjadi segmen dengan ambang kualitatif yang Anda nyatakan sendiri",
        "Beri kode visual berbeda untuk segmen rapat terjal, berangsur, dan renggang landai beserta alasannya pada legenda",
        "Baca DEMNAS secara kualitatif pada portal resminya untuk menguji apakah karakter segmen konsisten dengan pola kontur tanpa mengutip nilai angka",
        "Tandai perkiraan garis pembagian aliran air pada punggung barisan sebagai garis hipotesis dengan gaya pembeda dan catatan statusnya",
        "Bandingkan lebar dataran di kedua sisi barisan pada jalur pilihan Anda dengan pembacaan umum entri atlas barisan untuk menguji konsistensi",
        "Susun peta profil final dengan legenda, atribusi OpenStreetMap ODbL dan DEMNAS, serta paragraf keterbatasan yang memisahkan hipotesis dari penetapan resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: profil ini pembacaan visual kualitatif, bukan penentuan rute resmi, bukan pemetaan kebahayaan, dan bukan penetapan garis pembagian air yang sah",
        "Dilarang mengutip angka ketinggian puncak, koordinat elevasi, atau status kawasan mana pun tanpa sitasi basisdata resmi yang dikutip apa adanya",
        "Segmen yang konturnya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Setiap segmen dan garis hipotesis wajib dapat ditelusuri ke kontur yang mendasarinya sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi, DEMNAS wajib disertai atribusi BADAN INFORMASI GEOSPASIAL pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pembagian segmen berdasarkan karakter kontur beserta alasannya",
        "Kekuatan penandaan puncak vulkanik dan hipotesis pembagian aliran air pada punggung barisan",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan visual dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

for new in (chal21, chal22):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    walk_no_dash(new, new['id'])
    for t in new['datasets']:
        assert t in ds_tokens, f"token dataset tidak dikenal: {t}"

arr.append(chal21)
arr.append(chal22)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 22
print("OK: challenges 20 -> 22; id baru:", after[-2]['id'], ",", after[-1]['id'])
