# -*- coding: utf-8 -*-
"""C-40: tambah Tantangan 11 dan Tantangan 12 ke content/curated/challenges.json.

Tantangan baru:
1. chal-precision-agriculture  : Pertanian Presisi Skala Kecil
2. chal-public-transport-access: Aksesibilitas Transportasi Publik Kota

Skrip ini membaca challenges.json, memastikan skema 100 persen identik dengan
entri model (chal-waste-green-space), menambahkan dua tantangan di akhir array
"challenges", menulis ulang berkas dengan indent=1 (format berkas yang berlaku,
ditetapkan sejak C-30) dan ensure_ascii=False, lalu memvalidasi: json.load
ulang, jumlah wajib 12, penomoran "Tantangan 11/12" berurutan 1..12, id unik,
kesepuluh tantangan lama tidak berubah, token dataset hanya memakai token yang
sudah ada pada berkas, serta pemeriksaan em dash (U+2014) dan en dash (U+2013)
pada seluruh berkas.
"""

import json
import os
import re
import sys

PATH = "/home/z/my-project/content/curated/challenges.json"

# ---------------------------------------------------------------------------
# Tantangan 11: Pertanian Presisi Skala Kecil
# ---------------------------------------------------------------------------

TANTANGAN_11 = {
    "id": "chal-precision-agriculture",
    "title": "Tantangan 11: Pertanian Presisi Skala Kecil",
    "context": "Satu desa atau blok areal pertanian pilihan Anda, misalnya blok sawah di dataran Jawa, ladang kering di Nusa Tenggara, atau areal hortikultura dataran tinggi, dengan pola usaha tani skala kecil.",
    "problem": "Pertanian presisi sering diasosiasikan dengan sensor dan peralatan mahal yang sulit dijangkau petani kecil, padahal prinsip dasarnya, yaitu mengenali variasi lahan lalu menindaklanjutinya secara selektif, dapat dijalankan secara kualitatif dengan data terbuka. Gunakan satu scene Sentinel-2 yang diperoleh melalui Copernicus Data Space Ecosystem (dataspace.copernicus.eu), kelas tanaman pangan ESA WorldCover (esa-worldcover.org) sebagai konteks areal, serta parsel lahan hasil digitasi atau poligon landuse=farmland OpenStreetMap (openstreetmap.org) untuk memetakan variasi antarparsel pada satu musim tanam. Konteks statistik pertanian seperti komposisi petani dan komoditas daerah diambil dari publikasi BPS (bps.go.id), sedangkan kerangka konsep pertanian presisi skala kecil dapat dirujuk pada publikasi FAO (fao.org). Keluaran tantangan ini adalah peta parsel berkelas kualitatif beserta rekomendasi pemeriksaan lapangan, bukan rekomendasi dosis pupuk atau prediksi hasil panen.",
    "objectives": [
        "Mengunduh satu scene Sentinel-2 dengan tutupan awan rendah melalui Copernicus Data Space Ecosystem dan memangkasnya untuk wilayah pilihan",
        "Mendelineasi parsel lahan usaha tani secara visual atau menggunakan poligon landuse=farmland OpenStreetMap sebagai draf yang diperbaiki",
        "Membandingkan tampilan warna alami dan false color antarparsel untuk mengidentifikasi heterogenitas lahan secara kualitatif",
        "Menyusun peta parsel berkelas kualitatif sederhana (misalnya seragam, beragam, perlu pemeriksaan lapangan) dengan legenda yang jelas",
        "Menuliskan implikasi kualitatif untuk keputusan tanam dan pemupukan beserta keterbatasan data dan rencana verifikasi lapangan"
    ],
    "datasets": ["sentinel2", "esa-worldcover", "osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Pilih satu tanggal citra pada musim tanam aktif dengan tutupan awan rendah, lalu buat komposit warna alami dan false color",
        "Digitasi batas parsel di atas citra, atau ambil poligon landuse=farmland OpenStreetMap sebagai draf dan perbaiki kesalahan batasnya secara visual",
        "Nilai variasi antarparsel hanya pada satu tanggal citra, tanpa perbandingan lintas musim yang memerlukan catatan fenologi",
        "Klasifikasikan parsel ke dalam kelas kualitatif berbasis interpretasi visual, tanpa indeks vegetasi terkalibrasi atau threshold yang tidak dapat dijelaskan",
        "Susun peta parsel dengan legenda, tanggal citra, sumber data, dan lisensi, lalu lampirkan tabel catatan pemeriksaan lapangan yang disarankan"
    ],
    "rules": [
        "Wajib menyatakan bahwa analisis bersifat konseptual dan kualitatif untuk mendukung keputusan tanam dan pemupukan, bukan rekomendasi agronomi resmi; dosis pupuk, jadwal tanam, dan prediksi hasil panen tidak boleh dibuat dari citra tanpa kalibrasi lapangan",
        "Wajib menyatakan keterbatasan: resolusi dasar Sentinel-2 sekitar 10 meter dapat lebih kasar daripada ukuran parsel petani kecil, ESA WorldCover menggambarkan tutupan lahan pada satu tahun repositori, dan poligon parsel OpenStreetMap dapat tidak lengkap atau tidak mutakhir",
        "Wajib mencantumkan sumber data, tanggal akuisisi citra, dan lisensi untuk setiap dataset yang digunakan",
        "Karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": ["Kejelasan metode", "Kejujuran keterbatasan", "Mutu kartografis", "Relevansi interpretasi"],
    "featuredSubmissions": []
}

# ---------------------------------------------------------------------------
# Tantangan 12: Aksesibilitas Transportasi Publik Kota
# ---------------------------------------------------------------------------

TANTANGAN_12 = {
    "id": "chal-public-transport-access",
    "title": "Tantangan 12: Aksesibilitas Transportasi Publik Kota",
    "context": "Satu kota atau kawasan perkotaan pilihan Anda yang memiliki layanan transportasi publik berjejak rute, misalnya bus kota, bus rapid transit, atau angkutan perkotaan dengan koridor yang terpetakan pada OpenStreetMap.",
    "problem": "Aksesibilitas transportasi publik sering dibahas tanpa peta yang dapat diperiksa ulang. Ekstrak jaringan dan rute transportasi publik dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), misalnya relasi dengan tag route=bus dan tag sejenis beserta titik halte, lalu susun peta akses halte dengan buffer jarak tempuh kaki berkelas sederhana (misalnya 400 m dan 800 m) di atas areal permukiman. Kaitkan hasil secara kualitatif dengan prinsip umum penataan ruang sebagaimana diatur dalam UU 26/2007 tentang Penataan Ruang, serta gunakan konteks penduduk dan statistik kota dari BPS (bps.go.id) bila diperlukan. Peta yang dihasilkan menggambarkan aksesibilitas fisik berbasis kelengkapan pemetaan terbuka, bukan mutu layanan transportasi, dan tidak boleh memuat angka layanan di luar sumber resmi yang disitasi.",
    "objectives": [
        "Mengekstrak relasi rute dan titik halte transportasi publik dari OpenStreetMap melalui Overpass Turbo, lalu memverifikasi sampel koordinat terhadap citra basemap",
        "Membangun zona akses berkelas terhadap halte sebagai perkiraan jarak tempuh kaki pada CRS meter",
        "Menghitung areal permukiman per zona akses dan merangkum cakupan layanan per kecamatan dalam tabel",
        "Memetakan jaringan koridor beserta halte untuk menggambarkan keterhubungan antarkoridor secara kualitatif",
        "Menyusun peta aksesibilitas beserta narasi prinsip tata ruang dan keterbatasan data yang jujur"
    ],
    "datasets": ["osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk relasi route=bus serta tag sejenis dan titik halte (misalnya highway=bus_stop atau public_transport=platform), lalu simpan geometri rute dan titik halte secara terpisah",
        "Verifikasi sampel halte terhadap basemap dan catat halte yang tidak beraspal, bergeser, atau meragukan",
        "Buat buffer berkelas (misalnya 400 m dan 800 m) terhadap halte pada CRS meter dan tegaskan bahwa buffer bukan waktu tempuh",
        "Overlay zona akses dengan areal permukiman (misalnya landuse=residential), lalu ringkas luas terlayani per kecamatan dalam tabel",
        "Susun layout dua peta sejajar (jaringan rute dan zona akses halte) dengan legenda, sumber data, dan lisensi yang lengkap"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: buffer merupakan jarak lurus (euclidiana), bukan waktu tempuh atau jaringan pejalan kaki sesungguhnya, sedangkan kelengkapan data rute dan halte OpenStreetMap bervariasi antarkota sehingga peta menggambarkan aksesibilitas fisik berbasis pemetaan, bukan mutu layanan transportasi",
        "Dilarang memuat headway, kapasitas angkut, tarif, atau statistik layanan resmi lain tanpa sitasi publikasi resmi; data penduduk dan statistik kota bila digunakan wajib bersumber dari BPS (bps.go.id)",
        "Kaitan dengan kebijakan penataan ruang hanya boleh dibahas secara kualitatif dengan merujuk prinsip umum UU 26/2007 tentang Penataan Ruang, tanpa mengutip pasal spesifik",
        "Wajib mencantumkan sumber data dan lisensi ODbL untuk OpenStreetMap; karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": ["Kejelasan metode", "Kejujuran keterbatasan", "Mutu kartografis", "Relevansi interpretasi"],
    "featuredSubmissions": []
}

NEW_CHALLENGES = [TANTANGAN_11, TANTANGAN_12]
ID_BARU = {c["id"] for c in NEW_CHALLENGES}
JUMLAH_AKHIR = 12

# Token dataset yang sudah dipakai entri lama; token baru tidak boleh di luar ini
TOKEN_DATASET_DIIZINKAN = {
    "osm", "landsat", "sentinel2", "big-demnas", "esa-worldcover",
    "usgs-landsat", "openaq", "bmkg"
}

POLA_JUDUL = re.compile(r"^Tantangan (\d+): .+$")


def validasi_baru(c, model):
    """Skema, urutan kunci, dan tipe nilai wajib identik dengan entri model."""
    assert list(c.keys()) == list(model.keys()), (
        "Urutan/kunci schema tidak cocok untuk %s: %s" % (c["id"], list(c.keys()))
    )
    for k in model.keys():
        assert type(c[k]) is type(model[k]), (
            "Tipe nilai beda pada %s.%s" % (c["id"], k)
        )
        if isinstance(model[k], list):
            for item in c[k]:
                assert isinstance(item, str), "Item bukan string pada %s.%s" % (c["id"], k)
    assert isinstance(c["id"], str) and c["id"]
    m = POLA_JUDUL.match(c["title"])
    assert m, "Judul tidak mengikuti pola 'Tantangan N: ...' -> %r" % c["title"]
    assert isinstance(c["context"], str) and c["context"]
    assert isinstance(c["problem"], str) and c["problem"]
    assert isinstance(c["objectives"], list) and len(c["objectives"]) >= 4
    assert isinstance(c["datasets"], list) and c["datasets"]
    token_tak_kenal = set(c["datasets"]) - TOKEN_DATASET_DIIZINKAN
    assert not token_tak_kenal, "Token dataset tidak dikenal: %s" % token_tak_kenal
    assert isinstance(c["software"], list) and c["software"]
    assert isinstance(c["methodologySuggestions"], list) and c["methodologySuggestions"]
    assert isinstance(c["rules"], list) and len(c["rules"]) >= 4
    assert c["deadline"] is None
    assert isinstance(c["criteria"], list) and len(c["criteria"]) == 4
    assert c["featuredSubmissions"] == []
    # NOL em dash dan en dash pada seluruh nilai string entri baru
    def telusuri(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "Dash terlarang pada %s" % c["id"]
        elif isinstance(x, list):
            for item in x:
                telusuri(item)
    telusuri(c)


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, dict) and list(data.keys()) == ["challenges"]
    chals = data["challenges"]
    lama = list(chals)
    if len(lama) != 10:
        # Jalankan ulang setelah entri sudah pernah ditambahkan (idempoten)
        assert len(lama) == JUMLAH_AKHIR and all(
            c["id"] in ID_BARU for c in lama[-2:]
        ), "Kondisi berkas tidak terduga: %d entri" % len(lama)
        print("Entri sudah pernah ditambahkan; memverifikasi ulang tanpa menambah.")

    # Skema model: entri terakhir (chal-waste-green-space) dicari berdasarkan id
    by_id = {c["id"]: c for c in chals}
    model = by_id.get("chal-waste-green-space")
    assert model is not None, "Entri model chal-waste-green-space tidak ditemukan"

    added = []
    for c in NEW_CHALLENGES:
        validasi_baru(c, model)
        if any(x["id"] == c["id"] for x in chals):
            print("Lewati (id sudah ada):", c["id"])
            continue
        chals.append(c)
        added.append(c["id"])

    # Id unik di seluruh array sebelum menulis
    semua_id = [c["id"] for c in chals]
    assert len(semua_id) == len(set(semua_id)), "Ada id ganda: %s" % semua_id

    # Tulis ulang dengan indent=1 (format berkas yang berlaku) dan ensure_ascii=False, akhiri newline
    tmp_path = PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_path, PATH)

    # Validasi 1: berkas dapat dibaca ulang sebagai JSON
    with open(PATH, encoding="utf-8") as f:
        hasil = json.load(f)
    print("JSON valid")

    # Validasi 2: jumlah wajib 12
    daftar = hasil["challenges"]
    print("Jumlah tantangan =", len(daftar))
    assert len(daftar) == JUMLAH_AKHIR, "Jumlah tantangan harus %d, ditemukan %d" % (
        JUMLAH_AKHIR, len(daftar))

    # Validasi 3: penomoran konsisten dan berurutan Tantangan 1..12
    nomor = []
    for c in daftar:
        m = POLA_JUDUL.match(c["title"])
        assert m, "Pola judul rusak pada %s: %r" % (c["id"], c["title"])
        nomor.append(int(m.group(1)))
    assert nomor == list(range(1, JUMLAH_AKHIR + 1)), "Penomoran tidak berurutan: %s" % nomor
    print("PENOMORAN:", ", ".join("Tantangan %d" % n for n in nomor))

    # Validasi 4: dua entri terakhir adalah tantangan baru dan id unik
    assert [daftar[-2]["id"], daftar[-1]["id"]] == ["chal-precision-agriculture", "chal-public-transport-access"], (
        "Dua entri terakhir salah: %s, %s" % (daftar[-2]["id"], daftar[-1]["id"])
    )
    ids = [c["id"] for c in daftar]
    assert len(ids) == len(set(ids)), "ID ganda setelah menulis"
    print("ID DUA TERAKHIR:", ids[-2], ",", ids[-1])
    print("ID UNIK: YA")

    # Validasi 5: tantangan lama tidak berubah (bandingkan isi yang sudah diurai)
    assert daftar[:10] == lama[:10], "TANTANGAN LAMA BERUBAH!"
    print("TANTANGAN LAMA: TIDAK BERUBAH")

    # Validasi 6: skema seluruh entri konsisten dengan entri model (kunci + tipe)
    model_keys = list(model.keys())
    for c in daftar:
        assert list(c.keys()) == model_keys, "Kunci menyimpang pada %s" % c["id"]
        for k in model_keys:
            assert type(c[k]) is type(model[k]), "Tipe beda pada %s.%s" % (c["id"], k)
        assert c["deadline"] is None and c["featuredSubmissions"] == []
    print("SKEMA + TIPE + deadline null + featuredSubmissions kosong: KONSISTEN")

    # Validasi 7: em dash (U+2014) dan en dash (U+2013) pada seluruh berkas
    with open(PATH, encoding="utf-8") as f:
        text = f.read()
    lokasi = []
    for i, line in enumerate(text.split("\n"), start=1):
        for ch, nama in ((chr(0x2014), "EM DASH"), (chr(0x2013), "EN DASH")):
            if ch in line:
                lokasi.append("baris %d: %s -> %r" % (i, nama, line.strip()[:80]))
    if lokasi:
        print("DITEMUKAN KARAKTER TERLARANG:")
        for l in lokasi:
            print(" ", l)
    else:
        print("EM DASH: NOL")
        print("EN DASH: NOL")

    if not added:
        print("CATATAN: tidak ada entri baru yang ditambahkan (id sudah ada).")
    else:
        print("DITAMBAHKAN:", ", ".join(added))
    return 0 if not lokasi else 1


if __name__ == "__main__":
    sys.exit(main())
