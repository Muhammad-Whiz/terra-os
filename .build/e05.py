# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-05',
    nameId='Pemetaan Tematik',
    descriptionId=(
        'Peta tematik menerjemahkan statistik menjadi geografi, dan mata kuliah ini melatih penerjemahan itu secara disiplin. '
        'Dimulai dari perbedaan peta tematik dan peta referensi, mahasiswa menguasai metode klasifikasi data (jarak sama, kuantil, break alami Jenks, simpangan baku, manual) beserta efek kuatnya terhadap pola yang tampak. '
        'Teknik representasi inti berikutnya mencakup peta koroplet dengan disiplin normalisasi dan persoalan rasio versus jumlah, peta simbol proporsional, peta titik, isolin, aliran, dasimetrik, hingga peta multivariat dan animasi. '
        'Modul khas Indonesia memetakan data Sensus Penduduk dan SUSENAS dari BPS hingga tingkat desa, termasuk pembersihan data dan penerbitan peta untuk perencana. '
        'Praktikum menekankan perbandingan klasifikasi, koroplet ternormalisasi, dan verifikasi lapangan pola yang dipetakan.'
    ),
    deepIntroduction=(
        'Angka dalam tabel statistik hanya menjadi pengetahuan geografis ketika dipetakan dengan benar, dan di sinilah pemetaan tematik berperan sebagai jembatan antara statistik dan keputusan. '
        'Kekuatan sekaligus bahaya peta tematik terletak pada keputusan yang tidak terlihat: metode klasifikasi, penyebut normalisasi, dan jenis simbol semuanya mengubah pola yang tampak dari data yang sama. '
        'Mata kuliah ini melatih mahasiswa mengendalikan keputusan tersebut secara sadar, sehingga peta yang dihasilkan menampilkan pola yang benar, bukan pola yang sekadar tampak menarik.\n\n'
        'Indonesia menyediakan laboratorium data yang kaya: Sensus Penduduk dan SUSENAS dari BPS memberi statistik hingga tingkat desa, sementara persoalan nyata seperti kemiskinan, kepadatan penduduk, dan kerawanan bencana menuntut peta yang sahih untuk perencanaan kabupaten dan kota. '
        'Mahasiswa akan berlatih membandingkan klasifikasi kuantil dengan Jenks, membangun koroplet ternormalisasi dari data desa, menggambar simbol proporsional populasi kecamatan, dan memverifikasi pola peta di lapangan pada satu desa. '
        'Dengan disiplin ini peta tematik menjadi alat kebijakan yang dapat dipertanggungjawabkan, bukan sekadar ilustrasi warna.'
    ),
    objectivesId=[
        'Membedakan peta tematik dari peta referensi dan menentukan tujuan desainnya',
        'Memilih metode klasifikasi data yang dapat dipertanggungjawabkan',
        'Menormalisasi data dengan benar untuk peta koroplet',
        'Menghasilkan seluruh bentuk standar peta tematik, dari koroplet hingga kartogram',
        'Membersihkan dan memetakan data statistik BPS tingkat desa',
        'Mendeteksi desain tematik yang menyesatkan',
    ],
    prerequisitesId=['Desain Peta dan Semiotika Kartografis', 'Pengantar Statistika'],
    conceptsId=[
        {'term': 'Peta koroplet', 'en': 'choropleth map', 'def': 'Peta yang mengisi unit statistik seperti desa atau kecamatan dengan warna sesuai nilai rata data, paling umum untuk data administratif.'},
        {'term': 'Klasifikasi data', 'en': 'data classification', 'def': 'Pembagian rentang nilai data ke dalam kelas warna dengan metode jarak sama, kuantil, Jenks, simpangan baku, atau manual.'},
        {'term': 'Normalisasi', 'en': 'normalization', 'def': 'Pengubahan jumlah mentah menjadi rasio seperti per penduduk, per luas, atau per rumah tangga sebelum dipetakan agar unit area tidak menipu.'},
        {'term': 'Simbol proporsional', 'en': 'proportional symbol', 'def': 'Simbol berukuran sebanding nilai data, biasanya lingkaran, yang menskalakan menurut luas agar pembacaan nilai cukup akurat.'},
        {'term': 'Isohyet', 'en': 'isohyet', 'def': 'Garis pada peta yang menghubungkan titik dengan curah hujan sama; keluarga garis ini juga mencakup isoterm dan isobath.'},
        {'term': 'Pemetaan dasimetrik', 'en': 'dasymetric mapping', 'def': 'Teknik memperhalus peta statistik menggunakan data bantu seperti penggunaan lahan sehingga nilai tidak terbagi rata di area yang kosong.'},
        {'term': 'Peta bivariat', 'en': 'bivariate map', 'def': 'Peta yang menampilkan dua variabel sekaligus melalui kombinasi warna dua dimensi untuk memperlihatkan hubungan pola.'},
        {'term': 'Persoalan unit area yang dapat diubah', 'en': 'modifiable areal unit problem (MAUP)', 'def': 'Fenomena berubahnya pola statistik ketika unit agregasi wilayah berubah, misalnya dari desa ke kecamatan, sehingga kesimpulan harus hati-hati.'},
    ],
    theoriesId=[
        'Optimisasi break alami Jenks',
        'Penskalaan persepsi Flannery',
        'Teori MAUP Openshaw',
        'Prinsip pemetaan dasimetrik',
    ],
    applicationsId=[
        'Pemetaan kemiskinan SUSENAS untuk pemerintah kabupaten',
        'Halaman atlas kepadatan penduduk',
        'Peta tematik statistik kesehatan',
        'Peta ringkasan dampak bencana',
    ],
    indonesiaExamples=[
        {'title': 'Peta kemiskinan SUSENAS tingkat kabupaten', 'location': 'Pemerintah kabupaten/kota di Indonesia', 'detail': 'Data kemiskinan SUSENAS dari BPS rutin dipetakan oleh pemerintah daerah untuk menargetkan program bantuan. Kasus ini mencontohkan pentingnya normalisasi dan klasifikasi yang tepat karena pola kemiskinan berubah drastis bila data jumlah mentah langsung dipetakan.'},
        {'title': 'Peta kepadatan penduduk hasil Sensus Penduduk', 'location': 'Nasional, khususnya Pulau Jawa', 'detail': 'Peta kepadatan penduduk dari data Sensus menampilkan kontras kuat antara koridor urban Jawa utara dan wilayah pertanian. Latihan kelas menggunakan data ini untuk mendemonstrasikan bias area dan manfaat normalisasi per luas.'},
        {'title': 'Peta tematik kesehatan untuk puskesmas', 'location': 'Dinas kesehatan kabupaten/kota', 'detail': 'Dinas kesehatan memetakan statistik kasus per puskesmas untuk menyusun prioritas layanan. Pemetaan memakai rasio per penduduk, bukan jumlah kasus mentah, sehingga puskesmas berpopulasi besar tidak tampak lebih berbahaya secara semu.'},
        {'title': 'Peta ringkasan dampak bencana pasca insiden', 'location': 'Area bencana seperti banjir dan gempa di wilayah Indonesia', 'detail': 'Setelah bencana, peta tematik ringkas menyajikan jumlah pengungsi, rumah rusak, dan fasilitas terdampak untuk koordinasi penanganan. Kasus ini menuntut peta yang cepat dibaca dengan klasifikasi jelas dan sumber data yang dicantumkan.'},
    ],
    internationalExample='Biro Sensus Amerika Serikat menerbitkan peta koroplet statistik hingga tingkat traktur sensus yang menjadi contoh internasional standar normalisasi, klasifikasi, dan penyediaan batas wilayah bersama data statistiknya.',
    topicsContent=[
        {
            'titleId': 'Peta Tematik versus Peta Referensi',
            'introId': 'Menetapkan perbedaan tujuan antara peta yang menyimpan banyak tema dan peta yang mengangkat satu tema.',
            'subtopics': [
                {'titleId': 'Tujuan dan tingkat intelektual', 'explanationId': 'Peta referensi menyediakan banyak tema secara berimbang untuk penggunaan umum, sedangkan peta tematik mengangkat satu tema ke posisi paling penting. Perbedaan tujuan ini mengatur seluruh keputusan desain berikutnya.', 'misconception': None},
                {'titleId': 'Peran peta dasar dan kerangka', 'explanationId': 'Peta dasar berperan memberi lokasi dan konteks tanpa bersaing dengan tema utama, biasanya dipudarkan. Kerangka peta menetapkan wilayah pembahasan dan titik potong yang adil bagi pola data.', 'misconception': None},
                {'titleId': 'Audiens dan konteks penggunaan', 'explanationId': 'Audiens menentukan bahasa visual: peta untuk pembuat kebijakan menekankan pola regional, sedangkan peta untuk warga menekankan simbol yang mudah dikenali. Konteks pemakaian, layar atau kertas, juga mengatur ukuran huruf dan kontras.', 'misconception': None},
                {'titleId': 'Contoh dari atlas dan laporan pemerintah', 'explanationId': 'Atlas dan laporan pemerintah menyediakan galeri contoh peta tematik yang baik maupun buruk, dari atlas ekonomi hingga peta risiko bencana. Membaca contoh nyata melatih kepekaan desain lebih cepat daripada teori semata.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Metode Klasifikasi Data',
            'introId': 'Cara membagi rentang nilai ke kelas warna dan bagaimana setiap metode mengubah pola yang tampak.',
            'subtopics': [
                {'titleId': 'Skema jarak sama dan kuantil', 'explanationId': 'Skema jarak sama membagi rentang data sama lebar sehingga mudah dijelaskan, sedangkan kuantil membagi jumlah unit sama per kelas sehingga peta tampak berimbang. Keduanya dapat menghasilkan pola yang sangat berbeda pada data yang sama.', 'misconception': None},
                {'titleId': 'Break alami dan optimisasi Jenks', 'explanationId': 'Metode break alami Jenks mencari pemisahan yang meminimalkan variasi dalam kelas dan memaksimalkan variasi antarkelas. Metode ini menjadi titik awal standar untuk data yang bergelombang.', 'misconception': None},
                {'titleId': 'Kelas simpangan baku', 'explanationId': 'Kelas simpangan baku menyesuaikan data berdistribusi normal dengan pusat pada rata-rata sehingga anomali mudah terbaca. Skema ini kurang tepat untuk data miring seperti distribusi pendapatan.', 'misconception': None},
                {'titleId': 'Break manual dan bertujuan', 'explanationId': 'Break manual dipilih dari kebijakan nyata, misalnya ambang kemiskinan resmi atau batas mutu air. Skema bertujuan seperti ini membuat peta langsung dapat dipakai oleh pengambil keputusan.', 'misconception': None},
                {'titleId': 'Efek jumlah kelas terhadap persepsi pola', 'explanationId': 'Jumlah kelas mengatur granularitas pesan: terlalu sedikit menyembunyikan pola, terlalu banyak memecah perhatian pembaca. Menyediakan dua alternatif klasifikasi adalah praktik yang jujur bagi pengguna peta.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Pemetaan Koroplet dan Normalisasi',
            'introId': 'Teknik paling umum pemetaan data statistik beserta disiplin normalisasi yang tidak boleh dilewati.',
            'subtopics': [
                {'titleId': 'Unit statistik dan bias area', 'explanationId': 'Peta koroplet mengisi unit statistik seperti desa atau kecamatan dengan warna menurut nilai data. Unit wilayah yang luas tampak dominan secara visual sehingga menimbulkan bias area yang harus disadari pembaca.', 'misconception': None},
                {'titleId': 'Persoalan rasio versus jumlah', 'explanationId': 'Menggambar jumlah kasus mentah pada peta koroplet menipu karena wilayah besar dengan penduduk banyak otomatis memuat angka besar. Data harus dinormalisasi menjadi rasio sebelum diwarnai pada peta koroplet.', 'misconception': 'Kesalahan paling umum adalah memetakan jumlah mentah; keputusan ini hampir selalu menghasilkan peta yang menipu.'},
                {'titleId': 'Menormalisasi menurut luas, penduduk, atau rumah tangga', 'explanationId': 'Penormalan memilih penyebut yang tepat: luas untuk kepadatan lahan, penduduk untuk kasus kesehatan, dan rumah tangga untuk statistik permukiman. Pilihan penyebut mengubah pesan peta dan harus dinyatakan jelas pada legenda.', 'misconception': None},
                {'titleId': 'Desain skema warna dan legenda', 'explanationId': 'Legenda koroplet perlu menampilkan kelas beserta rentang angkanya secara jelas dengan skema warna yang mendukung urutan data. Legenda dengan angka terpotong atau dibulatkan membuat peta salah dibaca.', 'misconception': None},
                {'titleId': 'Pengenalan MAUP', 'explanationId': 'Persoalan unit area yang dapat diubah (MAUP) menyatakan bahwa pola statistik berubah ketika unit agregasi berubah, misalnya dari desa ke kecamatan. Kesadaran MAUP mencegah kesimpulan berlebihan dari satu peta saja.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Peta Simbol Proporsional',
            'introId': 'Menyatakan kuantitas melalui ukuran simbol dengan disiplin penskalaan dan penempatan.',
            'subtopics': [
                {'titleId': 'Penskalaan lingkaran: persepsi radius versus luas', 'explanationId': 'Ukuran simbol harus diskalakan menurut luas, bukan radius, karena pembaca menafsirkan ukuran melalui area. Penskalaan radius langsung membuat nilai besar tampak jauh lebih besar daripada sebenarnya.', 'misconception': None},
                {'titleId': 'Kompensasi persepsi Flannery', 'explanationId': 'Flannery mengusulkan koreksi persepsi yang sedikit memperbesar simbol agar pembaca menaksir nilai lebih mendekati sebenarnya. Koreksi ini diadopsi banyak perangkat lunak pemetaan kuantitatif.', 'misconception': None},
                {'titleId': 'Simbol berjenjang versus proporsional sejati', 'explanationId': 'Simbol berjenjang memakai beberapa ukuran kelas sehingga mudah dibaca, sedangkan simbol proporsional sejati menyatakan nilai secara kontinu. Pilihan menimbang presisi pengukuran versus keterbacaan.', 'misconception': None},
                {'titleId': 'Simbol bertumpuk dan saling tindih', 'explanationId': 'Simbol bertumpuk pada titik-titik dekat perlu diatur dengan transparansi, urutan penggambaran, atau penggeseran kecil. Tanpa aturan ini peta kota menjadi gumpalan lingkaran yang tidak terbaca.', 'misconception': None},
                {'titleId': 'Keputusan penempatan titik', 'explanationId': 'Simbol dapat ditempatkan pada titik sebenarnya, pusat unit statistik, atau disebarkan sesuai distribusi. Meletakkan simbol di pusat kecamatan harus dinyatakan agar tidak dibaca sebagai lokasi persis.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Peta Titik, Isolin, dan Aliran',
            'introId': 'Keluarga peta kuantitatif lain: titik untuk distribusi, isolin untuk permukaan, aliran untuk pergerakan.',
            'subtopics': [
                {'titleId': 'Nilai dan aturan penempatan titik', 'explanationId': 'Peta titik menyatakan satu titik mewakili sejumlah unit, dan nilai titik beserta penempatannya menentukan kesetiaan peta. Titik ditempatkan di area yang memang terdistribusi, bukan secara seragam semu.', 'misconception': None},
                {'titleId': 'Garis isohyet, isoterm, dan isobath', 'explanationId': 'Garis isolit menghubungkan nilai sama: isohyet untuk curah hujan, isoterm untuk suhu, dan isobath untuk kedalaman. Garis ini menyajikan permukaan kontinu secara efisien dan mudah dibaca.', 'misconception': None},
                {'titleId': 'Interpolasi permukaan isolin', 'explanationId': 'Isolin ditarik dari permukaan interpolasi data titik, dan kepadatan sampel serta metode interpolasi menentukan keandalan bentuk garis. Menafsirkan isolin tanpa mengetahui sumber datanya berisiko salah.', 'misconception': None},
                {'titleId': 'Konvensi lebar dan arah aliran', 'explanationId': 'Peta aliran memakai lebar garis untuk besaran dan panah untuk arah, misalnya migrasi penduduk atau arus perdagangan. Konvensi lebar harus dinyatakan pada legenda agar tidak ditafsir sembarang.', 'misconception': None},
                {'titleId': 'Kartogram area dan jarak', 'explanationId': 'Kartogram menyatakan ruang menurut nilai statistik (kartogram area) atau waktu perjalanan (kartogram jarak), melengkungkan geometri demi pesan. Peta semacam ini kuat untuk komunikasi namun menuntut penjelasan bagi pembaca.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Pemetaan Dasimetrik dan Multivariat',
            'introId': 'Teknik lanjutan: memperhalus statistik dengan data bantu dan menampilkan lebih dari satu variabel.',
            'subtopics': [
                {'titleId': 'Perhalusan dasimetrik dengan data bantu', 'explanationId': 'Metode dasimetrik memperhalus koroplet dengan data bantu seperti citra penggunaan lahan sehingga populasi tidak terbagi rata di area kosong. Metode ini menyatukan data statistik dengan pengetahuan fisik wilayah.', 'misconception': None},
                {'titleId': 'Desain koroplet bivariat', 'explanationId': 'Koroplet bivariat menampilkan dua variabel sekaligus melalui kisi warna dua dimensi, misalnya kepadatan penduduk dan kerawanan banjir. Desainnya menantang karena jumlah warna cepat membingungkan pembaca.', 'misconception': None},
                {'titleId': 'Small multiples', 'explanationId': 'Deret gambar kecil (small multiples) menampilkan banyak periode atau variabel dengan simbol dan skala identik sehingga perbandingan jujur. Teknik ini menyederhanakan perbandingan antar waktu tanpa animasi.', 'misconception': None},
                {'titleId': 'Peta tematik animasi dan interaktif', 'explanationId': 'Animasi dan interaksi membawa waktu serta eksplorasi ke peta tematik, seperti penggeser waktu untuk perubahan tutupan lahan. Kecepatan animasi dan kontrol pengguna harus dirancang agar pola tidak lewat begitu saja.', 'misconception': None},
                {'titleId': 'Pemetaan dasbor', 'explanationId': 'Dasbor memadukan peta, grafik, dan indikator untuk pemantauan berkelanjutan, misalnya statistik kesehatan mingguan. Desain dasbor menuntut hirarki informasi dan disiplin pembaruan data.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Pemetaan Data Sensus dan Survei Indonesia',
            'introId': 'Dari tabel BPS ke peta sahih: struktur data, akses tingkat desa, pembersihan, dan penerbitan untuk perencana.',
            'subtopics': [
                {'titleId': 'Struktur Sensus Penduduk dan SUSENAS BPS', 'explanationId': 'BPS menyelenggarakan Sensus Penduduk berkala dan Survei Sosial Ekonomi Nasional (SUSENAS) sebagai sumber statistik dasar peta tematik. Memahami struktur tabel dan tingkat agregasinya adalah prasyarat sebelum memetakan.', 'misconception': None},
                {'titleId': 'Statistik tingkat desa dan jalur aksesnya', 'explanationId': 'Statistik tingkat desa tersedia melalui publikasi BPS dan portal data terbuka, membuka kemungkinan peta berbutir halus. Pengguna harus mencatat tahun data dan batas wilayah yang bersesuaian agar tidak mismatch.', 'misconception': None},
                {'titleId': 'Memetakan kemiskinan dan kepadatan di Jawa', 'explanationId': 'Peta kemiskinan dan kepadatan penduduk di Jawa menampilkan kontras tinggi antara koridor urban dan wilayah pertanian. Kasus ini melatih normalisasi serta penafsiran pola pada wilayah yang sangat padat.', 'misconception': None},
                {'titleId': 'Pembersihan data sebelum koroplet', 'explanationId': 'Data BPS perlu dibersihkan: satuan yang tidak konsisten, nilai hilang, dan nama wilayah yang berubah antar tahun. Pembersihan yang tercatat dalam skrip menjaga peta dapat direproduksi.', 'misconception': None},
                {'titleId': 'Menerbitkan peta tematik untuk perencana', 'explanationId': 'Peta tematik untuk perencana dituntut lengkap metadatanya: sumber BPS, tahun, definisi indikator, dan batas wilayah yang dipakai. Publikasi yang rapi meningkatkan peluang peta dipakai dalam dokumen resmi.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Perbandingan klasifikasi kuantil versus Jenks', 'task': 'Petakan satu indikator statistik dengan metode kuantil, jarak sama, dan Jenks, lalu bandingkan pola yang tampak dan tulis evaluasi mana yang paling jujur untuk data tersebut.'},
        {'title': 'Koroplet ternormalisasi dari data desa BPS', 'task': 'Bangun peta koroplet ternormalisasi dari data tingkat desa BPS, cantumkan penyebut normalisasi, dan cek kesesuaian batas wilayah dengan tahun data.'},
        {'title': 'Peta simbol proporsional populasi kecamatan', 'task': 'Buat peta simbol proporsional populasi kecamatan dengan penskalaan luas, atur simbol yang bertumpuk, dan uji pembacaan nilai dengan lima pembaca.'},
        {'title': 'Verifikasi lapangan pola yang dipetakan', 'task': 'Kunjungi satu desa untuk memverifikasi pola yang muncul di peta Anda, dokumentasikan bukti lapangan berupa foto dan catatan, lalu tulis refleksi atas kesenjangan peta dan realita.'},
    ],
    evaluationQuestions=[
        {'q': 'Sebuah lingkaran proporsional digambar dengan radius dua kali lingkaran acuan. Berapa kali luasnya dibandingkan acuan, dan apa implikasinya bagi desain?', 'type': 'numerik'},
        {'q': 'Jelaskan perbedaan skema kuantil dan jarak sama beserta dampaknya pada pola yang tampak di peta.', 'type': 'konsep'},
        {'q': 'Diskusikan MAUP dan berikan contoh pengaruhnya ketika data yang sama dipetakan tingkat desa dan kecamatan.', 'type': 'esai'},
        {'q': 'Apa fungsi metode dasimetrik dan data bantu apa yang biasa dipakai untuk memperhalus peta populasi?', 'type': 'konsep'},
        {'q': 'Uraikan langkah pembersihan data BPS sebelum dipetakan dan risiko yang muncul bila langkah itu dilewati.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Memetakan jumlah mentah tanpa normalisasi sehingga peta menipu tentang pola.',
        'Memilih metode klasifikasi yang membuat pola tampak menarik tetapi tidak mewakili data.',
        'Menggambar simbol proporsional dari radius, bukan luas, sehingga nilai besar terlalu menonjol.',
        'Mengabaikan perubahan batas wilayah antar tahun sehingga data dan unit tidak cocok.',
        'Membuat legenda tanpa rentang angka kelas yang jelas dan lengkap.',
    ],
    conceptualSummary=(
        'Pemetaan tematik menerjemahkan statistik menjadi pola geografis yang dapat dibaca dan diputuskan. '
        'Kualitas peta ditentukan oleh keputusan yang tak terlihat: metode klasifikasi, penyebut normalisasi, dan jenis simbol yang dipilih. '
        'Koroplet menuntut rasio bukan jumlah, simbol proporsional menuntut penskalaan luas, dan keluarga titik-isolin-aliran-kartogram memperkaya representasi. '
        'Teknik dasimetrik serta peta multivariat memperhalus pesan ketika data mentah terlalu kasar atau variabel bertambah. '
        'Dengan data BPS hingga tingkat desa, mahasiswa Indonesia memiliki laboratorium nyata untuk melatih semua disiplin ini secara bertanggung jawab.'
    ),
    competenciesId=[
        'Memilih metode klasifikasi yang dapat dipertanggungjawabkan',
        'Menormalisasi data dengan benar untuk peta koroplet',
        'Menghasilkan seluruh bentuk standar peta tematik',
        'Membersihkan dan memetakan data statistik BPS',
        'Mendeteksi desain tematik yang menyesatkan',
    ],
    finalCompetency='Mahasiswa mampu menghasilkan peta tematik yang sahih dan jujur dari data statistik resmi untuk mendukung keputusan perencanaan di Indonesia.',
)
