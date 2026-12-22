#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-93: tambah 2 atlas kualitatif (atlas-terasering-sawah, atlas-bukit-barisan).
Schema mirror entri terakhir atlas.json; id unik; append-only byte-identik;
tanpa em dash/en dash; tanpa angka, tanpa daftar resmi dihafal;
hanya URL yang curl 200 (opentopomap.org, tanahair.indonesia.go.id/demnas)."""
import json, copy

PATH = 'content/curated/atlas.json'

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
MAP_KEYS = list(model['mapStyle'].keys())
print("MODEL:", model['id'], "| n keys:", len(MODEL_KEYS), "| mapStyle keys:", MAP_KEYS)
before_dump = json.dumps(arr, ensure_ascii=False)

existing_ids = {a['id'] for a in arr}

def bbox_indonesia():
    return [94.5, -11.2, 141.2, 6.3]

atlas_terasering = {
    "id": "atlas-terasering-sawah",
    "title": "Sawah Terasering dan Mosaik Lereng",
    "subtitle": "Konseptual kualitatif: pola petak berjenjang pada lereng dibaca di atas basemap topografi sebagai lapisan pemikiran awal, tanpa angka luas, tanpa daftar kawasan resmi, dan tanpa klaim produktivitas",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [110.3, -7.3],
        "zoom": 4.7,
        "overlay": "none"
    },
    "bbox": bbox_indonesia(),
    "source": "Konsep sawah terasering dan mosaik lereng sebagai peta kualitatif; basemap OpenTopoMap dengan data SRTM (opentopomap.org) memperlihatkan kontur dan relief sehingga pola petak berjenjang dapat dikenali sebagai garis mengikuti kelengkungan lereng; entri ini tidak mencantumkan angka luas, peringkat kawasan, maupun daftar warisan resmi karena penetapan status kawasan merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang keluarga lanskap lereng lihat atlas-lereng-longsor, kesuburan tanah vulkanik lihat atlas-volcanic-soil, tata air irigasi komunal lihat atlas-irigasi-tata-air, dan keberagaman lanskap pangan lihat atlas-pangan-lokal pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap per tanggal akses; DEMNAS diperbarui oleh lembaga sumbernya",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Pola garis berjenjang mengikuti kelengkungan lereng: petak sawah yang membentuk lengkung sejajar kontur terbaca sebagai penanda terasering pada basemap topografi (konseptual)",
        "Mosaik lereng: kombinasi petak kecil berjenjang di hulu, petak lebih lebar di kaki lereng, dan pola irigasi yang menyertai aliran dari atas ke bawah (konseptual)",
        "Dua wajah terasering: terasering fungsional untuk menahan aliran air pada sawah aktif dan terasering warisan yang bentuknya tertua bersama lanskap dibaca tanpa klaim status resmi (konseptual)",
        "Pemeliharaan sebagai bagian bentang alam: bibir teras, saluran pembawa air, dan jalur antarpetak adalah bagian lanskap yang membutuhkan perawatan bersama sebagaimana tata air komunal (rujukan kualitatif)",
        "Batasan pembacaan: garis berjenjang juga bisa berasal dari penutupan lahan lain sehingga konfirmasi lapangan atau citra lebih tajam dibutuhkan sebelum menyebutnya sawah (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); petak terasering tidak digambar sebagai poligon resmi sehingga entri ini membingkai pola berjenjang sebagai lapisan pembacaan awal, bukan inventaris kawasan",
    "scientificExplanation": "Sawah terasering adalah cara mengolah lereng menjadi petak berjenjang yang menahan air dan tanah: air dialirkan dari petak lebih tinggi ke petak di bawahnya, sehingga lereng yang seharusnya cepat membuang air berubah menjadi rangkaian petak yang menyimpan dan membagi air secara berjenjang. Pada basemap topografi pola ini terbaca karena bibir petak mengikuti garis kontur: lengkungan sejajar kontur yang rapat dan berulang pada lereng adalah jejak terasering, dan bentuknya paling jelas pada lereng vulkanik yang subur sebagaimana diuraikan entri atlas-volcanic-soil sebab tanah yang subur membalas kerja pembentukan petak dengan panen yang menopang keberlanjutan perawatannya. Terpering tidak berdiri sendiri: ia menuntut tata air yang dibagi adil lewat saluran dan giliran sebagaimana diuraikan entri atlas-irigasi-tata-air, serta pemahaman baca lereng sebagaimana dibingkai entri atlas-lereng-longsor agar perawatan petak tidak berubah menjadi pemotongan lereng yang berisiko. Dalam mosaik pangan sebagaimana konteks entri atlas-pangan-lokal, terasering adalah salah satu wajah lanskap pangan pada bagian atas sistem bertingkat dari dataran irigasi sampai kaki pegunungan. Pembacaan kualitatif ini berhenti sebelum status resmi: penetapan kawasan warisan pertanian, angka luas, dan peringkat produktivitas adalah hasil proses lembaga berwenang yang berubah melalui penilaian, sehingga entri ini menyiapkan cara melihat pola berjenjang dan pertanyaannya, bukan daftar kawasannya.",
    "geographicInterpretation": "Telusuri basemap topografi pada satu lereng vulkanik pilihan dan cari lengkungan sejajar kontur yang berulang, bandingkan dengan lereng yang polos tanpa petak, hubungkan pola itu dengan arah aliran air dari hulu ke kaki lereng, lalu rumuskan pertanyaan bagaimana masyarakat membagi air dan memelihara bibir teras agar lanskap itu tetap berfungsi.",
    "analyticalQuestions": [
        "Mengapa lengkungan sejajar kontur pada basemap topografi dapat menjadi petunjuk awal sawah terasering, dan kapan petunjuk visual itu perlu dikonfirmasi lebih lanjut?",
        "Bagaimana terasering, kesuburan tanah vulkanik, dan pembagian air secara adil saling menopang sebagai satu sistem lanskap?",
        "Mengapa entri ini tidak mencantumkan daftar kawasan terasering yang diakui resmi, dan proses siapa yang sah untuk penetapannya?"
    ]
}

atlas_barisan = {
    "id": "atlas-bukit-barisan",
    "title": "Tangga Bukit Barisan dan Pembacaan Pegunungan Lipat",
    "subtitle": "Konseptual kualitatif: tulang punggung pegunungan di barat pulau terbesar barat dibaca di atas basemap topografi dan DEM nasional sebagai lapisan pemikiran awal, tanpa angka ketinggian puncak dan tanpa daftar gunung dihafal",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [101.0, -1.5],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": bbox_indonesia(),
    "source": "Konsep tangga pegunungan lipat di bagian barat pulau terbesar barat Indonesia sebagai peta kualitatif; basemap OpenTopoMap dengan data SRTM (opentopomap.org) memperlihatkan kontur dan relief tulang punggung pegunungan; DEM nasional DEMNAS dirujuk pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL untuk kebutuhan pembacaan elevasi akademik; entri ini tidak mencantumkan daftar gunung dan angka ketinggian karena data elevasi titik wajib dirujuk pada basisdata resmi yang diperbarui lembaga berwenang; rujukan silang pembacaan topografi nasional lihat atlas-topography, barisan vulkanik aktif lihat atlas-volcanoes, kerangka lempeng pembentuk pegunungan lihat atlas-plate-tectonics, dan pembacaan lereng serta risikonya lihat atlas-lereng-longsor pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap per tanggal akses; DEMNAS diperbarui oleh lembaga sumbernya",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Tulang punggung di barat pulau: barisan pegunungan memanjang dari ujung utara sampai ujung selatan terbaca sebagai pita kontur rapat pada basemap topografi (konseptual)",
        "Tangga lanskap dari dua arah: pantai timur yang landai membentang luas di satu sisi dan pesisir barat yang sempit serta terjal di sisi lain (konseptual)",
        "Mata rantai vulkanik: sejumlah puncak pada barisan merupakan gunung api sehingga barisan ini sekaligus koridor kegiatan vulkanik (rujukan silang entri vulkanik)",
        "Pemisah aliran: barisan menjadi batas air yang memisahkan aliran sungai menuju dua pesisir sebagaimana kerangka daerah aliran sungai (rujukan kualitatif)",
        "Batasan pembacaan: barisan ini adalah kesatuan bentang alam yang pembacaannya kualitatif, sementara angka ketinggian dan status kawasan wajib dirujuk basisdata resmi lembaga geospasial (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); batas barisan tidak digambar sebagai garis resmi sehingga entri ini membingkai pegunungan sebagai lapisan pembacaan bentang alam, bukan poligon penetapan kawasan",
    "scientificExplanation": "Bagian barat pulau terbesar barat Indonesia dibingkai tulang punggung pegunungan yang memanjang hampir menyeluruh dari utara ke selatan, dan bentuknya terbaca pada basemap topografi sebagai pita kontur rapat yang diapit dua pesisir berbeda wajah: pesisir barat yang sempit dengan lereng yang cepat menjunam ke laut, dan pesisir timur dengan dataran yang lebih lebar menuju laut dangkal. Pembentukan barisan ini selaras dengan kerangka pertemuan lempeng sebagaimana diuraikan entri atlas-plate-tectonics: kerak yang tertekuk dan terangkat membangun rangkaian pegunungan lipat, sementara jalur vulkanik di sepanjang barisan menghadirkan puncak gunung api sebagaimana keluarga barisan vulkanik diuraikan entri atlas-volcanoes. Barisan ini bekerja sebagai pemisah air: curah hujan yang jatuh di punggungnya terbagi ke daerah aliran sungai yang berujung di dua pesisir sebagaimana kerangka entri atlas-das-major, sehingga pola permukiman dan lahan di kedua sisi berkembang dengan irama berbeda. Perbedaan kemiringan di kedua sisi juga berarti pembacaan lereng sebagaimana dibingkai entri atlas-lereng-longsor perlu dibedakan antara sisi yang landai dan sisi yang terjal. Pembacaan kualitatif ini berhenti sebelum angka: ketinggian puncak, koordinat titik, dan status kawasan lindung wajib dirujuk pada basisdata resmi lembaga geospasial yang diperbarui berkala, sehingga entri ini menyiapkan cara membaca tangga bentang alam dan pertanyaannya, bukan tabel elevasi.",
    "geographicInterpretation": "Telusuri basemap topografi dari ujung utara sampai ujung selatan barisan pada satu pulau pilihan, bandingkan lebar dataran di kedua sisi barisan, tandai bagian yang konturnya menandai puncak vulkanik, lalu hubungkan pembagian aliran air dengan perbedaan pola permukiman di pesisir barat dan timur sebelum menyimpulkan peran barisan bagi lanskap pulau.",
    "analyticalQuestions": [
        "Mengapa pesisir barat dan timur di kedua sisi barisan menunjukkan wajah dataran yang berbeda, dan apa kaitannya dengan bentuk tulang punggung pegunungan?",
        "Bagaimana barisan berperan sebagai pemisah aliran air, dan akibat apa yang muncul pada pola sungai serta permukiman di kedua sisi?",
        "Mengapa angka ketinggian dan status kawasan tidak boleh digambar bebas pada peta konseptual ini, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

for new in (atlas_terasering, atlas_barisan):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    walk_no_dash(new, new['id'])

refs_t = ['atlas-lereng-longsor', 'atlas-volcanic-soil', 'atlas-irigasi-tata-air', 'atlas-pangan-lokal']
refs_b = ['atlas-topography', 'atlas-volcanoes', 'atlas-plate-tectonics', 'atlas-lereng-longsor', 'atlas-das-major']
for r in refs_t:
    assert r in atlas_terasering['source'] + atlas_terasering['scientificExplanation'], f"rujukan {r} tidak ada di entri terasering"
for r in refs_b:
    assert r in atlas_barisan['source'] + atlas_barisan['scientificExplanation'], f"rujukan {r} tidak ada di entri barisan"
assert refs_t == [r for r in refs_t if r in existing_ids], "id rujukan terasering tidak semua ada"
assert all(r in existing_ids for r in refs_b), "id rujukan barisan tidak semua ada"

arr.append(atlas_terasering)
arr.append(atlas_barisan)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 47
print("OK: atlas 45 -> 47; id baru:", after[-2]['id'], ",", after[-1]['id'])
