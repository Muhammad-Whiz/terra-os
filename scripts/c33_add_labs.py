# -*- coding: utf-8 -*-
"""
C-33: menambahkan 2 lab baru ke content/curated/labs.json.

Lab yang ditambahkan:
1. qgis-overpass-data   : Pengambilan Data Terkurasi dengan Overpass Turbo
2. qgis-kernel-density  : Analisis Kerapatan Kernel (Peta Heatmap)

Skrip ini membaca labs.json, menambahkan 2 lab di akhir array "labs",
menulis ulang berkas dengan indent=1 dan ensure_ascii=False, lalu
memvalidasi hasil (json.load) dan memeriksa karakter em dash (U+2014)
dan en dash (U+2013) pada seluruh berkas.
"""

import json
import re
import sys

LABS_PATH = "/home/z/my-project/content/curated/labs.json"

# ---------------------------------------------------------------------------
# Lab baru 1: Pengambilan Data Terkurasi dengan Overpass Turbo
# ---------------------------------------------------------------------------

LAB_OVERPASS = {
    "id": "qgis-overpass-data",
    "title": "Pengambilan Data Terkurasi dengan Overpass Turbo",
    "difficulty": "menengah",
    "minutes": 75,
    "software": ["QGIS", "Peramban web"],
    "objectives": [
        "Memahami struktur tag OpenStreetMap pada kunci amenity, highway, dan natural sebagai dasar penyaringan data",
        "Menyusun dan menjalankan kueri sederhana dengan wizard serta mengenali bahasa Overpass QL dasar pada overpass-turbo.eu",
        "Membatasi cakupan kueri untuk wilayah Indonesia tertentu menggunakan filter bounding box atau area",
        "Menelaah hasil kueri pada peta interaktif dan mengekspornya sebagai GeoJSON",
        "Memuat hasil ke QGIS, menyimpannya ke GeoPackage, dan menguraikan ketentuan lisensi ODbL untuk data turunan",
    ],
    "scenario": "Perangkat daerah atau tim riset meminta daftar lokasi fasilitas publik untuk sebuah wilayah di Indonesia, tetapi pengumpulan manual dengan menjelajahi peta memakan waktu. OpenStreetMap menyimpan data geometri dan tag secara terbuka dan dapat dikueri langsung melalui Overpass API, dengan antarmuka web Overpass Turbo sebagai ruang kerjanya. Anda diminta mengambil data tag tertentu untuk wilayah kajian, menyimpannya sebagai berkas vektor yang tertata di QGIS, dan menyebutkan atribusi serta ketentuan lisensi yang menyertai data tersebut.",
    "prerequisites": [
        "Lab qgis-03-load-data selesai",
        "Lab qgis-08-attributes selesai atau terbiasa membaca tabel atribut",
    ],
    "dataset": "Data diambil langsung dari OpenStreetMap melalui Overpass API pada overpass-turbo.eu, sehingga tidak diperlukan berkas unduhan awal; daftar kunci dan nilai tag dijelaskan pada wiki.openstreetmap.org (halaman Map Features) dan dapat ditelusuri pada taginfo.openstreetmap.org. Pilih wilayah kajian berukuran kota atau kabupaten agar kueri berjalan cepat dan hasilnya mudah ditelaah.",
    "steps": [
        "Pahami model tag OpenStreetMap terlebih dahulu: buka wiki.openstreetmap.org dan baca halaman Map Features; perhatikan bahwa setiap objek menyimpan pasangan kunci dan nilai, misalnya amenity untuk fasilitas publik (hospital, school), highway untuk jaringan jalan, dan natural untuk fitur alam (water, forest); kualitas pelengkapan tag berbeda antar wilayah karena data dibangun komunitas, sehingga jumlah hasil kueri mencerminkan kondisi pemetaan di wilayah itu.",
        "Buka overpass-turbo.eu pada peramban dan biarkan pada pengaturan bawaan; geser dan perbesar peta sampai wilayah kajian Anda di Indonesia mengisi tampilan; perhatikan bahwa peta dasar yang ditampilkan memakai data OpenStreetMap.",
        "Jalankan kueri pertama dengan wizard: klik tombol Wizard, ketik ungkapan sederhana seperti amenity=school, lalu jalankan; wizard menerjemahkan ungkapan itu menjadi kueri Overpass QL dan menandai kotaknya pada peta; baca teks kueri yang muncul pada panel kiri untuk mulai mengenali strukturnya.",
        "Bedah sintaks Overpass QL dasar dari hasil wizard: baris pengaturan [out:json][timeout:...] mengatur format dan batas waktu, pernyataan node, way, dan relation memilih jenis elemen, filter dalam tanda kurung siku seperti [\"amenity\"=\"school\"] menyaring tag, filter dalam tanda kurung biasa membatasi wilayah, dan pernyataan out mengatur keluaran; lakukan modifikasi kecil, misalnya mengganti nilai amenity menjadi hospital, lalu jalankan ulang dan bandingkan hasilnya.",
        "Kendalikan cakupan wilayah secara sadar: makro {{bbox}} pada kueri otomatis diganti dengan batas peta yang sedang dilihat, jadi arahkan peta persis ke wilayah kajian sebelum menjalankan kueri; bila perlu wilayah tetap yang dapat direproduksi, gunakan pernyataan area berdasarkan nama wilayah administratif (baca halaman Overpass QL di wiki.openstreetmap.org untuk sintaksnya) atau angka batas dalam urutan selatan, barat, utara, timur yang Anda ambil sendiri dari peta; jangan menyalin angka bbox dari contoh pihak lain karena angka itu hanya sah untuk wilayah penulisnya.",
        "Telaah hasil pada peta interaktif: Overpass Turbo menampilkan setiap hasil sebagai simbol pada peta; klik simbol untuk membaca tag lengkap satu objek, buka panel Data untuk melihat daftar hasil, dan catat jumlah fiturnya; ulangi kueri dengan satu kunci lain pada wilayah yang sama (misalnya highway atau natural) dan bandingkan sifat hasilnya, karena kunci highway umumnya menghasilkan way berbentuk garis, sedangkan amenity dapat berupa node maupun way.",
        "Ekspor hasil sebagai GeoJSON: buka tab Export, pilih unduhan data dalam format GeoJSON, dan simpan berkasnya ke folder proyek Anda; perhatikan bahwa node menjadi geometri titik pada ekspor, sedangkan way menjadi garis atau poligon sesuai konten tag dan pernyataan out pada kueri.",
        "Muat hasil ke QGIS dan simpan ke GeoPackage: gunakan Layer > Add Layer > Add Vector Layer atau seret berkas ke panel Layers; periksa properti layer dan pastikan CRS-nya WGS 84 (EPSG:4326) sebagaimana lazimnya GeoJSON dari Overpass; klik kanan layer > Export > Save Features As, pilih format GeoPackage, tetapkan nama berkas dan nama layer, lalu aktifkan opsi memuat layer hasil.",
        "Tutup dengan telaah atribut dan lisensi: buka tabel atribut di QGIS dan cocokkan kolom hasil ekspor dengan tag yang Anda telaah pada langkah enam; tulis atribusi baku OpenStreetMap contributors pada peta atau laporan yang memakai data ini; baca halaman hak cipta dan lisensi di osm.org/copyright, catat bahwa data OpenStreetMap berlisensi Open Database License (ODbL) dengan kewajiban atribusi serta ketentuan share-alike bagi yang mendistribusikan data turunan.",
    ],
    "scientificExplanation": "Overpass API adalah mesin kueri untuk basis data OpenStreetMap; Overpass Turbo adalah antarmuka web resmi di atasnya yang menyediakan editor kueri, wizard, dan peta pratinjau interaktif. Data OSM tersusun atas elemen node, way, dan relation yang masing-masing dapat membawa tag berupa pasangan kunci dan nilai; kueri Overpass QL memilih elemen dengan kombinasi filter jenis elemen, filter tag dalam tanda kurung siku, dan filter spasial seperti bounding box atau area. Makro {{bbox}} adalah fitur Overpass Turbo yang diganti dengan batas tampilan peta sebelum kueri dikirim, sehingga cakupan kueri mengikuti pandangan pengguna alih-alih mengeksekusi kueri seluruh planet yang berat bagi server. Hasil kueri dapat diekspor menjadi GeoJSON, format pertukaran vektor berbasis JSON yang lazimnya memakai CRS WGS 84 (EPSG:4326), lalu dimuat ke QGIS dan disatukan dalam GeoPackage, kontainer data OGC berbasis SQLite yang menampung banyak layer dalam satu berkas. Dari sisi legal, keseluruhan data OpenStreetMap berlisensi Open Database License (ODbL); pengguna wajib mencantumkan atribusi yang ditentukan dan, bila mendistribusikan basis data turunan, mengikuti ketentuan share-alike sebagaimana dirinci pada osm.org/copyright. Karena pelengkapan data komunitas tidak seragam antar wilayah, hasil kueri Overpass harus dibaca sebagai cerminan kondisi pemetaan OSM, bukan sebagai inventarisasi lapangan yang lengkap.",
    "expectedOutput": "Berkas GeoJSON hasil ekspor dari Overpass Turbo dan satu GeoPackage QGIS berisi layer hasil; ditambah catatan singkat yang memuat teks kueri akhir, jumlah fitur per kueri, contoh tag yang tampil di tabel atribut, baris atribusi OpenStreetMap contributors, dan ringkasan poin ketentuan ODbL yang relevan untuk laporan Anda.",
    "commonMistakes": [
        "Menyalin angka bounding box dari contoh pihak lain tanpa memeriksa apakah wilayahnya memang wilayah kajian Anda",
        "Menulis kunci atau nilai tag dari ingatan tanpa memeriksa wiki.openstreetmap.org sehingga kueri sah secara sintaks tetapi menghasilkan nol fitur",
        "Menjalankan kueri saat peta masih menampilkan cakupan luas sehingga waktu tunggu habis karena volume data",
        "Mempublikasikan peta hasil tanpa atribusi OpenStreetMap contributors",
        "Menganggap hasil kueri sebagai daftar fasilitas yang lengkap di lapangan, padahal kelengkapannya mengikuti pemetaan komunitas",
    ],
    "troubleshooting": [
        "Kueri berakhir timeout: perbesar zoom sehingga wilayah lebih kecil, batasi jenis elemen atau kombinasi tag, dan naikkan nilai timeout pada baris pengaturan bila perlu.",
        "Hasil kueri kosong padahal objek seharusnya ada: periksa ejaan kunci dan nilai tag, lalu telusuri taginfo.openstreetmap.org untuk menemukan nilai yang benar-benar dipakai mapper di wilayah Anda.",
        "GeoJSON gagal dimuat di QGIS: pastikan berkas berekstensi .geojson dan pilih jenis berkas GeoJSON pada dialog muat; bila geometrinya bermasalah, periksa dengan alur lab qgis-geometri-validasi.",
        "Overpass Turbo lambat atau tidak merespons: muat ulang halaman dan coba beberapa saat kemudian, atau ganti endpoint server pada pengaturan Overpass Turbo.",
    ],
    "challenge": "Bangun kueri gabungan (union) untuk dua kelas fasilitas sekaligus pada wilayah yang sama, misalnya amenity=hospital dan amenity=pharmacy, dengan membungkus dua pernyataan elemen dalam satu pasang kurung; ekspor sebagai GeoJSON, simpan ke satu GeoPackage yang sama, lalu tulis perbandingan jumlah dan sebaran kedua kelas beserta atribusi dan keterangan lisensinya.",
    "assessment": "Jelaskan struktur tag OpenStreetMap dan perbedaan peran kunci amenity, highway, serta natural; uraikan bagian-bagian kueri Overpass QL yang Anda jalankan beserta fungsi filter wilayah dan makro {{bbox}}; jelaskan alasan mengekspor ke GeoJSON lalu menyimpannya ke GeoPackage; serta tuliskan ketentuan ODbL yang wajib Anda patuhi bila peta hasil dipublikasikan.",
    "references": [
        "Overpass Turbo, antarmuka web resmi Overpass API: overpass-turbo.eu",
        "Wiki OpenStreetMap: halaman Map Features, Overpass API, dan Overpass turbo (wiki.openstreetmap.org)",
        "Taginfo OpenStreetMap untuk penelusuran tag: taginfo.openstreetmap.org",
        "Hak cipta dan lisensi OpenStreetMap (ODbL): osm.org/copyright",
        "QGIS User Guide: memuat data vektor dan menyimpan ke GeoPackage (docs.qgis.org)",
    ],
}

# ---------------------------------------------------------------------------
# Lab baru 2: Analisis Kerapatan Kernel (Peta Heatmap)
# ---------------------------------------------------------------------------

LAB_KERNEL = {
    "id": "qgis-kernel-density",
    "title": "Analisis Kerapatan Kernel (Peta Heatmap)",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["QGIS"],
    "objectives": [
        "Menjelaskan konsep estimasi kerapatan kernel (KDE) beserta peran kernel, radius atau bandwidth, dan ukuran piksel keluaran",
        "Menjalankan algoritma Heatmap dari Processing Toolbox QGIS untuk mengubah layer titik menjadi raster kepadatan",
        "Merender raster kepadatan dengan Singleband pseudocolor agar pusat kerapatan mudah dibaca",
        "Menguraikan konsekuensi pemilihan kernel dan radius terhadap bentuk permukaan kepadatan",
        "Membandingkan KDE dengan interpolasi IDW dan menentukan kapan masing-masing metode tepat dipakai",
    ],
    "scenario": "Unit kerja Anda meminta satu peta heatmap yang menunjukkan pusat kepadatan dari kumpulan titik fasilitas, misalnya sebaran lokasi fasilitas publik pada wilayah kota, untuk mendukung gambaran awal perencanaan. Data titik memang tersedia, tetapi pertanyaannya bukan nilai terukur di setiap titik melainkan seberapa rapat titik berkumpul di suatu tempat. Anda diminta menghitung kerapatan kernel di QGIS, menyetel parameter yang masuk akal, merender hasilnya dengan baik, dan menjelaskan batasan interpretasi peta heatmap kepada pembaca laporan.",
    "prerequisites": [
        "Lab qgis-10-raster-intro selesai atau pemahaman dasar raster",
        "Memahami konsep CRS proyeksi meter dari lab qgis-04-crs",
        "Lab qgis-idw-interpolasi selesai untuk dapat membandingkan kedua metode",
    ],
    "dataset": "Satu layer titik dari sumber yang Anda miliki secara sah: hasil digitasi sendiri, data proyek, atau data terbuka yang berlisensi jelas; titik fasilitas dari OpenStreetMap yang diambil pada lab qgis-overpass-data dapat dipakai dengan mencantumkan atribusi dan mematuhi ketentuan lisensinya. Lab ini tidak menyediakan angka contoh tertentu karena penekanannya pada prosedur, pengaturan parameter, dan interpretasi.",
    "steps": [
        "Siapkan layer titik: muat layer melalui Layer > Add Layer > Add Vector Layer dan pastikan proyek memakai CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs, karena radius heatmap dihitung dalam satuan peta; buka tabel atribut untuk memastikan jumlah fitur masuk akal dan, bila tersedia, kenali satu kolom numerik yang dapat dipakai sebagai bobot.",
        "Kenali dua jalur kerapatan pada QGIS: jalur penuh adalah algoritma Heatmap pada Processing Toolbox yang menghasilkan berkas raster, sedangkan pratinjau cepat adalah render type Heatmap pada Properties > Symbology layer titik yang hanya menggambar gaya tanpa menghasilkan berkas; latih keduanya untuk wilayah yang sama dan catat perbedaannya.",
        "Jalankan percobaan pertama dengan algoritma Heatmap: pada dialog algoritma tetapkan radius dan ukuran piksel keluaran (pixels), biarkan kernel pada pilihan bawaan, dan pastikan extent output mencakup wilayah kajian; jalankan algoritma, lalu amati bahwa raster muncul dengan nilai terbesar di sekitar kelompok titik yang rapat.",
        "Render hasil dengan benar: klik kanan raster hasil > Properties > Symbology, pilih render Singleband pseudocolor, tekan Classify agar rentang nilai dihitung dari raster, dan pilih color ramp gradasi yang intuitif dari kerapatan rendah ke tinggi; coba jumlah kelas dan mode interpolasi warna berbeda, lalu tetapkan satu pilihan yang paling mudah dibaca.",
        "Uji sensitivitas radius: jalankan ulang algoritma dengan radius kecil dan radius besar sambil mempertahankan parameter lain; radius kecil membuat puncak sempit yang mengikuti titik individual, sedangkan radius besar menghasilkan permukaan halus yang dapat menyatukan pusat kerapatan yang sebenarnya terpisah; rangkum temuan dalam tabel perbandingan parameter.",
        "Uji kernel dan opsi keluaran: ganti kernel lain yang tersedia pada dropdown algoritma (makna masing-masing dijelaskan pada panel bantuan) dan bandingkan bentuk permukaannya; perhatikan juga opsi nilai keluaran yang tersedia, misalnya kepadatan mentah berbanding nilai yang diskalakan, dan catat pengaruhnya terhadap rentang angka raster; parameter tambahan yang hanya berlaku untuk kernel tertentu, seperti penurunan bobot pada kernel triangular, juga dijelaskan pada panel bantuan.",
        "Uji ukuran piksel: bandingkan ukuran piksel kasar dan halus dengan radius yang sama; piksel halus menajamkan tampilan namun memperbesar berkas tanpa selalu menambah informasi, terutama bila radiusnya kecil; pilih ukuran piksel yang sepadan dengan ketelitian data titik Anda.",
        "Bandingkan dengan IDW: jalankan IDW interpolation pada layer titik yang sama seperti pada lab qgis-idw-interpolasi atau gunakan hasil lab tersebut; bandingkan sifat keduanya secara konseptual, yaitu KDE menghitung kepadatan keberadaan titik per satuan luas dan tidak memerlukan atribut nilai terukur, sedangkan IDW memperkirakan nilai atribut sampel di lokasi tanpa sampel; keduanya sama-sama permukaan perkiraan, bukan pengukuran lapangan.",
        "Susun keluaran akhir: rapikan tampilan peta dan tambahkan atribusi sumber data titik (komposisi penuh dapat mengikuti lab qgis-09-maplayout), lalu tulis paragraf interpretasi yang menyebut parameter akhir (kernel, radius, ukuran piksel), lokasi pusat kerapatan yang stabil, serta batasan bahwa peta heatmap sensitif terhadap parameter dan bergantung pada kelengkapan data titik.",
    ],
    "scientificExplanation": "Kernel density estimation (KDE) menempatkan satu fungsi kernel di sekitar setiap titik dan menjumlahkan kontribusinya: nilai pada suatu piksel merupakan akumulasi bobot dari semua titik yang berjarak dalam radius, dengan bobot menurun seiring jarak menurut bentuk kernel yang dipilih. Kernel quartic memberi penurunan bobot yang halus dan menjadi pilihan bawaan pada QGIS, kernel triangular menurun secara linier hingga nol pada tepi radius, dan kernel uniform memberi bobot sama di seluruh radius sehingga tepi permukaannya lebih tegas; bentuk lain tersedia pada dropdown algoritma dan dijelaskan pada panel bantuan. Radius atau bandwidth mengatur neraca antara detail dan penghalusan: radius kecil menonjolkan kerapatan lokal namun membuat peta tampak seperti gumpalan di sekitar titik, sedangkan radius besar menonjolkan struktur luas namun dapat menyamarkan pusat yang berdekatan. Ukuran piksel keluaran memengaruhi kualitas tampilan dan ukuran berkas tanpa mengubah konsep perhitungan. Keluaran KDE berupa kepadatan titik per satuan luas, bukan nilai atribut terukur, sehingga peta heatmap menjawab pertanyaan seberapa rapat keberadaan titik, bukan berapa besar suatu besaran di lokasi tanpa sampel; kebutuhan yang kedua lebih tepat dijawab interpolasi seperti IDW yang menimbang nilai sampel menurut jarak. Interpretasi heatmap juga bergantung pada kelengkapan data: wilayah yang tampak jarang bisa jadi wilayah yang minim pemetaan, bukan wilayah yang benar-benar kosong.",
    "expectedOutput": "Raster KDE yang dirender dengan Singleband pseudocolor dan color ramp yang mudah dibaca, tabel perbandingan variasi radius, kernel, dan ukuran piksel, satu pembanding singkat dengan hasil IDW dari lab qgis-idw-interpolasi, serta paragraf interpretasi yang mencantumkan parameter akhir, batasan interpretasi, dan atribusi sumber data titik.",
    "commonMistakes": [
        "Menghitung heatmap saat CRS masih derajat sehingga radius yang dimaksudkan dalam meter menjadi tidak bermakna",
        "Membaca nilai tinggi sebagai besaran atribut seperti harga atau curah hujan, padahal nilai itu kepadatan keberadaan titik",
        "Memakai radius terlalu kecil sehingga peta hanya menampilkan gumpalan di sekitar tiap titik, atau terlalu besar sehingga semua pusat menyatu, tanpa uji sensitivitas",
        "Menafsirkan wilayah dengan kepadatan rendah sebagai wilayah yang kosong tanpa mempertimbangkan kelengkapan data",
        "Memilih ukuran piksel terlalu halus sehingga berkas membengkak tanpa menambah informasi",
    ],
    "troubleshooting": [
        "Algoritma Heatmap tidak ditemukan: pastikan provider QGIS aktif pada pengaturan Processing dan ketik kata kunci Heatmap pada kotak pencarian Processing Toolbox.",
        "Raster hasil kosong atau extent salah: periksa bahwa layer berisi fitur, extent output memuat wilayah kajian, serta kombinasi radius dan ukuran piksel menghasilkan dimensi raster yang masuk akal.",
        "Raster tampil hampir seragam: radius terlalu besar relatif terhadap luas wilayah sehingga kontribusi titik tercampur merata; kecilkan radius atau perkecil wilayah kajian.",
        "Hasil sulit dibaca: gunakan render Singleband pseudocolor dengan Classify, naikkan jumlah kelas, atau coba color ramp lain agar gradasi kerapatan terlihat.",
    ],
    "challenge": "Buat dua raster KDE dari layer titik yang sama dengan dua radius berbeda namun kernel dan ukuran piksel identik, render keduanya dengan color ramp yang persis sama, lalu tulis satu paragraf analisis sensitivitas: pusat kerapatan mana yang muncul stabil pada kedua radius, mana yang hanya muncul pada satu radius, dan radius mana yang lebih sesuai untuk tujuan analisis Anda.",
    "assessment": "Jelaskan cara KDE membentuk nilai pada setiap piksel serta fungsi kernel, radius, dan ukuran piksel keluaran; uraikan perbedaan mendasar antara KDE dan interpolasi IDW beserta contoh tujuan analisis yang cocok untuk masing-masing; dan jelaskan mengapa kelengkapan data titik harus disebutkan ketika mempresentasikan peta heatmap.",
    "references": [
        "QGIS User Guide: algoritma Heatmap (kernel density estimation) pada Processing (docs.qgis.org)",
        "QGIS User Guide: render type Heatmap pada simbologi layer titik (docs.qgis.org)",
        "QGIS User Guide: render Singleband pseudocolor untuk raster (docs.qgis.org)",
        "QGIS User Guide: algoritma IDW interpolation pada Processing (docs.qgis.org)",
    ],
}

# ---------------------------------------------------------------------------
# Validasi dan penulisan
# ---------------------------------------------------------------------------

MODEL_KEYS = [
    "id", "title", "difficulty", "minutes", "software", "objectives",
    "scenario", "prerequisites", "dataset", "steps", "scientificExplanation",
    "expectedOutput", "commonMistakes", "troubleshooting", "challenge",
    "assessment", "references",
]
ALLOWED_DIFFICULTY = {"pemula", "pemula-menengah", "menengah"}
NEW_LABS = [LAB_OVERPASS, LAB_KERNEL]


def validate_lab(lab):
    assert list(lab.keys()) == MODEL_KEYS, "urutan/kunci field tidak identik: %s" % lab["id"]
    assert 60 <= lab["minutes"] <= 85, "minutes di luar rentang 60-85: %s" % lab["id"]
    assert lab["difficulty"] in ALLOWED_DIFFICULTY, "difficulty tidak dikenal: %s" % lab["id"]
    assert isinstance(lab["objectives"], list) and lab["objectives"], "objectives kosong: %s" % lab["id"]
    assert isinstance(lab["steps"], list) and len(lab["steps"]) >= 8, "steps terlalu sedikit: %s" % lab["id"]
    for k in MODEL_KEYS:
        if k in ("software", "objectives", "prerequisites", "steps", "commonMistakes", "troubleshooting", "references"):
            continue
        if k in ("minutes",):
            continue
        assert isinstance(lab[k], str) and lab[k].strip(), "field %s kosong: %s" % (k, lab["id"])


def main():
    raw = open(LABS_PATH, encoding="utf-8").read()
    data = json.loads(raw)
    labs = data["labs"]
    before = len(labs)
    assert before == 19, "jumlah lab awal tidak 19: %d" % before
    assert set(data.keys()) == {"labs"}, "kunci tingkat atas berubah"

    # Pastikan penulisan ulang dengan indent=1 + ensure_ascii=False stabil
    assert json.dumps(data, indent=1, ensure_ascii=False) + "\n" == raw, \
        "format berkas tidak stabil terhadap json.dumps(indent=1)"

    ids_before = [l["id"] for l in labs]
    for lab in NEW_LABS:
        assert lab["id"] not in ids_before, "id sudah ada: %s" % lab["id"]

    # Validasi struktur tiap lab baru
    for lab in NEW_LABS:
        validate_lab(lab)

    # Validasi prerequisite: hanya boleh merujuk id lab yang ada (setelah append)
    all_ids = set(ids_before) | {l["id"] for l in NEW_LABS}
    for lab in NEW_LABS:
        for preq in lab["prerequisites"]:
            refs = set(re.findall(r"[a-z0-9\-]{3,}(?:-[a-z0-9\-]+)+", preq))
            for ref in refs:
                assert ref in all_ids, "prerequisite merujuk id tak dikenal (%s): %s" % (ref, preq)

    # Append di akhir array
    labs.extend(NEW_LABS)
    assert len(labs) == 21, "jumlah lab akhir bukan 21: %d" % len(labs)

    out = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    assert out.count("\u2014") == 0, "em dash (U+2014) ditemukan"
    assert out.count("\u2013") == 0, "en dash (U+2013) ditemukan"

    with open(LABS_PATH, "w", encoding="utf-8") as f:
        f.write(out)

    # Validasi akhir: baca ulang berkas
    reloaded = json.load(open(LABS_PATH, encoding="utf-8"))
    assert len(reloaded["labs"]) == 21
    final_text = open(LABS_PATH, encoding="utf-8").read()
    em = final_text.count("\u2014")
    en = final_text.count("\u2013")

    print("JSON valid")
    print("Jumlah lab: %d" % len(reloaded["labs"]))
    print("Lab baru 1: %s (%s)" % (NEW_LABS[0]["id"], NEW_LABS[0]["title"]))
    print("Lab baru 2: %s (%s)" % (NEW_LABS[1]["id"], NEW_LABS[1]["title"]))
    print("EM DASH: NOL" if em == 0 else "EM DASH: %d DITEMUKAN" % em)
    print("EN DASH: NOL" if en == 0 else "EN DASH: %d DITEMUKAN" % en)
    return 0


if __name__ == "__main__":
    sys.exit(main())
