#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-104: tambah 2 tantangan kualitatif pendamping atlas C-103
(chal-terumbu-baca Tantangan 25, chal-wallace-pembagi Tantangan 26).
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
assert {'sentinel2', 'osm'} <= dataset_ids

chal_karang = {
    "id": "chal-terumbu-baca",
    "title": "Tantangan 25: Pembacaan Garis Karang Pesisir",
    "context": "Satu kawasan pesisir pilihan Anda di kawasan timur atau tengah kepulauan, dengan basemap yang memperlihatkan pantai, pulau kecil, dan perairan dangkal di sekitarnya.",
    "problem": "Terumbu karang adalah tepian hidup yang mengiringi pantai dan pulau kecil: ombak laut lepas terpecah di tepian itu sebelum menyentuh pantai sehingga pesisir di belakangnya lebih tenang sebagaimana diuraikan entri atlas terumbu pada atlas ini. Tantangan ini meminta Anda membaca garis karang itu secara kualitatif: pilih satu kawasan pesisir pada basemap OpenStreetMap (openstreetmap.org), tandai pantai yang menghadap laut lepas dan pantai yang lebih terlindung, bagi garis pantai menjadi segmen berdasarkan keberadaan petunjuk karang seperti jalur sempit mengiringi pantai atau pulau kecil di perairan dangkal, lalu bandingkan wajah dua pantai yang berbeda perlindungannya pada citra Sentinel yang tersedia di katalog dataset secara kualitatif tanpa mengutip angka mana pun. Panduan penandaan ekosistem karang oleh komunitas pemetaan dirujuk pada tag natural=reef wiki OpenStreetMap, dan setiap segmen wajib dapat ditelusuri ke bentuk pantai serta perairan yang mendasarinya. Kondisi kesehatan karang, luas terumbu, dan batas kawasan konservasi tidak boleh diklaim karena semuanya merupakan hasil pengukuran dan penetapan resmi lembaga berwenang.",
    "objectives": [
        "Memilih satu kawasan pesisir dan membedakan pantai yang menghadap laut lepas dengan pantai yang lebih terlindung",
        "Membagi garis pantai menjadi segmen berdasarkan petunjuk karang seperti jalur sempit dan pulau kecil di perairan dangkal tanpa mengutip angka",
        "Membandingkan wajah dua pantai yang berbeda perlindungan pada citra satelit secara kualitatif",
        "Menghubungkan peran pelindung terumbu dengan peran mangrove muara sebagai dua lapis pelindung pesisir",
        "Menyusun peta pembacaan pesisir dengan legenda segmen, atribusi lengkap, dan catatan keterbatasan pembacaan visual"
    ],
    "datasets": [
        "sentinel2",
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Gambar segmen garis pantai pada basemap dengan ambang kualitatif yang Anda nyatakan sendiri berdasarkan petunjuk karang yang terbaca",
        "Beri kode visual berbeda untuk pantai terbuka dan pantai terlindung beserta alasannya pada legenda",
        "Buka citra Sentinel dari katalog dataset dan bandingkan warna air serta bentuk pantai pada dua segmen pilihan tanpa mengutip nilai angka",
        "Tandai sambungan antara terumbu dan mangrove di muara terdekat sebagai satu lapisan pelindung pesisir yang menyambung",
        "Rujuk panduan tag natural=reef wiki OpenStreetMap saat menjelaskan cara komunitas pemetaan menandai ekosistem karang",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan citra Sentinel, serta paragraf keterbatasan yang memisahkan pembacaan visual dari penetapan resmi"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas petunjuk karang pada basemap dan citra satelit, bukan pemetaan terumbu resmi, bukan penilaian kesehatan karang, dan bukan penetapan kawasan konservasi",
        "Dilarang mengutip angka luas terumbu, kondisi tutupan karang, koordinat elevasi, atau status kawasan mana pun tanpa sitasi basisdata resmi yang dikutip apa adanya",
        "Segmen yang petunjuknya samar pada basemap dan citra wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Setiap segmen wajib dapat ditelusuri ke bentuk pantai dan perairan yang mendasarinya sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi, citra Sentinel wajib mengikuti ketentuan atribusi sumber pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pembagian segmen pantai berdasarkan petunjuk karang beserta alasannya",
        "Kekuatan perbandingan kualitatif dua pantai yang berbeda perlindungan pada citra satelit",
        "Kejujuran keterbatasan metodologis dan pemisahan pembacaan visual dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

chal_wallace = {
    "id": "chal-wallace-pembagi",
    "title": "Tantangan 26: Menelusuri Garis Pembagi Dunia Satwa",
    "context": "Rentetan selat dalam di antara pulau pulau tengah Nusantara pada basemap, dengan daratan barat dan daratan timur yang wajahnya berbeda di kedua sisi.",
    "problem": "Garis Wallace adalah usulan naturalis abad kesembilan belas yang menggarisbawahi perbedaan dunia satwa di antara kawasan barat dan timur Nusantara: daratan barat berbagi keluarga satwa dengan Asia, daratan timur berbagi keluarga satwa dengan Australia, dan rentetan selat dalam di antaranya menjadi penghalang lintasan banyak satwa darat sebagaimana diuraikan entri atlas garis Wallace pada atlas ini. Tantangan ini meminta Anda menelusuri pembagian itu secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): tandai daratan barat dan daratan timur dengan dua kelompok tanda berbeda, telusuri rentetan selat dalam di antara pulau pulau tengah dan gambar posisi garis bayangan pilihan Anda mengikuti pembacaan Anda, tandai bagian yang paling mungkin menjadi penghalang lintasan sebagai segmen perhatian, lalu bandingkan garis pilihan Anda dengan keterangan umum pada entri atlas untuk menguji konsistensi tanpa mengutip koordinat mana pun. Posisi garis berbeda menurut usulan peneliti dan tidak ada penetapan resmi tunggal, sehingga garis Anda wajib tampil sebagai hipotesis ruang yang menunggu kajian, bukan batas sah. Daftar satwa, koordinat resmi, dan status kawasan tidak boleh diklaim karena semuanya wajib dirujuk pada kajian ilmiah yang diperbarui.",
    "objectives": [
        "Menandai daratan barat dan daratan timur Nusantara dengan dua kelompok tanda berbeda beserta alasannya",
        "Menelusuri rentetan selat dalam di antara pulau pulau tengah sebagai petunjuk letak garis bayangan",
        "Menggambar posisi garis pilihan Anda sebagai hipotesis ruang mengikuti pembacaan sendiri tanpa mengutip koordinat",
        "Menandai segmen selat yang paling mungkin menjadi penghalang lintasan satwa darat sebagai segmen perhatian",
        "Menyusun peta pembacaan biogeografi dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan hipotesis dari penetapan resmi"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Gambar dua kelompok tanda untuk daratan barat dan timur pada basemap dengan alasan pembacaan yang Anda nyatakan pada legenda",
        "Telusuri selat dalam satu per satu dan catat wajah daratan serta laut di kedua sisi sebagai bahan penilaian posisi garis",
        "Gambar garis bayangan pilihan Anda dengan gaya pembeda dan label hipotesis ruang yang jelas",
        "Tandai segmen selat terlebar sebagai segmen perhatian dan jelaskan mengapa bagian itu paling sulit dilewati satwa darat",
        "Bandingkan garis pilihan Anda dengan keterangan umum entri atlas garis Wallace dan catat bagian yang tidak konsisten sebagai pertanyaan terbuka",
        "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan garis Anda bukan batas sah"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas pembagian dunia satwa, bukan penetapan garis resmi, bukan pemetaan habitat, dan bukan penilaian ilmiah yang sah",
        "Dilarang mengutip koordinat garis resmi, daftar satwa, atau status kawasan mana pun tanpa sitasi kajian ilmiah yang dikutip apa adanya",
        "Segmen yang wajahnya samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan masuk kelas tertentu",
        "Garis pilihan Anda wajib tampil sebagai hipotesis ruang yang menunggu kajian dan tidak boleh ditulis sebagai penetapan final; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan penandaan dua kawasan dan penelusuran rentetan selat dalam beserta alasannya",
        "Kekuatan hipotesis garis bayangan dan penandaan segmen penghalang lintasan",
        "Kejujuran keterbatasan metodologis dan pemisahan hipotesis dari penetapan resmi",
        "Mutu kartografis dan kelengkapan atribusi"
    ],
    "featuredSubmissions": []
}

for new in (chal_karang, chal_wallace):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH untuk {new['id']}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    assert set(new['datasets']) <= dataset_ids, f"dataset token tidak ada: {new['datasets']}"
    assert new['deadline'] is None and new['featuredSubmissions'] == []
    walk_no_dash(new, new['id'])

arr.append(chal_karang)
arr.append(chal_wallace)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 26
print("OK: challenges 24 -> 26; id baru:", after[-2]['id'], ",", after[-1]['id'])
