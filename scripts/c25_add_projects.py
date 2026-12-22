# -*- coding: utf-8 -*-
"""C-25: tambah 2 proyek baru ke content/curated/projects.json.

Menambahkan dua proyek QGIS (aksesibilitas faskes berbasis jaringan jalan,
dan perubahan tutupan lahan dua waktu) di akhir daftar proyek, lalu
menulis ulang berkas dengan indent=1 dan ensure_ascii=False, disertai
validasi json.load dan pemeriksaan em dash / en dash.
"""

import json
import os
import sys

PATH = "/home/z/my-project/content/curated/projects.json"

PROYEK_FASKES = {
    "id": "proj-faskes-aksesibilitas",
    "title": "Analisis Aksesibilitas Fasilitas Kesehatan Berbasis Jaringan Jalan",
    "category": "Accessibility",
    "difficulty": "lanjutan",
    "hours": 16,
    "problem": "Akses terhadap fasilitas kesehatan memengaruhi kecepatan penanganan kasus dan mutu layanan kesehatan masyarakat, tetapi analisis buffer berbasis jarak lurus sering menyesatkan karena penduduk menempuh perjalanan melalui jaringan jalan. Analisis jaringan memperhitungkan konektivitas jalan sehingga ukuran aksesibilitas lebih dekat dengan kondisi nyata, meskipun tetap bukan model perjalanan yang lengkap.",
    "context": "Pilih satu kabupaten atau kota yang jaringan jalannya relatif lengkap pada OpenStreetMap. Titik fasilitas kesehatan (rumah sakit, puskesmas, klinik) diambil dari OSM melalui Overpass Turbo (overpass-turbo.eu) atau dari portal tanahair.indonesia.go.id, lalu kelengkapannya dicek terhadap daftar fasilitas kesehatan wilayah tersebut. Jaringan jalan sederhana dibangun dari data jalan OSM. Data penduduk per desa dari BPS (bps.go.id) dapat dipakai sebagai konteks beban layanan, bukan sebagai input model utama.",
    "question": "Wilayah mana yang paling jauh dari fasilitas kesehatan bila diukur melalui jaringan jalan, dan seberapa berbeda hasilnya dengan ukuran jarak lurus?",
    "objectives": [
        "Mengambil titik fasilitas kesehatan dari OSM (Overpass Turbo) atau tanahair.indonesia.go.id dan membersihkan atributnya",
        "Membangun jaringan jalan sederhana dari data OSM: pemilihan kelas jalan, pemeriksaan topologi, dan penetapan biaya per segmen",
        "Menjalankan analisis jalan terpendek dan service area dengan algoritma network analysis di QGIS Processing, atau GRASS v.net sebagai alternatif",
        "Menghitung matriks jarak jaringan dari pusat desa atau permukiman ke fasilitas terdekat",
        "Membandingkan hasil jaringan dengan buffer euclidean dan distance matrix sebagai pembanding",
        "Mengidentifikasi wilayah dengan aksesibilitas terburuk dan menuliskan keterbatasan data jaringan maupun fasilitas"
    ],
    "skills": [
        "gis-analysis",
        "gis-query",
        "cartography",
        "data-quality"
    ],
    "prerequisites": [
        "Lab qgis-05-buffer",
        "Lab qgis-08-attributes"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS (Processing: network analysis atau GRASS)"
    ],
    "workflow": [
        "Unduh titik fasilitas kesehatan dan jaringan jalan untuk area kajian (Overpass Turbo dengan filter misalnya amenity=hospital, amenity=clinic, amenity=doctors, atau POI dari tanahair.indonesia.go.id)",
        "Filter kelas jalan yang relevan, jadikan satu layer garis pada CRS meter, dan periksa sambungan jaringan (mis. dengan Topology Checker dan algoritma Snap geometries)",
        "Tetapkan biaya per segmen (panjang segmen, atau kecepatan sederhana per kelas jalan) dan dokumentasikan pilihan tersebut",
        "Jalankan Shortest path (point to point) dan Service area (from layer) dari Processing Toolbox QGIS, atau v.net.distance dan v.net.iso pada GRASS",
        "Hitung jarak jaringan dari pusat desa atau permukiman ke fasilitas terdekat, lalu bandingkan dengan buffer euclidean dan distance matrix",
        "Petakan wilayah dengan jarak jaringan terjauh, tumpangkan jumlah penduduk per desa dari BPS sebagai konteks, dan susun laporan keterbatasan"
    ],
    "methodology": "Analisis jaringan sederhana berbasis jarak (atau biaya kecepatan manual per kelas jalan) menggunakan algoritma service area dan shortest path pada QGIS Processing, dengan GRASS v.net sebagai alternatif. Buffer euclidean dan distance matrix dihitung sebagai pembanding untuk menunjukkan bias jarak lurus. Proyek ini bukan model akses lengkap yang memperhitungkan moda transportasi, jam layanan, dan kondisi jalan.",
    "limitations": "Kelengkapan OSM terhadap jalan dan fasilitas berbeda antarwilayah sehingga hasil tidak dapat digeneralisasi tanpa pemeriksaan; koreksi topologi sederhana tidak menjamin jaringan bebas galat; biaya kecepatan ditetapkan manual, bukan dari data lalu lintas; ukuran jarak jaringan bukan waktu tempuh nyata dan tidak memperhitungkan moda, medan, serta kapasitas layanan fasilitas.",
    "deliverables": [
        "Peta service area dan wilayah terjauh dari fasilitas kesehatan",
        "Tabel matriks jarak jaringan per desa atau permukiman",
        "Perbandingan jarak jaringan dan jarak lurus (buffer atau distance matrix)",
        "Laporan metode, keputusan biaya jaringan, dan keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Jaringan jalan dibangun dan topologinya diperiksa",
            "weight": 25
        },
        {
            "criterion": "Service area dan jarak jaringan dihitung benar",
            "weight": 25
        },
        {
            "criterion": "Pembanding buffer atau distance matrix dilakukan",
            "weight": 20
        },
        {
            "criterion": "Identifikasi wilayah terjauh logis dan terpetakan",
            "weight": 15
        },
        {
            "criterion": "Dokumentasi keputusan dan keterbatasan jujur",
            "weight": 15
        }
    ],
    "references": [
        "OpenStreetMap (openstreetmap.org) dan Overpass Turbo (overpass-turbo.eu)",
        "Portal tanahair.indonesia.go.id (BIG)",
        "Data penduduk per desa BPS (bps.go.id)",
        "Dokumentasi algoritma Processing QGIS (docs.qgis.org)"
    ]
}

PROYEK_LULC = {
    "id": "proj-lulc-change",
    "title": "Analisis Perubahan Tutupan Lahan Dua Waktu dengan Tabel Transisi",
    "category": "Environmental Geography",
    "difficulty": "lanjutan",
    "hours": 18,
    "problem": "Perubahan tutupan lahan, misalnya lahan pertanian yang berubah menjadi areal terbangun, berdampak pada pangan, hidrologi, dan tata ruang, tetapi perbandingan dua peta kategori sering berhenti pada luas tiap kelas tanpa tabel transisi. Aljabar raster dua waktu menghasilkan kode transisi yang menjelaskan dari kelas apa ke kelas apa perubahan terjadi, sehingga arah perubahan dapat diinterpretasikan secara eksplisit.",
    "context": "Pilih satu wilayah yang Anda yakini mengalami perubahan lahan, misalnya pinggiran kota yang berkembang atau areal perkebunan yang meluas. Dua peta tutupan lahan dua tanggal dapat diperoleh dari ESA WorldCover tahun 2020 dan 2021 (esa-worldcover.org), atau diklasifikasi sendiri dari dua citra Sentinel-2 dua periode yang diunduh melalui Copernicus Data Space Ecosystem (dataspace.copernicus.eu) dengan plugin Semi-Automatic Classification (SCP) di QGIS.",
    "question": "Dari kelas tutupan lahan apa ke kelas apa perubahan terjadi di wilayah X antara dua tanggal, dan apa arti arah perubahan tersebut bagi penggunaan lahan wilayah itu?",
    "objectives": [
        "Memperoleh dua peta tutupan lahan dua tanggal: WorldCover dua tahun, atau klasifikasi SCP dari dua citra Sentinel-2",
        "Menyelaraskan kelas, sistem koordinat, resolusi, dan cakupan kedua raster sebelum aljabar raster",
        "Menjalankan deteksi perubahan dengan Raster Calculator berupa kode transisi dari pasangan kelas lama dan kelas baru",
        "Menyusun tabel transisi sederhana: luas per pasangan kelas dan prosentase terhadap luas wilayah",
        "Menginterpretasi arah perubahan utama (mis. pertanian menjadi terbangun) beserta lokasinya",
        "Menuliskan keterbatasan: akurasi klasifikasi, piksel campuran, dan perbedaan definisi kelas antarproduk"
    ],
    "skills": [
        "remote-sensing",
        "gis-analysis",
        "cartography",
        "data-quality"
    ],
    "prerequisites": [
        "Lab qgis-10-raster-intro",
        "Lab qgis-08-attributes"
    ],
    "datasets": [
        "copernicus-land",
        "sentinel2"
    ],
    "software": [
        "QGIS (plugin SCP bila klasifikasi mandiri)"
    ],
    "workflow": [
        "Tetapkan wilayah kajian dan dua tanggal; unduh tile WorldCover 2020 dan 2021, atau dua citra Sentinel-2 bebas awan dari dataspace.copernicus.eu",
        "Bila klasifikasi mandiri: siapkan komposit citra, buat poligon pelatihan (ROI) di SCP, dan klasifikasikan kedua tanggal dengan skema kelas yang sama",
        "Sejajarkan kedua raster (CRS, resolusi, extent, penjajakan piksel) agar perbandingan sel per sel sah",
        "Hitung kode transisi di Raster Calculator, misalnya kelas lama dikali 100 ditambah kelas baru (A*100+B), lalu reklasifikasi menjadi peta perubahan",
        "Susun tabel transisi dari laporan nilai unik raster perubahan: luas per pasangan kelas dan prosentase terhadap luas wilayah",
        "Susun peta perubahan (kelas utama dan lokasinya), interpretasi arah perubahan, dan tulis keterbatasan analisis"
    ],
    "methodology": "Deteksi perubahan post-klasifikasi berbasis aljabar raster: pasangan kelas dua tanggal dikodekan pada satu raster perubahan, lalu dirangkum menjadi tabel transisi. Untuk jalur SCP, kualitas klasifikasi dilaporkan dengan matriks konfusi sederhana bila titik uji disiapkan. Pendekatan ini bukan analisis tren multi-tanggal dan bukan pemodelan perubahan lahan.",
    "limitations": "Perbandingan dua produk kategori dapat memuat perbedaan definisi kelas dan ambang sensor sehingga sebagian perubahan dapat merupakan artefak; piksel campuran umum pada resolusi 10 sampai 20 m; klasifikasi mandiri bergantung pada kualitas poligon pelatihan dan ketersediaan citra bebas awan; tabel transisi tidak menjelaskan sebab perubahan dan tidak menggantikan data penggunaan lahan resmi (mis. BIG atau BPS).",
    "deliverables": [
        "Peta tutupan lahan dua tanggal dan peta perubahan berkode transisi",
        "Tabel transisi (luas per pasangan kelas) dan prosentase perubahan",
        "Interpretasi arah perubahan utama beserta lokasinya",
        "Laporan metode, akurasi klasifikasi (bila jalur SCP), dan keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Kedua raster dua waktu selaras dan siap dianalisis",
            "weight": 20
        },
        {
            "criterion": "Aljabar raster kode transisi benar",
            "weight": 25
        },
        {
            "criterion": "Tabel transisi dan prosentase tepat",
            "weight": 20
        },
        {
            "criterion": "Interpretasi arah perubahan logis dan berbasis lokasi",
            "weight": 20
        },
        {
            "criterion": "Dokumentasi dan keterbatasan jujur",
            "weight": 15
        }
    ],
    "references": [
        "ESA WorldCover 2020 dan 2021 (esa-worldcover.org)",
        "Copernicus Data Space Ecosystem (dataspace.copernicus.eu)",
        "Dokumentasi Raster Calculator QGIS (docs.qgis.org)",
        "Panduan plugin Semi-Automatic Classification (SCP)"
    ]
}

SCHEMA_FIELDS = [
    "id", "title", "category", "difficulty", "hours", "problem", "context",
    "question", "objectives", "skills", "prerequisites", "datasets",
    "software", "workflow", "methodology", "limitations", "deliverables",
    "rubric", "references"
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    projs = data["projects"]
    asli = list(projs)

    for baru in (PROYEK_FASKES, PROYEK_LULC):
        # Skema wajib identik dengan entri terbaru
        if list(baru.keys()) != SCHEMA_FIELDS:
            sys.exit("SKEMA TIDAK COCOK untuk %s: %s" % (baru["id"], list(baru.keys())))
        # Id tidak boleh sudah ada
        if any(p["id"] == baru["id"] for p in projs):
            sys.exit("ID sudah ada: %s" % baru["id"])
        # Bobot rubrik harus 100
        total = sum(r["weight"] for r in baru["rubric"])
        if total != 100:
            sys.exit("Rubrik %s berjumlah %d" % (baru["id"], total))
        projs.append(baru)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")

    # Validasi ulang dari berkas yang baru ditulis
    with open(PATH, encoding="utf-8") as f:
        hasil = json.load(f)
    daftar = hasil["projects"]

    print("JSON valid")
    print("JUMLAH PROYEK:", len(daftar))
    print("ID TERAKHIR:", daftar[-2]["id"], ",", daftar[-1]["id"])

    # 12 proyek awal tidak berubah
    if daftar[:len(asli)] != asli:
        sys.exit("PROYEK LAMA BERUBAH!")
    print("PROYEK LAMA: TIDAK BERUBAH")

    raw = open(PATH, encoding="utf-8").read()
    n_em = raw.count("\u2014")
    n_en = raw.count("\u2013")
    print("EM DASH:", "NOL" if n_em == 0 else "ADA %d" % n_em)
    print("EN DASH:", "NOL" if n_en == 0 else "ADA %d" % n_en)

    # Skema semua entri tetap konsisten
    salah = [p["id"] for p in daftar if list(p.keys()) != SCHEMA_FIELDS]
    print("SKEMA KONSISTEN:", "YA" if not salah else "GAGAL %s" % salah)


if __name__ == "__main__":
    main()
