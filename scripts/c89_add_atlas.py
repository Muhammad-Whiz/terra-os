#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-89: tambah 2 atlas kualitatif (atlas-pangan-lokal, atlas-pasar-antarpulau).
Schema mirror entri terakhir atlas.json; id unik; append-only byte-identik;
tanpa em dash/en dash; tanpa angka, tanpa indeks resmi; hanya URL yang curl 200."""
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

atlas_pangan = {
    "id": "atlas-pangan-lokal",
    "title": "Ketahanan Pangan Lokal dan Keberagaman Pangan Daerah",
    "subtitle": "Konseptual kualitatif: keberagaman lanskap pangan dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa indeks resmi, tanpa angka produksi, dan tanpa klaim ketersediaan pangan per wilayah",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [110.0, -6.5],
        "zoom": 4.5,
        "overlay": "none"
    },
    "bbox": bbox_indonesia(),
    "source": "Konsep ketahanan pangan lokal dan keberagaman pangan daerah sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; ritme musiman hujan dan kemarau dibaca kualitatif pada konteks portal BMKG (bmkg.go.id); entri ini tidak mencantumkan indeks ketahanan pangan resmi, angka produksi, maupun peta wilayah defisit karena penyusunan indeks dan statistik pangan merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang ritme hujan lihat atlas-monsoon-rain, kesuburan tanah vulkanik lihat atlas-volcanic-soil, tata air irigasi komunal lihat atlas-irigasi-tata-air, dan kerangka daerah aliran sungai lihat atlas-das-major pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Mozaik lanskap pangan: sawah irigasi di dataran rendah, ladang dan tegalan di dataran lebih kering, kebun campuran di lereng, serta tambak di pesisir terbaca sebagai pola tutupan lahan di basemap (konseptual)",
        "Keberagaman pangan pokok lokal mengikuti lingkungan: padi pada kawasan irigasi, jagung dan umbi pada kawasan kering, serta sagu pada kawasan timur yang lembap sebagai contoh ragam pangan pokok tanpa daftar resmi (konseptual)",
        "Musim sebagai ritme pasokan: pergantian hujan dan kemarau mengubah ritme tanam dan panen sehingga pasokan pangan lokal berirama musiman (rujukan kualitatif)",
        "Penopang alam produksi pangan: kesuburan tanah vulkanik dan aliran air dari pegunungan menopang wilayah pertanian intensif sebagaimana entri tanah vulkanik dan irigasi pada atlas ini (rujukan silang)",
        "Batasan pembacaan: ketahanan pangan mencakup ketersediaan, keterjangkauan, dan pemanfaatan yang penilaiannya resmi lintas lembaga sehingga peta ini bukan ukuran ketahanan dan tidak menggantikan dokumen resmi (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); lanskap pangan tidak digambar sebagai poligon resmi sehingga entri ini membingkai keberagaman pangan sebagai lapisan pembacaan awal, bukan peta ketersediaan",
    "scientificExplanation": "Keberagaman pangan daerah lahir dari keberagaman lanskap yang menopangnya: dataran rendah yang dialiri irigasi menopang padi sebagaimana tata air irigasi diuraikan entri atlas-irigasi-tata-air, dataran kering lebih cocok bagi jagung dan umbi yang tidak menuntut air berdiri, lereng vulkanik yang subur menopang kebun campuran sebagaimana kesuburan tanah diuraikan entri atlas-volcanic-soil, dan kawasan timur yang lembap memberi ruang bagi pangan lokal berbeda seperti sagu. Ritme musiman yang dibingkai entri atlas-monsoon-rain membuat pasokan berirama: musim hujan memperkaya musim tanam dan panen tertentu sedangkan kemarau menuntut strategi simpan dan tukar, sehingga pembacaan ketahanan pangan pada tingkat lokal menuntut perhatian pada stabilitas pasokan lintas musim, bukan hanya pada satu potret panen. Jaringan sungai pada daerah aliran sungai sebagaimana kerangka entri atlas-das-major menautkan lanskap produksi dengan pasar dan permukiman di hilir, sehingga pangan lokal bergerak mengikuti jala jala jalan dan sungai yang terbaca pada basemap. Pembacaan kualitatif ini berhenti sebelum klaim terukur: indeks ketahanan pangan, angka produksi, dan penetapan wilayah prioritas merupakan hasil proses resmi lembaga berwenang yang datanya berubah melalui pengukuran berkala, sehingga entri ini hanya menyiapkan cara melihat mozaik lanskap pangan dan pertanyaannya, bukan jawaban angkanya.",
    "geographicInterpretation": "Telusuri basemap dari satu dataran irigasi menuju dataran kering dan lereng pada satu pulau pilihan, amati perubahan pola tutupan lahan yang menyertai perubahan lingkungan, hubungkan pola itu dengan ragam pangan pokok yang tumbuh di masing masing lanskap, lalu rumuskan pertanyaan bagaimana pasokan pangan lokal dijaga ketika musim berganti dari hujan ke kemarau.",
    "analyticalQuestions": [
        "Bagaimana keberagaman lanskap dari sawah irigasi, dataran kering, lereng vulkanik, dan kawasan lembap membentuk keberagaman pangan pokok daerah?",
        "Mengapa ritme musim hujan dan kemarau menjadikan pasokan pangan lokal berirama, dan strategi apa yang terbaca sebagai respons lanskap?",
        "Mengapa peta konseptual ini tidak boleh dipakai sebagai ukuran ketahanan pangan, dan dokumen resmi apa sifatnya yang wajib dirujuk?"
    ]
}

atlas_pasar = {
    "id": "atlas-pasar-antarpulau",
    "title": "Jaringan Pasar Antarpulau",
    "subtitle": "Konseptual kualitatif: pasar dan dermaga terbaca sebagai simpul jaringan di atas basemap OpenStreetMap, tanpa volume perdagangan, tanpa statistik logistik, dan tanpa klaim arus barang terukur",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.5, -5.5],
        "zoom": 4.6,
        "overlay": "none"
    },
    "bbox": bbox_indonesia(),
    "source": "Konsep jaringan pasar antarpulau sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; penandaan lokasi pasar mengikuti amenity=marketplace dan penandaan dermaga mengikuti man_made=pier sebagaimana dihimpun wiki OpenStreetMap (wiki.openstreetmap.org); irama angin pelayaran musiman dibaca kualitatif pada konteks portal BMKG (bmkg.go.id); entri ini tidak mencantumkan volume perdagangan, arus barang terukur, maupun peta logistik resmi karena pengukuran arus barang merupakan proses resmi lembaga perhubungan dan statistik berwenang; rujukan silang selat strategis pelayaran lihat atlas-strategic-strait, angin pelayaran musiman lihat atlas-angin-pelayaran, lanskap pangan lokal sebagai muatan pasar lihat atlas-pangan-lokal, dan pinggiran kota tempat pasar tumbuh lihat atlas-urban-fringe pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Marketplace sebagai simpul pertemuan: penanda amenity=marketplace pada OpenStreetMap menandai lokasi pasar sebagai titik pertemuan penjual dan pembeli (konseptual)",
        "Dermaga sebagai gerbang simpul: penanda man_made=pier menandai pijakan perahu dan kapal kecil sehingga pasar dekat dermaga sering menjadi pintu keluar masuk barang pesisir (konseptual)",
        "Jalur laut sebagai sambungan pikir: garis lurus antar simpul pada peta hanya alat keterhubungan, bukan rute resmi kapal dan bukan volume arus barang (batasan metode)",
        "Musim pelayaran sebagai irama jaringan: angin musiman memengaruhi kapan jalur laut nyaman dilayari sebagaimana konteks entri angin pelayaran pada atlas ini (rujukan kualitatif)",
        "Jaringan berjenjang: simpul pasar besar tumbuh di kota sedangkan simpul kecil menyertai dermaga kampung dan pasar desa sehingga hirarki jaringan terbaca dari kepadatan simpul tanpa angka (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); jalur laut tidak digambar sebagai rute resmi sehingga entri ini membingkai pasar dan dermaga sebagai simpul pemikiran di atas peta umum, bukan peta arus barang",
    "scientificExplanation": "Indonesia sebagai negara kepulauan membuat pertemuan penjual dan pembeli sering melewati laut: barang dari lanskap pangan satu pulau bergerak menuju dermaga, dilayari melintasi perairan antarpulau, lalu tiba di dermaga pulau lain sebelum tersebar ke pasar sekitarnya. Berpikir jaringan membantu membaca pola ini tanpa alat ukur: pasar adalah simpul yang menarik dan memancarkan barang, dermaga adalah gerbang tempat simpul bertemu laut, dan sambungan antar simpul adalah jalur laut yang dalam entri ini hanya digambar sebagai garis pikir. Basemap OpenStreetMap menyediakan bahan baku simpul lewat penandaan amenity=marketplace bagi pasar dan man_made=pier bagi dermaga sebagaimana dihimpun wiki OpenStreetMap, sehingga pembaca dapat menghimpun sendiri sebaran simpul pada wilayah pilihan lalu menggambar garis keterhubungannya sebagai hipotesis ruang. Irama jaringan dipengaruhi musim: angin pelayaran musiman sebagaimana diuraikan entri atlas-angin-pelayaran membuat jalur tertentu lebih nyaman dilayari pada musim tertentu, dan selat strategis sebagaimana dibingkai entri atlas-strategic-strait menandai ruang penyempitan yang dilewati lintasan laut besar. Batasan pembacaan perlu dijaga tegas: volume perdagangan, arus barang terukur, dan klasifikasi pelabuhan resmi adalah hasil pengukuran lembaga perhubungan dan statistik berwenang yang tidak tergambar pada basemap, sehingga entri ini menyiapkan cara membaca simpul dan sambungan beserta pertanyaannya, bukan angka arus barang.",
    "geographicInterpretation": "Telusuri garis pantai satu wilayah pilihan dan tandai penanda pasar yang dekat dermaga, bandingkan dengan pasar di pedalaman, lalu gambar garis pikir antar simpul melintasi perairan dan tanyakan arah mana yang tampak paling pendek, paling musiman, dan paling padat simpul perantara sebelum menyimpulkan pola jaringan.",
    "analyticalQuestions": [
        "Mengapa pasar dekat dermaga sering berperan ganda sebagai simpul darat dan gerbang laut, dan apa akibatnya bagi pola jaringan pesisir?",
        "Bagaimana angin pelayaran musiman mengubah keterhubungan antarpulau sepanjang tahun, dan kapan garis sambungan menjadi rapuh?",
        "Mengapa garis antar simpul pada peta ini tidak boleh dibaca sebagai volume perdagangan, dan data arus barang yang sah berasal dari proses siapa?"
    ]
}

for new in (atlas_pangan, atlas_pasar):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    walk_no_dash(new, new['id'])

refs = ['atlas-monsoon-rain', 'atlas-volcanic-soil', 'atlas-irigasi-tata-air', 'atlas-das-major',
        'atlas-strategic-strait', 'atlas-angin-pelayaran', 'atlas-pangan-lokal', 'atlas-urban-fringe']
src_pangan = atlas_pangan['source'] + ' ' + atlas_pangan['scientificExplanation']
src_pasar = atlas_pasar['source'] + ' ' + atlas_pasar['scientificExplanation']
for r in refs[:4]:
    assert r in src_pangan, f"rujukan {r} tidak ada di entri pangan"
for r in refs[4:]:
    assert r in src_pasar, f"rujukan {r} tidak ada di entri pasar"
assert all(r in existing_ids for r in refs[:4]), "id rujukan pangan tidak semua ada"
assert all(r in existing_ids or r == 'atlas-pangan-lokal' for r in refs[4:]), "id rujukan pasar tidak semua ada"

arr.append(atlas_pangan)
arr.append(atlas_pasar)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 45
print("OK: atlas 43 -> 45; id baru:", after[-2]['id'], ",", after[-1]['id'])
