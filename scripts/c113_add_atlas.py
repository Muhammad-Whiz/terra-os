#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-113: tambah 2 atlas kualitatif tema bebas lanskap Indonesia (atlas-pesisir-berbatu, atlas-sungai-kota).
Schema mirror entri terakhir atlas.json; id unik; append-only byte-identik;
tanpa em dash/en dash; konseptual tanpa angka data, tanpa daftar resmi dihafal;
tanpa URL baru: hanya atribusi basemap OpenStreetMap yang sudah menjadi rujukan baku entri osm."""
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
assert 'atlas-pesisir-berbatu' not in existing_ids and 'atlas-sungai-kota' not in existing_ids
for a in arr:
    assert 'Berbatu' not in a['title'] and 'Tebing Laut' not in a['title'], f"tema pesisir berbatu sudah ada: {a['id']}"
    assert 'Sungai Kota' not in a['title'] and 'Drainase' not in a['title'], f"tema sungai kota sudah ada: {a['id']}"

atlas_berbatu = {
    "id": "atlas-pesisir-berbatu",
    "title": "Pesisir Berbatu dan Tebing Laut",
    "subtitle": "Konseptual kualitatif: pesisir yang menghadap langsung gelombang laut lepas dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka tinggi tebing, tanpa daftar kawasan resmi, dan tanpa klaim klasifikasi bentang pantai",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [110.5, -8.2],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep pesisir berbatu dan tebing laut sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka tinggi tebing, jenis batuan, maupun daftar kawasan resmi karena pembacaan geologi pantai merupakan hasil kajian lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang garis karang pesisir lihat atlas-terumbu-karang, pelindung mangrove lihat atlas-coastal-mangrove, risiko banjir pesisir lihat atlas-coastal-flood, dan pembanding teluk meneduhkan lihat atlas-teluk-pelabuhan pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Pantai yang menghadap gelombang: tepian berbatu yang menghadap laut lepas terbaca sebagai garis pantai yang tegas tanpa jalur pasir yang lebar (konseptual)",
        "Tebing dan bantaran batu: lereng laut yang tegak dan lempeng batu yang rata oleh gerusan gelombang sepanjang masa (rujukan kualitatif)",
        "Tenaga gelombang penuh: pantai berbatu menyambut gelombang laut lepas langsung sehingga bentuknya berbeda nyata dari teluk yang meneduhkan (rujukan silang)",
        "Kehidupan di celah batu: cebongan air dan celah batu pada tepian menjadi ruang kehidupan laut kecil yang menyertai garis pantai (konseptual)",
        "Batasan pembacaan: tinggi tebing, jenis batuan, dan batas kawasan wajib dirujuk peta geologi resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); tebing dan bantaran batu tidak digambar sebagai poligon resmi sehingga entri ini membingkai pesisir berbatu sebagai lapisan pembacaan pesisir awal, bukan peta geologi pantai",
    "scientificExplanation": "Pantai yang menghadap laut lepas menerima tenaga gelombang secara penuh: ombak yang berjalan jauh di atas laut lepas menghantam tepian tanpa penghalang, sehingga pantai yang dihadapinya membentuk wajah yang tegas berupa tebing yang tegak dan lempeng batu yang rata oleh gerusan sepanjang masa. Batuan yang keras menahan serangan gelombang lebih lama dan berdiri sebagai tebing, sementara bagian yang lebih lunak menyerah lebih dulu dan membuka lekukan kecil; puing yang jatuh digerus halus menjadi bantaran batu, dan celah di antara batuan menyimpan air saat pasang lalu mengeluarkannya saat surut sehingga cebongan menjadi tanda pemisah tenaga gelombang yang berubah sepanjang hari. Wajah pantai seperti ini berbeda nyata dari teluk yang meneduhkan sebagaimana diuraikan entri atlas-teluk-pelabuhan: bila teluk menyimpan air yang tenang untuk perahu, pantai berbatu justru memperlihatkan pertemuan paling langsung antara daratan dan gelombang, dan keduanya bersama garis karang pesisir sebagaimana diuraikan entri atlas-terumbu-karang serta pelindung mangrove sebagaimana diuraikan entri atlas-coastal-mangrove melengkapi ragam wajah pesisir Indonesia. Tenaga gelombang yang penuh juga berarti paparan yang besar ketika cuaca buruk, sehingga pantai terbuka semacam ini kerap menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas-coastal-flood. Pembacaan kualitatif ini berhenti sebelum pengukuran: tinggi tebing, jenis batuan, dan batas kawasan adalah hasil kajian geologi resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara melihat pesisir berbatu dan pertanyaannya, bukan penetapan bentangnya.",
    "geographicInterpretation": "Telusuri basemap pada satu pantai yang menghadap laut lepas pilihan, amati garis pantai yang tegas tanpa jalur pasir yang lebar, bandingkan wajah pantai terbuka ini dengan teluk yang meneduhkan pada kawasan yang sama, amati jejak cebongan dan celah batu dari pembacaan keterangan umum, lalu rumuskan pertanyaan bagaimana masyarakat pesisir berbatu hidup berdampingan dengan gelombang yang penuh tenaga.",
    "analyticalQuestions": [
        "Mengapa pantai yang menghadap laut lepas membentuk tebing dan bantaran batu, dan bagaimana perbedaan kekerasan batuan mengubah wajahnya?",
        "Bagaimana wajah pesisir berbatu berbeda dari teluk yang meneduhkan, dan apa makna perbedaan itu bagi perahu dan kehidupan pesisir?",
        "Mengapa tinggi tebing, jenis batuan, dan batas kawasan tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

atlas_sungaikota = {
    "id": "atlas-sungai-kota",
    "title": "Sungai Kota dan Jaringan Drainase",
    "subtitle": "Konseptual kualitatif: sungai yang melintasi kota beserta saluran drainasenya dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka debit, tanpa daftar kota resmi, dan tanpa klaim status kebersihan sungai",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [107.6, -6.2],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep sungai kota dan jaringan drainase sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka debit, lebar sungai, maupun daftar kota resmi karena pengukuran aliran dan penataan drainase merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang koridor urban lihat atlas-urban-java, jaringan sungai nasional lihat atlas-das-major, risiko banjir lihat atlas-coastal-flood, dan pinggiran kota lihat atlas-urban-fringe pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Sungai yang melintasi kota: aliran yang masuk dari tepi kota, berkelok di antara bangunan, dan keluar menuju laut (konseptual)",
        "Saluran drainase: garis air pendek yang menyambung jalan dan permukiman ke sungai sebagai jaringan penyalur air hujan (konseptual)",
        "Jalan mengikuti sungai: jalan yang berkelok mengikuti lembah dan jembatan sebagai simpul penyambung kedua tepinya (rujukan kualitatif)",
        "Dua arah risiko: air hujan yang tergenang di dalam kota dan muara yang dipengaruhi pasang laut sebagaimana dibingkai entri banjir pesisir (rujukan silang)",
        "Batasan pembacaan: debit, lebar sungai, dan status kebersihan wajib dirujuk pengukuran resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); sungai kota dan drainase tidak digambar sebagai poligon resmi sehingga entri ini membingkainya sebagai lapisan pembacaan kota awal, bukan peta tata air kota",
    "scientificExplanation": "Sungai yang melintasi kota adalah bagian hilir dari jaringan air yang jauh lebih luas: aliran yang lahir di perbukitan hulu mengalir turun mengikuti lembahnya sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major, lalu masuk ke tepi kota, berkelok di antara bangunan, dan bermuara ke laut. Di dalam kota, sungai bekerja dua arah: ia menerima air hujan yang ditampung jaringan drainase dari jalan dan permukiman, dan pada saat yang sama mulutnya dipengaruhi pasang laut sehingga ketika hujan deras bertemu pasang tinggi, air sulit keluar dan tergenang sebagaimana risiko banjir pesisir dibingkai entri atlas-coastal-flood. Bentuk kota mengikuti air: jalan berkelok mengikuti lembah sungai, jembatan tumbuh menjadi simpul penyambung kedua tepi, dan bangunan padat mengiringi tepian, sebagaimana koridor urban yang diuraikan entri atlas-urban-java; ketika kota tumbuh melebar, tepi kota yang baru berganti wajah sebagaimana pinggiran kota diuraikan entri atlas-urban-fringe dan jaringan airnya pun ikut berubah. Pembacaan kualitatif ini berhenti sebelum pengukuran: debit, lebar sungai, dan status kebersihan adalah hasil pengukuran dan penataan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca sungai kota dan pertanyaannya, bukan penilaian tata airnya.",
    "geographicInterpretation": "Telusuri basemap pada satu kota pilihan di koridor urban, ikuti aliran sungai dari tepi kota sampai muaranya, amati jembatan dan jalan yang mengikuti lembah, cari garis air pendek yang menyambung permukiman ke sungai, lalu rumuskan pertanyaan bagaimana kota hidup berdampingan dengan sungai yang menerima air hujan sekaligus dipengaruhi pasang laut.",
    "analyticalQuestions": [
        "Mengapa sungai kota merupakan bagian hilir dari jaringan air yang lebih luas, dan bagaimana alirannya berubah wajah saat masuk kota?",
        "Bagaimana air hujan dari jaringan drainase dan pasang laut di muara bertemu di sungai kota, dan risiko apa yang menyertainya?",
        "Mengapa debit, lebar sungai, dan status kebersihan tidak boleh digambar bebas pada basemap, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

for new in (atlas_berbatu, atlas_sungaikota):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    assert new['bbox'] == [94.5, -11.2, 141.2, 6.3]
    walk_no_dash(new, new['id'])

refs_berbatu = ['atlas-terumbu-karang', 'atlas-coastal-mangrove', 'atlas-coastal-flood', 'atlas-teluk-pelabuhan']
refs_sungaikota = ['atlas-urban-java', 'atlas-das-major', 'atlas-coastal-flood', 'atlas-urban-fringe']
src_berbatu = atlas_berbatu['source'] + ' ' + atlas_berbatu['scientificExplanation']
src_sungaikota = atlas_sungaikota['source'] + ' ' + atlas_sungaikota['scientificExplanation']
for r in refs_berbatu:
    assert r in src_berbatu, f"rujukan {r} tidak ada di teks entri berbatu"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_sungaikota:
    assert r in src_sungaikota, f"rujukan {r} tidak ada di teks entri sungai kota"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(atlas_berbatu)
arr.append(atlas_sungaikota)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 55
print("OK: atlas 53 -> 55; id baru:", after[-2]['id'], ",", after[-1]['id'])
