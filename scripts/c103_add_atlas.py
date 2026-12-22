#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-103: tambah 2 atlas kualitatif tema bebas lanskap Indonesia (atlas-terumbu-karang, atlas-garis-wallace).
Schema mirror entri terakhir atlas.json; id unik; append-only byte-identik;
tanpa em dash/en dash; konseptual tanpa angka data, tanpa daftar resmi dihafal;
URL baru Tag:natural=reef wiki.openstreetmap.org terverifikasi curl 200 sebelum dikutip."""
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
assert 'atlas-terumbu-karang' not in existing_ids and 'atlas-garis-wallace' not in existing_ids
for a in arr:
    assert 'Terumbu' not in a['title'], f"tema terumbu sudah ada: {a['id']}"
    assert 'Wallace' not in a['title'] and 'wallace' not in a['id'], f"tema garis biogeografi sudah ada: {a['id']}"

atlas_karang = {
    "id": "atlas-terumbu-karang",
    "title": "Terumbu Karang dan Garis Kehidupan Pesisir",
    "subtitle": "Konseptual kualitatif: terumbu karang sebagai bentang pesisir dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka luas terumbu, tanpa daftar kawasan konservasi resmi, dan tanpa klaim kondisi kesehatan karang",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [123.0, -5.6],
        "zoom": 4.7,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep terumbu karang dan garis kehidupan pesisir sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; penandaan ekosistem karang oleh komunitas pemetaan dirujuk pada panduan tag natural=reef wiki OpenStreetMap (wiki.openstreetmap.org); entri ini tidak mencantumkan angka luas terumbu, peringkat kesehatan karang, maupun daftar kawasan konservasi resmi karena penetapan status konservasi dan pengukuran kondisi karang merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang pesisir dan mangrove lihat atlas-coastal-mangrove, zonasi wilayah laut lihat atlas-marine-zoning, mozaik lanskap pangan pesisir lihat atlas-pangan-lokal, dan selat pelayaran strategis lihat atlas-strategic-strait pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Garis karang di sekitar pantai: terumbu terbaca sebagai jalur sempit yang mengiringi garis pantai dan pulau kecil pada basemap kawasan pesisir timur dan tengah (konseptual)",
        "Dua letak terumbu: karang yang menempel pada tepi pantai dan karang yang tumbuh terpisah dari daratan di laut dangkal membentuk wajah pesisir yang berbeda (konseptual)",
        "Peran pelindung pantai: terumbu yang utuh memecah gelombang laut sebelum menyentuh pantai sehingga pesisir di belakangnya lebih tenang (rujukan kualitatif)",
        "Karang sebagai lumbung pangan dan ruang hidup: kehidupan laut di sekitar terumbu menopang penangkapan ikan kecil pesisir sebagaimana mozaik pangan diuraikan entri lanskap pangan (rujukan silang)",
        "Batasan pembacaan: basemap tidak memperlihatkan kondisi kesehatan karang dan batas kawasan konservasi wajib dirujuk dokumen resmi lembaga berwenang (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); terumbu tidak digambar sebagai poligon resmi sehingga entri ini membingkai karang sebagai lapisan pembacaan pesisir awal, bukan inventaris kawasan konservasi",
    "scientificExplanation": "Terumbu karang adalah bangunan alam dari ribuan hewan kecil penghasil karang yang tubuh luarnya mengeras dan bertumpuk sepanjang waktu, sehingga di dekat garis pantai terbentuk tepian hidup yang menempel daratan atau berdiri sendiri di laut dangkal. Pada basemap kawasan timur dan tengah kepulauan, terumbu terbaca sebagai jalur sempit yang mengiringi pantai dan pulau kecil, dan komunitas pemetaan mencatat ekosistem ini lewat panduan tag natural=reef wiki OpenStreetMap sehingga penandaannya terdokumentasi bersama. Terumbu bekerja sebagai pelindung: ombak yang datang dari laut lepas terpecah di tepian karang sebelum menggulung pantai, sama pentingnya dengan peran mangrove di muara sebagaimana dibingkai entri atlas-coastal-mangrove, dan keduanya membentuk dua lapis pelindung pesisir yang saling menyambung. Kehidupan di sekitar terumbu menopang nelayan kecil pesisir sebagaimana lanskap pangan diuraikan entri atlas-pangan-lokal, sehingga karang bukan hanya bentang laut yang indah melainkan bagian dari penopang hidup pesisir. Ketika pembagian ruang laut disusun sebagaimana kerangka zonasi wilayah laut diuraikan entri atlas-marine-zoning, terumbu menjadi salah satu wilayah yang paling diperhatikan karena gampang terganggu oleh kegiatan di darat dan di laut. Pembacaan kualitatif ini berhenti sebelum penilaian: kondisi kesehatan karang, luasnya, dan status kawasan konservasi adalah hasil pengukuran dan penetapan resmi lembaga berwenang, sehingga entri ini menyiapkan cara melihat garis kehidupan pesisir dan pertanyaannya, bukan daftar kawasannya.",
    "geographicInterpretation": "Telusuri basemap pada satu kawasan pesisir pilihan di kawasan timur kepulauan, amati jalur sempit yang mengiringi pantai dan pulau kecil sebagai petunjuk awal terumbu, bandingkan pantai yang terlindung karang dengan pantai yang terbuka langsung ke laut lepas, lalu rumuskan pertanyaan bagaimana masyarakat pesisir menjaga terumbu sekaligus bergantung padanya untuk hidup.",
    "analyticalQuestions": [
        "Mengapa terumbu karang terbaca sebagai jalur sempit yang mengiringi pantai dan pulau kecil pada basemap, dan apa perbedaan karang yang menempel pantai dengan karang lepas pantai?",
        "Bagaimana terumbu bersama mangrove membentuk dua lapis pelindung pesisir yang saling menyambung?",
        "Mengapa kondisi kesehatan karang dan batas kawasan konservasi tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?"
    ]
}

atlas_wallace = {
    "id": "atlas-garis-wallace",
    "title": "Garis Wallace dan Pembagian Dunia Satwa Nusantara",
    "subtitle": "Konseptual kualitatif: garis pemisah dunia satwa di antara kawasan barat dan timur Nusantara dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa koordinat resmi garis, tanpa daftar satwa dihafal, dan tanpa klaim penetapan ilmiah final",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [123.5, -2.4],
        "zoom": 4.8,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep garis Wallace sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; garis ini adalah usulan naturalis abad kesembilan belas yang menggarisbawahi perbedaan dunia satwa di antara kawasan barat dan timur Nusantara dan tetap menjadi bahan kajian para peneliti dengan sejumlah usulan garis alternatif, sehingga entri ini tidak mencantumkan koordinat resmi garis dan tidak menetapkan satu posisi tunggal; rujukan silang koridor habitat satwa lihat atlas-wildlife-corridor, keanekaragaman bahasa dan kelompok etnik lihat atlas-language-diversity, kerangka lempeng pembentuk daratan lihat atlas-plate-tectonics, dan bingkai kepulauan Indonesia lihat atlas-indonesia-overview pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Garis bayangan di antara dua dunia satwa: pembagian yang mengiringi rentetan selat dalam di antara daratan barat dan daratan timur Nusantara terbaca sebagai lapisan pemikiran di atas basemap (konseptual)",
        "Dua wajah satwa: kawasan barat yang berbagi keluarga satwa dengan daratan Asia dan kawasan timur yang berbagi keluarga satwa dengan Australia tanpa daftar satwa dihafal (konseptual)",
        "Selat dalam sebagai penjaga batas: laut dalam yang lebar di antara pulau pulau tengah menjadi penghalang lintasan bagi banyak satwa darat sepanjang masa lalu (rujukan kualitatif)",
        "Garis yang tidak mengunci manusia: pembagian dunia satwa tidak berhenti pada batas bahasa dan kelompok etnik yang justru sangat beragam di kedua sisi (rujukan silang)",
        "Batasan pembacaan: posisi garis berbeda menurut usulan peneliti dan tidak ada penetapan resmi tunggal sehingga entri ini membingkai garis sebagai cara bertanya, bukan batas sah (batasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); garis Wallace tidak digambar sebagai garis resmi pada peta sehingga entri ini membingkainya sebagai lapisan pembacaan biogeografi, bukan penetapan batas sah",
    "scientificExplanation": "Pada abad kesembilan belas, naturalis Alfred Russel Wallace berkeliling kepulauan Nusantara dan mencurigai adanya pembagian besar di dunia satwa: keluarga satwa pada daratan barat tampak berbagi asal dengan Asia, sementara keluarga satwa pada daratan timur menunjukkan kekerabatan dengan Australia, dan di antara keduanya terbentang rentetan selat dalam yang sejak masa lalu menyulitkan lintasan banyak satwa darat. Pemahaman modern menautkan pembagian ini dengan kerangka pertemuan lempeng sebagaimana diuraikan entri atlas-plate-tectonics: daratan barat dan timur Nusantara tumbuh pada kerak yang berbeda sehingga satwa daratnya mengikuti perjalanan daratan masing masing, sementara laut dalam di antara pulau pulau tengah bekerja seperti parit pemisah yang sulit dilewati. Garis yang diusulkan Wallace bukan satu posisi tetap: peneliti berikutnya mengusulkan sejumlah garis alternatif karena perbedaan kemampuan lintas laut di antara jenis satwa, sehingga pembacaan yang sehat menanggapinya sebagai payung pertanyaan, bukan batas sah. Menariknya, pembagian dunia satwa tidak mengunci manusia: keanekaragaman bahasa dan kelompok etnik sebagaimana dibingkai entri atlas-language-diversity justru sangat kaya di kedua sisi garis, dan koridor habitat sebagaimana diuraikan entri atlas-wildlife-corridor menjadi kepedulian masa kini agar sisa satwa Nusantara tetap memiliki ruang hidup yang tersambung di dalam masing masing kawasan. Pembacaan kualitatif ini berhenti sebelum penetapan: koordinat resmi garis dan daftar satwa yang terkait wajib dirujuk kajian ilmiah yang diperbarui, sehingga entri ini menyiapkan cara membaca pembagian dunia satwa dan pertanyaannya, bukan jawaban finalnya.",
    "geographicInterpretation": "Telusuri basemap di antara daratan barat dan timur Nusantara, amati rentetan selat dalam di antara pulau pulau tengah sebagai petunjuk letak garis bayangan, bandingkan wajah daratan di kedua sisi termasuk perbedaan tutupan lahan dan bentuk pulau, lalu rumuskan pertanyaan mengapa satwa darat berhenti berpindah sementara manusia justru berpindah bebas di antara pulau pulau.",
    "analyticalQuestions": [
        "Mengapa rentetan selat dalam di antara pulau pulau tengah Nusantara dapat menjadi petunjuk letak garis pemisah dunia satwa?",
        "Bagaimana kerangka pertemuan lempeng menjelaskan perbedaan keluarga satwa pada daratan barat dan timur Nusantara?",
        "Mengapa posisi garis Wallace tidak ada penetapan resmi tunggal, dan bagaimana entri ini membingkai garis sebagai pertanyaan alih alih batas sah?"
    ]
}

for new in (atlas_karang, atlas_wallace):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert list(new['mapStyle'].keys()) == MAP_KEYS, f"MAP KEY ORDER MISMATCH: {list(new['mapStyle'].keys())}"
    assert new['id'] not in existing_ids, f"ID duplikat: {new['id']}"
    assert new['bbox'] == [94.5, -11.2, 141.2, 6.3]
    walk_no_dash(new, new['id'])

refs_karang = ['atlas-coastal-mangrove', 'atlas-marine-zoning', 'atlas-pangan-lokal', 'atlas-strategic-strait']
refs_wallace = ['atlas-wildlife-corridor', 'atlas-language-diversity', 'atlas-plate-tectonics', 'atlas-indonesia-overview']
src_karang = atlas_karang['source'] + ' ' + atlas_karang['scientificExplanation']
src_wallace = atlas_wallace['source'] + ' ' + atlas_wallace['scientificExplanation']
for r in refs_karang:
    assert r in src_karang, f"rujukan {r} tidak ada di teks entri karang"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"
for r in refs_wallace:
    assert r in src_wallace, f"rujukan {r} tidak ada di teks entri wallace"
    assert r in existing_ids, f"id rujukan {r} tidak ada di atlas"

arr.append(atlas_karang)
arr.append(atlas_wallace)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 51
print("OK: atlas 49 -> 51; id baru:", after[-2]['id'], ",", after[-1]['id'])
