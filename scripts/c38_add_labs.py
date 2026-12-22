# -*- coding: utf-8 -*-
"""
C-38: menambahkan 2 lab baru ke content/curated/labs.json.

Lab yang ditambahkan:
1. python-rasterio-01-baca-raster : Membaca Raster dengan Rasterio pada Python
2. qgis-statistik-spasial         : Statistik Spasial Dasar pada QGIS

Skrip ini membaca labs.json, menambahkan 2 lab di akhir array "labs",
menulis ulang berkas dengan indent=1 dan ensure_ascii=False (menyesuaikan
format berkas yang sudah ada, konsisten dengan skrip c33_add_labs.py), lalu
memvalidasi hasil: json round-trip, keunikan id, kesetaraan kunci dengan
entri lama, larangan em dash (U+2014) dan en dash (U+2013) pada setiap
string, konsistensi identifier dataset terhadap datasets.json, serta
referensi id lab pada prerequisites.
"""

import json
import re
import sys

LABS_PATH = "/home/z/my-project/content/curated/labs.json"
DATASETS_PATH = "/home/z/my-project/content/curated/datasets.json"

# ---------------------------------------------------------------------------
# Lab baru 1: Membaca Raster dengan Rasterio pada Python
# ---------------------------------------------------------------------------

LAB_RASTERIO = {
    "id": "python-rasterio-01-baca-raster",
    "title": "Membaca Raster dengan Rasterio pada Python",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["Python", "Rasterio", "Jupyter"],
    "objectives": [
        "Menyiapkan lingkungan Python dan menginstal Rasterio beserta NumPy melalui pip atau conda",
        "Membuka dataset raster dengan rasterio.open() serta menelaah metadata, CRS, transform, dan bounds",
        "Membaca nilai band ke array NumPy dengan dataset.read() dan menangani nilai nodata",
        "Menggunakan context manager with serta rasterio.Env dan menutup dataset dengan benar",
        "Menjelaskan kaitan antara transform, resolusi piksel, dan koordinat peta pada raster yang dibaca",
    ],
    "scenario": "Anda menerima satu tile DEM untuk wilayah kajian tugas akhir Anda dalam format GeoTIFF, dan laporan meminta ringkasan teknis berkas tersebut: dimensi, resolusi, CRS, cakupan koordinat, dan rentang nilai elevasi. Pemeriksaan semacam ini juga akan diulang untuk banyak berkas pada bab berikutnya, sehingga dilakukan secara terprogram dengan Rasterio pada Python dan didokumentasikan sebagai notebook, bukan pemeriksaan klik satu kali pada perangkat lunak desktop. Anda diminta membaca raster, merangkum karakteristiknya, menampilkan cuplikannya, dan mencatat batasan bacaan Anda.",
    "prerequisites": [
        "Pemahaman dasar Python: fungsi print, tipe data, dan array NumPy tingkat dasar",
        "Konsep CRS dan resolusi piksel dari lab qgis-04-crs atau lab qgis-10-raster-intro dipersilakan, tetapi tidak wajib",
    ],
    "dataset": "Satu berkas raster GeoTIFF untuk latihan, misalnya satu tile DEM Nasional (DEMNAS) dari BIG yang tersedia pada portal tanahair.indonesia.go.id dengan resolusi sekitar 8 meter (identifier katalog data TerraOS: big-demnas), atau satu band citra Landsat 30 meter dari USGS Earth Explorer pada earthexplorer.usgs.gov (identifier katalog data TerraOS: landsat); pilih tile atau potongan kecil di wilayah yang Anda kenal agar pembacaan, statistik, dan visualisasi berjalan ringan.",
    "steps": [
        "Siapkan lingkungan Python terpisah: pada terminal jalankan python -m venv .venv lalu aktifkan (.venv/Scripts/activate pada Windows PowerShell; source .venv/bin/activate pada Linux/macOS), atau gunakan conda: conda create -n gis python=3.11 kemudian conda activate gis. Lingkungan terpisah mencegah konflik dengan paket sistem.",
        "Instal pustaka: pip install rasterio numpy jupyter, atau jalur yang lebih stabil untuk berkas raster: conda install -c conda-forge rasterio numpy jupyter karena Rasterio bergantung pada pustaka GDAL yang lebih mudah diperoleh melalui conda-forge. Verifikasi dengan python -c 'import rasterio; print(rasterio.__version__)' dan catat versi di buku kerja Anda.",
        "Jalankan jupyter lab, buat notebook baru, dan tulis import rasterio serta import numpy as np pada sel pertama; unduh satu raster latihan (tile DEMNAS atau satu band Landsat sesuai bagian dataset) dan simpan pada folder data/ dengan nama tanpa spasi, misalnya dem_tile.tif.",
        "Buka dataset dengan rasterio.open('data/dem_tile.tif') dan simpan sebagai src; telaah metadata melalui src.meta dan src.profile yang memuat driver, dtype, width, height, count, crs, dan transform; perhatikan bahwa objek dataset ini baru menyimpan metadata, piksel belum dimuat seluruhnya ke memori sampai Anda memanggil read.",
        "Telaah georeferensi: cetak src.crs untuk mengenal sistem koordinat berkas (misalnya EPSG:4326 pada tile DEMNAS), src.transform untuk matriks afin yang memuat resolusi piksel dan koordinat titik asal, serta src.bounds untuk batas koordinat kiri, bawah, kanan, atas; hubungkan komponen transform dengan width dan height sehingga Anda dapat menjelaskan cakupan wilayah berkas dalam satuan CRS-nya.",
        "Baca band ke NumPy: band1 = src.read(1); periksa band1.shape dan band1.dtype, lalu hitung ringkasan nilai untuk DEM seperti band1.min(), band1.max(), dan band1.mean(); bandingkan dengan src.read() tanpa argumen yang mengembalikan array tiga dimensi berbentuk (band, baris, kolom) bila berkasnya multispektral; baca pula dengan src.read(1, masked=True) sehingga nilai nodata menjadi mask dan tidak ikut mengacaukan statistik.",
        "Kenali context manager lingkungan kerja: dokumentasi Rasterio memperkenalkan rasterio.Env sebagai context manager yang mengatur lingkungan kerja driver GDAL, misalnya menerapkan opsi konfigurasi GDAL hanya dalam blok tertentu; praktikkan pola with rasterio.open(...) as src: sebagai pola baku, jalankan selnya, lalu sengaja buka nama berkas yang salah dan biasakan membaca pengecualian yang dikeluarkan Rasterio.",
        "Tutup dataset secara sadar: bila membuka tanpa pola with, panggil src.close() setelah selesai dan periksa atribut src.closed yang bernilai True setelah dataset ditutup; bandingkan pola with dengan pola manual yang menuntut pemanggilan close, dan catat risiko dataset dibiarkan terbuka pada notebook yang panjang; jadikan pola with kebiasaan baku pada seluruh notebook Anda.",
        "Visualisasi sederhana dan penyusunan keluaran: tampilkan band dengan matplotlib.pyplot melalui imshow(band1) untuk gambar cepat, atau rasterio.plot.show(src) yang memakai transform sehingga sumbu gambar berada dalam koordinat peta; tambahkan judul dan colorbar, simpan notebook, lalu catat ringkasan teknis berkas (dimensi, resolusi, CRS, bounds, rentang nilai) sebagai bahan laporan.",
    ],
    "scientificExplanation": "Rasterio adalah pustaka Python untuk membaca dan menulis data raster geospasial yang bekerja di atas pustaka GDAL: rasterio.open() mengembalikan objek dataset yang menyimpan metadata (driver, dimensi, jumlah band, dtype, CRS, transform) tanpa memuat seluruh piksel, sedangkan dataset.read() mengambil band sebagai array NumPy secara tertunda sehingga pembacaan dapat dibatasi band, jendela, atau bentuk keluaran tertentu. Transform adalah matriks afin enam angka yang memetakan indeks piksel (kolom, baris) ke koordinat peta dan menentukan resolusi serta orientasi berkas, bounds diturunkan dari transform dan dimensi, sedangkan CRS menjelaskan sistem koordinat yang dirujuk; ketiganya harus dibaca bersama karena angka piksel tanpa CRS dan transform tidak bermakna geografis. Context manager adalah pola baku Rasterio: with rasterio.open(...) menjamin dataset ditutup segera setelah blok selesai atau galat terjadi, dan rasterio.Env bekerja senada pada lingkungan GDAL dengan menerapkan konfigurasi hanya dalam blok itu; pola ini mencegah berkas terkunci dan memori menumpuk. Nilai nodata dikelola melalui atribut dataset dan argumen masked pada read, yang menghasilkan masked array NumPy sehingga statistik seperti minimum, maksimum, dan rata-rata dihitung hanya atas piksel valid.",
    "expectedOutput": "Notebook Jupyter yang berjalan mulus dari sel pertama sampai terakhir berisi pembukaan raster, cetakan metadata (profile), CRS, transform, dan bounds, ringkasan statistik satu band (bentuk array, tipe data, nilai minimum, maksimum, dan rata-rata), satu gambar band dengan sumbu koordinat peta, bukti dataset tertutup (src.closed bernilai True), serta catatan ringkasan teknis berkas siap ditempel ke laporan.",
    "commonMistakes": [
        "Membuka dataset tanpa pola with dan lupa memanggil close sehingga berkas tetap terkunci dan memori menumpuk pada notebook panjang",
        "Mengira rasterio.open memuat seluruh piksel ke memori, padahal piksel baru dibaca saat dataset.read() dipanggil",
        "Menghitung statistik tanpa menangani nodata sehingga nilai pola nodata ikut terhitung pada minimum, maksimum, atau rata-rata",
        "Mengartikan indeks baris dan kolom array NumPy sebagai bujur dan lintang tanpa memakai transform dan CRS",
        "Menginstal Rasterio dengan campuran pip dan conda pada satu lingkungan sehingga ketergantungan GDAL rusak",
    ],
    "troubleshooting": [
        "Instalasi Rasterio gagal karena GDAL: gunakan conda-forge atau perbarui pip agar roda bawaan tersedia, dan jangan campur pip dengan conda pada satu lingkungan.",
        "rasterio.open gagal membuka berkas: periksa path relatif terhadap direktori kerja notebook, pastikan berkas tidak rusak, dan pastikan formatnya didukung driver GDAL.",
        "Array berisi nilai ekstrem yang tidak masuk akal: itu kemungkinan pola nodata; bandingkan dengan src.nodatavals dan baca ulang dengan src.read(1, masked=True).",
        "Hasil imshow tampak terbalik atau sumbunya salah: imshow tidak mengetahui georeferensi; gunakan rasterio.plot.show yang memakai transform agar sumbu mengikuti koordinat peta.",
    ],
    "challenge": "Baca dua raster berbeda di wilayah yang sama (misalnya tile DEMNAS dan satu band Landsat), bandingkan dimensi, jumlah band, dtype, transform, CRS, dan bounds keduanya dalam satu tabel kecil, tampilkan keduanya dengan rasterio.plot.show pada sel terpisah, lalu tulis satu paragraf tentang perbedaan karakter kedua raster serta alasan resolusi dan cakupannya tidak sama.",
    "assessment": "Jelaskan apa yang disimpan objek dataset hasil rasterio.open dan mengapa piksel tidak langsung dimuat; uraikan makna transform dan kaitannya dengan resolusi serta koordinat peta; tunjukkan cara membaca satu band ke array NumPy beserta penanganan nodata; dan bandingkan pola with rasterio.open(...) as src dengan pembukaan manual yang menuntut pemanggilan close.",
    "references": [
        "Dokumentasi resmi Rasterio: Quickstart (rasterio.readthedocs.io)",
        "Dokumentasi resmi Rasterio: Topics Datasets dan Topics Reading (rasterio.readthedocs.io)",
        "Dokumentasi resmi Rasterio: Topics Configuration untuk context manager rasterio.Env (rasterio.readthedocs.io)",
        "Dokumentasi resmi Rasterio: Topics Plotting (rasterio.readthedocs.io)",
        "Dokumentasi resmi NumPy (numpy.org)",
        "Portal DEMNAS BIG: tanahair.indonesia.go.id; citra Landsat: EarthExplorer USGS (earthexplorer.usgs.gov)",
    ],
}

# ---------------------------------------------------------------------------
# Lab baru 2: Statistik Spasial Dasar pada QGIS
# ---------------------------------------------------------------------------

LAB_QGIS_STATS = {
    "id": "qgis-statistik-spasial",
    "title": "Statistik Spasial Dasar pada QGIS",
    "difficulty": "menengah",
    "minutes": 65,
    "software": ["QGIS"],
    "objectives": [
        "Menjalankan algoritma Basic statistics for fields untuk merangkum nilai minimum, maksimum, rata-rata, median, dan simpangan baku atribut numerik",
        "Menghitung pusat rata-rata (mean center) dengan algoritma Mean coordinate(s), termasuk versi berbobot dan versi per kategori",
        "Menurunkan standard distance dari kolom koordinat X dan Y menggunakan statistik kolom",
        "Membandingkan statistik keseluruhan dengan statistik per kategori melalui algoritma Statistics by categories",
        "Menguraikan makna dan batasan ringkasan statistik spasial sederhana pada peta dan laporan",
    ],
    "scenario": "Tim penelitian Anda telah memetakan titik lokasi fasilitas pada satu wilayah kota dan kini diminta memberi gambaran awal sebarannya dalam satu halaman ringkasan: kecenderungan lokasi pusat, seberapa menyebar titik dari pusat itu, dan ringkasan angka atribut seperti kapasitas atau luas. Anda diminta menghitung statistik spasial dasar tersebut di QGIS dengan alat baku Processing, menggambarkan pusat dan lingkaran standard distance pada peta, serta menjelaskan batasan interpretasi ringkasan semacam ini kepada pembaca non teknis.",
    "prerequisites": [
        "Lab qgis-08-attributes selesai atau terbiasa bekerja dengan tabel atribut dan field calculator",
        "Memahami konsep CRS proyeksi meter dari lab qgis-04-crs",
        "Lab qgis-overpass-data selesai bila memakai titik fasilitas dari OpenStreetMap",
    ],
    "dataset": "Satu layer titik dengan satu kolom atribut numerik (misalnya kapasitas) dan satu kolom kategori untuk pembandingan: titik fasilitas dari OpenStreetMap hasil lab qgis-overpass-data (identifier katalog data TerraOS: osm, wajib atribusi dan mematuhi ketentuan ODbL) atau titik hasil digitasi sendiri; simpan sebagai GeoPackage, proyeksikan ke CRS proyeksi meter sesuai lab qgis-04-crs, dan pilih wilayah kecil agar pengujian cepat.",
    "steps": [
        "Siapkan layer titik: muat layer melalui Layer > Add Layer > Add Vector Layer, buka tabel atribut, pastikan ada satu kolom numerik untuk statistik dan satu kolom kategori, lalu pastikan CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs karena mean center dan standard distance dihitung dalam satuan peta.",
        "Jalankan Basic statistics for fields: buka Processing Toolbox, cari algoritma itu pada kelompok Vector analysis (menu bawaan Vector > Analysis Tools juga tersedia), pilih layer dan kolom numerik, jalankan, lalu buka hasilnya melalui Processing > Results viewer; catat Count, Minimum, Maximum, Mean, Median, Standard deviation, dan Sum untuk kolom pilihan Anda.",
        "Baca hasil secara kritis: bandingkan mean dengan median untuk menandai kecondongan sebaran nilai, periksa Range, dan cocokkan Count dengan jumlah fitur; ulangi algoritma pada kolom kategori bertipe teks untuk melihat bahwa jenis statistik yang dihitung QGIS menyesuaikan tipe kolom.",
        "Tambahkan kolom koordinat: pastikan layer dalam CRS meter, lalu gunakan field calculator untuk membuat kolom x berisi $x dan kolom y berisi $y; dua kolom ini menjadi bahan menurunkan standard distance pada langkah berikutnya.",
        "Hitung mean center: jalankan Mean coordinate(s) pada kelompok Vector analysis dengan layer titik Anda dan amati satu titik pusat hasil; ulangi dengan Weight field berupa kolom numerik dan bandingkan pergeseran pusatnya; ulangi pula dengan Unique ID field diisi kolom kategori sehingga menghasilkan satu pusat untuk tiap kategori sebagaimana dijelaskan pada dokumentasi algoritma.",
        "Turunkan standard distance: dari langkah empat ambil nilai rata-rata kolom x dan y, buat kolom baru bernama kuadrat_jarak berisi (x dikurangi rata-rata x) dikuadratkan ditambah (y dikurangi rata-rata y) dikuadratkan melalui field calculator, jalankan Basic statistics for fields pada kolom itu, lalu hitung akar dari Sum dibagi Count; angka itulah standard distance, yaitu jarak standar titik terhadap mean center.",
        "Gambarkan ringkasan pada peta: muat layer mean center di atas layer titik, lalu buat lingkaran berpusat di titik itu dengan radius sebesar standard distance memakai algoritma buffer dalam satuan meter (praktik buffer mengikuti lab qgis-05-buffer); bandingkan lingkaran standard distance dengan sebaran titik sesungguhnya dan catat bagian wilayah yang berada di luar lingkaran.",
        "Bandingkan per kategori: jalankan Statistics by categories untuk merangkum kolom numerik per kategori, bandingkan pusat per kategori dari langkah lima dengan pusat keseluruhan, dan catat kategori dengan pusat paling menyimpang; renungkan apakah perbedaan itu mencerminkan pola nyata atau sekadar perbedaan jumlah titik per kategori.",
        "Susun ringkasan laporan: satu tabel statistik (minimum, maksimum, rata-rata, median, simpangan baku), satu peta dengan mean center dan lingkaran standard distance, atribusi sumber data bila memakai OpenStreetMap, serta paragraf batasan yang menyatakan bahwa satu titik dan satu lingkaran menyederhanakan sebaran dan tidak menunjukkan bentuk, arah, atau klaster sebaran.",
    ],
    "scientificExplanation": "Mean center adalah titik rata-rata koordinat: nilai x dan y seluruh titik dirata-ratakan, sehingga algoritma Mean coordinate(s) pada QGIS menghitung pusat massa geometri input dengan opsi bobot dan pengelompokan menurut kolom kategori. Standard distance adalah padanan dua dimensi dari simpangan baku, yaitu akar dari jumlah kuadrat jarak setiap titik terhadap mean center dibagi jumlah titik; karena kelompok Vector analysis pada QGIS tidak menyediakan algoritma khusus bernama standard distance, nilai itu diturunkan secara transparan dari statistik kolom koordinat sehingga pengguna memahami rumusnya, bukan hanya tombolnya. Algoritma Basic statistics for fields merangkum satu kolom dengan statistik yang menyesuaikan tipe kolom; untuk kolom numerik dihasilkan antara lain Count, Minimum, Maximum, Sum, Mean, Median, dan Standard deviation, yang dapat dikeluarkan sebagai tabel maupun berkas HTML dan dibuka melalui Processing Results viewer. Pasangan mean center dan standard distance meringkas lokasi dan penyebaran ke dalam satu titik dan satu lingkaran: sangat sensitif terhadap pencilan dan kelengkapan data, tidak menangkap bentuk sebaran, dan harus dibaca sebagai gambaran awal, bukan analisis klaster; algoritma Nearest neighbour analysis pada kelompok yang sama dapat menjadi pembanding tahap lanjut.",
    "expectedOutput": "Tabel ringkasan statistik kolom numerik (Count, Minimum, Maximum, Mean, Median, Standard deviation, Sum), layer titik mean center keseluruhan, versi berbobot, dan versi per kategori, angka standard distance beserta catatan langkah perhitungannya, satu peta berisi titik pusat dan lingkaran standard distance, tabel Statistics by categories, serta paragraf batasan interpretasi.",
    "commonMistakes": [
        "Menghitung mean center dan standard distance saat layer masih CRS derajat sehingga hasil jarak tidak bermakna fisik",
        "Mengabaikan pencilan: satu titik jauh dapat menggeser mean center dan membesarkan standard distance tanpa terlihat pada tabel statistik",
        "Membaca rata-rata dan median sebagai angka yang selalu hampir sama tanpa memeriksa kecondongan sebaran nilai",
        "Lupa mengisi Unique ID field saat ingin pusat per kategori sehingga QGIS hanya menghasilkan satu titik untuk seluruh layer",
        "Menginterpretasikan lingkaran standard distance sebagai batas wilayah yang memuat semua titik, padahal banyak titik dapat berada di luar lingkaran",
    ],
    "troubleshooting": [
        "Algoritma tidak ditemukan: pastikan provider QGIS aktif pada pengaturan Processing dan ketik nama persis seperti di Processing Toolbox (Basic statistics for fields, Mean coordinate(s), Statistics by categories).",
        "Kolom $x dan $y berisi derajat: layer masih CRS geografis; reproyeksikan melalui klik kanan layer > Export > Save Features As dengan CRS proyeksi meter sebelum menghitung.",
        "Hasil Basic statistics tidak muncul: buka Processing > Results viewer dan pastikan keluaran HTML maupun tabel tidak diatur Skip Output pada dialog algoritma.",
        "Angka standard distance tidak masuk akal: periksa kembali nilai rata-rata x dan y yang dipakai pada ekspresi, pastikan kolom koordinat tidak berisi nilai kosong, dan pastikan jumlah fitur lebih dari nol.",
    ],
    "challenge": "Hitung mean center dan standard distance untuk dua kategori berbeda pada data yang sama, gambar kedua lingkaran standard distance pada satu peta dengan simbol yang mudah dibedakan, lalu tulis perbandingan singkat: pusat mana yang lebih menyimpang dari pusat keseluruhan, lingkaran mana yang lebih lebar, dan apa indikasi itu untuk pertanyaan penelitian Anda.",
    "assessment": "Jelaskan statistik apa saja yang dihasilkan Basic statistics for fields untuk kolom numerik dan makna mean, median, serta simpangan baku pada konteks data Anda; uraikan cara Mean coordinate(s) menghitung pusat termasuk opsi bobot dan pengelompokan; dan tunjukkan langkah menurunkan standard distance dari kolom koordinat beserta makna dan batasan lingkaran standard distance pada peta.",
    "references": [
        "QGIS User Guide: algoritma Basic statistics for fields pada kelompok Vector analysis (docs.qgis.org)",
        "QGIS User Guide: algoritma Mean coordinate(s) pada kelompok Vector analysis (docs.qgis.org)",
        "QGIS User Guide: algoritma Statistics by categories pada Processing (docs.qgis.org)",
        "QGIS User Guide: algoritma Nearest neighbour analysis pada kelompok Vector analysis (docs.qgis.org)",
        "Hak cipta dan lisensi OpenStreetMap (ODbL): osm.org/copyright",
    ],
}

NEW_LABS = [LAB_RASTERIO, LAB_QGIS_STATS]

EXPECTED_BEFORE = 21
EXPECTED_AFTER = 23

ALLOWED_DIFFICULTY = {"pemula", "pemula-menengah", "menengah"}

# Identifier dataset yang dipakai pada field dataset (harus ada di datasets.json)
REQUIRED_DATASET_IDS = {
    "python-rasterio-01-baca-raster": ["big-demnas", "landsat"],
    "qgis-statistik-spasial": ["osm"],
}

# Cakupan materi minimum (topic coverage) yang wajib muncul pada teks lab
REQUIRED_TOPICS = {
    "python-rasterio-01-baca-raster": [
        "rasterio.Env", "rasterio.open", "read(1", "transform", "src.crs",
        "src.bounds", "close", "NumPy", "metadata",
    ],
    "qgis-statistik-spasial": [
        "Basic statistics for fields", "Mean coordinate(s)",
        "Statistics by categories", "standard distance", "Median",
        "simpangan baku",
    ],
}

LIST_FIELDS = ("software", "objectives", "prerequisites", "steps",
               "commonMistakes", "troubleshooting", "references")


def iter_strings(obj):
    """Yield semua string secara rekursif dari dict/list bersarang."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            for s in iter_strings(v):
                yield s
    elif isinstance(obj, list):
        for item in obj:
            for s in iter_strings(item):
                yield s


def collect_dataset_ids(path):
    """Kumpulkan semua nilai kunci 'id' pada datasets.json."""
    with open(path, encoding="utf-8") as f:
        catalog = json.load(f)
    ids = set()

    def walk(node):
        if isinstance(node, dict):
            if isinstance(node.get("id"), str):
                ids.add(node["id"])
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(catalog)
    return ids


def validate_lab(lab, template, existing_difficulties):
    lab_id = lab["id"]
    assert list(lab.keys()) == list(template.keys()), \
        "urutan/kunci tidak identik dengan template: %s" % lab_id
    assert isinstance(lab["id"], str) and lab["id"].strip()
    assert isinstance(lab["title"], str) and lab["title"].strip()
    assert lab["difficulty"] in existing_difficulties, \
        "difficulty tidak ada pada nilai eksisting: %s" % lab["difficulty"]
    assert lab["difficulty"] in ALLOWED_DIFFICULTY
    assert isinstance(lab["minutes"], int) and lab["minutes"] > 0
    assert isinstance(lab["software"], list) and all(
        isinstance(s, str) and s.strip() for s in lab["software"])
    assert isinstance(lab["dataset"], str) and lab["dataset"].strip()
    assert isinstance(lab["steps"], list) and len(lab["steps"]) >= 8, \
        "steps terlalu sedikit: %s" % lab_id
    for field in LIST_FIELDS:
        assert isinstance(lab[field], list) and len(lab[field]) >= 1, \
            "field %s kosong: %s" % (field, lab_id)
    for field in ("scenario", "scientificExplanation", "expectedOutput",
                  "challenge", "assessment"):
        assert isinstance(lab[field], str) and lab[field].strip(), \
            "field %s kosong: %s" % (field, lab_id)


def main():
    raw = open(LABS_PATH, encoding="utf-8").read()
    data = json.loads(raw)
    labs = data["labs"]
    before = len(labs)
    assert before == EXPECTED_BEFORE, "jumlah lab awal tidak %d: %d" % (
        EXPECTED_BEFORE, before)
    assert set(data.keys()) == {"labs"}, "kunci tingkat atas berubah"

    # Pastikan penulisan ulang dengan indent=1 + ensure_ascii=False stabil
    assert json.dumps(data, indent=1, ensure_ascii=False) + "\n" == raw, \
        "format berkas tidak stabil terhadap json.dumps(indent=1)"

    # Semua lab eksisting wajib punya kunci dan urutan yang sama
    key_order = list(labs[0].keys())
    for lab in labs:
        assert list(lab.keys()) == key_order, "kunci lab eksisting berbeda: %s" % lab["id"]

    # Keunikan id
    ids_before = [l["id"] for l in labs]
    assert len(ids_before) == len(set(ids_before)), "id eksisting duplikat"
    for lab in NEW_LABS:
        assert lab["id"] not in ids_before, "id sudah ada: %s" % lab["id"]

    # Nilai difficulty yang teramati
    existing_difficulties = {l["difficulty"] for l in labs}

    # Validasi struktur tiap lab baru
    for lab in NEW_LABS:
        validate_lab(lab, labs[0], existing_difficulties)

    # Batas menit sesuai spesifikasi tugas
    assert 60 <= LAB_RASTERIO["minutes"] <= 75
    assert 60 <= LAB_QGIS_STATS["minutes"] <= 70
    assert "Python" in LAB_RASTERIO["software"] and "Rasterio" in LAB_RASTERIO["software"]
    assert LAB_QGIS_STATS["software"] == ["QGIS"]

    # Larangan em dash dan en dash pada SETIAP string lab baru
    for lab in NEW_LABS:
        for s in iter_strings(lab):
            assert "\u2014" not in s, "em dash pada string lab %s: %r" % (lab["id"], s[:80])
            assert "\u2013" not in s, "en dash pada string lab %s: %r" % (lab["id"], s[:80])

    # Cakupan materi minimum
    for lab in NEW_LABS:
        joined = " ".join(iter_strings(lab))
        for topic in REQUIRED_TOPICS[lab["id"]]:
            assert topic in joined, "topik wajib tidak ditemukan (%s): %s" % (
                lab["id"], topic)

    # Identifier dataset harus konsisten dengan datasets.json
    catalog_ids = collect_dataset_ids(DATASETS_PATH)
    for lab in NEW_LABS:
        for ds_id in REQUIRED_DATASET_IDS[lab["id"]]:
            assert ds_id in catalog_ids, "identifier tidak ada di datasets.json: %s" % ds_id
            assert ds_id in lab["dataset"], \
                "identifier %s tidak disebut pada dataset lab %s" % (ds_id, lab["id"])

    # Prerequisite hanya boleh merujuk id lab yang ada (setelah append)
    all_ids = set(ids_before) | {l["id"] for l in NEW_LABS}
    for lab in NEW_LABS:
        for preq in lab["prerequisites"]:
            refs = set(re.findall(r"[a-z0-9\-]{3,}(?:-[a-z0-9\-]+)+", preq))
            for ref in refs:
                assert ref in all_ids, "prerequisite merujuk id tak dikenal (%s): %s" % (
                    ref, preq)

    # Append di akhir array
    labs.extend(NEW_LABS)
    assert len(labs) == EXPECTED_AFTER, "jumlah lab akhir bukan %d: %d" % (
        EXPECTED_AFTER, len(labs))

    # JSON round-trip dan entri lama tidak berubah
    out = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    reloaded_in_memory = json.loads(out)
    assert reloaded_in_memory == data, "json round-trip tidak identik"
    assert reloaded_in_memory["labs"][:EXPECTED_BEFORE] == json.loads(raw)["labs"], \
        "entri lama berubah"

    # Larangan em dash dan en dash pada SELURUH berkas hasil
    assert out.count("\u2014") == 0, "em dash (U+2014) ditemukan pada berkas hasil"
    assert out.count("\u2013") == 0, "en dash (U+2013) ditemukan pada berkas hasil"

    with open(LABS_PATH, "w", encoding="utf-8") as f:
        f.write(out)

    # Validasi akhir: baca ulang berkas
    reloaded = json.load(open(LABS_PATH, encoding="utf-8"))
    assert len(reloaded["labs"]) == EXPECTED_AFTER
    final_ids = [l["id"] for l in reloaded["labs"]]
    assert len(final_ids) == len(set(final_ids)), "id akhir duplikat"
    final_text = open(LABS_PATH, encoding="utf-8").read()
    em = final_text.count("\u2014")
    en = final_text.count("\u2013")

    print("JSON valid dan round-trip identik")
    print("Jumlah lab: %d (sebelum %d)" % (len(reloaded["labs"]), EXPECTED_BEFORE))
    print("Lab baru 1: %s (%s)" % (NEW_LABS[0]["id"], NEW_LABS[0]["title"]))
    print("Lab baru 2: %s (%s)" % (NEW_LABS[1]["id"], NEW_LABS[1]["title"]))
    print("Keyset lab baru identik dengan eksisting: OK")
    print("ID unik (23): OK")
    print("EM DASH: NOL" if em == 0 else "EM DASH: %d DITEMUKAN" % em)
    print("EN DASH: NOL" if en == 0 else "EN DASH: %d DITEMUKAN" % en)
    return 0


if __name__ == "__main__":
    sys.exit(main())
