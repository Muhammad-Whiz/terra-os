# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-09',
    nameId='Geovisualisasi',
    descriptionId=(
        'Geovisualisasi mengubah peta dari pesan tetap menjadi instrumen interaktif untuk berpikir. '
        'Mahasiswa mengkaji kubus penggunaan peta MacEachren, pergeseran dari komunikasi ke eksplorasi, serta komponen peta interaktif: geser, zum, kontrol lapisan, pop-up, kueri, dan penggeser waktu. '
        'Benang praktik mencakup pustaka pemetaan web (Leaflet, OpenLayers, Mapbox GL dan MapLibre), visualisasi 3D dengan terrain serta globe virtual, hingga dasbor dan analitik visual. '
        'Topik penutup membahas peta cerita, pemetaan partisipatif (PPGIS), serta privasi dan bias dalam geovisualisasi. '
        'Praktikum menuntut mahasiswa membangun peta web dari data lokal dan mengujinya kepada pengguna nyata.'
    ),
    deepIntroduction=(
        'Selama sejarahnya peta berfungsi sebagai pesan yang sudah selesai, tetapi komputer mengubahnya menjadi ruang kerja: pengguna dapat menelusuri data, memfilter, membandingkan, dan membangun pertanyaan baru secara langsung. '
        'Geovisualisasi adalah bidang yang mengelola perubahan ini, dengan kubus penggunaan peta MacEachren sebagai peta konsepnya dan paradigma visualisasi ilmiah DiBiase sebagai penjelas posisinya dalam siklus penelitian. '
        'Dalam kerangka ini kartografi tidak lagi berhenti saat peta diterbitkan; desain berlanjut ke interaksi, kecepatan respons, dan pengalaman pengguna.\n\n'
        'Mata kuliah ini bersifat praktik: mahasiswa membangun peta web dengan Leaflet di atas data GeoJSON BPS, menata kontrol lapisan, pop-up, dan kueri; merender data vektor dengan MapLibre; membangun tur terrain 3D; dan menyusun dasbor serta peta cerita untuk kebutuhan nyata seperti kesiapsiagaan bencana dan pemetaan partisipatif kampung. '
        'Diskusi etika menutup setiap proyek: privasi lokasi individu, bias data yang terkonsentrasi pada area terhubung, dan cara menampilkan masukan masyarakat secara adil. '
        'Ujian akhirnya sederhana namun tegas: apakah produk visualisasi benar-benar dipahami dan dipakai oleh pengguna nyata.'
    ),
    objectivesId=[
        'Menjelaskan pergeseran paradigma dari komunikasi kartografis ke geovisualisasi eksploratif',
        'Membangun peta web interaktif dari data lokal dengan kontrol dan kueri yang berfungsi',
        'Merender dan menggayakan data vektor serta raster pada pustaka web modern',
        'Merancang dasbor dan peta cerita yang dapat digunakan oleh pengguna nyata',
        'Menerapkan etika geovisualisasi termasuk privasi dan bias',
        'Mengevaluasi kualitas produk interaktif melalui pengujian pengguna',
    ],
    prerequisitesId=['Kartografi Digital', 'Pengantar Sistem Informasi Geografis'],
    conceptsId=[
        {'term': 'Kubus penggunaan peta', 'en': 'map use cube', 'def': 'Kerangka MacEachren yang memosisikan penggunaan peta menurut kefamilian data, interaksi, dan audiens, dari peta publik statis hingga peta riset interaktif.'},
        {'term': 'Gaya peta vektor', 'en': 'vector tile styling', 'def': 'Pengaturan tampilan tile vektor yang dirender di klien sehingga simbol dapat diubah dinamis tanpa mengunduh ulang data.'},
        {'term': 'Dasbor', 'en': 'dashboard', 'def': 'Antarmuka yang memadukan peta, kartu indikator, dan grafik dalam satu layar untuk pemantauan berkelanjutan suatu program atau wilayah.'},
        {'term': 'Peta cerita', 'en': 'storytelling map', 'def': 'Peta yang menyusun narasi berurutan dengan media dan pandangan peta terkunci untuk memandu pembaca melalui kisah geografis.'},
        {'term': 'PPGIS', 'en': 'PPGIS', 'def': 'Pemetaan partisipatif berbasis sistem informasi geografis yang melibatkan masyarakat menggambar dan menilai ruang mereka sendiri.'},
        {'term': 'Analitik visual', 'en': 'visual analytics', 'def': 'Gabungan visualisasi interaktif dan analisis otomatis untuk mendukung penalaran atas data besar dalam waktu nyata.'},
        {'term': 'Tampilan terhubung', 'en': 'linked views', 'def': 'Penyinkronan beberapa tampilan seperti peta dan grafik sehingga seleksi pada satu tampilan tercermin pada tampilan lainnya.'},
        {'term': 'Analisis data spasial eksploratif', 'en': 'exploratory spatial data analysis', 'def': 'Pemeriksaan awal pola spasial melalui visualisasi dan statistik deskriptif sebelum hipotesis formal dibentuk.'},
    ],
    theoriesId=[
        'Kerangka geovisualisasi MacEachren',
        'Analisis data eksploratif Tukey diterapkan pada peta',
        'Paradigma visualisasi ilmiah DiBiase',
        'Semiotika Bertin yang diperluas ke interaksi',
    ],
    applicationsId=[
        'Dasbor sensus interaktif untuk pemerintah kabupaten',
        'Peta web untuk pendidikan lapangan universitas',
        'Tampilan pemetaan partisipatif kampung',
        'Peta cerita pariwisata dan warisan budaya',
        'Dasbor status bencana',
    ],
    indonesiaExamples=[
        {'title': 'Peta web interaktif data statistik BPS', 'location': 'Praktikum di kampus dan unit data pemerintah daerah', 'detail': 'Mahasiswa membangun peta Leaflet di atas GeoJSON batas desa beserta atribut statistik BPS sehingga angka sensus dapat ditelusuri per wilayah. Proyek ini menjadi dasar dasbor data sederhana untuk kantor Bappeda tingkat kabupaten.'},
        {'title': 'Pemetaan partisipatif kampung', 'location': 'Kampung-kampung kota di Indonesia dan desa rawan bencana', 'detail': 'Komunitas dan akademisi menyusun peta kampung bersama warga untuk mencatat fasilitas, risiko, dan ruang penting yang tidak tercatat data resmi. Hasilnya ditampilkan sebagai peta interaktif yang menghormati masukan masyarakat sebagai sumber sah.'},
        {'title': 'Dasbor pemantauan bencana berbasis komunitas', 'location': 'Kota-kota rawan banjir seperti Jakarta dan Semarang', 'detail': 'Inisiatif seperti PetaBencana.id mengumpulkan laporan warga dan menampilkannya sebagai dasbor banjir waktu nyata untuk dukungan BPBD. Kasus ini mencontohkan integrasi data komunitas, visualisasi interaktif, dan tanggap darurat.'},
        {'title': 'Peta cerita pariwisata dan warisan', 'location': 'Kabupaten dan kota yang mengembangkan destinasi', 'detail': 'Pemerintah daerah dan komunitas menyusun peta cerita destinasi wisata yang memandu pengunjung melalui narasi lokasi, foto, dan video. Format ini memperlihatkan kekuatan peta cerita untuk komunikasi publik.'},
    ],
    internationalExample='NASA Worldview menyediakan antarmuka web interaktif untuk menelusuri citra harian bumi dengan kontrol lapisan, penggeser waktu, dan perbandingan tanggal, menjadi contoh internasional platform geovisualisasi eksploratif yang terbuka bagi publik.',
    topicsContent=[
        {
            'titleId': 'Konsep Geovisualisasi',
            'introId': 'Pergeseran paradigma dari peta sebagai pesan ke peta sebagai instrumen berpikir.',
            'subtopics': [
                {'titleId': 'Dari komunikasi ke eksplorasi', 'explanationId': 'Geovisualisasi menggeser peran peta dari menyampaikan pesan siap pakai menjadi instrumen berpikir dan eksplorasi data. Pergeseran ini membuka peta untuk penelitian di mana pertanyaan belum pasti.', 'misconception': None},
                {'titleId': 'Kubus penggunaan peta MacEachren', 'explanationId': 'Kubus penggunaan peta MacEachren memosisikan penggunaan peta menurut kefamilian data, interaksi, dan audiens, dari peta publik statis hingga peta riset interaktif. Kubus ini menjadi peta konsep bagi lapangan geovisualisasi.', 'misconception': None},
                {'titleId': 'Paradigma visualisasi ilmiah DiBiase', 'explanationId': 'Paradigma visualisasi ilmiah DiBiase menggambarkan rentang penggunaan peta dari penemuan hingga penyajian dalam siklus penelitian. Kerangka ini menautkan kartografi dengan alur kerja ilmiah modern.', 'misconception': None},
                {'titleId': 'Kontinum interaktivitas', 'explanationId': 'Interaksi membentang dari geser-zum sederhana hingga kueri lanjutan dan penyaringan dinamis. Merancang pada titik yang tepat dalam kontinum ini menjaga keseimbangan manfaat dan kompleksitas.', 'misconception': None},
                {'titleId': 'Penggunaan peta publik versus privat', 'explanationId': 'Peta publik menuntut kesederhanaan dan akses, sedangkan peta privat untuk analisis membebaskan pilihan simbol dan kontrol. Mengetahui tujuan penggunaan menghindari desain yang salah sasaran.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Komponen Peta Interaktif',
            'introId': 'Komponen inti antarmuka peta web dan prinsip kebergunaan yang mengikat semuanya.',
            'subtopics': [
                {'titleId': 'Geser, zum, dan kontrol lapisan', 'explanationId': 'Komponen dasar peta interaktif meliputi geser, zum, dan kontrol lapisan yang mengatur apa yang tampak. Ketiganya harus bekerja halus di berbagai perangkat dan ukuran layar.', 'misconception': None},
                {'titleId': 'Pop-up, kueri, dan tabel atribut', 'explanationId': 'Pop-up dan tabel atribut membuka data di balik fitur melalui klik dan kueri. Desain pop-up yang ringkas menurunkan beban kognitif pengguna.', 'misconception': None},
                {'titleId': 'Penggeser waktu dan animasi', 'explanationId': 'Penggeser waktu dan animasi menampilkan dinamika data seperti perubahan tutupan lahan antar tahun. Kecepatan dan granularitas harus sesuai dengan fenomena yang dipresentasikan.', 'misconception': None},
                {'titleId': 'Pengalihan peta dasar', 'explanationId': 'Pengalihan peta dasar dari citra ke peta jalan membantu memandang konteks berbeda dalam satu aplikasi. Peta dasar yang netral menjaga tema utama tetap dominan.', 'misconception': None},
                {'titleId': 'Kebergunaan dan desain antarmuka', 'explanationId': 'Kebergunaan diuji dengan pengguna nyata: apakah mereka menemukan data, memahami legenda, dan tidak tersesat. Iterasi desain berdasarkan hasil uji menjadi standar pengembangan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Pustaka Pemetaan Web',
            'introId': 'Alat utama pengembang peta web: Leaflet, OpenLayers, mesin vektor, tile, dan JavaScript minimal.',
            'subtopics': [
                {'titleId': 'Dasar-dasar Leaflet', 'explanationId': 'Leaflet adalah pustaka ringan untuk peta interaktif berbasis tile dengan API sederhana, cocok untuk proyek cepat. Sebagian besar peta web sederhana di dunia berjalan di atasnya.', 'misconception': None},
                {'titleId': 'Kapabilitas OpenLayers', 'explanationId': 'OpenLayers menyediakan kapabilitas lebih luas termasuk proyeksi kustom dan kontrol tingkat lanjut. Pustaka ini menjadi pilihan untuk aplikasi yang menuntut fleksibilitas.', 'misconception': None},
                {'titleId': 'Gaya vektor Mapbox GL dan MapLibre', 'explanationId': 'Mesin peta vektor Mapbox GL dan cabang terbukanya MapLibre merender vektor langsung di klien dengan gaya dinamis. Teknologi ini menggerakkan peta modern yang halus saat zum.', 'misconception': None},
                {'titleId': 'Tile dan peta dasar', 'explanationId': 'Tile memecah peta menjadi potongan kecil per tingkat zum sehingga rendering cepat. Memilih sumber tile menentukan tampilan dan lisensi peta dasar yang boleh dipakai.', 'misconception': None},
                {'titleId': 'JavaScript minimal untuk geografer', 'explanationId': 'Geografer cukup memahami JavaScript minimal: struktur data, fungsi, dan pemanggilan API untuk membangun peta fungsional. Pendekatan ini menurunkan hambatan masuk ke pengembangan.', 'misconception': None},
            ],
        },
        {
            'titleId': '3D dan Globe Virtual',
            'introId': 'Menyajikan dunia tiga dimensi: terrain, model kota, tur virtual, dan nilai analitisnya.',
            'subtopics': [
                {'titleId': 'Penyampukan terrain dan eksagerasi elevasi', 'explanationId': 'Menyampulkan data di atas terrain 3D dengan eksagerasi elevasi membantu memahami relief secara langsung. Eksagerasi harus dicantumkan agar pembaca tidak menafsirkan lereng berlebihan.', 'misconception': None},
                {'titleId': 'Model kota dan bangunan 3D', 'explanationId': 'Model kota 3D menyajikan bangunan dengan tinggi nyata untuk analisis pandangan dan simulasi. Data bangunan berasal dari fotogrametri atau LiDAR.', 'misconception': None},
                {'titleId': 'Tur Google Earth', 'explanationId': 'Tur Google Earth memandu audiens melalui rangkaian kamera virtual yang menghubungkan narasi dan lokasi. Format ini efektif untuk cerita geografis publik.', 'misconception': None},
                {'titleId': 'Cesium dan globe 3D web', 'explanationId': 'Cesium menyediakan globe 3D berbasis web yang mendukung data dinamis dan skala besar. Pustaka ini menjadi standar aplikasi globe di browser.', 'misconception': None},
                {'titleId': 'Penggunaan analitis pandangan 3D', 'explanationId': 'Pandangan 3D digunakan analitis untuk kajian intervisibilitas, perencanaan visual, dan simulasi skenario. Nilai analitis ini menjadikan 3D lebih dari sekadar dekorasi.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Dasbor dan Analitik Visual',
            'introId': 'Menata data besar menjadi antarmuka yang dapat dipindai: kartu KPI, tampilan terhubung, dan umpan nyata.',
            'subtopics': [
                {'titleId': 'Layout dasbor dan kartu KPI', 'explanationId': 'Layout dasbor mengatur kartu indikator, grafik, dan peta dalam hirarki yang mudah dipindai. Kartu KPI menarik perhatian ke angka utama sebelum detail dibuka.', 'misconception': None},
                {'titleId': 'Tampilan terhubung dan brushing', 'explanationId': 'Tampilan terhubung menyinkronkan peta dan grafik, sedangkan brushing menyaring data antar tampilan. Teknik ini mempercepat eksplorasi pola secara interaktif.', 'misconception': None},
                {'titleId': 'Analisis data eksploratif dengan peta', 'explanationId': 'Analisis data eksploratif memakai peta untuk menemukan pola sebelum hipotesis dibentuk. Peta pada tahap ini sengaja dibuat cepat dan kasar.', 'misconception': None},
                {'titleId': 'Data geodata besar: pengelompokan dan agregasi', 'explanationId': 'Data geospasial besar dikelola dengan pengelompokan dan agregasi agar tetap dapat dirender. Menampilkan jutaan titik mentah justru menyembunyikan pola.', 'misconception': None},
                {'titleId': 'Umpan data waktu nyata', 'explanationId': 'Umpan waktu nyata seperti laporan banjir atau posisi kendaraan memperbarui dasbor berkelanjutan. Desain harus menangani data tidak lengkap dan keterlambatan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Penceritaan, Partisipasi, dan Etika',
            'introId': 'Peta sebagai media cerita dan ruang partisipasi, beserta tanggung jawab etisnya.',
            'subtopics': [
                {'titleId': 'Struktur narasi peta cerita', 'explanationId': 'Peta cerita menyusun narasi dengan urutan bab, media, dan pandangan peta terkunci. Struktur naratif menentukan apakah cerita mengalir atau tersangkut.', 'misconception': None},
                {'titleId': 'Pemetaan partisipatif (PPGIS)', 'explanationId': 'Pemetaan partisipatif (PPGIS) melibatkan warga menggambar dan menilai ruang mereka sendiri. Proses ini menambah pengetahuan lokal yang tidak tercatat dalam data resmi.', 'misconception': None},
                {'titleId': 'Menampilkan masukan komunitas', 'explanationId': 'Masukan masyarakat ditampilkan dengan transparansi sumber dan tanpa menghapus konteks kritik. Cara menampilkan menentukan kepercayaan publik terhadap proses.', 'misconception': None},
                {'titleId': 'Privasi dan bias dalam geovisualisasi', 'explanationId': 'Geovisualisasi menimbulkan persoalan privasi lokasi individu dan bias data yang terkonsentrasi pada area terhubung. Etika kerja menuntut agregasi dan keterbukaan atas batas data.', 'misconception': None},
                {'titleId': 'Mengevaluasi mutu visualisasi', 'explanationId': 'Mutu visualisasi dinilai dari kegunaan, kejujuran data, dan dampak bagi pengguna. Evaluasi berbasis pengguna menjadi penutup siklus desain.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Peta Leaflet dengan lapisan GeoJSON BPS', 'task': 'Bangun peta Leaflet dari GeoJSON batas desa beserta atribut statistik BPS, lengkapi kontrol lapisan, pop-up, dan satu kueri interaktif sederhana.'},
        {'title': 'Interaksi lapisan, pop-up, dan kueri', 'task': 'Tambahkan penggeser waktu dan pengalihan peta dasar ke peta web Anda, lalu tulis catatan desain atas pilihan interaksi yang dipakai.'},
        {'title': 'Tur terrain 3D Google Earth', 'task': 'Susun tur terrain 3D untuk satu wilayah studi menggunakan Google Earth dengan kamera terjadwal dan titik narasi yang jelas.'},
        {'title': 'Ekspor peta tematik via QGIS2Web dan uji pengguna', 'task': 'Ekspor peta tematik QGIS ke web dengan QGIS2Web, uji kebergunaannya kepada tiga pengguna nyata, dan laporkan temuan perbaikan.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan posisi peta publik statis dan peta riset interaktif dalam kubus penggunaan peta MacEachren.', 'type': 'konsep'},
        {'q': 'Sebutkan komponen inti peta web interaktif dan fungsi masing-masing.', 'type': 'konsep'},
        {'q': 'Kapan memilih tile raster dan kapan memilih tile vektor dalam pengembangan peta web? Jelaskan alasan teknisnya.', 'type': 'esai'},
        {'q': 'Uraikan cara merancang dasbor pemantauan bencana yang memadukan peta, kartu KPI, dan umpan data waktu nyata.', 'type': 'esai'},
        {'q': 'Sebutkan dua risiko etika utama geovisualisasi dan langkah mitigasi yang wajar untuk masing-masing.', 'type': 'konsep'},
    ],
    commonMistakes=[
        'Membangun peta interaktif penuh fitur tanpa memahami tujuan pengguna akhir.',
        'Menampilkan data mentah berukuran besar tanpa pengelompokan sehingga peta lambat dan tak terbaca.',
        'Menggunakan eksagerasi elevasi atau animasi tanpa pernyataan sehingga menipu pembaca.',
        'Menampilkan lokasi individu tanpa agregasi sehingga melanggar privasi.',
        'Tidak menguji kebergunaan dengan pengguna nyata sebelum produk dirilis.',
    ],
    conceptualSummary=(
        'Geovisualisasi memindahkan peta dari pesan tetap menjadi instrumen berpikir yang interaktif, dengan kubus MacEachren dan paradigma DiBiase sebagai kerangka konseptualnya. '
        'Komponen peta web, pustaka pemetaan modern, dan globe 3D menyediakan perangkat teknis untuk mewujudkan eksplorasi data. '
        'Dasbor dan analitik visual mengelola data besar dan umpan waktu nyata menjadi antarmuka yang dapat dipindai. '
        'Peta cerita dan PPGIS memperluas peran peta sebagai media narasi serta ruang partisipasi masyarakat. '
        'Etika privasi dan bias menegaskan bahwa setiap keputusan visualisasi juga keputusan tanggung jawab.'
    ),
    competenciesId=[
        'Membangun peta web interaktif dari data lokal',
        'Merancang dasbor dan peta cerita yang dapat digunakan',
        'Memvisualisasikan data geodata besar secara tepat',
        'Menerapkan etika geovisualisasi termasuk privasi',
        'Mengevaluasi produk interaktif dengan pengguna',
    ],
    finalCompetency='Mahasiswa mampu merancang dan membangun geovisualisasi interaktif yang berguna, jujur, dan beretika untuk pengguna nyata di Indonesia.',
)
