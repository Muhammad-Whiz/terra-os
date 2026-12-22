#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-114: tambah 2 tantangan kualitatif pendamping atlas C-113.
chal-tebing-gelombang (Tantangan 29) dan chal-sungai-kota-tata-air (Tantangan 30).
Schema mirror entri terakhir challenges.json; id unik; append-only byte-identik;
tanpa em dash/en dash; dataset token tervalidasi ada di datasets.json;
tanpa angka data, tanpa daftar resmi, tanpa URL baru."""
import json, copy

PATH = 'content/curated/challenges.json'
DATASETS_PATH = 'content/curated/datasets.json'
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

dataset_data = json.load(open(DATASETS_PATH, encoding='utf-8'))
dataset_key = list(dataset_data.keys())[0]
dataset_ids = {d['id'] for d in dataset_data[dataset_key]}
assert 'osm' in dataset_ids

atlas_data = json.load(open(ATLAS_PATH, encoding='utf-8'))
atlas_key = list(atlas_data.keys())[0]
atlas_ids = {a['id'] for a in atlas_data[atlas_key]}

existing_ids = {c['id'] for c in arr}
assert 'chal-tebing-gelombang' not in existing_ids and 'chal-sungai-kota-tata-air' not in existing_ids
for c in arr:
    assert 'Tantangan 29' not in c['title'] and 'Tantangan 30' not in c['title']
    assert 'Berbatu' not in c['title'] and 'Tebing' not in c['title'], f"tema sudah ada: {c['id']}"
    assert 'Sungai Kota' not in c['title'], f"tema sudah ada: {c['id']}"

chal_tebing = {
    "id": "chal-tebing-gelombang",
    "title": "Tantangan 29: Memisahkan Pantai Terbuka dari Teluk Teduh",
    "context": "Basemap OpenStreetMap pada satu kawasan pesisir pilihan yang memuat pantai yang menghadap laut lepas dan teluk yang meneduhkan di dalam satu pandangan pembacaan.",
    "problem": "Wajah pesisir Indonesia menyimpan dua bentang yang wajahnya berlawanan: pantai yang menghadap laut lepas menerima tenaga gelombang secara penuh sehingga membentuk tebing dan bantaran batu, sementara teluk yang dikelilingi daratan menyimpan air yang tenang untuk berlabuh sebagaimana diuraikan entri atlas pesisir berbatu dan tebing laut (atlas-pesisir-berbatu) serta entri atlas teluk terlindung dan pelabuhan kecil pesisir (atlas-teluk-pelabuhan) pada atlas ini. Tantangan ini meminta Anda memisahkan kedua wajah itu secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): pilih satu kawasan pesisir yang memuat keduanya, tandai segmen pantai yang terbuka langsung ke gelombang dan segmen teluk yang terlindung dengan dua kelompok tanda berbeda beserta alasannya, tandai jejak pembacaan seperti garis pantai yang tegas tanpa jalur pasir lebar dan lekukan teluk dengan mulut terbuka, lalu jelaskan bagaimana paparan gelombang yang besar ketika cuaca buruk menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas banjir pesisir (atlas-coastal-flood). Perbandingan dengan garis karang pesisir yang diuraikan entri atlas terumbu karang (atlas-terumbu-karang) dianjurkan agar wajah tepian yang beragam saling melengkapi. Tinggi tebing, jenis batuan, dan batas kawasan adalah hasil kajian geologi resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan wajah pesisir, bukan peta geologi pantai.",
    "objectives": [
        "Memilih satu kawasan pesisir yang memuat pantai terbuka dan teluk meneduhkan dalam satu pandangan pembacaan",
        "Memisahkan segmen pantai terbuka dari segmen teluk dengan dua kelompok tanda berbeda beserta alasannya",
        "Menandai jejak pembacaan seperti garis pantai tegas, lekukan teluk, dan mulut teluk tanpa klaim pengukuran",
        "Menjelaskan hubungan paparan gelombang dengan pembacaan risiko banjir pesisir secara kualitatif",
        "Menyusun peta pembacaan pesisir dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari kajian geologi resmi"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Pilih kawasan pesisir yang memuat kedua bentang dan tetapkan batas kawasan pembacaan Anda secara gamblang",
        "Beri dua kelompok tanda untuk pantai terbuka dan teluk terlindung lalu jelaskan dasar pembacaan pada legenda",
        "Tandai jejak pembacaan seperti garis pantai yang tegas, lekukan teluk, dan mulut teluk dengan label kualitatif",
        "Bandingkan wajah kedua bentang dan tuliskan perbedaan perannya bagi perahu dan kehidupan pesisir mengikuti pembacaan Anda",
        "Bandingkan hasil pembacaan Anda dengan keterangan entri atlas pesisir berbatu dan entri atlas teluk lalu catat bagian yang tidak konsisten sebagai pertanyaan terbuka",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan peta geologi resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas wajah pesisir, bukan peta geologi pantai, bukan penilaian keselamatan pelayaran, dan bukan pemetaan kawasan resmi",
        "Dilarang mengklaim tinggi tebing, jenis batuan, atau batas kawasan mana pun tanpa sitasi kajian resmi yang dikutip apa adanya",
        "Segmen yang wajahnya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pemisahan segmen pantai terbuka dari segmen teluk beserta alasannya",
        "Kekuatan penandaan jejak pembacaan dan perbandingan peran kedua bentang",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari kajian resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": [],
}

chal_sungaikota = {
    "id": "chal-sungai-kota-tata-air",
    "title": "Tantangan 30: Menelusuri Sungai Kota dari Tepi sampai Muara",
    "context": "Basemap OpenStreetMap pada satu kota pilihan dengan sungai yang melintasi kota, jembatan sebagai simpul, jalan yang mengikuti lembah, serta garis air pendek yang menyambung permukiman ke sungai.",
    "problem": "Sungai kota adalah bagian hilir dari jaringan air yang jauh lebih luas: aliran yang lahir di perbukitan hulu sebagaimana jaringan sungai nasional diuraikan entri atlas DAS utama dan jaringan sungai Indonesia (atlas-das-major) masuk ke tepi kota, berkelok di antara bangunan, dan bermuara ke laut yang dipengaruhi pasang sebagaimana diuraikan entri atlas sungai kota dan jaringan drainase (atlas-sungai-kota) pada atlas ini. Tantangan ini meminta Anda menelusuri satu sungai kota secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti aliran dari tepi kota sampai muaranya, tandai jembatan sebagai simpul penyambung dan jalan yang berkelok mengikuti lembah, tandai garis air pendek yang menyambung jalan dan permukiman ke sungai sebagai pembacaan jaringan drainase, lalu tunjukkan titik temu dua arah risiko yaitu air hujan yang tergenang di dalam kota dan pasang laut di muara sebagaimana risiko banjir dibingkai entri atlas banjir pesisir utara Jawa rob dan penurunan muka tanah (atlas-coastal-flood). Konteks koridor urban yang diuraikan entri atlas kepadatan urban koridor megapolitan Jawa (atlas-urban-java) dianjurkan sebagai pembanding tumbuhnya kota di sekitar air. Debit, lebar sungai, dan status kebersihan adalah hasil pengukuran resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan tata air kota, bukan penilaian resmi sungai.",
    "objectives": [
        "Menelusuri aliran sungai kota dari tepi kota sampai muaranya pada basemap",
        "Menandai jembatan dan jalan lembah sebagai jejak bentang yang mengikuti air beserta alasannya",
        "Menandai garis air pendek yang menyambung permukiman ke sungai sebagai pembacaan jaringan drainase",
        "Menunjukkan titik temu risiko genangan air hujan dan pasang laut di muara secara kualitatif",
        "Menyusun peta penelusuran dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari pengukuran resmi"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Pilih satu sungai kota pada basemap dan tetapkan batas penelusuran dari tepi kota sampai muara secara gamblang",
        "Ikuti aliran dan tandai kelokan utama beserta perubahan wajahnya saat masuk kawasan padat",
        "Tandai jembatan dan jalan lembah sebagai simpul penyambung dengan label kualitatif tanpa klaim pengukuran",
        "Tandai garis air pendek yang menyambung jalan dan permukiman ke sungai sebagai pembacaan drainase beserta batasannya",
        "Tunjukkan titik temu risiko air hujan dan pasang laut lalu jelaskan hubungannya dengan pembacaan banjir pesisir dan koridor urban",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan penilaian resmi sungai"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas sungai kota, bukan peta tata air resmi, bukan penilaian kebersihan sungai, dan bukan pemetaan risiko yang sah",
        "Dilarang mengklaim debit, lebar sungai, atau status kebersihan mana pun tanpa sitasi pengukuran resmi yang dikutip apa adanya",
        "Bagian aliran yang samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan penelusuran aliran dari tepi kota sampai muara beserta jejak bentangnya",
        "Kekuatan pembacaan jaringan drainase dan titik temu risiko genangan pasang",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari pengukuran resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": [],
}

for new in (chal_tebing, chal_sungaikota):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}: {list(new.keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    for ds in new['datasets']:
        assert ds in dataset_ids, f"dataset token tidak ada: {ds}"
    assert any('ODbL' in r for r in new['rules']), f"aturan atribusi ODbL wajib ada di {new['id']}"
    assert new['deadline'] is None and new['featuredSubmissions'] == []
    walk_no_dash(new, new['id'])

refs_tebing = ['atlas-pesisir-berbatu', 'atlas-teluk-pelabuhan', 'atlas-coastal-flood', 'atlas-terumbu-karang']
refs_sungaikota = ['atlas-sungai-kota', 'atlas-das-major', 'atlas-coastal-flood', 'atlas-urban-java']
for r in refs_tebing:
    assert r in chal_tebing['problem'], f"rujukan {r} tidak ada di teks tantangan tebing"
    assert r in atlas_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_sungaikota:
    assert r in chal_sungaikota['problem'], f"rujukan {r} tidak ada di teks tantangan sungai kota"
    assert r in atlas_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(chal_tebing)
arr.append(chal_sungaikota)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 30
print("OK: challenges 28 -> 30; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Judul:", after[-2]['title'], "|", after[-1]['title'])
