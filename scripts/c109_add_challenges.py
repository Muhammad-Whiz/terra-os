#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-109: tambah 2 tantangan kualitatif pendamping atlas C-108.
chal-teluk-teduh (Tantangan 27) dan chal-sabana-musim (Tantangan 28).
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
assert 'osm' in dataset_ids and 'sentinel2' in dataset_ids

atlas_data = json.load(open(ATLAS_PATH, encoding='utf-8'))
atlas_key = list(atlas_data.keys())[0]
atlas_ids = {a['id'] for a in atlas_data[atlas_key]}

existing_ids = {c['id'] for c in arr}
assert 'chal-teluk-teduh' not in existing_ids and 'chal-sabana-musim' not in existing_ids
for c in arr:
    assert 'Tantangan 27' not in c['title'] and 'Tantangan 28' not in c['title']
    assert 'Teluk' not in c['title'] and 'Sabana' not in c['title'], f"tema sudah ada: {c['id']}"

chal_teluk = {
    "id": "chal-teluk-teduh",
    "title": "Tantangan 27: Membaca Teluk Teduh dan Sandaran Perahu",
    "context": "Basemap OpenStreetMap pada satu kawasan pesisir pilihan, dengan lekuk pantai yang dikelilingi daratan dan terbuka pada mulutnya, garis dermaga kecil yang menjorok ke laut, serta permukiman yang mengiringi tepi teluk.",
    "problem": "Teluk yang meneduhkan adalah perairan yang dikelilingi daratan dan terbuka hanya pada mulutnya sehingga air di dalamnya lebih tenang daripada laut lepas, menjadi tempat perahu kecil berlabuh, dermaga kecil bersandar, permukiman pesisir bertumpu, dan hasil laut berpindah tangan menuju kebutuhan pangan lokal sebagaimana diuraikan entri atlas pangan lokal (atlas-pangan-lokal) dan entri atlas teluk terlindung dan pelabuhan kecil pesisir (atlas-teluk-pelabuhan) pada atlas ini. Tantangan ini meminta Anda membaca satu teluk pilihan secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): tandai lekuk teluk dan mulutnya sebagai pengingat rupa teluk, tandai tepi yang terlindung dan tepi yang terbuka langsung ke gelombang, tandai dermaga kecil dan permukiman tepi teluk sebagai jejak kegiatan pesisir, lalu hubungkan pembacaan Anda dengan arah angin musim sebagaimana diuraikan entri atlas musim angin pelayaran (atlas-angin-pelayaran) untuk menjelaskan mengapa sandaran perahu bisa berganti mengikuti musim. Perbandingan dengan selat pelayaran strategis yang diuraikan entri atlas selat strategis (atlas-strategic-strait) dianjurkan agar teluk kecil tidak tertukar dengan jalur kapal besar. Klasifikasi pelabuhan, kapasitas, dan status operasinya adalah penetapan resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan bentang berteduh, bukan inventaris infrastruktur pelabuhan.",
    "objectives": [
        "Menandai lekuk teluk dan mulut teluk pada basemap sebagai pengingat rupa teluk yang meneduhkan",
        "Memisahkan tepi teluk yang terlindung dengan tepi yang terbuka langsung ke gelombang",
        "Menandai dermaga kecil dan permukiman tepi teluk sebagai jejak kegiatan pesisir beserta alasannya",
        "Menjelaskan hubungan arah angin musim dengan pergantian teluk yang meneduhkan sepanjang tahun",
        "Menyusun peta pembacaan teluk dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan resmi"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Pilih satu teluk pada basemap dan gambar garis pembuka mulut teluknya sebagai batas kawasan pembacaan",
        "Beri tanda berbeda untuk tepi terlindung dan tepi terbuka lalu jelaskan dasar pembacaan pada legenda",
        "Tandai penanda dermaga kecil dan permukiman tepi teluk pada basemap dengan label kualitatif tanpa klaim status",
        "Buat panah arah angin musim sederhana dan tunjukkan teluk mana yang meneduhkan pada tiap musim mengikuti pembacaan Anda",
        "Bandingkan teluk pilihan Anda dengan keterangan entri atlas teluk dan entri atlas selat strategis lalu catat perbedaan peran keduanya",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan penetapan pelabuhan resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas bentang teluk, bukan pemetaan infrastruktur, bukan klasifikasi pelabuhan, dan bukan penilaian keselamatan pelayaran",
        "Dilarang mengklaim kapasitas pelabuhan, status operasi, atau klasifikasi pelabuhan mana pun tanpa sitasi dokumen resmi yang dikutip apa adanya",
        "Tepi yang wajahnya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan penandaan lekuk teluk, mulut teluk, dan pemisahan tepi terlindung dari tepi terbuka",
        "Kekuatan penandaan dermaga kecil dan permukiman tepi teluk beserta alasan kualitatifnya",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": [],
}

chal_sabana = {
    "id": "chal-sabana-musim",
    "title": "Tantangan 28: Mengikuti Irama Musim pada Padang Kering",
    "context": "Kawasan timur Nusantara pada basemap OpenStreetMap dan citra Sentinel kualitatif, dengan bentang terbuka berumput dan pepohonan jarang, jejak aliran yang menyusut, serta pergantian musim hujan dan kemarau yang tegas.",
    "problem": "Padang kering kawasan timur Nusantara adalah bentang terbuka yang wajahnya berganti mengikuti musim: hijau pada musim hujan, menguning ketika kemarau berpanjangan, dengan aliran air yang hidup lalu menyusut sebagaimana diuraikan entri atlas bentang padang kering kawasan timur (atlas-sabana-timur) pada atlas ini. Tantangan ini meminta Anda menelusuri irama musim itu secara kualitatif: pilih satu bentang terbuka pilihan, tandai perairan dan jejak aliran yang terbaca pada basemap sebagai hipotesis sungai musiman, baca citra Sentinel kualitatif untuk menangkap perbedaan wajah lanskap pada musim yang berbeda tanpa mengukur angka apa pun, tandai area padang terbuka dan pepohonan jarang sebagai pembacaan berlapis, lalu tuliskan narasi bagaimana masyarakat menata tanam, merumput ternak, dan menjaga pangan lokal mengikuti irama musim sebagaimana dibingkai entri atlas pangan lokal (atlas-pangan-lokal). Klasifikasi tutupan lahan adalah hasil pemetaan resmi lembaga berwenang sehingga dilarang ditetapkan sendiri: pembacaan citra Anda wajib tampil sebagai perbandingan kualitatif antar musim yang dianjurkan dibandingkan dengan kerangka pemetaan tutupan lahan sebagaimana diuraikan entri atlas penutupan lahan (atlas-landcover-worldcover), dan kerawanan kemarau panjang terhadap pertanian cukup dibaca lewat entri atlas kerawanan kekeringan (atlas-drought-agriculture) tanpa menetapkan klaim baru.",
    "objectives": [
        "Menandai bentang terbuka dan pepohonan jarang pada satu bentang pilihan sebagai pembacaan berlapis",
        "Menandai jejak aliran dan perairan sebagai hipotesis sungai musiman beserta alasannya",
        "Membaca perbandingan kualitatif wajah lanskap antar musim dari citra Sentinel tanpa mengukur angka",
        "Menuliskan narasi penataan tanam, ternak, dan pangan lokal yang mengikuti irama musim",
        "Menyusun peta pembacaan musiman dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari klasifikasi resmi"
    ],
    "datasets": [
        "osm",
        "sentinel2"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Pilih satu bentang terbuka pada basemap dan tetapkan batas kawasan pembacaan Anda secara gamblang",
        "Tandai perairan dan jejak aliran sebagai hipotesis sungai musiman dengan label kualitatif",
        "Baca citra Sentinel pada dua wajah musim secara kualitatif dan catat perbedaan warna bentang tanpa mengukur nilai apa pun",
        "Pisahkan pembacaan padang terbuka dari pepohonan jarang pada dua lapisan berbeda beserta alasannya",
        "Bandingkan pembacaan Anda dengan kerangka entri atlas penutupan lahan dan catat bagian yang tidak dapat dipastikan sebagai pertanyaan terbuka",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, dan atribusi citra Sentinel, serta paragraf keterbatasan yang menegaskan karya Anda bukan klasifikasi tutupan lahan resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif antar musim, bukan klasifikasi tutupan lahan, bukan pemetaan kawasan sabana resmi, dan bukan penilaian kekeringan yang sah",
        "Dilarang mengklaim jenis tutupan lahan, luas kawasan, atau batas kawasan mana pun tanpa sitasi peta resmi yang dikutip apa adanya",
        "Area yang wajahnya samar pada citra wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Pembacaan citra Sentinel hanya boleh kualitatif tanpa mengukur atau mengklaim nilai angka apa pun; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan penandaan bentang terbuka, pepohonan jarang, dan hipotesis sungai musiman beserta alasannya",
        "Kekuatan perbandingan kualitatif antar musim dari citra Sentinel tanpa klaim angka",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari klasifikasi resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": [],
}

for new in (chal_teluk, chal_sabana):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}: {list(new.keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    for ds in new['datasets']:
        assert ds in dataset_ids, f"dataset token tidak ada: {ds}"
    assert any('ODbL' in r for r in new['rules']), f"aturan atribusi ODbL wajib ada di {new['id']}"
    assert new['deadline'] is None and new['featuredSubmissions'] == []
    walk_no_dash(new, new['id'])

refs_teluk = ['atlas-teluk-pelabuhan', 'atlas-angin-pelayaran', 'atlas-strategic-strait', 'atlas-pangan-lokal']
refs_sabana = ['atlas-sabana-timur', 'atlas-landcover-worldcover', 'atlas-drought-agriculture', 'atlas-pangan-lokal']
for r in refs_teluk:
    assert r in chal_teluk['problem'], f"rujukan {r} tidak ada di teks tantangan teluk"
    assert r in atlas_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_sabana:
    assert r in chal_sabana['problem'], f"rujukan {r} tidak ada di teks tantangan sabana"
    assert r in atlas_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(chal_teluk)
arr.append(chal_sabana)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 28
print("OK: challenges 26 -> 28; id baru:", after[-2]['id'], ",", after[-1]['id'])
print("Judul:", after[-2]['title'], "|", after[-1]['title'])
