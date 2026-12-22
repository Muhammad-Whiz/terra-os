# -*- coding: utf-8 -*-
"""C-57: tambah 2 lab (analisis jaringan QGIS; ekspor batch atlas) ke labs.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash."""
import json, sys, unicodedata

PATH = "content/curated/labs.json"

LAB_NET = {
    "id": "qgis-network-service-area",
    "title": "Analisis Jaringan Jalan dengan Service Area QGIS",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["QGIS"],
    "objectives": [
        "Memuat jaringan jalan siap analisis dan memeriksa ketersambungan geometri garis sebelum analisis jaringan",
        "Menjalankan algoritma Service area (from point) pada Processing untuk memetakan wilayah terjangkau jalan dari satu fasilitas",
        "Menjalankan algoritma Shortest path (point to point) untuk menemukan rute terpendek antara dua titik kajian",
        "Mengisi parameter biaya tempuh dan field arah sehingga perbedaan kelas jalan ikut memengaruhi hasil",
        "Menafsirkan peta service area secara kualitatif sebagai indikasi keterjangkauan jaringan, bukan pernyataan waktu tempuh mutlak"
    ],
    "scenario": "Unit perencanaan fasilitas publik di satu kecamatan meminta gambaran awal wilayah yang dapat dijangkau dari satu gerbang layanan melalui jaringan jalan. Analisis buffer garis lurus yang dipraktikkan pada lab sebelumnya mengabaikan topologi jalan sehingga wilayah terjangkau tampak membulat tanpa dasar; petugas membutuhkan pendekatan yang mengikuti jalan benar dan tetap dapat dijelaskan secara kualitatif dalam rapat teknis.",
    "prerequisites": [
        "Lab qgis-05-buffer selesai atau memahami keterbatasan buffer garis lurus terhadap topologi jaringan",
        "Lab qgis-overpass-data selesai atau memiliki layer jaringan jalan OSM dengan atribusi dan kepatuhan ODbL",
        "Lab qgis-04-crs selesai atau terbiasa mengatur CRS proyeksi meter untuk pengukuran jarak"
    ],
    "dataset": "Layer garis jalan satu kecamatan atau kota kecil dengan atribut kelas jalan, serta satu layer titik fasilitas asal dan satu layer titik tujuan latihan. Sumber data yang sah antara lain hasil unduhan Overpass Turbo pada lab qgis-overpass-data yang wajib menyertakan atribusi dan mematuhi ketentuan ODbL, berkas jalan wilayah Indonesia dari peladen unduhan Geofabrik pada download.geofabrik.de, atau data jalan proyek Anda sendiri. Jika memakai OpenStreetMap, tuliskan atribusi pada keluaran akhir. Simpan data pada folder proyek dan pastikan layer memakai CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs.",
    "steps": [
        "Siapkan proyek dan data: buat folder proyek, muat layer jalan dan layer titik melalui Layer > Add Layer > Add Vector Layer, atur CRS proyek dan pastikan layer memakai CRS proyeksi meter, lalu simpan proyek dengan nama deskriptif.",
        "Periksa kesiapan topologi jaringan: jalankan algoritma Check Validity pada kelompok Vector geometry tools untuk menemukan geometri rusak, periksa potongan garis yang terputus pada persimpangan, dan catat segmen bermasalah; jaringan dengan simpul yang tidak bersambung akan menghasilkan wilayah terjangkau yang robek.",
        "Kenali keluarga algoritma network analysis: buka Processing Toolbox, ketik network pada kotak pencarian, dan temukan kelompok Network analysis berisi algoritma Service area dan Shortest path; buka halaman dokumentasi Network analysis pada QGIS User Guide untuk membaca makna tiap parameter sebelum mengisi dialog.",
        "Jalankan Service area (from point): isi Vector layer representing network dengan layer jalan, isi Path type to calculate dengan Shortest, isi Start point dengan koordinat fasilitas atau pilih dari layer titik, isi Travel cost dengan jarak tempuh maksimal dalam satuan meter sesuai skenario latihan Anda, lalu jalankan dan perhatikan dua keluaran yaitu jaringan yang terjangkau dan garis batas wilayah terjangkau.",
        "Jalankan Shortest path (point to point): isi layer jaringan yang sama, isi Start point dan End point dari dua titik latihan, jalankan dengan Path type to calculate = Shortest, lalu periksa rute hasil dan bandingkan jaraknya dengan jarak garis lurus kedua titik.",
        "Pertimbangkan biaya dan arah: bila data jalan Anda memiliki atribut arah satu arah, buka dialog algoritma Shortest path dan isi Direction field dengan kolom arah, tetapkan Value for forward direction, Value for backward direction, dan Default direction sesuai cara kolom tersebut menyandi arah, kemudian ulangi analisis dan catat perubahan rute.",
        "Bandingkan dengan buffer: jalankan algoritma Buffer jarak 800 meter pada titik fasilitas yang sama sebagai pembanding metodologis, tampilkan layer buffer dan layer batas service area berdampingan dengan simbologi garis berbeda, dan tangkap tangkapan layar perbandingan bentuk wilayah.",
        "Susun lembar interpretasi: buat layout sederhana berisi dua peta komparasi, tuliskan keterangan bahwa service area mengikuti jaringan jalan dan buffer mengikuti jarak euclidean, serta cantumkan atribusi data dan batasan analisis seperti tidak memperhitungkan arus lalu lintas nyata.",
        "Ekspor dan arsipkan: ekspor layout ke PDF, simpan berkas proyek, dan tulis catatan singkat berisi parameter yang dipakai pada setiap algoritma agar analisis dapat diulang orang lain dengan hasil yang konsisten."
    ],
    "scientificExplanation": "Analisis jaringan memodelkan jalan sebagai graf berbentuk simpul dan sisi: setiap pertemuan dua garis adalah simpul dan setiap ruas jalan adalah sisi yang memiliki biaya tempuh. Algoritma service area menjajaki sisi yang dapat dicapai dari titik asal selama akumulasi biaya belum melewati batas Travel cost, lalu QGIS menyajikan sisi tersebut sebagai layer jaringan terjangkau dan garis batas wilayahnya. Pendekatan ini berbeda mendasar dari buffer euclidean yang menggambar lingkaran jarak dari titik tanpa mempertimbangkan sambungan jalan, sehingga service area menyusut pada wilayah dengan jaringan jarang dan memanjang mengikuti koridor jalan padat. Parameter Direction field memungkinkan jaringan memperhitungkan larangan arah seperti jalan satu arah; cara penyandian arah menentukan nilai yang harus diisi pada parameter nilai arah maju, mundur, dan bawaan, sehingga membaca dokumentasi sebelum mengisi dialog menjadi langkah yang tidak dapat dilewati. Hasil analisis tetap bersifat kualitatif untuk perencanaan awal karena tidak memasukkan arus lalu lintas nyata, kondisi permukaan, atau kejadian kemacetan.",
    "expectedOutput": "Satu layer batas service area dari titik fasilitas yang menunjukkan wilayah terjangkau mengikuti jalan, satu rute terpendek antara dua titik latihan beserta perbandingan jaraknya dengan garis lurus, satu peta komparasi buffer 800 meter lawan service area yang memperlihatkan perbedaan bentuk wilayah, serta catatan parameter dan batasan analisis. Laporan refleksi memuat temuan kualitatif: di bagian kecamatan mana wilayah terjangkau menyusut karena jaringan jarang dan mengapa buffer menghasilkan kesan keterjangkauan yang terlalu optimistis.",
    "commonMistakes": [
        "Menjalankan analisis saat layer jalan masih CRS geografis sehingga nilai Travel cost dalam meter sebenarnya dibaca sebagai derajat dan hasil tidak bermakna",
        "Membiarkan segmen garis tidak bersambung di persimpangan sehingga wilayah terjangkau robek menjadi pulau pulau terpisah",
        "Mengisi Direction field dengan kolom yang tidak benar benar menyandi arah sehingga rute mengabaikan jalan satu arah atau sebaliknya salah membatasi",
        "Menafsirkan batas service area sebagai janji waktu tempuh pengguna alih alih indikasi keterjangkauan jaringan kualitatif",
        "Menyebarkan peta hasil tanpa atribusi OpenStreetMap padahal jaringan jalan bersumber dari data OSM yang mewajibkan atribusi dan kepatuhan ODbL"
    ],
    "troubleshooting": [
        "Service area hasil kosong: pastikan titik Start point berada tepat pada jaringan; gunakan snapping atau geser titik ke garis jalan terdekat lalu jalankan ulang",
        "Wilayah terjangkau robek pada banyak tempat: periksa ketersambungan ujung garis pada persimpangan, perbaiki dengan algoritma penyambung atau Extent snapping pada data, lalu ulangi",
        "Rute hasil jelas salah atau berputar: periksa isi Direction field dan nilai arah maju, mundur, serta bawaan; cocokkan dengan cara penyandian arah pada data Anda",
        "Keluaran tidak dimuat: pastikan kedua keluaran algoritma tidak dimatikan pada dialog dan diberi nama keluaran sebelum menjalankan"
    ],
    "challenge": "Ulangi analisis service area untuk tiga fasilitas berbeda pada kecamatan yang sama, gabungkan batas wilayah terjangkau ketiganya, dan tandai desa atau kelurahan yang tidak tersentuh oleh wilayah mana pun sebagai indikasi kesenjangan keterjangkauan kualitatif; susun satu peta ringkasan dengan keterangan metode dan batasan, lalu tuliskan dua paragraf rekomendasi kualitatif tanpa mengklaim angka waktu tempuh.",
    "assessment": "Jelaskan perbedaan konseptual buffer euclidean dan service area berbasis jaringan beserta implikasinya pada bentuk wilayah terjangkau; uraikan makna parameter Travel cost, Path type to calculate, dan Direction field pada algoritma network analysis QGIS; dan tunjukkan langkah pemeriksaan topologi yang wajib dilakukan sebelum analisis agar hasil tidak robek.",
    "references": [
        "QGIS User Guide: algoritma Network analysis Service area dan Shortest path pada Processing (docs.qgis.org)",
        "QGIS Training Manual: latihan analisis vektor dan topologi (docs.qgis.org)",
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright"
    ]
}

LAB_ATLAS_BATCH = {
    "id": "qgis-atlas-batch-export",
    "title": "Ekspor Batch Layout Peta dengan Atlas Generator QGIS",
    "difficulty": "menengah",
    "minutes": 60,
    "software": ["QGIS"],
    "objectives": [
        "Menyiapkan layout atlas sebagai template produksi yang siap diekspor massal, melanjutkan keterampilan lab qgis-atlas-report",
        "Mengatur Page name pada pengaturan atlas agar nama berkas ekspor berasal dari atribut fitur secara otomatis",
        "Menerapkan data-defined override pada item layout sehingga elemen peta berubah mengikuti fitur coverage",
        "Menjalankan ekspor batch ke satu berkas PDF berhalaman banyak dan ke berkas PDF terpisah per fitur",
        "Menyusun daftar periksa kontrol kualitas keluaran batch sebelum berkas didistribusikan"
    ],
    "scenario": "Unit kartografi diminta menerbitkan atlas profil desa satu kecamatan untuk rapat kerja tahunan. Arsip meminta satu berkas PDF berhalaman banyak, sedangkan lampiran undangan meminta satu berkas per desa yang namanya tertata rapi. Ekspor manual satu per satu memakan waktu dan rawan tertukar nama; petugas membutuhkan alur ekspor batch yang penamaannya otomatis dari data dan hasilnya dapat diperiksa secara sistematis.",
    "prerequisites": [
        "Lab qgis-atlas-report selesai atau terbiasa mengaktifkan atlas dan mengendalikan map item pada Print Layout",
        "Lab qgis-09-maplayout selesai atau memahami item layout dasar seperti map, label, legenda, dan skala bar",
        "Terbiasa menulis ekspresi QGIS dasar pada label sebagaimana dipraktikkan pada lab qgis-08-attributes"
    ],
    "dataset": "Coverage layer batas desa atau kecamatan satu wilayah dengan atribut nama resmi yang unik dan bersih dari karakter tak lazim, dari data proyek Anda, hasil digitasi sendiri, atau portal batas resmi seperti tanahair.indonesia.go.id sebagaimana dipraktikkan pada lab sebelumnya. Layer tematik pelengkap opsional seperti kelas tutupan lahan atau risiko bila ingin isi halaman lebih kaya. Pastikan jumlah fitur masuk akal untuk latihan, misalnya dua puluh hingga tiga puluh desa, agar ekspor batch berjalan cepat dan daftar periksa kualitas dapat dituntaskan dalam satu sesi.",
    "steps": [
        "Siapkan template: buka proyek yang memuat coverage layer desa, buat Print Layout baru, tambahkan item map, label judul, legenda, dan skala bar, lalu simpan proyek sebelum mengatur atlas.",
        "Aktifkan atlas: pada tab Atlas panel Layout centang Generate an atlas, pilih Coverage layer berupa batas desa, dan isi Page name dengan atribut nama desa; pastikan centang Control map by atlas aktif agar setiap halaman menampilkan fitur desa masing-masing.",
        "Rapikan penamaan halaman: uji ekspresi atribut nama pada pratinjau, perbaiki nilai yang mengandung spasi ganda atau karakter aneh pada data sumber, dan pastikan tidak ada dua fitur bernama sama karena nama halaman inilah yang menjadi dasar penamaan berkas ekspor per fitur.",
        "Terapkan data-defined override: pilih item label judul dan ikat teksnya pada atribut nama desa, pilih item map dan atur skala atau extent mengikuti fitur bila perlu, lalu gunakan tombol data-defined override untuk memastikan elemen berubah mengikuti fitur coverage dan bukan nilai statis.",
        "Uji pratinjau atlas: aktifkan Preview atlas, telusuri beberapa halaman, dan periksa kesesuaian extent, judul, dan legenda pada tiap fitur sebelum satu pun ekspor dijalankan; perbaiki masalah pada template, bukan pada hasil ekspor.",
        "Ekspor PDF tunggal: buka Layout > Export as PDF, pada dialog ekspor aktifkan opsi ekspor atlas sebagai satu berkas PDF tunggal, tentukan nama arsip, dan setelah selesai buka berkasnya untuk memastikan jumlah halaman sama dengan jumlah fitur coverage.",
        "Ekspor per berkas: jalankan ulang ekspor dengan opsi berkas terpisah per halaman atlas sehingga tiap desa menghasilkan satu PDF bernama sesuai Page name, simpan pada folder produksi yang berbeda dari folder kerja, dan telusuri nama berkas untuk memastikan tidak ada yang kosong atau tertimpa.",
        "Kontrol kualitas batch: buka berkas acak dari kedua bentuk keluaran, gunakan daftar periksa tertulis berisi kesesuaian judul dengan nama desa, extent tidak memotong fitur, legenda sesuai simbologi, atribusi data tertulis, dan tidak ada halaman kosong; catat temuan dan perbaiki template bila ada cacat berulang.",
        "Arsipkan alur produksi: simpan layout pada berkas proyek, tulis catatan berisi versi data, tanggal ekspor, dan pengaturan atlas yang dipakai, lalu rapikan folder produksi agar orang lain dapat mengulang ekspor dengan hasil konsisten."
    ],
    "scientificExplanation": "Atlas pada QGIS adalah siklus perenderan berulang yang mengikat satu layout ke fitur fitur coverage layer: pada setiap iterasi QGIS menetapkan variabel atlas seperti nama halaman dan fitur aktif, menggeser map item ke extent fitur bila Control map by atlas aktif, dan mengevaluasi ulang seluruh ekspresi serta data-defined override sehingga label, simbologi tertentu, dan pengaturan map item mengikuti fitur berjalan. Ekspor batch memanggil siklus itu hingga selesai: mode berkas tunggal mengumpulkan seluruh halaman ke satu PDF berurutan, sedangkan mode per berkas menulis hasil tiap iterasi ke berkas yang namanya diturunkan dari Page name, sehingga kualitas penamaan data sumber langsung menentukan keteraturan arsip. Data-defined override adalah mekanisme kunci produksi massal karena memindahkan sumber kebenaran dari tangan operator ke data; layout menjadi template dan variasi antar halaman berasal dari atribut, bukan dari suntingan manual yang rawan inkonsistensi. Daftar periksa kualitas tetap diperlukan sebab kesalahan sistematis seperti filter coverage aktif atau atribut kosong akan berulang di semua berkas.",
    "expectedOutput": "Satu berkas PDF berhalaman sebanyak fitur coverage untuk arsip, satu set berkas PDF per desa dengan nama bermakna di folder produksi, daftar periksa kontrol kualitas yang sudah dituntaskan beserta catatan temuan, dan berkas proyek yang menyimpan layout atlas sebagai template. Refleksi tertulis memuat dua perbedaan utama antara ekspor manual dan ekspor batch yang Anda rasakan serta satu cacat yang ditemukan daftar periksa dan cara memperbaikinya pada template.",
    "commonMistakes": [
        "Membiarkan dua fitur coverage bernama sama sehingga berkas ekspor per berkas saling menimpa tanpa peringatan",
        "Lupa mengaktifkan Control map by atlas sehingga seluruh halaman memakai satu extent yang sama dan atlas kehilangan maknanya",
        "Mengekspor langsung tanpa pratinjau sehingga cacat template seperti judul statis ikut tercetak di seluruh berkas",
        "Memakai atribut nama yang mengandung karakter tak lazim sehingga nama berkas berantakan atau gagal tersimpan pada sebagian sistem",
        "Menutup proyek tanpa menyimpan sehingga pengaturan atlas dan layout produksi hilang dan ekspor ulang harus disusun dari awal"
    ],
    "troubleshooting": [
        "Jumlah halaman tidak sama dengan jumlah fitur: periksa apakah coverage layer sedang terfilter, hapus filter untuk ekspor lengkap atau sadari sengaja menyaring, lalu ekspor ulang",
        "Nama berkas ekspor kosong atau generik: periksa isi Page name pada tab Atlas dan pastikan atribut terpilih benar serta tidak kosong pada fitur mana pun",
        "Label judul tidak berubah antar halaman: pastikan ikatan data-defined override menunjuk atribut yang tepat dan bukan teks statis",
        "Berkas PDF sangat besar: kurangi resolusi ekspor, sederhanakan simbologi, atau matikan layer yang tidak diperlukan pada halaman atlas sebelum ekspor ulang"
    ],
    "challenge": "Tambahkan produksi varian presentasi: ekspor ulang atlas ke berkas gambar per desa untuk lampiran slaid, kemudian susun satu halaman ringkasan berisi daftar seluruh desa beserta nama berkasnya; tulis prosedur singkat lima langkah agar rekan kerja dapat mengulang seluruh alur tanpa panduan lisan, dan uji prosedur tersebut dengan meminta anggota lain menjalankannya bila memungkinkan.",
    "assessment": "Jelaskan alur data dari fitur coverage menjadi nama berkas ekspor melalui Page name dan ekspresi atribut; uraikan perbedaan hasil ekspor PDF tunggal dan ekspor per berkas beserta kegunaan masing-masing pada unit kerja; dan sebutkan minimal tiga butir daftar periksa kualitas yang Anda pakai sebelum keluaran batch didistribusikan.",
    "references": [
        "QGIS User Guide: Atlas generation pada halaman Create output (docs.qgis.org)",
        "QGIS User Guide: data-defined override dan pengaturan atlas pada halaman Create output (docs.qgis.org)",
        "QGIS User Guide: Overview of Layout Items pada bab Print layout (docs.qgis.org)"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    labs = doc["labs"]
    model = [l for l in labs if l["id"] == "qgis-processing-modeler"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (LAB_NET, LAB_ATLAS_BATCH):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {l["id"] for l in labs}
    for new in (LAB_NET, LAB_ATLAS_BATCH):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(LAB_NET); walk(LAB_ATLAS_BATCH)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(labs, ensure_ascii=False)

    labs.append(LAB_NET)
    labs.append(LAB_ATLAS_BATCH)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 5. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["labs"]) == len(labs), "jumlah lab tidak konsisten"
    ids = [l["id"] for l in after["labs"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: labs.json kini {len(after['labs'])} entri")
    print(f"  + {LAB_NET['id']} ({LAB_NET['minutes']} mnt, {LAB_NET['difficulty']})")
    print(f"  + {LAB_ATLAS_BATCH['id']} ({LAB_ATLAS_BATCH['minutes']} mnt, {LAB_ATLAS_BATCH['difficulty']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["labs"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
