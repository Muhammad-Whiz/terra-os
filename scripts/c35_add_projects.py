# -*- coding: utf-8 -*-
"""C-35: tambah 2 proyek baru ke content/curated/projects.json.

Menambahkan dua proyek QGIS tingkat lanjutan (pemetaan kesenjangan spasial
sosial-ekonomi dari indikator BPS, dan konformitas bantaran sungai terhadap
tata ruang dari overlay WorldCover) di akhir daftar proyek, lalu menulis
ulang berkas dengan indent=1 dan ensure_ascii=False, disertai validasi
json.load, pemeriksaan em dash / en dash, assert jumlah 16, dan assert
bobot rubrik tiap proyek berjumlah 100.
"""

import json
import sys

PATH = "/home/z/my-project/content/curated/projects.json"

PROYEK_INEQUALITY = {
    "id": "proj-spatial-inequality",
    "title": "Pemetaan Kesenjangan Spasial Sosial-Ekonomi",
    "category": "Urban Geography",
    "difficulty": "lanjutan",
    "hours": 14,
    "problem": "Kesenjangan sosial-ekonomi antarwilayah sering dibahas secara naratif tanpa dasar peta, padahal peta choropleth indikator per wilayah administratif dapat menunjukkan pola spasialnya secara eksplisit. Masalahnya, tampilan dan pembacaan choropleth sangat bergantung pada pilihan metode klasifikasi: data yang sama dapat terlihat berbeda bila dipetakan dengan equal interval, quantile, atau natural breaks. Tanpa membandingkan metode secara sadar, pola kesenjangan mudah dibaca keliru.",
    "context": "Pilih satu provinsi sebagai wilayah kajian. Ambil satu indikator sosial-ekonomi per kabupaten/kota dari publikasi BPS (bps.go.id), misalnya persentase penduduk miskin atau rata-rata lama sekolah penduduk 15 tahun ke atas, dengan tahun data yang seragam. Nilai indikator diambil sendiri oleh mahasiswa langsung dari situs BPS dan disalin ke tabel (CSV atau spreadsheet); proyek tidak menyertakan tabel angka. Batas administrasi kabupaten/kota diperoleh dari GADM level 2 (gadm.org) atau sumber batas wilayah lain yang kredibel.",
    "question": "Bagaimana pola spasial kesenjangan sosial-ekonomi di provinsi X bila dipetakan per kabupaten/kota, dan bagaimana pilihan metode klasifikasi mengubah pembacaan pola tersebut?",
    "objectives": [
        "Mengunduh batas administrasi kabupaten/kota dan menyiapkan satu indikator sosial-ekonomi per wilayah yang nilainya diambil langsung dari situs BPS (bps.go.id)",
        "Menggabungkan tabel indikator ke layer batas administrasi melalui join atribut berbasis kode wilayah dan menangani wilayah yang tidak cocok",
        "Membuat peta choropleth dengan tiga metode klasifikasi (equal interval, quantile, natural breaks/Jenks) pada jumlah kelas yang sama dan membandingkan pengaruhnya terhadap pembacaan peta",
        "Menerapkan simbologi kartografis yang benar: color ramp sekuensial untuk data berurutan, legenda yang akurat terhadap kategori, judul, skala, dan sumber data",
        "Menginterpretasi pola spasial kesenjangan (klaster wilayah dengan nilai ekstrem, wilayah transisi, arah ketimpangan) berdasarkan peta terpilih",
        "Menuliskan keterbatasan indikator tunggal, risiko salah baca akibat klasifikasi, dan sumber data yang dipakai"
    ],
    "skills": [
        "gis-analysis",
        "cartography",
        "data-quality"
    ],
    "prerequisites": [
        "Lab qgis-08-attributes",
        "Pathway gisf modul 1-5"
    ],
    "datasets": [
        "gadm-id",
        "bps"
    ],
    "software": [
        "QGIS"
    ],
    "workflow": [
        "Unduh batas administrasi kabupaten/kota provinsi pilihan (GADM level 2 atau sumber setara), simpan pada CRS meter, dan periksa kelengkapan wilayahnya",
        "Buka publikasi BPS (bps.go.id) untuk provinsi pilihan, pilih satu indikator (mis. persentase penduduk miskin atau rata-rata lama sekolah) satu tahun, lalu salin nilainya per kabupaten/kota ke tabel dengan kode wilayah yang konsisten",
        "Gabungkan tabel indikator ke layer batas dengan Join attributes by field name; daftar wilayah yang gagal bergabung dicek dan nilai kosong ditangani secara eksplisit",
        "Buat simbologi graduated dengan tiga metode klasifikasi (equal interval, quantile, natural breaks) pada jumlah kelas yang sama, lalu susun tiga peta sebanding untuk dibandingkan",
        "Pilih satu peta utama dengan color ramp sekuensial, lengkapi legenda, judul, skala, dan atribusi BPS; jelaskan alasan metode klasifikasi dan jumlah kelas yang dipilih",
        "Interpretasi pola spasial kesenjangan berdasarkan peta utama (lokasi wilayah ekstrem, klaster, wilayah transisi) dan tulis keterbatasan analisis beserta rujukan data"
    ],
    "methodology": "Peta choropleth univariat per wilayah administratif dengan perbandingan tiga metode klasifikasi (equal interval, quantile, natural breaks/Jenks) pada jumlah kelas yang sama, dilanjutkan interpretasi pola spasial. Perbandingan metode bersifat eksploratif kartografis; proyek tidak melakukan analisis statistik spasial formal dan tidak menyertakan tabel angka karena nilai indikator dikumpulkan sendiri oleh mahasiswa dari situs BPS (bps.go.id).",
    "limitations": "Satu indikator tidak menggambarkan kesenjangan secara menyeluruh dan definisi atau metode pengukuran BPS dapat berubah antarperiode; nilai per kabupaten/kota menyembunyikan variasi di dalam wilayah sehingga kesimpulan tingkat agregat tidak boleh diperlakukan seolah berlaku ke setiap titik; metode klasifikasi mengubah tampilan pola sehingga kesimpulan bergantung pada pilihan yang didokumentasikan; choropleth pada wilayah dengan luas sangat bervariasi menimbulkan persepsi bias; perbandingan antarwilayah hanya sah bila tahun data seragam.",
    "deliverables": [
        "Tiga peta choropleth sebanding dari metode klasifikasi berbeda (equal interval, quantile, natural breaks) pada jumlah kelas yang sama",
        "Peta utama dengan simbologi lengkap: color ramp sekuensial, legenda akurat, judul, skala, dan sumber data BPS",
        "Narasi interpretasi pola spasial kesenjangan beserta catatan keputusan klasifikasi (metode, jumlah kelas, alasan)",
        "Laporan sumber data (indikator, tahun, halaman BPS yang dirujuk), proses join atribut, dan keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Tabel indikator BPS digabung ke batas administrasi dengan benar dan wilayah yang tidak cocok ditangani",
            "weight": 20
        },
        {
            "criterion": "Tiga metode klasifikasi dibandingkan secara adil pada jumlah kelas yang sama",
            "weight": 25
        },
        {
            "criterion": "Simbologi kartografis benar: color ramp sekuensial, legenda akurat, judul, skala, dan sumber data",
            "weight": 20
        },
        {
            "criterion": "Interpretasi pola spasial kesenjangan logis, merujuk lokasi, dan konsisten dengan peta terpilih",
            "weight": 20
        },
        {
            "criterion": "Dokumentasi sumber data dan keterbatasan jujur",
            "weight": 15
        }
    ],
    "references": [
        "Badan Pusat Statistik, indikator sosial-ekonomi per kabupaten/kota (bps.go.id)",
        "Batas administrasi GADM level 2 (gadm.org)",
        "Dokumentasi QGIS: Graduated renderer dan mode klasifikasi (docs.qgis.org)",
        "ColorBrewer untuk pemilihan color ramp sekuensial (colorbrewer2.org)"
    ]
}

PROYEK_RIVERBANK = {
    "id": "proj-riverbank-conformity",
    "title": "Konformitas Bantaran Sungai terhadap Tata Ruang",
    "category": "Land Use Planning",
    "difficulty": "lanjutan",
    "hours": 16,
    "problem": "Bangunan di bantaran sungai kerap menjadi isu tata ruang karena berpotensi mengganggu aliran dan memperbesar kerentanan bencana, tetapi pembahasannya sering berhenti pada narasi tanpa dasar spasial. Overlay sederhana antara zona bantaran dan peta terbangun memungkinkan keberadaan bangunan di dalam zona batasan diperiksa secara objektif, dengan penilaian yang tetap kualitatif dan tidak menggantikan penetapan resmi RTRW maupun keputusan instansi.",
    "context": "Pilih satu potongan sungai di wilayah yang Anda kenal. Garis sungai diambil dari OpenStreetMap melalui Overpass Turbo (overpass-turbo.eu), sedangkan areal terbangun diambil dari ESA WorldCover (esa-worldcover.org) kelas Built-up. Lebar bantaran sungai yang berlaku ditetapkan melalui RTRW dan peraturan daerah; dokumen tersebut tidak dijadikan data proyek, sehingga analisis memakai dua skenario metodologis lebar buffer (mis. 30 m dan 100 m) untuk membandingkan sensitivitas hasil. Angka lebar tersebut harus ditandai eksplisit sebagai skenario metodologis, bukan batas hukum. Kaitan dengan UU No. 26 Tahun 2007 tentang Penataan Ruang dibahas secara konseptual.",
    "question": "Sejauh mana areal terbangun berada di dalam zona bantaran sungai pada dua skenario lebar, dan apa implikasi kualitatifnya bila dinilai terhadap kewajiban kesesuaian pemanfaatan ruang menurut peraturan penataan ruang?",
    "objectives": [
        "Mengambil garis sungai dari OSM melalui Overpass Turbo dan memeriksa kelengkapan serta geometrinya untuk potongan sungai pilihan",
        "Mengunduh ESA WorldCover dan menyiapkan raster kelas Built-up untuk wilayah kajian pada CRS meter",
        "Membuat zona bantaran dari buffer garis sungai dengan dua skenario metodologis lebar (mis. 30 m dan 100 m) yang ditandai eksplisit sebagai parameter contoh, bukan batas hukum",
        "Meng-overlay zona bantaran dengan raster Built-up dan membedakan keberadaan terbangun di dalam zona dan di luar zona",
        "Menyusun penilaian konformitas kualitatif per segmen bantaran (mis. dominan terbangun, sebagian terbangun, tidak terbangun) tanpa menambahkan angka yang tidak berasal dari data",
        "Mengaitkan temuan secara konseptual dengan UU No. 26 Tahun 2007 dan RTRW, lalu menuliskan keterbatasan analisis"
    ],
    "skills": [
        "gis-analysis",
        "remote-sensing",
        "data-quality"
    ],
    "prerequisites": [
        "Lab qgis-05-buffer",
        "Lab qgis-10-raster-intro"
    ],
    "datasets": [
        "osm",
        "copernicus-land"
    ],
    "software": [
        "QGIS"
    ],
    "workflow": [
        "Tetapkan potongan sungai dan wilayah kajian; unduh garis sungai via Overpass Turbo (mis. waterway=river) dan periksa garis putus atau duplikasi sebelum digunakan",
        "Unduh tile ESA WorldCover (esa-worldcover.org) untuk wilayah kajian, potong sesuai batas kajian, dan pastikan seluruh layer berada pada CRS meter untuk analisis buffer",
        "Buat buffer dari garis sungai dengan dua skenario metodologis lebar (mis. 30 m dan 100 m) sebagai layer terpisah; beri penanda eksplisit 'skenario metodologis' pada nama layer, judul peta, dan laporan karena lebar hukum mengikuti RTRW atau Perda yang tidak dijadikan data proyek",
        "Ekstrak kelas Built-up WorldCover di dalam zona buffer (clip atau Raster Calculator) dan bandingkan secara deskriptif antara dua skenario untuk menilai sensitivitas hasil terhadap pilihan lebar",
        "Bagi bantaran menjadi segmen (mis. per kelurahan atau per potongan tetap) dan klasifikasikan secara kualitatif tiap segmen: dominan terbangun, sebagian terbangun, atau tidak terbangun, berdasarkan peta dan pemeriksaan visual, tanpa fabrikasi angka",
        "Susun peta akhir (sungai, dua zona skenario, terbangun di dalam zona, legenda berpenanda skenario metodologis), tabel kualitatif per segmen, dan pembahasan konseptual UU No. 26 Tahun 2007 serta RTRW"
    ],
    "methodology": "Overlay biner sederhana: zona bantaran hasil buffer garis sungai OSM dengan dua skenario metodologis lebar (mis. 30 m dan 100 m untuk perbandingan sensitivitas, ditandai eksplisit sebagai parameter contoh metodologi) disilangkan dengan raster kelas Built-up ESA WorldCover. Penilaian konformitas bersifat kualitatif kategorial per segmen bantaran dan bukan penetapan hukum; lebar bantaran yang berlaku ditetapkan melalui RTRW dan peraturan daerah yang tidak dijadikan data proyek, sedangkan kaitan dengan UU No. 26 Tahun 2007 dibahas secara konseptual. Proyek bukan verifikasi kepatuhan resmi dan tidak menyertakan angka yang tidak diukur dari data.",
    "limitations": "Garis sungai OSM dapat tidak lengkap atau bergeser dari kondisi nyata sehingga zona buffer bergeser pula; resolusi WorldCover (10 m) tidak menangkap bangunan kecil dan tanggal produk dapat berbeda dari kondisi terkini; lebar buffer pada proyek adalah skenario metodologis untuk membandingkan sensitivitas, bukan lebar hukum dari RTRW atau Perda; penilaian kualitatif per segmen bergantung pada pemeriksaan visual dan tidak menggantikan penilaian resmi instansi; tanpa data elevasi dan hidrologi, analisis tidak menyentuh risiko banjir maupun daya tampung aliran.",
    "deliverables": [
        "Peta zona bantaran dua skenario metodologis dan areal terbangun di dalam zona dengan legenda berpenanda 'skenario metodologis'",
        "Tabel kualitatif per segmen bantaran (dominan terbangun, sebagian terbangun, tidak terbangun)",
        "Ringkasan deskriptif perbandingan sensitivitas dua skenario lebar buffer",
        "Laporan metode, kaitan konseptual UU No. 26 Tahun 2007 dan RTRW, serta keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Garis sungai OSM diperiksa dan zona buffer dua skenario dibangun dengan benar",
            "weight": 25
        },
        {
            "criterion": "Overlay kelas Built-up ESA WorldCover dengan zona bantaran benar",
            "weight": 20
        },
        {
            "criterion": "Penilaian kualitatif per segmen konsisten dan bebas angka fabrikasi",
            "weight": 20
        },
        {
            "criterion": "Peta dan tabel kualitatif kartografis baik dengan penanda eksplisit skenario metodologis",
            "weight": 20
        },
        {
            "criterion": "Kaitan UU No. 26 Tahun 2007 dan RTRW konseptual serta keterbatasan jujur",
            "weight": 15
        }
    ],
    "references": [
        "OpenStreetMap (openstreetmap.org) dan Overpass Turbo (overpass-turbo.eu)",
        "ESA WorldCover (esa-worldcover.org)",
        "Undang-Undang Nomor 26 Tahun 2007 tentang Penataan Ruang",
        "Dokumentasi Buffer dan Raster Calculator QGIS (docs.qgis.org)"
    ]
}

SCHEMA_FIELDS = [
    "id", "title", "category", "difficulty", "hours", "problem", "context",
    "question", "objectives", "skills", "prerequisites", "datasets",
    "software", "workflow", "methodology", "limitations", "deliverables",
    "rubric", "references"
]

BARU = (PROYEK_INEQUALITY, PROYEK_RIVERBANK)


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    projs = data["projects"]
    asli = list(projs)
    print("Jumlah awal:", len(projs))
    assert len(projs) == 14, "Jumlah awal bukan 14"

    for baru in BARU:
        # Skema wajib identik dengan entri model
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
    assert len(daftar) == 16, "Jumlah akhir bukan 16"
    print("JUMLAH PROYEK:", len(daftar))

    # Bobot rubrik seluruh proyek (termasuk 14 lama) wajib 100
    for p in daftar:
        assert sum(r["weight"] for r in p["rubric"]) == 100, \
            "Rubrik %s tidak berjumlah 100" % p["id"]
    print("RUBRIK 16 PROYEK: SEMUA TOTAL 100")

    # 14 proyek lama tidak berubah
    if daftar[:len(asli)] != asli:
        sys.exit("PROYEK LAMA BERUBAH!")
    print("PROYEK LAMA: TIDAK BERUBAH")
    print("ID TERAKHIR:", daftar[-2]["id"], ",", daftar[-1]["id"])

    raw = open(PATH, encoding="utf-8").read()
    n_em = raw.count("\u2014")
    n_en = raw.count("\u2013")
    print("EM DASH:", "NOL" if n_em == 0 else "ADA %d" % n_em)
    print("EN DASH:", "NOL" if n_en == 0 else "ADA %d" % n_en)

    # Skema semua entri tetap konsisten
    salah = [p["id"] for p in daftar if list(p.keys()) != SCHEMA_FIELDS]
    print("SKEMA KONSISTEN:", "YA" if not salah else "GAGAL %s" % salah)

    # Nilai category, difficulty, skills, prerequisites wajib sudah ada di berkas lama
    lama = asli
    kat = set(p["category"] for p in lama)
    dif = set(p["difficulty"] for p in lama)
    skl = set(s for p in lama for s in p["skills"])
    pre = set(s for p in lama for s in p["prerequisites"])
    hrd = set(p["hours"] for p in lama)
    ok = all(
        p["category"] in kat and p["difficulty"] in dif
        and set(p["skills"]) <= skl and set(p["prerequisites"]) <= pre
        and p["hours"] in hrd
        for p in daftar
    )
    print("NILAI KATEGORI/SKILL/PRA/SYARAT KONSISTEN:", "YA" if ok else "TIDAK")


if __name__ == "__main__":
    main()
