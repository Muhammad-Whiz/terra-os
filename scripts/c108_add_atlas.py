#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-108: tambah 2 atlas kualitatif tema bebas lanskap Indonesia (atlas-teluk-pelabuhan, atlas-sabana-timur).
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
assert 'atlas-teluk-pelabuhan' not in existing_ids and 'atlas-sabana-timur' not in existing_ids
for a in arr:
    assert 'Teluk' not in a['title'] and 'Pelabuhan' not in a['title'], f"tema teluk pelabuhan sudah ada: {a['id']}"
    assert 'Sabana' not in a['title'] and 'Padang Kering' not in a['title'], f"tema padang kering sudah ada: {a['id']}"

atlas_teluk = {
    "id": "atlas-teluk-pelabuhan",
    "title": "Teluk Terlindung dan Pelabuhan Kecil Pesisir",
    "subtitle": "Konseptual kualitatif: teluk yang meneduhkan sebagai bentang pesisir dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka kapasitas pelabuhan, tanpa daftar pelabuhan resmi, dan tanpa klaim status operasi infrastruktur",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [127.8, -3.6],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep teluk terlindung dan pelabuhan kecil sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka kapasitas, klasifikasi pelabuhan, maupun daftar pelabuhan resmi karena penetapan status dan pengukuran infrastruktur merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang selat pelayaran strategis lihat atlas-strategic-strait, jaringan pasar antarpulau lihat atlas-pasar-antarpulau, mozaik lanskap pangan pesisir lihat atlas-pangan-lokal, pelindung pesisir mangrove lihat atlas-coastal-mangrove, dan musim angin pelayaran lihat atlas-angin-pelayaran pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Teluk sebagai tempat berteduh: lekuk pantai yang meneduhkan terbaca sebagai perairan yang dikelilingi daratan dan terbuka hanya pada mulut teluk sehingga perahu menemukan air yang tenang di dalamnya (konseptual)",
        "Dermaga kecil di tepi teluk: garis pendek yang menjorok ke laut pada basemap menandai sandaran perahu nelayan dan angkutan kecil (rujukan kualitatif pada penandaan pemetaan komunitas)",
        "Permukiman mengikuti tepi teluk: bangunan padat di sepanjang tepi yang tenang mengiringi pantai di dalam teluk (konseptual)",
        "Teluk dan musim angin: teluk yang meneduhkan berubah mengikuti arah angin musim sebagaimana dibingkai entri musim angin pelayaran (rujukan silang)",
        "Batasan pembacaan: klasifikasi pelabuhan, kapasitas, dan status operasinya wajib dirujuk dokumen resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); teluk dan dermaga tidak digambar sebagai poligon resmi sehingga entri ini membingkai teluk sebagai lapisan pembacaan pesisir awal, bukan inventaris infrastruktur pelabuhan",
    "scientificExplanation": "Teluk memberi perlindungan karena daratan yang mengelilinginya menutup datangnya angin dan gelombang dari banyak arah, sehingga air di dalamnya jauh lebih tenang daripada laut lepas dan perahu kecil dapat berlabuh dengan aman lewat mulut teluk yang terbuka. Bentuk teluk sendiri lahir dari kerja bentang yang beragam: batuan yang lebih lunak menyerah lebih dulu pada gerusan gelombang, lembah yang dahulu mengalir ke laut tenggelam oleh air laut, dan lekukan tepian karang mengiringi tepi teluk sebagaimana dibingkai entri atlas-terumbu-karang, sehingga setiap teluk membawa cerita bentang yang berbeda. Di kepala teluk yang paling tenang, air yang payau dan tenang menjadi tempat hidup mangrove sebagaimana diuraikan entri atlas-coastal-mangrove, sementara tepi teluk yang sibuk menjadi ruang dermaga kecil tempat perahu nelayan bersandar dan hasil laut pesisir berpindah tangan sebagaimana mozaik pangan diuraikan entri atlas-pangan-lokal. Ketenangan teluk juga berubah sepanjang tahun: arah angin musim berganti sebagaimana diuraikan entri atlas-angin-pelayaran, sehingga teluk yang meneduhkan pada satu musim dapat berubah terbuka pada musim berikutnya dan nelayan memilih sandaran mengikuti musim. Teluk kecil berbeda nasib dengan selat besar: bila selat strategis diuraikan entri atlas-strategic-strait menjadi jalur pelayaran besar yang dilalui kapal antarbangsa, teluk terlindung lebih sering menjadi rumah bagi ekonomi kecil pesisir yang menyambung pulau demi pulau lewat jaringan pasar sebagaimana diuraikan entri atlas-pasar-antarpulau. Pembacaan kualitatif ini berhenti sebelum penetapan: klasifikasi pelabuhan, kapasitas, dan status operasinya adalah hasil penilaian resmi lembaga berwenang, sehingga entri ini menyiapkan cara melihat teluk sebagai bentang berteduh dan pertanyaannya, bukan daftar infrastrukturnya.",
    "geographicInterpretation": "Telusuri basemap pada satu kawasan pesisir pilihan, cari lekuk pantai yang dikelilingi daratan dan terbuka pada mulutnya, bandingkan pantai yang terbuka langsung ke laut lepas dengan pantai di dalam teluk, amati dermaga kecil dan permukiman di tepinya, lalu rumuskan pertanyaan mengapa perahu kecil memilih teluk tertentu sebagai sandaran dan bagaimana musim mengubah pilihannya.",
    "analyticalQuestions": [
        "Mengapa teluk yang meneduhkan menjadi tempat berlabuh yang dicari perahu kecil, dan bagaimana bentuk lekuk pantai memengaruhi ketenangan airnya?",
        "Bagaimana pergantian arah angin musim mengubah teluk mana yang meneduhkan sepanjang tahun?",
        "Mengapa klasifikasi pelabuhan, kapasitas, dan status operasinya tidak boleh digambar bebas pada basemap, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

atlas_sabana = {
    "id": "atlas-sabana-timur",
    "title": "Bentang Padang Kering Kawasan Timur Nusantara",
    "subtitle": "Konseptual kualitatif: bentang terbuka kawasan timur Nusantara dengan pergantian musim hujan dan kemarau yang tegas dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka curah hujan, tanpa daftar kawasan resmi, dan tanpa klaim klasifikasi tutupan lahan",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [121.0, -9.2],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep padang kering kawasan timur Nusantara sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka curah hujan, luas kawasan, maupun daftar kawasan sabana resmi karena klasifikasi tutupan lahan merupakan hasil pemetaan resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang pola hujan musiman lihat atlas-monsoon-rain, kerawanan kekeringan dan pertanian lihat atlas-drought-agriculture, mozaik pangan lokal lihat atlas-pangan-lokal, dan pembanding pemetaan tutupan lahan lihat atlas-landcover-worldcover pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Bentang terbuka: kawasan timur memperlihatkan lapang yang luas dengan pepohonan jarang dan rumput yang menguning pada musim tertentu (konseptual)",
        "Musim yang tegas: pergantian hujan dan kemarau yang nyata mengubah wajah lanskap dari hijau pada musim hujan menuju kekuningan pada kemarau (rujukan kualitatif pada pola musim)",
        "Sungai musiman: aliran air yang hidup pada musim hujan dan menyusut ketika kemarau berpanjangan (konseptual)",
        "Rumput dan ternak: padang kering menopang peternakan rakyat dan pangan lokal sebagaimana dibingkai entri pangan lokal (rujukan silang)",
        "Batasan pembacaan: jenis tutupan lahan, luasnya, dan batas kawasannya wajib dirujuk peta penutupan lahan resmi yang diperbarui lembaga berwenang (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); padang kering tidak digambar sebagai poligon resmi sehingga entri ini membingkainya sebagai lapisan pembacaan lanskap awal, bukan peta klasifikasi tutupan lahan",
    "scientificExplanation": "Kawasan timur Nusantara membentang lebih dekat ke arah Australia dan mengikuti pola musim yang berbeda dari kawasan barat: musim kemarau berjalan lebih tegas dan berpanjangan sehingga bentang lahan lebih sering memperlihatkan rumput yang menguning alih alih rindangnya hutan sebagaimana pola hujan musiman diuraikan entri atlas-monsoon-rain. Padang kering adalah bentang terbuka yang ditumbuhi rumput dan pepohonan jarang: tanahnya tidak menahan air selama lamanya, aliran sungai hidup ketika hujan turun dan menyusut ketika kemarau berpanjangan, sehingga kehidupan di atasnya mengikuti irama musim dan bukan irama air yang tetap. Masyarakat yang tinggal di bentang ini menata hidupnya dengan menyesuaikan waktu tanam, merumput ternak pada padang terbuka, dan menjaga pangan lokal sebagaimana diuraikan entri atlas-pangan-lokal, sementara kerawanan ketika kemarau terlalu panjang menyentuh urusan pertanian sebagaimana dibingkai entri atlas-drought-agriculture. Wajah lanskap yang berganti musim membuat pembacaan satu kali saja tidak cukup: basemap umum memperlihatkan bentang pada saat pengambilan gambar dan tidak menetapkan jenis tutupan lahan secara resmi, sehingga pembacaan yang sehat membandingkannya dengan pemetaan tutupan lahan sebagaimana diuraikan entri atlas-landcover-worldcover yang membagi kelas lahan secara sistematis. Pembacaan kualitatif ini berhenti sebelum klasifikasi: jenis tutupan lahan, luasnya, dan batas kawasannya adalah hasil pemetaan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca padang kering dan pertanyaannya, bukan penetapan kawasannya.",
    "geographicInterpretation": "Telusuri basemap pada kawasan timur kepulauan, amati bentang lapang dengan pepohonan jarang dan jejak aliran yang menyusut, bandingkan wajah lanskap yang digambarkan anggota keluarga pada musim hujan dan musim kemarau, lalu rumuskan pertanyaan bagaimana masyarakat menata tanam, ternak, dan pangan mengikuti irama musim yang tegas.",
    "analyticalQuestions": [
        "Mengapa bentang terbuka lebih mudah terbaca pada kawasan timur Nusantara dibanding kawasan lain, dan bagaimana pergantian musim mengubah wajahnya?",
        "Bagaimana pola hujan musiman memengaruhi sungai musiman dan kehidupan peternakan pada padang kering?",
        "Mengapa jenis tutupan lahan dan batas kawasan sabana tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

for new in (atlas_teluk, atlas_sabana):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    assert new['bbox'] == [94.5, -11.2, 141.2, 6.3]
    walk_no_dash(new, new['id'])

refs_teluk = ['atlas-strategic-strait', 'atlas-pasar-antarpulau', 'atlas-pangan-lokal', 'atlas-coastal-mangrove', 'atlas-angin-pelayaran']
refs_sabana = ['atlas-monsoon-rain', 'atlas-drought-agriculture', 'atlas-pangan-lokal', 'atlas-landcover-worldcover']
src_teluk = atlas_teluk['source'] + ' ' + atlas_teluk['scientificExplanation']
src_sabana = atlas_sabana['source'] + ' ' + atlas_sabana['scientificExplanation']
for r in refs_teluk:
    assert r in src_teluk, f"rujukan {r} tidak ada di teks entri teluk"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_sabana:
    assert r in src_sabana, f"rujukan {r} tidak ada di teks entri sabana"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(atlas_teluk)
arr.append(atlas_sabana)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 53
print("OK: atlas 51 -> 53; id baru:", after[-2]['id'], ",", after[-1]['id'])
