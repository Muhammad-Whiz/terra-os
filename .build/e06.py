# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-06',
    nameId='Pemetaan Topografi',
    descriptionId=(
        'Peta topografi tetap menjadi alat paling awet untuk merepresentasikan relief dan detail planimetrik, dan mata kuliah ini mengkajinya secara menyeluruh. '
        'Mahasiswa mempelajari metode representasi relief (kontur, hachure, penyinaran, warna hipometrik, tampilan 3D), properti dan interpolasi kontur, serta organisasi lembar dan sistem indeks peta topografi. '
        'Modul sentral mengkaji seri Rupabumi Indonesia (RBI) terbitan BIG: hirarki skala 1:25.000 hingga 1:250.000, siklus produksi dan revisi, serta akses melalui IGN dan Ina Geoportal. '
        'Keterampilan membaca peta di lapangan, konstruksi potongan melintang dengan eksagerasi vertikal, dan pemutakhiran konten lembar dilatih melalui praktikum dan kerja lapangan. '
        'Lulusan mampu mengoperasikan peta topografi sebagai dasar navigasi, analisis bahaya, dan dokumen penataan ruang.'
    ),
    deepIntroduction=(
        'Peta topografi adalah bahasa universal pekerja lapangan: jalan, sungai, kontur, dan titik tinggi tersusun dalam sistem yang sama dari Amerika hingga Indonesia. '
        'Menguasai bahasa ini berarti mampu melihat relief tiga dimensi pada lembar kertas datar, menghitung jarak dan kemiringan, serta menemukan posisi diri di lanskap nyata. '
        'Kemampuan tersebut tetap vital di era digital karena data dasar yang disajikan di layar lahir dari tradisi topografi yang sama dan kualitasnya harus tetap dinilai oleh pembaca yang paham.\n\n'
        'Konteks Indonesia memperkenalkan seri Rupabumi Indonesia (RBI) dari BIG sebagai peta dasar nasional pada hirarki skala 1:25.000 hingga 1:250.000, yang menjadi data geospasial dasar menurut standar SINDBAD dan disalurkan melalui Jejaring Informasi Geospasial Nasional serta Ina Geoportal. '
        'Mahasiswa berlatih membaca tepi lembar RBI, menyusun indeks lembar satu provinsi, mengukur kemiringan dari jarak kontur, membangun potongan melintang dengan eksagerasi vertikal, dan memutakhirkan lembar tua memakai jejak GPS lapangan. '
        'Melalui praktikum orientasi lapangan dengan peta dan kompas, mahasiswa mengalami langsung hubungan antara generalisasi peta dan realitas lanskap.'
    ),
    objectivesId=[
        'Membaca dan menafsirkan lembar peta topografi secara lancar',
        'Mengukur jarak, luas, dan kemiringan dari peta dengan benar',
        'Mengkonstruksi potongan melintang yang akurat dengan eksagerasi vertikal terhitung',
        'Bernavigasi dan berorientasi di lapangan dengan peta dan kompas',
        'Memutakhirkan dan menganotasi konten topografi berbasis GPS',
        'Menghubungkan seri RBI dengan kerangka data dasar SINDBAD',
    ],
    prerequisitesId=['Pengantar Kartografi', 'Sistem Koordinat dan Referensi Keruangan'],
    conceptsId=[
        {'term': 'Kontur interval', 'en': 'contour interval', 'def': 'Selisih elevasi tetap antargaris kontur yang dipilih sesuai skala peta dan karakter relief wilayah.'},
        {'term': 'Eksagerasi vertikal', 'en': 'vertical exaggeration', 'def': 'Rasio skala vertikal terhadap skala horizontal pada potongan melintang atau tampilan 3D agar relief terlihat, yang wajib dicantumkan nilainya.'},
        {'term': 'Peta indeks lembar', 'en': 'sheet index', 'def': 'Peta gambaran seluruh lembar dalam satu seri beserta nomor dan nama lembar, untuk menemukan lembar yang dibutuhkan dengan cepat.'},
        {'term': 'Seri RBI', 'en': 'RBI series', 'def': 'Seri peta dasar Rupabumi Indonesia terbitan BIG pada skala 1:25.000 hingga 1:250.000 sebagai data geospasial dasar nasional.'},
        {'term': 'Warna hipometrik', 'en': 'hypsometric tint', 'def': 'Pewarnaan rentang elevasi dengan warna bertingkat, dari dataran hingga pegunungan, untuk memperkuat pembacaan relief.'},
        {'term': 'Intervisibilitas', 'en': 'intervisibility', 'def': 'Kondisi dua titik saling terlihat tanpa terhalang relief antara, yang dinilai dari potongan melintang atau analisis viewshed.'},
        {'term': 'Profil topografi', 'en': 'topographic profile', 'def': 'Gambar potongan elevasi sepanjang garis tertentu yang dibangun dari kontur dan titik tinggi pada peta.'},
        {'term': 'Revisi peta', 'en': 'map revision', 'def': 'Pemutakhiran konten lembar peta terhadap perubahan lanskap melalui citra baru, GPS, dan verifikasi lapangan.'},
    ],
    theoriesId=[
        'Abstraksi relief melalui kontur',
        'Ketergantungan detail terrain terhadap skala',
        'Model siklus revisi peta',
        'Representasi terrain hipometrik',
    ],
    applicationsId=[
        'Perencanaan rute untuk ekspedisi lapangan',
        'Penempatan infrastruktur berbasis potongan melintang',
        'Peta dasar evakuasi untuk desa',
        'Data dasar perencanaan dokumen RTRW kabupaten',
    ],
    indonesiaExamples=[
        {'title': 'Seri RBI 1:25.000 sampai 1:250.000 terbitan BIG', 'location': 'Nasional, produksi dan distribusi BIG', 'detail': 'RBI menyediakan peta dasar dalam hirarki skala dari rincian lokal 1:25.000 hingga gambaran regional 1:250.000, dengan kontur, planimetri, dan tepi lembar berstandar SINDBAD. Lembar ini menjadi objek utama praktikum membaca dan mengukur di mata kuliah ini.'},
        {'title': 'Akses lembar RBI melalui Ina Geoportal dan IGN', 'location': 'Jejaring Informasi Geospasial Nasional dan geoportal BIG', 'detail': 'Lembar RBI dan data terkaitnya dapat dicari melalui Ina Geoportal yang menghubungkan layanan antar lembaga. Praktik mencari, mengunduh, dan membaca keterangan lembar melatih keterlacakan data resmi.'},
        {'title': 'Peta dasar evakuasi desa dekat gunung api', 'location': 'Desa sekitar gunung api aktif di Indonesia', 'detail': 'Dokumen kesiapsiagaan desa memakai peta dasar topografi untuk menandai jalur evakuasi dan titik aman. Kasus ini menunjukkan peran langsung peta topografi dalam keselamatan masyarakat.'},
        {'title': 'Data dasar untuk dokumen RTRW kabupaten', 'location': 'Bappeda kabupaten dan kota', 'detail': 'Penyusunan pola ruang RTRW bertumpu pada data dasar topografi untuk batas kawasan, lereng, dan jaringan. Kualitas data dasar menentukan sahnya analisis perencanaan yang dibangun di atasnya.'},
    ],
    internationalExample='Peta topografi resmi Swiss (Swisstopo) pada skala 1:25.000 dikenal luas karena mutu representasi reliefnya yang memadukan kontur, penyinaran, dan warna hipometrik secara harmonis, menjadi referensi internasional standar kartografi terrain.',
    topicsContent=[
        {
            'titleId': 'Metode Representasi Relief',
            'introId': 'Pilihan teknik menyatakan ketinggian pada peta datar, dari kontur presisi hingga visualisasi 3D.',
            'subtopics': [
                {'titleId': 'Garis kontur dan kontur interval', 'explanationId': 'Garis kontur menghubungkan titik dengan elevasi sama dan menjadi cara paling efisien menyatakan relief pada peta datar. Selisih elevasi antargaris disebut kontur interval dan dipilih sesuai skala serta karakter relief wilayah.', 'misconception': None},
                {'titleId': 'Hachure dan penyinaran historis', 'explanationId': 'Hachures adalah garis pendek mengikuti arah lereng yang dipakai kartografi klasik sebelum teknik cetak warna berkembang. Metode ini memberi kesan relief secara visual namun tidak menyatakan elevasi persis.', 'misconception': None},
                {'titleId': 'Penyinaran bukit dan penyinaran analitis', 'explanationId': 'Penyinaran bukit (hill shading) menambah kesan relief dengan simulasi cahaya, dan kini dihitung analitis dari data DEM. Penyinaran multidireksi mengurangi bias cahaya satu arah pada lereng yang tidak terkena.', 'misconception': None},
                {'titleId': 'Warna hipometrik', 'explanationId': 'Warna hipometrik memberi rentang elevasi dengan warna bertingkat, dari hijau dataran hingga cokelat pegunungan. Pemilihan rona menuntut kesepakatan sehingga pembaca menafsirkan ketinggian secara konsisten.', 'misconception': None},
                {'titleId': 'Tampilan terrain 3D dan diagram blok', 'explanationId': 'Tampilan terrain 3D dan diagram blok menampilkan relief secara langsung dari sudut pandang tertentu, melengkapi kontur pada peta datar. Teknik ini lazim untuk komunikasi publik dan perencanaan visual.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Properti Kontur dan Interpolasi',
            'introId': 'Aturan baca kontur, tanda kontur khusus, dan cara menaksir elevasi di antara data terukur.',
            'subtopics': [
                {'titleId': 'Hubungan jarak kontur dengan lereng', 'explanationId': 'Jarak antargaris kontur berbanding terbalik dengan kemiringan: kontur rapat berarti lereng curam dan kontur jarang berarti landai. Hubungan ini menjadi dasar membaca dan menghitung lereng dari peta.', 'misconception': None},
                {'titleId': 'Kontur indeks dan kontur antara', 'explanationId': 'Kontur indeks digambar tebal dan berlabel setiap beberapa interval untuk memudahkan pembacaan cepat, sedangkan kontur antara lebih tipis. Pembacaan berpasangan keduanya mempercepat penentuan elevasi.', 'misconception': None},
                {'titleId': 'Kontur depresi, tebing, dan teras', 'explanationId': 'Kontur depresi ditandai garis asir ke dalam menunjukkan cekungan, kontur tebing menyatu, dan kontur teras menandai lereng bertingkat. Mengenali tanda-tanda ini mencegah salah tafsir bentuk lanskap.', 'misconception': None},
                {'titleId': 'Interpolasi antar titik tinggi', 'explanationId': 'Elevasi di antara titik tinggi terukur diperkirakan dengan interpolasi linier menurut jarak sepanjang arah lereng. Latihan menarik kontur dari titik tinggi adalah keterampilan klasik pemetaan.', 'misconception': None},
                {'titleId': 'Membaca bentuk lanskap dari kontur', 'explanationId': 'Pola kontur mengungkap bentuk: puncak konsentris, punggungan dengan lengkung membulat, dan lembah berbentuk V yang mengarah ke hulu. Kemampuan membaca bentuk ini menjadi dasar interpretasi terrain.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Sistem Lembar dan Indeks',
            'introId': 'Cara seri peta dibagi, diberi nama, dan dijaga konsistensinya antar lembar.',
            'subtopics': [
                {'titleId': 'Hirarki skala dan tepi lembar', 'explanationId': 'Seri peta topografi disusun dalam hirarki skala dengan tepi lembar yang terpotong rapi menurut sistem indeks. Konsistensi tepi lembar memastikan lembar bertetangga dapat disambung tanpa celah.', 'misconception': None},
                {'titleId': 'Peta indeks dan penamaan lembar', 'explanationId': 'Peta indeks menampilkan seluruh lembar seri beserta nama dan nomornya sehingga pengguna cepat menemukan lembar yang dibutuhkan. Sistem penamaan umumnya mengikuti koordinat sudut lembar.', 'misconception': None},
                {'titleId': 'Rangka graticule versus grid', 'explanationId': 'Rangka graticule menyatakan koordinat geografis sedangkan grid menyatakan koordinat bidang proyeksi, dan peta topografi umumnya memuat keduanya. Perbedaan ini penting saat mengukur sudut dan jarak di lapangan.', 'misconception': None},
                {'titleId': 'Legenda dan informasi tepi lembar', 'explanationId': 'Legenda seri topografi membakukan simbol, sedangkan tepi lembar memuat nomor, skala, datum, proyeksi, dan sumber. Informasi tepi inilah yang menjadikan lembar dapat ditelusuri dalam kerja resmi.', 'misconception': None},
                {'titleId': 'Konsistensi dalam satu seri', 'explanationId': 'Seri peta yang baik menjaga simbol, generalisasi, dan format antar lembar sehingga pengguna tidak perlu belajar ulang. Manajemen konsistensi menjadi tanggung jawab produksi, bukan hal yang kebetulan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Seri Topografi RBI Indonesia',
            'introId': 'Program peta dasar nasional: skala, siklus revisi, akses resmi, dan hubungannya dengan standar SINDBAD.',
            'subtopics': [
                {'titleId': 'Program Rupabumi Indonesia BIG', 'explanationId': 'Program Rupabumi Indonesia (RBI) dari BIG menyelenggarakan peta dasar nasional yang menjadi rujukan kegiatan pemetaan di Indonesia. RBI mencakup konten planimetrik dan kontur sesuai standar data geospasial dasar.', 'misconception': None},
                {'titleId': 'Hirarki skala 1:25.000 hingga 1:250.000', 'explanationId': 'RBI disusun dalam hirarki skala 1:25.000 hingga 1:250.000 yang melayani kebutuhan dari rincian lokal hingga gambaran regional. Pemilihan skala menentukan kepadatan konten dan interval kontur lembar.', 'misconception': None},
                {'titleId': 'Siklus produksi dan revisi', 'explanationId': 'Produksi dan revisi lembar RBI berjalan bersiklus sesuai ketersediaan citra dan prioritas pembangunan. Lembar lama tetap bernilai, tetapi tahun revisinya harus dibaca sebelum digunakan untuk analisis.', 'misconception': None},
                {'titleId': 'Akses melalui IGN dan Ina Geoportal', 'explanationId': 'Akses lembar RBI dilayani melalui Jejaring Informasi Geospasial Nasional dan Ina Geoportal sesuai ketentuan penggunaan. Kanal resmi ini menjaga legalitas serta versi terkini data.', 'misconception': None},
                {'titleId': 'Relasi dengan data geospasial dasar SINDBAD', 'explanationId': 'RBI merupakan wujud data geospasial dasar yang ditata oleh standar SINDBAD sehingga konsisten lintas lembaga. Relasi ini menempatkan peta topografi dalam kerangka tata kelola nasional.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Keterampilan Membaca Peta',
            'introId': 'Keterampilan dasar pengguna peta: orientasi, pengukuran, dan navigasi azimut.',
            'subtopics': [
                {'titleId': 'Orientasi peta dengan kompas dan terrain', 'explanationId': 'Orientasi peta memutar lembar hingga arah utara peta sejajar utara lapangan menggunakan kompas atau fitur terrain yang mudah dikenali. Peta yang terorientasi membuat fitur mudah dicocokkan dengan lanskap nyata.', 'misconception': None},
                {'titleId': 'Metode pengukuran jarak', 'explanationId': 'Jarak diukur dengan penggaris berjenjang, alat pengukur peta, atau mengikuti rute melalui potongan benang dan penjumlahan segmen. Setiap metode memiliki batas ketelitian yang harus diakui penggunanya.', 'misconception': None},
                {'titleId': 'Perhitungan luas dengan grid dan planimeter', 'explanationId': 'Luas dihitung dari sel grid, poligon kasar, atau planimeter klasik, sedangkan era digital memakai fitur ukur SIG. Ketelitian luas dibatasi oleh generalisasi batas pada skala peta.', 'misconception': None},
                {'titleId': 'Penaksiran kemiringan dari jarak kontur', 'explanationId': 'Kemiringan ditaksir dari perbandingan selisih elevasi terhadap jarak horizontal antar kontur. Rumus dasar ini cukup untuk penilaian cepat di lapangan sebelum analisis DEM yang lebih rinci.', 'misconception': None},
                {'titleId': 'Azimut dan azimut balik', 'explanationId': 'Azimut menyatakan arah dalam derajat dari utara, sedangkan azimut balik adalah arah kembali yang berbeda 180 derajat. Keduanya menjadi dasar navigasi lintas titik di lapangan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Konstruksi Potongan Melintang',
            'introId': 'Memindahkan relief dua dimensi peta menjadi potongan elevasi yang terbaca dan terhitung.',
            'subtopics': [
                {'titleId': 'Pemilihan garis profil', 'explanationId': 'Garis profil dipilih melintasi bentuk yang ingin dianalisis, misalnya memotong lembah secara tegak lurus. Pemilihan garis menentukan informasi apa yang akan terbaca dari potongan.', 'misconception': None},
                {'titleId': 'Menggambar elevasi sepanjang profil', 'explanationId': 'Elevasi sepanjang garis profil diambil dari kontur dan titik tinggi lalu digambar pada sumbu tinggi menurut jarak. Proses manual ini melatih pemahaman relief secara mendalam.', 'misconception': None},
                {'titleId': 'Perhitungan eksagerasi vertikal', 'explanationId': 'Eksagerasi vertikal mengubah rasio skala vertikal terhadap horizontal agar relief terlihat, dan nilainya dihitung serta dicantumkan pada gambar. Tanpa pernyataan eksagerasi, pembaca akan menafsirkan lereng salah.', 'misconception': 'Banyak orang membaca potongan tanpa melihat nilai eksagerasi lalu mengira lereng sesangkiti gambar; kenyataannya relief terlihat lebih curam dari kondisi nyata.'},
                {'titleId': 'Pemeriksaan intervisibilitas', 'explanationId': 'Pemeriksaan intervisibilitas menilai apakah dua titik saling terlihat dengan membandingkan garis pandang terhadap elevasi antara. Analisis ini mendukung penempatan menara, pos pantau, dan antena.', 'misconception': None},
                {'titleId': 'Interpretasi bentuk lembah dan punggungan', 'explanationId': 'Potongan mengungkap bentuk lembah berhuruf U atau V, punggungan, dan undulasi yang tidak jelas pada peta datar. Membaca potongan melatih intuisi bentuk tiga dimensi.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Sketsa Lapangan dan Pemutakhiran Peta',
            'introId': 'Dari catatan lapangan ke lembar terbaru: sketsa, revisi, pemutakhiran GPS, dan peran data dasar perencanaan.',
            'subtopics': [
                {'titleId': 'Prinsip peta sketsa', 'explanationId': 'Peta sketsa menyimpan informasi lapangan dengan acuan kasar namun elemen penting lengkap: utara, skala kasar, legenda, dan tanggal. Disiplin sketsa menjadikan catatan lapangan dapat dipetakan ulang oleh pihak lain.', 'misconception': None},
                {'titleId': 'Revisi konten lembar usang', 'explanationId': 'Revisi lembar membandingkan konten lama dengan kondisi kini, menandai fitur berubah seperti jalan baru dan permukiman berkembang. Dokumentasi perubahan menjadi bagian dari siklus pemutakhiran resmi.', 'misconception': None},
                {'titleId': 'Pemutakhiran fitur berbantuan GPS', 'explanationId': 'Jejak dan titik GPS menyediakan posisi fitur baru yang langsung dipindahkan ke lembar digital. Verifikasi lapangan tetap diperlukan untuk atribut yang tidak terbaca dari citra.', 'misconception': None},
                {'titleId': 'Anotasi bukti lapangan', 'explanationId': 'Catatan lapangan seperti foto dengan perekat lokasi, panah arah, dan sketsa kecil menempel pada lembar kerja. Bukti yang terdokumentasi menjadikan keputusan revisi dapat ditelusuri.', 'misconception': None},
                {'titleId': 'Data dasar topografi untuk penataan ruang', 'explanationId': 'Data dasar topografi menjadi fondasi dokumen penataan ruang, kajian bahaya, dan desain infrastruktur. Kualitas dasar menentukan kualitas seluruh analisis yang dibangun di atasnya.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Konstruksi profil dengan eksagerasi vertikal', 'task': 'Bangun potongan melintang dari lembar RBI melintasi satu lembah, hitung dan cantumkan eksagerasi vertikalnya, lalu interpretasikan bentuk lembah dan punggungan.'},
        {'title': 'Pengukuran kemiringan dan luas pada lembar RBI', 'task': 'Ukur kemiringan lima lereng dari jarak kontur dan hitung luas satu area dengan metode grid, lalu bandingkan hasilnya dengan pengukuran GIS.'},
        {'title': 'Latihan indeks lembar satu provinsi', 'task': 'Susun peta indeks lembar RBI untuk satu provinsi, tandai nomor lembar dan batas zonanya, serta tulis catatan keterlacakan tiap lembar.'},
        {'title': 'Pemutakhiran lembar tua dengan jejak GPS', 'task': 'Perbarui konten satu lembar 1:50.000 yang usang menggunakan jejak GPS lapangan dan citra terbaru, lalu anotasi bukti perubahan fitur.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan hubungan jarak antargaris kontur dengan kemiringan lereng beserta contoh penerapannya saat membaca peta.', 'type': 'konsep'},
        {'q': 'Pada potongan melintang skala horizontal 1:25.000 dan vertikal 1:5.000, berapa eksagerasi vertikalnya?', 'type': 'numerik'},
        {'q': 'Uraikan struktur hirarki skala seri RBI beserta perbedaan kegunaan tiap tingkat skala.', 'type': 'esai'},
        {'q': 'Bagaimana cara memeriksa intervisibilitas dua titik dari peta topografi, dan untuk keperluan apa analisis ini dipakai?', 'type': 'esai'},
        {'q': 'Sebutkan langkah mengorientasi peta di lapangan dan langkah pengukuran azimut balik.', 'type': 'konsep'},
    ],
    commonMistakes=[
        'Membaca potongan melintang tanpa memeriksa nilai eksagerasi vertikalnya.',
        'Mengukur jarak pada lembar lama tanpa memverifikasi tahun revisi dan status datanya.',
        'Mengira kontur rapat selalu berarti lembah, tanpa membaca pola dan label elevasi.',
        'Mencampur pengukuran pada grid dengan pengukuran graticule tanpa konversi.',
        'Memutakhirkan lembar tanpa mendokumentasikan bukti lapangan perubahan fitur.',
    ],
    conceptualSummary=(
        'Peta topografi menyatakan relief dan detail planimetrik melalui bahasa kontur, penyinaran, dan warna hipometrik yang terbaca lintas negara. '
        'Kemampuan mengukur jarak, luas, kemiringan, serta membangun potongan melintang dengan eksagerasi vertikal menjadikan peta alat analisis, bukan hanya gambar. '
        'Seri RBI terbitan BIG menyediakan peta dasar nasional pada skala 1:25.000 hingga 1:250.000 yang menjadi data geospasial dasar menurut standar SINDBAD. '
        'Praktik lapangan dengan peta dan kompas menghubungkan generalisasi peta dengan realitas lanskap secara langsung. '
        'Pemutakhiran lembar dengan GPS dan bukti lapangan menutup siklus hidup peta topografi sebagai data hidup yang menopang perencanaan.'
    ),
    competenciesId=[
        'Membaca dan menafsirkan lembar peta topografi secara lancar',
        'Mengukur jarak, luas, dan kemiringan dari peta',
        'Mengkonstruksi potongan melintang yang akurat',
        'Bernavigasi dan berorientasi di lapangan',
        'Memutakhirkan dan menganotasi konten topografi',
    ],
    finalCompetency='Mahasiswa mampu mengoperasikan peta topografi RBI secara profesional untuk navigasi, analisis terrain, dan dukungan perencanaan ruang di Indonesia.',
)
