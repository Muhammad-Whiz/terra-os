# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-03',
    nameId='Sistem Koordinat dan Referensi Keruangan',
    descriptionId=(
        'Setiap data spasial bertumpu pada kerangka referensi koordinat yang tidak terlihat, dan mata kuliah ini membangun kerangka itu dari dasar. '
        'Mahasiswa mempelajari lintang dan bujur geografis, perbedaan lintang geodetik dan geosentris, ellipsoid dan geoid, serta tinggi yang menghubungkan keduanya. '
        'Materi dilanjutkan dengan datum dan transformasi, sistem koordinat proyeksi termasuk UTM, dan praktik koordinat Indonesia meliputi DGN95 serta proyeksi TM-3 yang digunakan BIG. '
        'Topik referensi grid, dasar-dasar GNSS, georeferencing peta terpindai, dan alur konversi koordinat dengan QGIS serta PROJ melengkapi keterampilan praktis. '
        'Lulusan diharapkan mampu mendiagnosis kesalahan referensi keruangan yang menjadi penyebab utama kegagalan analisis spasial.'
    ),
    deepIntroduction=(
        'Bila proyeksi menentukan bagaimana Bumi dilipat ke peta, maka sistem koordinat dan datum menentukan di mana sesuatu sebenarnya berada. '
        'Dua titik yang tampak bertemu sempurna di layar dapat berjarak ratusan meter di lapangan hanya karena datanya dibangun di atas datum berbeda; kesalahan seperti ini bertanggung jawab atas banyak kegagalan proyek geospasial yang baru ketahuan setelah pekerjaan selesai. '
        'Mata kuliah ini melatih mahasiswa melihat kerangka referensi itu secara sadar: dari sudut lintang bujur, bentuk Bumi yang disederhanakan menjadi ellipsoid, medan gravitasi yang menyusun geoid, hingga tinggi yang diukur dari rata laut.\n\n'
        'Praktik Indonesia memperkaya materi ini: kerangka nasional DGN95 menggantikan datum lokal lama, peta RBI memakai zona TM-3 3 derajat, koordinat lapangan GNSS berjalan di atas WGS84 zona UTM 46N hingga 54N, dan datum vertikal nasional diturunkan dari jaringan muara pasut. '
        'Mahasiswa akan berlatih konversi manual notasi derajat, georeferencing lembar RBI terpindai dengan titik kontrol dan penilaian residual RMS, serta penggunaan cs2cs dan QGIS untuk konversi terdokumentasi. '
        'Kompetensi akhirnya bukan sekadar memindahkan angka, melainkan mampu menjelaskan mengapa angka itu sah, pada kerangka apa ia berdiri, dan berapa besar ketidakpastiannya.'
    ),
    objectivesId=[
        'Membaca dan mencatat koordinat dalam notasi geografis maupun grid yang standar',
        'Menjelaskan relasi ellipsoid, geoid, dan sistem tinggi pada kerja geospasial',
        'Melakukan transformasi datum dengan metode Helmert dan Molodensky',
        'Menerapkan sistem koordinat proyeksi UTM dan TM-3 sesuai bentang proyek',
        'Melakukan georeferencing peta terpindai dengan penilaian residual terkendali',
        'Mendiagnosis kesalahan referensi keruangan pada proyek data spasial',
    ],
    prerequisitesId=['Pengantar Kartografi', 'Proyeksi Peta'],
    conceptsId=[
        {'term': 'Datum geodesi', 'en': 'geodetic datum', 'def': 'Kerangka referensi yang menempelkan ellipsoid pada Bumi sehingga koordinat memiliki makna posisi nyata, contohnya WGS84, ID74, dan DGN95.'},
        {'term': 'Ellipsoid referensi', 'en': 'reference ellipsoid', 'def': 'Model matematis Bumi yang didefinisikan oleh jari-jari khatulistiwa (a) dan kepihan (f), menjadi permukaan acuan perhitungan koordinat.'},
        {'term': 'Geoid', 'en': 'geoid', 'def': 'Permukaan setara bidang rata laut yang mengikuti medan gravitasi Bumi, menjadi acuan alami tinggi dan bergelombang di atas atau di bawah ellipsoid.'},
        {'term': 'Lintang geodetik versus geosentris', 'en': 'geodetic versus geocentric latitude', 'def': 'Lintang geodetik diukur tegak lurus ellipsoid sedangkan lintang geosentris diukur dari pusat Bumi; keduanya berbeda dan tidak boleh dicampur.'},
        {'term': 'Grid UTM', 'en': 'UTM grid', 'def': 'Sistem koordinat bidang berbasis zona 6 derajat dengan nilai easting dan northing meter, menjadi bahasa kerja lapangan yang umum di Indonesia.'},
        {'term': 'Proyeksi TM-3', 'en': 'TM-3 projection', 'def': 'Varian Transverse Mercator zona 3 derajat yang dipakai BIG pada peta RBI agar tiap lembar berada dekat meridian tengah dengan distorsi minimal.'},
        {'term': 'DGN95', 'en': 'DGN95', 'def': 'Datum Geodesi Nasional 1995, kerangka referensi koordinat nasional Indonesia yang menggantikan datum lokal dan menjadi acuan data resmi.'},
        {'term': 'Georeferencing', 'en': 'georeferencing', 'def': 'Proses menempelkan citra atau peta terpindai ke sistem koordinat nyata melalui titik kontrol dan model transformasi.'},
        {'term': 'Kesalahan RMS', 'en': 'RMS error', 'def': 'Kesalahan kuadrat rata-rata residual titik kontrol yang menjadi indikator mutu georeferencing atau transformasi koordinat.'},
        {'term': 'Datum vertikal', 'en': 'vertical datum', 'def': 'Acuan tinggi yang ditetapkan dari bidang rata laut hasil pengamatan pasang surut jangka panjang, menjadi nol elevasi pada peta dan proyek.'},
    ],
    theoriesId=[
        'Teori kerangka referensi geodesi',
        'Teori transformasi Helmert dan Molodensky',
        'Matematika proyeksi peta',
        'Penyesuaian kuadrat terkecil dalam georeferencing',
    ],
    applicationsId=[
        'Mengonversi titik GNSS lapangan ke kerangka DGN95',
        'Georeferencing lembar peta Indonesia historis',
        'Menetapkan kebijakan koordinat pada perencanaan tingkat kota',
        'Menyiapkan datum vertikal untuk studi banjir',
    ],
    indonesiaExamples=[
        {'title': 'DGN95 sebagai kerangka referensi nasional', 'location': 'Nasional, dikelola BIG', 'detail': 'DGN95 menjadi kerangka koordinat resmi Indonesia yang menyatukan data dari banyak lembaga dan menggantikan datum lokal lama. Proyek lintas instansi seperti penataan ruang dan jaringan jalan menuntut data disetel ke kerangka ini agar saling cocok.'},
        {'title': 'Zona TM-3 pada peta RBI', 'location': 'Produksi peta BIG untuk seluruh wilayah Indonesia', 'detail': 'Lembar RBI menggunakan proyeksi TM-3 3 derajat sehingga distorsi tetap rendah pada tiap lembar. Kasus ini mencontohkan bagaimana lebar zona dipilih menurut kebutuhan presisi pemetaan dasar.'},
        {'title': 'Jaringan Pasut Nasional untuk datum vertikal', 'location': 'Muara pasut di berbagai pantai Indonesia', 'detail': 'BIG mengoperasikan jaringan muara pasut yang pengamatannya menurunkan acuan tinggi nasional. Datum vertikal inilah yang membuat elevasi pada proyek infrastruktur lintas kota dapat dibandingkan secara konsisten.'},
        {'title': 'Monumen geodesi dan pilar BM di kawasan kampus', 'location': 'Monumen geodesi BIG dan pilar bekas tingkat di berbagai kota', 'detail': 'Monumen geodesi dan pilar bekas tingkat (bench mark) tersebar di berbagai kota dan dipakai sebagai titik kontrol survei. Kunjungan lapangan ke monumen semacam ini membuat mahasiswa melihat fisik kerangka referensi yang biasanya hanya berupa angka.'},
    ],
    internationalExample='Sistem referensi ETRS89 di Eropa menyatukan koordinat negara-negara anggota melalui jaringan titik kontrol bersama dan transformasi yang terdokumentasi, menjadi contoh kerangka referensi regional yang mendisiplinkan data lintas negara.',
    topicsContent=[
        {
            'titleId': 'Koordinat Geografis',
            'introId': 'Bahasa posisi paling dasar: sudut pada bola Bumi, notasinya, dan penggunaannya pada lembar peta.',
            'subtopics': [
                {'titleId': 'Lintang, bujur, dan satuan sudut', 'explanationId': 'Lintang dan bujur adalah sudut yang diukur terhadap bidang khatulistiwa dan meridian acuan Greenwich, dinyatakan dalam derajat, menit, detik, atau derajat desimal. Memahami bahwa koordinat geografis adalah sudut, bukan jarak, mencegah salah tafsir saat berpindah sistem koordinat.', 'misconception': 'Banyak pemula mengira selisih satu derajat sama besar di semua arah; jarak sebenarnya berbeda antara arah utara-selatan dan timur-barat.'},
                {'titleId': 'Lingkaran besar dan lingkaran kecil', 'explanationId': 'Lingkaran besar adalah lingkaran pada bola yang bidangnya melalui pusat Bumi, seperti khatulistiwa dan meridian, sedangkan lingkaran kecil tidak melalui pusat, seperti paralel lintang. Rute terpendek di permukaan Bumi selalu mengikuti busur lingkaran besar.', 'misconception': None},
                {'titleId': 'Meridian, paralel, dan graticule', 'explanationId': 'Rangkaian meridian dan paralel membentuk graticule sebagai jaring acuan global penyata posisi. Berbeda dengan grid peta yang lurus dan berjarak sama, graticule menyempit ke arah kutub.', 'misconception': None},
                {'titleId': 'Notasi DMS versus derajat desimal', 'explanationId': 'Notasi derajat-menit-detik (DMS) dan derajat desimal (DD) menyatakan posisi yang sama dengan cara berbeda, misalnya 6 derajat 30 menit sama dengan 6,5 derajat. Kesalahan konversi antar notasi adalah penyebab kacau data koordinat yang paling sering dijumpai.', 'misconception': 'Kesalahan klasik memperlakukan 6,30 derajat sebagai 6 derajat 30 menit; nilai itu sesungguhnya 6,3 derajat atau 6 derajat 18 menit.'},
                {'titleId': 'Melokalisasi titik pada lembar peta Indonesia', 'explanationId': 'Mahasiswa berlatih melokalisasi titik pada lembar peta Indonesia memakai koordinat geografis dan grid, misalnya memverifikasi lokasi kampus terhadap lembar RBI. Latihan ini menyatukan notasi koordinat dengan produk peta nyata.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Ellipsoid, Geoid, dan Tinggi',
            'introId': 'Model Bumi yang berlapis: ellipsoid matematis, geoid gravitasi, dan sistem tinggi yang menghubungkannya.',
            'subtopics': [
                {'titleId': 'Parameter ellipsoid referensi (a, f)', 'explanationId': 'Ellipsoid referensi didefinisikan oleh jari-jari khatulistiwa (a) dan kepihan (f), mendekati bentuk Bumi yang menyepit di kutub. Parameter yang berbeda menghasilkan ellipsoid berbeda seperti pada WGS84 dan GRS80.', 'misconception': None},
                {'titleId': 'Undulasi geoid dan medan gravitasi', 'explanationId': 'Geoid adalah permukaan setara bidang rata laut yang mengikuti medan gravitasi dan bergelombang (undulasi) di atas atau di bawah ellipsoid. Selisih geoid dan ellipsoid menjadi kunci menghubungkan pengukuran satelit dengan ketinggian rata laut.', 'misconception': None},
                {'titleId': 'Lintang geodetik versus geosentris', 'explanationId': 'Lintang geodetik diukur tegak lurus permukaan ellipsoid sedangkan lintang geosentris diukur dari pusat Bumi, dan keduanya berbeda hingga belasan menit busur di lintang menengah. Peta dan sistem GNSS secara lazim memakai lintang geodetik.', 'misconception': None},
                {'titleId': 'Tinggi ortometrik dan elipsoid', 'explanationId': 'Tinggi ortometrik diukur sepanjang arah gravitasi hingga geoid, setara tinggi di atas rata laut, sedangkan tinggi elipsoid diukur langsung ke ellipsoid seperti hasil GNSS. Keduanya terhubung melalui undulasi geoid dan tidak boleh dicampur tanpa koreksi.', 'misconception': 'Tinggi dari penerima GNSS adalah tinggi elipsoid; dipakai mentah sebagai tinggi rata laut akan menghasilkan elevasi yang salah.'},
                {'titleId': 'Datum vertikal dan bidang rata laut', 'explanationId': 'Datum vertikal ditetapkan dari pengamatan pasang surut jangka panjang pada muara pasut, menghasilkan bidang rata laut sebagai nol ketinggian. Acuan vertikal nasional Indonesia diturunkan dari jaringan muara pasut nasional.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Datum dan Transformasi',
            'introId': 'Cara kerangka koordinat yang berbeda dihubungkan secara matematis dan seberapa besar ketidakpastiannya.',
            'subtopics': [
                {'titleId': 'Datum lokal versus geosentris', 'explanationId': 'Datum lokal menempelkan ellipsoid pada wilayah tertentu sehingga pas secara lokal, sedangkan datum geosentris menempatkan pusat ellipsoid di pusat massa Bumi untuk cakupan global. Indonesia lama memakai datum lokal seperti ID74 sebelum berpindah ke DGN95 yang geosentris.', 'misconception': None},
                {'titleId': 'WGS84 dan datum Indonesia DGN95', 'explanationId': 'WGS84 menjadi kerangka default penerima GNSS, sedangkan DGN95 menjadi kerangka koordinat nasional Indonesia yang diwujudkan dari jaringan pengamatan GPS nasional. Hubungan keduanya dinyatakan sebagai parameter transformasi agar data lintas kerangka tetap konsisten.', 'misconception': None},
                {'titleId': 'Transformasi Helmert tujuh parameter', 'explanationId': 'Transformasi Helmert menggeser, memutar, dan mengskalakan koordinat melalui tujuh parameter sehingga titik dapat dipindahkan antar datum secara matematis. Parameter diperoleh dari penyesuaian titik kontrol yang tersedia di kedua datum.', 'misconception': None},
                {'titleId': 'Metode Molodensky abridged', 'explanationId': 'Metode Molodensky abridged mengoreksi lintang, bujur, dan tinggi secara langsung menggunakan perbedaan parameter ellipsoid dan tiga pergeseran datum. Metode ini praktis untuk penerima GPS lapangan tanpa komputasi berat.', 'misconception': None},
                {'titleId': 'Akurasi transformasi dan residual', 'explanationId': 'Akurasi transformasi dilaporkan melalui residual pada titik uji dan dibatasi oleh mutu jaringan asal. Transformasi tidak menambah informasi; ia hanya menggeser koordinat dengan kesalahan yang harus diketahui penggunanya.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Sistem Koordinat Proyeksi',
            'introId': 'Dari derajat ke meter: sistem koordinat bidang yang menjadikan pengukuran sehari-hari mungkin.',
            'subtopics': [
                {'titleId': 'Koordinat bidang dan sistem grid', 'explanationId': 'Sistem koordinat bidang menyatakan posisi dalam easting dan northing meter sehingga pengukuran jarak dan luas dapat langsung dilakukan. Sistem grid inilah bahasa kerja harian pemetaan dan konstruksi.', 'misconception': None},
                {'titleId': 'Struktur dan notasi koordinat UTM', 'explanationId': 'UTM membagi Bumi menjadi 60 zona dengan notasi easting, northing, zona, dan hemisfer; salah zona membuat koordinat menunjuk lokasi yang sepenuhnya salah. Membaca koordinat UTM dengan benar mencakup ketiga komponen tersebut.', 'misconception': None},
                {'titleId': 'Sistem regional konik seperti Lambert', 'explanationId': 'Sistem konik regional seperti Lambert dipakai untuk wilayah yang membentang timur-barat pada lintang menengah, memberi koordinat bidang dengan distorsi terkendali. Sistem semacam ini lazim untuk peta satu provinsi atau satu negara.', 'misconception': None},
                {'titleId': 'Varian grid lokal dan munisipal', 'explanationId': 'Banyak kota dan proyek lama memakai grid lokal untuk kebutuhan konstruksi, sehingga datanya tidak langsung cocok dengan sistem nasional. Integrasi data menuntut parameter transformasi yang terdokumentasi baik.', 'misconception': None},
                {'titleId': 'Memilih sistem menurut bentang proyek', 'explanationId': 'Pemilihan sistem mengikuti bentang proyek: satu zona untuk proyek kecil, rangkaian zona untuk wilayah luas, dan sistem khusus untuk kebutuhan presisi tinggi. Keputusan ini dibakukan sejak awal proyek agar data tidak berulang kali diubah.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Praktik Koordinat Indonesia',
            'introId': 'Kerangka nasional DGN95, proyeksi TM-3 BIG, zona UTM, migrasi datum lama, dan datum vertikal nasional.',
            'subtopics': [
                {'titleId': 'DGN95 sebagai kerangka referensi nasional', 'explanationId': 'DGN95 adalah kerangka referensi geodesi nasional yang menjadi acuan koordinat resmi Indonesia dan bertahap menggantikan datum lokal seperti ID74. Data tematik resmi dituntut merujuk kerangka ini agar konsisten lintas lembaga.', 'misconception': None},
                {'titleId': 'Proyeksi TM-3 3 derajat yang digunakan BIG', 'explanationId': 'BIG memakai proyeksi TM-3 3 derajat untuk peta RBI sehingga setiap lembar berada dekat meridian tengah zonanya dengan distorsi rendah. Praktik ini mencontohkan penyesuaian lebar zona terhadap kebutuhan presisi pemetaan dasar.', 'misconception': None},
                {'titleId': 'Zona UTM 46-54 dalam penggunaan rutin', 'explanationId': 'Zona UTM 46N hingga 54N menjadi bahasa kerja lapangan karena penerima GNSS secara default bekerja di atas WGS84. Data lapangan perlu ditransformasi ke DGN95 sebelum digabungkan dengan data resmi.', 'misconception': None},
                {'titleId': 'Mengonversi datum lokal lama', 'explanationId': 'Data lama pada datum lokal harus ditransformasi ke DGN95 melalui titik kontrol yang tersedia di kedua kerangka. Proses ini kerap menjadi pekerjaan besar saat migrasi basis data lembaga.', 'misconception': None},
                {'titleId': 'Datum vertikal dari rekaman muara pasut', 'explanationId': 'Datum vertikal nasional diturunkan dari pengamatan pasang surut jaringan muara pasut sehingga ketinggian konsisten di seluruh Indonesia. Proyek infrastruktur lintas kota bergantung pada satu datum vertikal agar elevasi tidak bertabrakan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Referensi Grid dan Dasar GNSS',
            'introId': 'Cara menyatakan posisi dengan grid dan prinsip kerja sistem satelit navigasi yang menyuplai koordinat lapangan.',
            'subtopics': [
                {'titleId': 'Referensi grid easting/northing', 'explanationId': 'Referensi grid menyatakan posisi dengan pasangan easting dan northing pada koordinat bidang, mudah dibaca pada tepi lembar peta. Sistem ini menjadi acuan cepat pelaporan lokasi di lapangan.', 'misconception': None},
                {'titleId': 'Referensi enam dan delapan angka', 'explanationId': 'Referensi enam angka menyatakan posisi hingga keperluan presisi sekitar 100 m sedangkan delapan angka hingga sekitar 10 m; semakin banyak angka semakin presisi. Pemilihan tingkat presisi mengikuti kebutuhan, misalnya pelaporan bencana atau survei teknis.', 'misconception': None},
                {'titleId': 'Segmen GNSS dan prinsip penentuan posisi', 'explanationId': 'GNSS bekerja melalui tiga segmen: satelit di orbit, segmen kontrol pada stasiun darat, dan segmen pengguna pada penerima. Posisi dihitung dari trilaterasi jarak yang diturunkan dari waktu perambatan sinyal.', 'misconception': None},
                {'titleId': 'Akurasi pengamatan kode versus fasa', 'explanationId': 'Pengamatan kode memberi posisi pada tingkat meter, sedangkan pengamatan fasa pembawa menurunkan kesalahan hingga sentimeter dengan pengolahan lebih kompleks. Pemilihan metode menimbang kebutuhan presisi, waktu pengamatan, dan biaya.', 'misconception': None},
                {'titleId': 'Differential GPS dan praktik penerima genggam', 'explanationId': 'DGPS memperbaiki posisi dengan koreksi dari stasiun referensi yang posisinya diketahui, dipakai luas pada navigasi dan pemetaan lapangan. Penerima genggam modern menggabungkan koreksi satelit sehingga akurasi tingkat meter dapat dicapai di lapangan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Georeferencing dan Konversi Koordinat',
            'introId': 'Keterampilan integrasi: menempel peta terpindai ke dunia nyata dan mengonversi koordinat secara terdokumentasi.',
            'subtopics': [
                {'titleId': 'Georeferencing peta RBI hasil pemindaian', 'explanationId': 'Georeferencing menempelkan peta hasil pemindaian ke sistem koordinat nyata sehingga dapat digunakan bersama data digital. Lembar RBI lama yang masih kertas menjadi bahan latihan utama teknik ini di kelas.', 'misconception': None},
                {'titleId': 'Titik kontrol lapangan dan model affine', 'explanationId': 'Titik kontrol diambil dari fitur yang mudah dikenali dan stabil seperti persimpangan jalan, lalu hubungan piksel dan koordinat dimodelkan misalnya dengan transformasi affine. Jumlah dan sebaran titik kontrol menentukan mutu hasil georeferencing.', 'misconception': None},
                {'titleId': 'Penilaian residual RMS', 'explanationId': 'Kesalahan rms mengukur deviasi rata-rata titik kontrol terhadap model transformasi dan menjadi indikator mutu georeferencing. Nilai residual harus dibaca bersama sebaran titik karena kesalahan bisa terkonsentrasi di lokasi tertentu.', 'misconception': 'Residual rata-rata yang kecil belum tentu berarti hasil baik bila kesalahan menumpuk pada satu sisi lembar peta.'},
                {'titleId': 'Alur konversi dengan cs2cs dan QGIS', 'explanationId': 'Perangkat seperti cs2cs dari PROJ dan fitur reproyeksi QGIS menjalankan konversi koordinat secara terdokumentasi dan dapat diulang. Menyimpan parameter konversi pada skrip menekan kesalahan manual.', 'misconception': None},
                {'titleId': 'Latihan konversi terstruktur antar sistem', 'explanationId': 'Latihan terstruktur memindahkan satu titik melalui DD-DMS, dari geografis ke UTM, dan antar datum mengajarkan mekanisme internal konversi. Pemahaman mekanis ini membedakan pengguna yang andal dari pengguna yang sekadar menekan tombol.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Konversi manual koordinat', 'task': 'Lakukan konversi DD-DMS dan geografis-UTM tanpa kalkulator khusus untuk sepuluh titik kota Indonesia, lalu verifikasi hasilnya dengan cs2cs atau QGIS.'},
        {'title': 'Georeferencing lembar RBI terpindai', 'task': 'Georeferencing satu lembar RBI 1:25.000 hasil pemindaian menggunakan titik kontrol, catat residual tiap titik, dan laporkan RMS beserta analisis sebaran kesalahannya.'},
        {'title': 'Transformasi Helmert langkah demi langkah', 'task': 'Hitung transformasi Helmert tujuh parameter pada set kecil titik uji secara manual atau dengan lembar kerja, lalu bandingkan hasilnya dengan output perangkat lunak.'},
        {'title': 'Survei kontrol GNSS dan kunjungan monumen', 'task': 'Lakukan survei kontrol GNSS sederhana di kampus dan kunjungi monumen geodesi atau pilar benchmark terdekat untuk membandingkan koordinat terhadap kerangka nasional.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan perbedaan tinggi elipsoid dan tinggi ortometrik serta hubungan keduanya melalui undulasi geoid.', 'type': 'konsep'},
        {'q': 'Konversikan koordinat 106 derajat 45 menit 30 detik menjadi derajat desimal dengan dua angka desimal.', 'type': 'numerik'},
        {'q': 'Apa perbedaan datum lokal dan datum geosentris, dan mengapa Indonesia beralih ke DGN95?', 'type': 'konsep'},
        {'q': 'Uraikan proses georeferencing lembar peta terpindai mulai dari pemilihan titik kontrol hingga penilaian RMS.', 'type': 'esai'},
        {'q': 'Sebuah titik memiliki northing 9.850.000 m pada zona UTM selatan. Berapa jaraknya dari khatulistiwa dalam kilometer?', 'type': 'numerik'},
    ],
    commonMistakes=[
        'Mencampur tinggi elipsoid hasil GNSS dengan tinggi rata laut tanpa koreksi geoid.',
        'Mengonversi notasi DMS ke derajat desimal dengan salah tafsir menit dan detik.',
        'Mencatat zona UTM atau TM-3 yang salah sehingga seluruh data bergeser konsisten.',
        'Menganggap semua datum sama begitu saja karena data tampak sejajar di layar.',
        'Menerima hasil georeferencing tanpa menilai residual titik kontrolnya.',
    ],
    conceptualSummary=(
        'Referensi keruangan adalah fondasi tak terlihat yang menentukan sah atau tidaknya data spasial. '
        'Koordinat geografis menyatakan posisi sebagai sudut, ellipsoid dan geoid menyediakan model bentuk serta tinggi, sedangkan datum menyatukan keduanya menjadi kerangka yang bermakna. '
        'Transformasi antar datum selalu membawa ketidakpastian yang harus dilaporkan, dan praktik Indonesia dengan DGN95, TM-3, serta zona UTM 46N hingga 54N menunjukkan pentingnya kerangka yang disiplin. '
        'Keterampilan georeferencing dan konversi terdokumentasi menjadikan data lama dan data baru dapat dipertemukan secara aman. '
        'Mahasiswa yang menguasai topik ini akan mampu mencegah kesalahan koordinat yang biasanya baru ketahuan setelah analisis selesai.'
    ),
    competenciesId=[
        'Membaca dan mencatat koordinat dalam notasi standar apa pun',
        'Melakukan dan memverifikasi transformasi datum',
        'Melakukan georeferencing peta terpindai dengan residual terkendali',
        'Menerapkan setelan DGN95, TM-3, dan UTM dengan benar',
        'Mendiagnosis kesalahan referensi keruangan dalam proyek data',
    ],
    finalCompetency='Mahasiswa mampu menata referensi keruangan data, dari koordinat hingga datum dan georeferencing, agar analisis valid dan keterlacakannya terjaga.',
)
