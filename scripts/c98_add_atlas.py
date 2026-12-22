#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-98: tambah 2 atlas kualitatif tema bebas lanskap Indonesia (atlas-delta-muara, atlas-danau-cekungan).
Schema mirror entri terakhir atlas.json; id unik; append-only byte-identik;
tanpa em dash/en dash; konseptual tanpa angka data, tanpa daftar resmi dihafal;
hanya basemap dan URL yang sudah terverifikasi (openstreetmap.org, opentopomap.org)."""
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
assert 'atlas-delta-muara' not in existing_ids and 'atlas-danau-cekungan' not in existing_ids
for tema, kata in (('delta', 'delta'), ('danau', 'danau')):
    pass  # tema diperiksa lewat judul di bawah
for a in arr:
    assert 'Delta' not in a['title'], f"tema delta sudah ada: {a['id']}"
    assert not a['id'].startswith('atlas-danau'), f"tema danau sudah ada: {a['id']}"

atlas_delta = {
    "id": "atlas-delta-muara",
    "title": "Dataran Delta Muara dan Kerja Sedimen Sungai",
    "subtitle": "Konseptual kualitatif: dataran muara hasil pengendapan sedimen sungai dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka luas delta, tanpa daftar delta resmi, dan tanpa klaim laju pertumbuhan daratan",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [110.5, -6.2],
        "zoom": 4.6,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep dataran delta muara dan kerja sedimen sungai sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka luas delta, laju pertumbuhan daratan, maupun daftar delta yang diakui resmi karena penetapan batas delta dan pengukuran sedimentasi merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang jaringan sungai nasional lihat atlas-rivers-das, kerangka daerah aliran sungai besar lihat atlas-das-major, risiko banjir pesisir dan rob lihat atlas-coastal-flood, dan mozaik lanskap pangan hilir lihat atlas-pangan-lokal pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Bentuk delta pada basemap: aliran sungai yang bercabang cabang dan melebar saat mendekati laut terbaca sebagai pola jaringan hilir pada dataran muara yang landai (konseptual)",
        "Tanah warisan sedimen: dataran muara rendah merupakan hasil pengendapan sedimen yang dibawa sungai dari hulu sehingga tanahnya dalam dan lembut dibanding pinggirannya (konseptual)",
        "Delta sebagai lanskap kerja: petak pertanian, permukiman padat, dan simpul jalan mengikuti dataran rendah dekat muara sehingga hilir DAS menjadi ruang paling sibuk (rujukan silang)",
        "Dua wajah risiko pesisir: daratan delta yang rendah dekat laut menghadapi banjir pesisir dan rob sebagaimana dibingkai entri banjir pesisir utara Jawa pada atlas ini (rujukan kualitatif)",
        "Batasan pembacaan: batas delta tidak digambar resmi pada basemap sehingga entri ini membingkai delta sebagai cara membaca dataran muara dan pertanyaannya, bukan poligon penetapan kawasan (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); batas delta tidak digambar sebagai poligon resmi sehingga entri ini membingkai dataran muara sebagai lapisan pembacaan bentang alam, bukan peta penetapan kawasan",
    "scientificExplanation": "Delta adalah dataran yang dibangun sungai di tempat temuannya dengan laut: sepanjang perjalanan dari hulu, sungai memuat sedimen hasil pelapukan tanah dan erosi lereng, lalu saat arus melambat di muara, muatan itu mengendap lapis demi lapis sehingga daratan landai melebar ke arah laut. Dataran inilah yang pada basemap terbaca sebagai jaringan aliran bercabang di atas tanah rendah, dan kesinilah kerangka jaringan sungai nasional sebagaimana dibingkai entri atlas-rivers-das bermuara: seluruh air DAS besar sebagaimana kerangka entri atlas-das-major berakhir di hilir yang menampung sedimen hulunya. Kesuburan tanah sedimentasi menjadikan delta ruang pertanian dan permukiman yang sibuk sebagaimana mozaik lanskap pangan diuraikan entri atlas-pangan-lokal, namun ketinggiannya yang rendah dekat muka laut membuat delta sekaligus menghadapi risiko banjir pesisir dan rob sebagaimana dibingkai entri atlas-coastal-flood, sehingga kepadatan dan kerentanan tumbuh berdampingan di ruang yang sama. Pembacaan kualitatif ini berhenti sebelum angka: batas delta, luasnya, dan laju pertumbuhan daratannya berubah melalui pengukuran berkala lembaga berwenang, sehingga entri ini menyiapkan cara membaca kerja sedimen dan pertanyaannya, bukan tabel pengukurannya.",
    "geographicInterpretation": "Telusuri basemap pada satu muara sungai besar yang bertemu laut dangkal di pesisir utara pulau Jawa, amati percabangan aliran dan melebarnya dataran saat mendekati laut, bandingkan dengan muara sungai pegunungan yang lerengnya menjunam langsung ke laut, lalu rumuskan pertanyaan bagaimana masyarakat memanfaatkan tanah sedimentasi sekaligus menghadapi risiko banjir pesisirnya.",
    "analyticalQuestions": [
        "Mengapa dataran muara di hilir sungai besar cenderung landai dan rendah, dan apa kaitannya dengan pengendapan sedimen yang dibawa dari hulu?",
        "Bagaimana delta menjadi pusat pertanian dan permukiman sekaligus ruang yang paling terpapar banjir pesisir dan rob?",
        "Mengapa batas delta, luasnya, dan laju pertumbuhan daratannya tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

atlas_danau = {
    "id": "atlas-danau-cekungan",
    "title": "Danau Besar dan Cekungan Air Indonesia",
    "subtitle": "Konseptual kualitatif: danau sebagai permukaan air pada cekungan dibaca di atas basemap topografi sebagai lapisan pemikiran awal, tanpa angka kedalaman, tanpa daftar danau resmi, dan tanpa klaim volume air",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [120.5, -3.2],
        "zoom": 4.6,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep danau besar dan cekungan air sebagai peta kualitatif; basemap OpenTopoMap dengan data SRTM (opentopomap.org) memperlihatkan kontur yang mengelilingi permukaan air sehingga cekungan dapat dikenali sebagai bentang tanah yang lebih rendah dari lingkungannya; entri ini tidak mencantumkan angka kedalaman, luas permukaan, maupun daftar danau yang diakui resmi karena pengukuran hidrografi dan penetapan batas waduk merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang asal cekungan pada kerangka lempeng lihat atlas-plate-tectonics, cekungan pada tubuh gunung api lihat atlas-volcanoes, hubungan permukaan air dengan air bawah tanah lihat atlas-groundwater-aquifer, dan kedudukan danau dalam jaringan sungai lihat atlas-das-major pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap per tanggal akses; DEMNAS diperbarui oleh lembaga sumbernya",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Permukaan air pada cekungan: danau terbaca sebagai bentang air yang dikelilingi kontur naik ke segala arah pada basemap topografi, menandai tanah yang lebih rendah dari lingkungannya (konseptual)",
        "Dua asal cekungan: cekungan yang terbentuk dari gerakan dan penekukan kerak serta cekungan yang tersisa pada tubuh gunung api menghasilkan danau dengan wajah lanskap berbeda (rujukan silang)",
        "Danau sebagai bagian jaringan sungai: danau menerima aliran dari lingkungannya dan mengeluarkannya lewat sungai sehingga menjadi air dataran tinggi dalam kerangka DAS (rujukan kualitatif)",
        "Kaitan dengan air bawah tanah: permukaan danau berhubungan dengan akuifer di bawahnya sehingga perubahan pada satu sisi dapat terbaca pada sisi lainnya (rujukan silang)",
        "Batasan pembacaan: kedalaman, luas permukaan, dan batas danau berubah melalui pengukuran resmi sehingga entri ini tidak mencantumkan angkanya dan membingkai danau sebagai cara membaca cekungan (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); batas danau tidak digambar sebagai poligon resmi sehingga entri ini membingkai cekungan air sebagai lapisan pembacaan bentang alam, bukan inventaris danau",
    "scientificExplanation": "Danau lahir ketika permukaan tanah pada suatu cekungan berada di bawah ketinggian air yang mengisinya: hujan dan aliran dari lingkungannya berkumpul di titik terendah dan membentuk bentang air yang pada basemap topografi terbaca dikelilingi kontur yang naik ke segala arah. Asal cekungan menentukan wajah danau: kerak yang tertekuk dan menjorok sebagaimana kerangka pertemuan lempeng diuraikan entri atlas-plate-tectonics dapat menghasilkan cekungan memanjang yang dalam dengan tepian terjal, sedangkan tubuh gunung api yang runtuh atau tersisa kalderanya sebagaimana keluarga vulkanik diuraikan entri atlas-volcanoes menghasilkan cekungan bulat yang dikelilingi dinding bekas gunungnya. Danau tidak pernah berdiri sendiri: ia menerima aliran dari DAS lingkungannya dan mengeluarkannya lewat sungai sehingga kedudukannya dalam kerangka entri atlas-das-major membuat danau menjadi penampung dan penyeimbang aliran, sementara hubungannya dengan air bawah tanah sebagaimana diuraikan entri atlas-groundwater-aquifer membuat permukaannya turut mengikuti cadangan air di bawah tanah. Pembacaan kualitatif ini berhenti sebelum angka: kedalaman, luas permukaan, dan batas danau berubah melalui pengukuran hidrografi lembaga berwenang, sehingga entri ini menyiapkan cara membaca cekungan air dan pertanyaannya, bukan daftar pengukurannya.",
    "geographicInterpretation": "Telusuri basemap topografi pada satu cekungan air pilihan dan amati kontur yang mengelilingi permukaan airnya, bandingkan cekungan pada kawasan vulkanik yang dindingnya membulat dengan cekungan memanjang di lembah lembah besar, hubungkan aliran masuk dan keluar danau dengan jaringan sungainya, lalu rumuskan pertanyaan bagaimana permukaan danau bergerak mengikuti musim dan cadangan air bawah tanah.",
    "analyticalQuestions": [
        "Mengapa danau dapat dibaca sebagai permukaan air pada cekungan, dan petunjuk kontur apa yang menandainya pada basemap topografi?",
        "Bagaimana asal cekungan yang berbeda, yaitu penekukan kerak dan sisa tubuh gunung api, menghasilkan danau dengan wajah lanskap yang berbeda?",
        "Mengapa kedalaman, luas permukaan, dan batas danau tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

for new in (atlas_delta, atlas_danau):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    assert new['bbox'] == [94.5, -11.2, 141.2, 6.3]
    walk_no_dash(new, new['id'])

refs_delta = ['atlas-rivers-das', 'atlas-das-major', 'atlas-coastal-flood', 'atlas-pangan-lokal']
refs_danau = ['atlas-plate-tectonics', 'atlas-volcanoes', 'atlas-groundwater-aquifer', 'atlas-das-major']
src_delta = atlas_delta['source'] + ' ' + atlas_delta['scientificExplanation']
src_danau = atlas_danau['source'] + ' ' + atlas_danau['scientificExplanation']
for r in refs_delta:
    assert r in src_delta, f"rujukan {r} tidak ada di teks entri delta"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_danau:
    assert r in src_danau, f"rujukan {r} tidak ada di teks entri danau"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(atlas_delta)
arr.append(atlas_danau)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 49
print("OK: atlas 47 -> 49; id baru:", after[-2]['id'], ",", after[-1]['id'])
