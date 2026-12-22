# -*- coding: utf-8 -*-
"""
C-23: menambahkan 2 lab baru ke content/curated/labs.json.

Lab yang ditambahkan:
1. qgis-idw-interpolasi  : Interpolasi IDW untuk Data Titik
2. qgis-scp-klasifikasi  : Klasifikasi Terbimbing Sederhana dengan SCP

Skrip ini membaca labs.json, menambahkan 2 lab di akhir array "labs",
menulis ulang berkas dengan indent=1 dan ensure_ascii=False, lalu
memvalidasi hasil (json.load) dan memeriksa karakter em dash (U+2014)
dan en dash (U+2013) pada seluruh berkas.
"""

import json
import os
import sys

LABS_PATH = "/home/z/my-project/content/curated/labs.json"

# ---------------------------------------------------------------------------
# Lab baru 1: Interpolasi IDW
# ---------------------------------------------------------------------------

LAB_IDW = {
    "id": "qgis-idw-interpolasi",
    "title": "Interpolasi IDW untuk Data Titik",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["QGIS"],
    "objectives": [
        "Menjalankan algoritma IDW interpolation dari Processing Toolbox untuk mengubah sampel titik menjadi raster permukaan",
        "Menyetel parameter interpolasi berbasis atribut dan koordinat, termasuk jumlah titik tetangga dan koefisien jarak",
        "Menampilkan hasil raster dengan color ramp yang tepat agar pola sebaran nilai mudah dibaca",
        "Membandingkan hasil interpolasi dengan variasi jumlah tetangga dan koefisien jarak",
        "Menguraikan keterbatasan IDW seperti bullseye effect dan rentang nilai yang tidak melampaui sampel",
    ],
    "scenario": "Anda memiliki hasil pencatatan titik pengamatan lapangan, misalnya sebaran nilai sampel kualitas udara konseptual pada sejumlah titik atau kepadatan temuan titik di sebuah kawasan. Data hanya tersedia di lokasi titik, sedangkan laporan meminta peta permukaan yang menunjukkan perkiraan nilai pada wilayah di antara titik pengamatan. Anda diminta menghasilkan peta kontinu dengan interpolasi Inverse Distance Weighted (IDW) di QGIS dan menjelaskan seberapa jauh hasil itu boleh dipercaya.",
    "prerequisites": [
        "Lab qgis-03-load-data selesai",
        "Lab qgis-10-raster-intro selesai atau pemahaman dasar raster",
        "Memahami konsep CRS proyeksi meter dari lab qgis-04-crs",
    ],
    "dataset": "Satu layer titik dengan satu kolom atribut numerik berisi nilai sampel untuk diinterpolasi: contohnya titik pengamatan kualitas udara konseptual dengan kolom nilai parameter (konteks data stasiun pemantauan dapat dilihat di bmkg.go.id), atau titik kepadatan temuan yang Anda digitkan sendiri di QGIS; pilih wilayah kecil agar pengujian parameter berjalan cepat.",
    "steps": [
        "Siapkan layer titik yang akan diinterpolasi: muat layer melalui Layer > Add Layer > Add Vector Layer, pastikan CRS kerja proyeksi meter seperti yang dipraktikkan pada lab qgis-04-crs, dan pastikan ada satu kolom atribut numerik berisi nilai sampel; buka tabel atribut dan periksa bahwa tidak ada nilai kosong atau angka yang tersimpan sebagai teks.",
        "Kenali algoritma yang dipakai: buka Processing Toolbox, cari IDW interpolation pada kelompok Interpolation, dan baca deskripsi algoritma pada panel bantu; algoritma ini memperkirakan nilai di lokasi tanpa sampel dengan menimbang nilai titik tetangga menurut jaraknya, dan pada kelompok yang sama tersedia TIN interpolation yang dapat dipakai sebagai pembanding di langkah akhir.",
        "Susun input interpolasi: pada dialog IDW interpolation, tambahkan layer titik ke daftar input, pilih kolom atribut nilai sampel sebagai atribut interpolasi (algoritma memakai atribut nilai dan koordinat titik sebagai dasar perhitungan), lalu pastikan extent output mencakup wilayah minat dan tetapkan ukuran piksel yang masuk akal (misalnya puluhan meter untuk skala kawasan) agar berkas tidak membengkak.",
        "Jalankan interpolasi pertama dengan pengaturan bawaan: biarkan jumlah titik tetangga dan koefisien jarak pada nilai bawaan, jalankan algoritma, lalu amati raster hasil; perhatikan bahwa permukaan tepat pada lokasi titik sampel mengikuti nilai sampel dan melandai di antara titik.",
        "Tampilkan raster dengan color ramp: klik kanan layer raster > Properties > Symbology, ganti render ke Singleband pseudocolor, gunakan rentang nilai raster hasil, dan pilih color ramp yang intuitif untuk konteks Anda (misalnya gradasi untuk membedakan nilai rendah hingga tinggi), kemudian coba mode interpolasi warna yang berbeda dan amati perubahan tampilannya.",
        "Uji pengaruh jumlah titik tetangga: jalankan IDW interpolation beberapa kali dengan jumlah tetangga kecil (misalnya 3) dan besar (misalnya 12) sambil mempertahankan parameter lain, tumpukkan hasil pada panel Layers secara bergantian, dan catat perbedaan pola; tetangga sedikit cenderung menghasilkan permukaan yang mengikuti nilai lokal, sedangkan tetangga banyak menghaluskan permukaan karena titik jauh ikut dibobot.",
        "Uji pengaruh koefisien jarak: ulangi interpolasi dengan koefisien jarak kecil dan besar (misalnya 1 berbanding 3); koefisien besar membuat pengaruh titik tetangga meluruh cepat sehingga permukaan condong ke nilai di sekitar titik, sedangkan koefisien kecil menyebarkan pengaruh titik lebih jauh; rangkum temuan dalam tabel perbandingan parameter sederhana.",
        "Telaah keterbatasan IDW pada hasil Anda: cari bukti bullseye effect berupa pola lingkaran konsentris di sekitar titik sampel bernilai ekstrem, periksa dengan pemeriksaan nilai (identify) bahwa nilai raster tidak pernah melampaui nilai maksimum atau minimum sampel karena IDW adalah rata-rata tertimbang, dan renungkan bahwa IDW tidak memperhitungkan karakter permukaan seperti arah aliran, lereng, atau batas penutup lahan.",
        "Susun kesimpulan laporan: pilih satu hasil terbaik beserta alasannya, bandingkan sekilas dengan TIN interpolation atau dengan keadaan lapangan yang Anda ketahui, tuliskan parameter akhir (jumlah tetangga dan koefisien jarak), dan nyatakan dengan jelas bahwa peta permukaan IDW adalah perkiraan untuk eksplorasi dan visualisasi, bukan pengganti pengukuran pada lokasi tanpa sampel.",
    ],
    "scientificExplanation": "IDW adalah interpolasi penimbang jarak: nilai pada lokasi tanpa sampel diperkirakan sebagai rata-rata tertimbang nilai titik di sekitarnya, dengan bobot yang berbanding terbalik terhadap jarak berpangkat sehingga titik terdekat berpengaruh paling besar; koefisien jarak mengatur cepatnya peluruhan pengaruh tersebut, sedangkan jumlah tetangga mengatur cakupan titik yang dilibatkan dalam perkiraan. Karena hasilnya rata-rata tertimbang, IDW tidak menghasilkan nilai di luar rentang sampel dan cenderung menimbulkan bullseye effect, yaitu pola lingkaran konsentris di sekitar titik ekstrem, karena fungsi penimbangnya simetris terhadap jarak dan tidak memperhatikan arah. IDW juga mengabaikan karakter permukaan fisik seperti lereng, arah aliran, atau batas penutup lahan, sehingga bila analisis menuntut pemodelan struktur spasial, metode geostatistik yang lebih maju perlu dipertimbangkan; untuk keperluan eksplorasi dan visualisasi sebaran sampel, IDW tetap banyak dipakai karena sederhana, cepat, dan mudah dijelaskan.",
    "expectedOutput": "Raster permukaan hasil IDW dengan ukuran piksel yang wajar, ditampilkan dengan Singleband pseudocolor dan color ramp yang sesuai konteks, disertai tabel perbandingan beberapa variasi parameter (jumlah tetangga dan koefisien jarak), catatan lokasi munculnya bullseye effect serta nilai ekstrem, dan paragraf kesimpulan yang menyebut parameter akhir beserta batasan interpretasi peta.",
    "commonMistakes": [
        "Menginterpolasi saat CRS masih derajat sehingga jarak dan ukuran piksel tidak bermakna fisik",
        "Mengartikan nilai antar piksel sebagai kebenaran lapangan, padahal itu perkiraan antar sampel",
        "Memilih ukuran piksel terlalu halus sehingga berkas membengkak tanpa menambah informasi",
        "Memakai color ramp yang menyesatkan, misalnya rentang warna tidak mengikuti rentang nilai sampel",
        "Menyimpulkan bullseye sebagai fenomena nyata lapangan, padahal itu artefak metode interpolasi",
    ],
    "troubleshooting": [
        "Algoritma IDW interpolation tidak muncul di Processing Toolbox: pastikan provider QGIS aktif pada pengaturan Processing dan kata kunci pencarian ditulis tepat (IDW).",
        "Raster hasil kosong atau extent salah: periksa extent dan ukuran piksel pada dialog algoritma, lalu pastikan layer input benar-benar berisi fitur dan berada pada CRS yang sama dengan extent output.",
        "Raster tampil kelabu tanpa gradasi warna: ganti render type ke Singleband pseudocolor pada Properties > Symbology dan tekan Classify agar rentang nilai dihitung dari raster.",
        "Hasil interpolasi terlalu tajam atau terlalu halus: atur ulang jumlah tetangga dan koefisien jarak satu variabel pada satu waktu agar pengaruh masing-masing dapat dibaca dengan jelas.",
    ],
    "challenge": "Buat dua peta permukaan dari data titik yang sama: satu dengan IDW interpolation dan satu dengan TIN interpolation dari kelompok Interpolation yang sama; tampilkan keduanya dengan color ramp identik, tuliskan perbedaan visual terpenting, lalu jelaskan dalam satu paragraf kapan IDW lebih tepat dipakai daripada TIN dan kapan sebaliknya.",
    "assessment": "Jelaskan cara IDW menimbang nilai titik tetangga, fungsi jumlah tetangga dan koefisien jarak pada hasil interpolasi, tiga keterbatasan IDW yang Anda buktikan pada data sendiri (bullseye effect, rentang nilai yang tidak melampaui sampel, dan pengabaian karakter permukaan), serta alasan memilih color ramp tertentu agar hasil mudah dibaca.",
    "references": [
        "QGIS User Guide: algoritma IDW interpolation pada Processing (docs.qgis.org)",
        "QGIS User Guide: algoritma TIN interpolation pada Processing (docs.qgis.org)",
        "QGIS User Guide: Symbology Properties untuk raster (docs.qgis.org)",
        "Konteks data kualitas udara stasiun pemantauan: bmkg.go.id",
        "Data titik pembanding: openstreetmap.org",
    ],
}

# ---------------------------------------------------------------------------
# Lab baru 2: Klasifikasi terbimbing dengan SCP
# ---------------------------------------------------------------------------

LAB_SCP = {
    "id": "qgis-scp-klasifikasi",
    "title": "Klasifikasi Terbimbing Sederhana dengan SCP",
    "difficulty": "menengah",
    "minutes": 90,
    "software": ["QGIS", "Plugin Semi-Automatic Classification (SCP)"],
    "objectives": [
        "Memasang Semi-Automatic Classification Plugin (SCP) melalui Plugin Manager",
        "Mengunduh citra Sentinel-2 atau Landsat melalui layanan unduh resmi yang disediakan SCP dan menyusun band set",
        "Membuat ROI pelatihan untuk kelas tutupan lahan seperti vegetasi, air, bangunan, dan tanah terbuka",
        "Menjalankan klasifikasi terbimbing sederhana dengan algoritma Maximum Likelihood",
        "Menilai akurasi sederhana dengan ROI validasi dan membaca matriks kekeliruan yang dihasilkan SCP",
    ],
    "scenario": "Perencana kawasan meminta peta tutupan lahan sederhana untuk satu wilayah di Indonesia: berapa perkiraan luas vegetasi, badan air, bangunan, dan tanah terbuka. Tim hanya memiliki akses citra satelit mentah, bukan peta jadi. Anda diminta memanfaatkan Semi-Automatic Classification Plugin (SCP) untuk mengambil citra, menyiapkan sampel pelatihan, menghasilkan klasifikasi terbimbing, dan melaporkan perkiraan akurasi secara jujur beserta batasannya.",
    "prerequisites": [
        "Lab qgis-01-install selesai",
        "Lab qgis-10-raster-intro selesai atau pemahaman dasar raster multispektral",
        "Koneksi internet stabil dan akun terdaftar pada layanan data citra resmi yang diminta SCP",
    ],
    "dataset": "Satu citra satelit untuk wilayah kecil (AOI sempit) dari Sentinel-2 atau Landsat yang diunduh langsung melalui tab Download products SCP dengan akun pada layanan resmi (dataspace.copernicus.eu untuk Sentinel-2 dan EarthExplorer usgs.gov untuk Landsat); pilih citra dengan tutupan awan sedikit di atas wilayah Indonesia yang Anda kenal baik agar sampel kelas mudah ditentukan.",
    "steps": [
        "Pasang plugin: buka Plugins > Manage and Install Plugins, cari Semi-Automatic Classification Plugin, instal, dan biarkan QGIS memuat dock SCP di sisi kanan; plugin karya Luca Congedo ini terdokumentasi resmi pada situs dokumentasinya dan dapat diperbarui melalui Plugin Manager.",
        "Kenali panel SCP sebelum bekerja: dock SCP menyediakan tab Band set, Preprocessing, Download products, dan alat ROI creation beserta menu Basic tools; baca sekilas halaman dokumentasi resmi plugin agar istilah seperti band set, ROI, dan classification preview tidak membingungkan saat praktik.",
        "Unduh citra melalui layanan resmi: pada tab Download products pilih platform Sentinel-2 atau Landsat, masukkan akun layanan resmi yang diminta plugin (dataspace.copernicus.eu untuk Sentinel-2; EarthExplorer usgs.gov untuk Landsat), gambarkan AOI kecil pada peta atau isi koordinatnya, saring pencarian berdasarkan tutupan awan dan rentang tanggal, lalu unduh satu produk dan biarkan SCP memuat band citra ke QGIS.",
        "Susun band set dan tampilkan komposit warna asli: masukkan band citra pada tab Band set sesuai urutan band, muat band set ke proyek, lalu tampilkan komposit warna asli (true color) agar vegetasi, air, bangunan, dan tanah terbuka dapat dibedakan secara visual sebelum menandai sampel.",
        "Lakukan praproses dasar bila diperlukan: gunakan fitur Preprocessing SCP untuk konversi citra (misalnya konversi Sentinel-2) dan potong citra ke AOI agar berkas lebih ringan; catat langkah ini karena klasifikasi bekerja pada nilai band yang konsisten antar band set.",
        "Buat ROI pelatihan: aktifkan alat ROI creation di dock SCP, gambarkan poligon kecil pada objek yang homogen (kanopi vegetasi, badan air, atap bangunan, lahan terbuka), beri nama kelas beserta kode nilai yang unik untuk kelas vegetasi, air, bangunan, dan tanah terbuka, lalu simpan ke ROI layer; ulangi hingga tiap kelas mempunyai beberapa ROI yang mewakili variasi penampakannya.",
        "Jalankan klasifikasi terbimbing: pastikan ROI pelatihan terbaca sebagai input, pilih algoritma Maximum Likelihood pada panel klasifikasi SCP, tetapkan lokasi output pada folder kerja, jalankan, lalu amati peta terklasifikasi dan bandingkan cepat dengan citra asli untuk menandai kelas yang tampak tertukar.",
        "Nilai akurasi secara sederhana: buat ROI validasi baru yang tidak dipakai saat pelatihan (beberapa poligon per kelas pada lokasi berbeda), jalankan perhitungan laporan klasifikasi atau matriks kekeliruan terhadap ROI validasi, baca akurasi keseluruhan serta pasangan kelas yang paling sering saling tertukar, dan catat hasilnya tanpa mengubah pelatihan berulang kali hanya demi memperbaiki angka.",
        "Rapikan hasil dan susun laporan: simpan ROI layer, peta klasifikasi, dan matriks kekeliruan pada folder kerja yang tertata (mengikuti kebiasaan dari lab qgis-data-hygiene), hitung perkiraan luas tiap kelas bila CRS sudah proyeksi meter, lalu tuliskan keterangan kelas, sumber citra beserta tanggal akuisisi, algoritma klasifikasi, dan batasan klasifikasi sederhana ini.",
    ],
    "scientificExplanation": "Klasifikasi terbimbing mempelajari hubungan antara nilai spektral dan kelas dari sampel yang ditandai pengguna, kemudian menerapkan aturan itu ke seluruh piksel citra; algoritma Maximum Likelihood memilih kelas yang memberikan kemungkinan terbesar berdasarkan sebaran nilai sampel tiap kelas, sehingga mutu hasil sangat bergantung pada keterwakilan dan kemurnian ROI pelatihan. Matriks kekeliruan yang dihitung terhadap ROI validasi memperlihatkan pasangan kelas yang saling tertukar, misalnya tanah terbuka dengan permukaan terbangun atau vegetasi kering dengan atap tertentu, dan itulah alasan ROI validasi harus berasal dari lokasi yang tidak dipakai saat pelatihan. Kelas sederhana seperti vegetasi, air, bangunan, dan tanah terbuka dipilih sebagai pengantar karena kontras spektralnya relatif jelas pada citra Sentinel-2 maupun Landsat, sehingga cocok untuk praktik pertama sebelum menakluki taksonomi tutupan lahan yang lebih rinci.",
    "expectedOutput": "Proyek QGIS berisi band set citra Sentinel-2 atau Landsat beserta komposit warna asli, ROI layer pelatihan dan ROI validasi yang terpisah, peta klasifikasi Maximum Likelihood berkode kelas vegetasi, air, bangunan, dan tanah terbuka, matriks kekeliruan hasil penilaian akurasi sederhana, serta catatan singkat berisi sumber citra, tanggal akuisisi, dan keterbatasan hasil.",
    "commonMistakes": [
        "Menandai ROI pada objek campuran sehingga sampel pelatihan tidak murni mewakili satu kelas",
        "Memakai ROI yang sama untuk pelatihan dan validasi sehingga akurasi terlihat terlalu baik",
        "Mengunduh wilayah terlalu luas sehingga unduhan dan klasifikasi berat tanpa kebutuhan analisis",
        "Mengabaikan urutan band pada band set sehingga komposit warna dan klasifikasi menjadi kacau",
        "Mengubah sampel pelatihan berulang kali hanya demi angka akurasi tanpa membaca matriks kekeliruan",
    ],
    "troubleshooting": [
        "Plugin SCP tidak muncul setelah instalasi: periksa persyaratan versi pada dokumentasi resmi plugin, muat ulang melalui menu Plugins, dan pastikan dock SCP diaktifkan pada panel tampilan QGIS.",
        "Unduhan citra gagal atau meminta autentikasi: pastikan akun layanan resmi (dataspace.copernicus.eu untuk Sentinel-2, EarthExplorer usgs.gov untuk Landsat) terdaftar dan terverifikasi, periksa koneksi internet, lalu coba AOI dan rentang tanggal yang lebih sempit.",
        "Klasifikasi menghasilkan kelas berantakan atau menyatu: periksa kemurnian ROI, tambahkan sampel pada variasi objek yang terlewat, dan pastikan band set berisi band yang tepat sebelum menjalankan ulang.",
        "Matriks kekeliruan tidak dapat dihitung: pastikan ROI validasi tersimpan pada layer terpisah dan kode kelasnya konsisten dengan kelas pelatihan yang dipakai saat klasifikasi.",
    ],
    "challenge": "Ulangi klasifikasi pada citra dengan tanggal akuisisi berbeda (musim berbeda) untuk wilayah yang sama, bandingkan perkiraan luas kelas pilihan Anda (misalnya vegetasi atau tanah terbuka) antar tanggal, lalu tuliskan satu paragraf tentang pengaruh musim dan fenologi terhadap hasil klasifikasi tutupan lahan serta sebutkan sumber kedua citra secara lengkap.",
    "assessment": "Uraikan alur SCP dari pemasangan plugin hingga peta klasifikasi jadi, bedakan ROI pelatihan dan ROI validasi beserta alasan keduanya dipisah, jelaskan cara Maximum Likelihood memilih kelas untuk tiap piksel, dan tunjukkan makna matriks kekeliruan dalam menilai mutu klasifikasi sederhana Anda.",
    "references": [
        "Dokumentasi resmi Semi-Automatic Classification Plugin karya Luca Congedo (semiautomaticclassificationplugin.readthedocs.io)",
        "Katalog plugin resmi QGIS: plugins.qgis.org",
        "QGIS User Guide: Plugins Manage and Install Plugins (docs.qgis.org)",
        "QGIS User Guide: Working with Raster Data (docs.qgis.org)",
        "Layanan citra Sentinel-2: Copernicus Data Space Ecosystem (dataspace.copernicus.eu)",
        "Layanan citra Landsat: EarthExplorer (usgs.gov)",
    ],
}

NEW_LABS = [LAB_IDW, LAB_SCP]

# ---------------------------------------------------------------------------
# Eksekusi: baca, append, tulis ulang (indent=1, ensure_ascii=False), validasi
# ---------------------------------------------------------------------------

SCHEMA_KEYS = [
    "id", "title", "difficulty", "minutes", "software", "objectives",
    "scenario", "prerequisites", "dataset", "steps", "scientificExplanation",
    "expectedOutput", "commonMistakes", "troubleshooting", "challenge",
    "assessment", "references",
]

LIST_FIELDS = [
    "software", "objectives", "prerequisites", "steps", "commonMistakes",
    "troubleshooting", "references",
]


def validate_schema(lab, reference_keys):
    assert list(lab.keys()) == reference_keys, (
        "Urutan/kunci schema tidak cocok untuk lab %s: %s" % (lab["id"], list(lab.keys()))
    )
    assert isinstance(lab["id"], str) and lab["id"]
    assert isinstance(lab["title"], str) and lab["title"]
    assert isinstance(lab["difficulty"], str) and lab["difficulty"]
    assert isinstance(lab["minutes"], int) and 60 <= lab["minutes"] <= 90
    for f in LIST_FIELDS:
        assert isinstance(lab[f], list) and lab[f] and all(isinstance(x, str) for x in lab[f]), (
            "Field %s pada lab %s harus list of str" % (f, lab["id"])
        )
    for f in ("scenario", "dataset", "scientificExplanation", "expectedOutput",
              "challenge", "assessment"):
        assert isinstance(lab[f], str) and lab[f], (
            "Field %s pada lab %s harus str terisi" % (f, lab["id"])
        )


def main():
    with open(LABS_PATH, encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, dict) and "labs" in data and isinstance(data["labs"], list)
    labs = data["labs"]
    existing_ids = {lab["id"] for lab in labs}
    reference_keys = list(labs[-1].keys())

    added = []
    for lab in NEW_LABS:
        validate_schema(lab, reference_keys)
        if lab["id"] in existing_ids:
            print("Lewati (id sudah ada):", lab["id"])
            continue
        labs.append(lab)
        added.append(lab["id"])

    # Tulis ulang dengan indent=1 dan ensure_ascii=False, akhiri newline
    tmp_path = LABS_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_path, LABS_PATH)

    # Validasi 1: berkas dapat dibaca ulang sebagai JSON
    with open(LABS_PATH, encoding="utf-8") as f:
        reloaded = json.load(f)
    print("JSON valid")
    print("Jumlah lab =", len(reloaded["labs"]))

    # Validasi 2: id baru ada di akhir array, lab lama tidak bergeser
    ids = [lab["id"] for lab in reloaded["labs"]]
    assert ids[-2:] == added or all(a in ids for a in added), "Lab baru tidak ada di array"
    assert len(ids) == len(set(ids)), "Ada id duplikat"

    # Validasi 3: cek em dash (U+2014) dan en dash (U+2013) pada seluruh berkas
    with open(LABS_PATH, encoding="utf-8") as f:
        text = f.read()
    locations = []
    for i, line in enumerate(text.split("\n"), start=1):
        for ch, name in ((chr(0x2014), "EM DASH"), (chr(0x2013), "EN DASH")):
            if ch in line:
                locations.append("baris %d: %s -> %r" % (i, name, line.strip()[:80]))
    if locations:
        print("DITEMUKAN KARAKTER TERLARANG:")
        for loc in locations:
            print(" ", loc)
    else:
        print("EM DASH: NOL")
        print("EN DASH: NOL")

    return 0 if not locations else 1


if __name__ == "__main__":
    sys.exit(main())
