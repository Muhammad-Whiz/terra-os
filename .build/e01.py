# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-01',
    nameId='Pengantar Kartografi dan Ilmu Peta',
    descriptionId=(
        'Mata kuliah pengantar ini menempatkan kartografi sebagai ilmu sekaligus seni dalam merepresentasikan permukaan Bumi. '
        'Mahasiswa mempelajari definisi dan lingkup ilmu peta, lalu menelusuri sejarah kartografi dari tablet tanah liat Babilonia, karya Ptolemaios, zaman penjelajahan, hingga era digital. '
        'Mahasiswa dilatih mengklasifikasikan peta berdasarkan tujuannya, meliputi peta topografi, tematik, kadastral, bahari, dan aeronautika. '
        'Materi merinci unsur-unsur esensial peta dan tiga sistem skala utama, serta menjelaskan proses komunikasi kartografis di mana peta berperan sebagai model realitas yang disederhanakan. '
        'Komponen khas mata kuliah ini adalah telaah tata kelola informasi geospasial Indonesia, termasuk UU No. 4 Tahun 2011 tentang Informasi Geospasial, mandat BIG, serta standar SINDBAD dan SINATAS. '
        'Dengan fondasi tersebut mahasiswa siap menilai produk peta yang digunakan lintas institusi di Indonesia.'
    ),
    deepIntroduction=(
        'Peta adalah salah satu artefak tertua dan paling abadi peradaban manusia: sejak tablet tanah liat Babilonia hingga layar ponsel hari ini, manusia selalu membutuhkan representasi yang dipadatkan dari dunia yang jauh lebih luas daripada pandangan matanya. '
        'Kartografi mempelajari cara representasi itu dibuat, dibaca, dan dipertanggungjawabkan. Ia bersifat ganda, yaitu ilmu yang menjelaskan prinsip transformasi data geospasial menjadi gambar, sekaligus keterampilan merancang peta yang benar, jelas, dan etis. '
        'Kata kunci yang akan terus kembali di mata kuliah ini adalah abstraksi: setiap peta memilih, menyederhanakan, dan menyimbolkan realitas, sehingga peta adalah model, bukan potret.\n\n'
        'Bagi Indonesia yang merupakan negara kepulauan dengan ribuan pulau, kartografi bukan sekadar kebutuhan akademik melainkan kebutuhan tata negara: batas wilayah, tata ruang, navigasi pelayaran, pertanahan, dan tanggap bencana semuanya bertumpu pada data dan peta yang sahih. '
        'Karena itu mata kuliah ini tidak berhenti pada teknik, tetapi juga memperkenalkan kerangka hukum dan kelembagaan Indonesia, mulai dari UU No. 4 Tahun 2011 tentang Informasi Geospasial, peran Badan Informasi Geospasial (BIG), standar SINDBAD dan SINATAS, hingga Kebijakan Satu Peta. '
        'Mahasiswa akan berlatih membaca lembar peta Rupabumi Indonesia (RBI), mengaudit kelengkapan unsur peta, mengonversi skala, dan membaca peta secara kritis sebagaimana dibangkitkan oleh Monmonier dalam gagasan tentang kebohongan peta yang menyesatkan.'
    ),
    objectivesId=[
        'Menjelaskan lingkup kartografi dan kedudukan peta sebagai model realitas',
        'Mengklasifikasikan jenis peta utama beserta kegunaan kelembagaannya',
        'Mengidentifikasi dan mengevaluasi unsur-unsur esensial sebuah peta',
        'Mengonversi dan menerapkan skala pecahan, skala verbal, dan skala grafis',
        'Mendeskripsikan proses komunikasi kartografis beserta mode kegagalannya',
        'Merangkum UU No. 4 Tahun 2011 dan mandat BIG dalam produksi peta di Indonesia',
    ],
    prerequisitesId=['Pengantar Geografi'],
    conceptsId=[
        {'term': 'Skala peta (pecahan skala)', 'en': 'map scale (representative fraction)', 'def': 'Rasio antara jarak pada peta dan jarak sebenarnya di lapangan yang dinyatakan dalam satuan yang sama, misalnya 1:25.000, sehingga satu cm di peta mewakili 250 m di lapangan.'},
        {'term': 'Unsur peta', 'en': 'map element', 'def': 'Komponen wajib yang membuat peta dapat dibaca dan dipertanggungjawabkan, seperti judul, legenda, anak panah utara, grid koordinat, catatan sumber, dan inset.'},
        {'term': 'Generalisasi', 'en': 'generalization', 'def': 'Penyederhanaan selektif konten peta ketika skala diperkecil, melalui seleksi, simplifikasi, dan eksagerasi, agar peta tetap terbaca tanpa kehilangan karakter wilayahnya.'},
        {'term': 'Komunikasi kartografis', 'en': 'cartographic communication', 'def': 'Proses penyaluran informasi ruang dari pembuat peta melalui medium peta kepada pengguna, yang dianggap berhasil bila pesan dipahami sesuai maksud pembuatnya.'},
        {'term': 'Peta topografi versus tematik', 'en': 'topographic versus thematic map', 'def': 'Peta topografi menyajikan bentuk muka bumi dan detail dasar secara berimbang, sedangkan peta tematik menyoroti satu tema data khusus seperti kemiskinan atau penggunaan lahan.'},
        {'term': 'Peta kadastral', 'en': 'cadastral map', 'def': 'Peta untuk administrasi pertanahan yang menampilkan batas parsel dan hak atas tanah sebagai dasar registrasi, sertifikasi, dan penataan tanah.'},
        {'term': 'Informasi geospasial (IG)', 'en': 'geospatial information (IG)', 'def': 'Data yang mengidentifikasi lokasi geografis fitur dan batas di Bumi beserta atributnya; penyelenggaraannya di Indonesia diatur oleh UU No. 4 Tahun 2011.'},
        {'term': 'SINDBAD', 'en': 'SINDBAD', 'def': 'Standar nasional untuk data geospasial dasar yang menjamin konsistensi data dasar seperti batas wilayah dan lahan di seluruh lembaga penyedia data di Indonesia.'},
        {'term': 'Peta sebagai model realitas', 'en': 'map as a model of reality', 'def': 'Konsep bahwa peta adalah abstraksi tersusun yang menyederhanakan dunia nyata dengan memilih, menyederhanakan, dan menyimbolkan fitur sesuai tujuan peta.'},
    ],
    theoriesId=[
        'Model komunikasi kartografis Kolacny',
        'Konsep abstraksi peta sebagai model realitas',
        'Semiotika kartografis: peta sebagai sistem tanda',
        'Prinsip distorsi dan penyalahgunaan peta menurut Monmonier',
        'Kerangka infrastruktur data spasial nasional (SDI)',
    ],
    applicationsId=[
        'Membaca dan mengevaluasi lembar peta RBI untuk berbagai keperluan teknis',
        'Menilai legalitas dan lisensi peta berdasarkan UU No. 4 Tahun 2011',
        'Merancang peta sketsa untuk perencanaan tingkat desa dan kampus',
        'Edukasi literasi peta untuk kesadaran dan kesiapsiagaan bencana',
    ],
    indonesiaExamples=[
        {'title': 'Peta Rupabumi Indonesia (RBI) terbitan BIG', 'location': 'Nasional, diterbitkan Badan Informasi Geospasial', 'detail': 'Seri RBI adalah peta dasar resmi Indonesia pada hirarki skala 1:25.000 hingga 1:250.000 yang memenuhi standar SINDBAD. Tepi lembar RBI memuat nomor lembar, skema lembar bertetangga, proyeksi, datum, dan sumber data, sehingga menjadi contoh nyata unsur peta dan sistem penomoran lembar yang dipelajari di mata kuliah ini.'},
        {'title': 'Program Peta Mudah BAKOSURTANAL', 'location': 'Desa-desa rawan bencana di Indonesia', 'detail': 'Pada era BAKOSURTANAL diluncurkan peta mudah, yaitu peta sederhana berukuran besar dengan bahasa dan simbol yang mudah dipahami warga, untuk mendukung kesiapsiagaan bencana di tingkat desa. Kasus ini menunjukkan bagaimana skala, simbol, dan unsur peta disesuaikan dengan audiens, persis seperti diajarkan dalam teori komunikasi kartografis.'},
        {'title': 'Peta bahari (chart) DISHIDROS TNI AL', 'location': 'Perairan Indonesia, Dinas Hidro-Oseanografi TNI AL', 'detail': 'Peta laut resmi perairan Indonesia menampilkan kedalaman, bahaya navigasi, jalur pelayaran, dan rambu navigasi. Produk ini memperlihatkan perbedaan nyata antara peta umum, peta kadastral, dan peta bahari, karena setiap jenis dibuat institusi berbeda untuk pengguna berbeda.'},
        {'title': 'Kebijakan Satu Peta dan Ina Geoportal', 'location': 'Instansi penataan ruang pusat dan daerah, geoportal BIG', 'detail': 'Inpres Nomor 2 Tahun 2018 tentang Kebijakan Satu Peta mewajibkan penataan ruang menggunakan acuan peta dasar tunggal, sementara Ina Geoportal menjadi kanal distribusi informasi geospasial nasional. Kasus ini memperlihatkan penerapan langsung tata kelola IG yang diatur UU No. 4 Tahun 2011 dalam praktik pemerintahan.'},
    ],
    internationalExample='Survei Pemerintah Amerika Serikat (USGS) menerbitkan seri peta topografi quadrangle 7,5 menit berskala 1:24.000 yang menjadi acuan klasik pemetaan dasar di banyak buku teks kartografi, dengan unsur peta lengkap, datum dan proyeksi yang dicantumkan jelas, serta sistem penomoran lembar yang dirujuk lintas negara.',
    topicsContent=[
        {
            'titleId': 'Definisi dan Lingkup Kartografi',
            'introId': 'Topik pembuka ini menegaskan apa itu kartografi, di mana kedudukannya di antara ilmu kebumian, dan apa saja fungsi produk yang dihasilkannya.',
            'subtopics': [
                {'titleId': 'Peta sebagai abstraksi dan model realitas', 'explanationId': 'Peta tidak mungkin menampilkan semua detail dunia, sehingga pembuat peta memilih fitur penting, menyederhanakan bentuk, dan menyimbolkannya secara tersusun. Proses abstraksi inilah yang menjadikan peta sebuah model: representasi yang disederhanakan namun tetap setia pada susunan spasial realitas.', 'misconception': 'Sering disangka peta adalah potret objektif dunia; padahal setiap peta memuat pilihan dan penyederhanaan yang dilakukan pembuatnya.'},
                {'titleId': 'Kedudukan kartografi di antara ilmu kebumian dan geomatika', 'explanationId': 'Kartografi berdiri di persimpangan ilmu kebumian dan geomatika: ia memanfaatkan hasil survei, penginderaan jauh, dan SIG sebagai sumber data, lalu mengolahnya menjadi representasi visual yang dapat dikomunikasikan. Kedudukan ini menjadikan kartografi jembatan antara pengumpulan data geospasial dan penggunaannya oleh masyarakat.', 'misconception': None},
                {'titleId': 'Fungsi peta: penyimpanan, analisis, penyajian', 'explanationId': 'Peta menjalankan tiga fungsi klasik: menyimpan informasi ruang sebagai arsip, menjadi alat analisis ruang seperti pengukuran jarak dan pola, dan menyajikan hasil kepada pembaca. Pada era digital fungsi-fungsi ini terbagi antara basis data, sistem SIG, dan produk kartografis, tetapi logikanya tetap sama.', 'misconception': None},
                {'titleId': 'Perbedaan peta, chart, denah, dan diagram', 'explanationId': 'Istilah peta (map), bagan pelayaran atau penerbangan (chart), denah (plan), dan diagram menunjuk produk berbeda: chart khusus navigasi laut dan udara, denah untuk area kecil dengan detail besar seperti situs bangunan, sedangkan diagram menyajikan hubungan konsep tanpa acuan geografis yang ketat. Memahami perbedaan ini penting agar media yang dipilih sesuai tujuan penggunaan.', 'misconception': None},
                {'titleId': 'Proses pembuatan peta dari survei hingga simbolisasi', 'explanationId': 'Proses kartografi bergerak dari pengumpulan data melalui survei lapangan, citra, dan data administrasi, dilanjutkan pengolahan dan generalisasi, penetapan proyeksi dan datum, hingga simbolisasi dan penyusunan layout akhir. Setiap tahap mengandung keputusan yang menentukan kualitas dan kejujuran peta hasil.', 'misconception': 'Banyak pemula mengira membuat peta hanya soal menggambar; kenyataannya keputusan data dan geometri di tahap awal jauh lebih menentukan daripada sentuhan akhir.'},
            ],
        },
        {
            'titleId': 'Sejarah Kartografi',
            'introId': 'Menelusuri jejak kartografi dari peradaban kuno hingga pemetaan Nusantara untuk memahami akar praktik modern.',
            'subtopics': [
                {'titleId': 'Tablet tanah liat Babilonia dan pandangan dunia awal', 'explanationId': 'Tablet tanah liat Babilonia memuat gambar lahan, kota, dan dunia, antara lain tablet Nippur dan peta dunia Imago Mundi. Artefak ini menunjukkan bahwa sejak awal manusia membutuhkan pencatatan klaim wilayah dan kosmos dalam bentuk grafis.', 'misconception': None},
                {'titleId': 'Geographia Ptolemaios dan gagasan koordinat', 'explanationId': 'Ptolemaios pada abad ke-2 Masehi menulis Geographia yang mencatat lokasi tempat dalam lintang dan bujur, meletakkan dasar gagasan koordinat dan proyeksi. Karya ini kembali dikenal di Eropa pada masa Renaisans dan menginspirasi peta dunia serta tradisi survei nasional.', 'misconception': None},
                {'titleId': 'Mappa mundi abad pertengahan dan portolan chart', 'explanationId': 'Mappa mundi abad pertengahan menampilkan dunia dalam kerangka religius dan simbolik, sementara portolan chart dari perairan Mediterania menuntun pelayaran dengan rumpun garis kompas dan rincian pantai. Perbandingan keduanya menunjukkan bahwa tujuan penggunaan menentukan bentuk peta, dari kebutuhan spiritual hingga navigasi praktis.', 'misconception': None},
                {'titleId': 'Era penjelajahan dan peta dunia Mercator 1569', 'explanationId': 'Era penjelajahan melahirkan kebutuhan peta dunia untuk pelayaran jarak jauh; Gerardus Mercator merancang proyeksi 1569 yang mempertahankan sudut sehingga kapal dapat mengikuti garis lurus dengan arah konstan. Proyeksi ini sekaligus memperbesar area di lintang tinggi, menjadi pelajaran awal bahwa setiap proyeksi membawa kompromi.', 'misconception': None},
                {'titleId': 'Survei nasional dan pemetaan era VOC di kepulauan Indonesia', 'explanationId': 'Survei peta nasional berkembang di Eropa pada abad ke-18 dan ke-19, sementara kawasan Nusantara dipetakan intensif sejak era VOC untuk kepentingan perdagangan dan pelayaran, disusul pemetaan topografi kolonial seperti peta pulau Jawa pada abad ke-19. Sejarah ini menjadi akar data dasar, penamaan geografis, dan sistem lembar yang diwarisi pemetaan Indonesia modern.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Jenis-Jenis Peta',
            'introId': 'Mengenali keluarga peta berdasarkan tujuan dan penggunanya, dari peta dasar hingga peta mental dan multimedia.',
            'subtopics': [
                {'titleId': 'Peta topografi dan pemetaan dasar', 'explanationId': 'Peta topografi menampilkan muka bumi, sungai, jaringan jalan, permukiman, dan batas wilayah secara berimbang sebagai peta dasar bagi berbagai kegiatan. Di Indonesia peran ini dijalankan seri Rupabumi Indonesia (RBI) yang diterbitkan BIG.', 'misconception': None},
                {'titleId': 'Peta tematik dan statistik', 'explanationId': 'Peta tematik menyoroti satu tema seperti kepadatan penduduk, penggunaan lahan, atau angka kemiskinan, dengan peta dasar sebagai latar. Kualitasnya sangat ditentukan oleh normalisasi data dan desain simbol, yang akan diperdalam pada mata kuliah pemetaan tematik.', 'misconception': None},
                {'titleId': 'Peta kadastral untuk administrasi pertanahan', 'explanationId': 'Peta kadastral mencatat parsel tanah, batas, dan hak atas tanah sebagai dasar administrasi pertanahan. Di Indonesia Kementerian ATR-BPN menyelenggarakan peta kadastral digital yang menjadi rujukan sertifikat dan penataan tanah.', 'misconception': 'Kesalahan umum menganggap peta kadastral sama dengan peta topografi; keduanya berbeda tujuan, presisi batas, dan dasar hukumnya.'},
                {'titleId': 'Peta bahari dan peta aeronautika', 'explanationId': 'Peta bahari memuat kedalaman, bahaya navigasi, dan rambu untuk keselamatan pelayaran, sedangkan peta aeronautika menyajikan bandar udara, rute, dan rintangan untuk penerbangan. Keduanya disusun institusi khusus, di Indonesia DISHIDROS TNI AL untuk laut dan otoritas informasi penerbangan untuk udara.', 'misconception': None},
                {'titleId': 'Peta mental dan peta multimedia', 'explanationId': 'Peta mental adalah citra ruang dalam kepala seseorang yang memengaruhi cara ia bernavigasi dan menilai wilayah, sedangkan peta multimedia memadukan suara, video, dan interaksi digital. Keduanya memperluas gagasan peta melampaui lembar kertas statis.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Unsur Peta dan Skala',
            'introId': 'Mengenal komponen wajib peta dan tiga sistem skala, lalu berlatih membacanya pada lembar RBI.',
            'subtopics': [
                {'titleId': 'Judul, legenda, utara, grid koordinat, sumber, inset', 'explanationId': 'Judul menyatakan isi dan wilayah peta, legenda menerjemahkan simbol, anak panah utara dan grid koordinat memberi orientasi serta acuan lokasi, sedangkan catatan sumber, skala, dan inset melengkapi akuntabilitas peta. Peta yang kehilangan unsur ini mudah disalahpahami atau bahkan tidak sah secara administratif.', 'misconception': 'Banyak pemula menganggap legenda cukup dibuat belakangan; kenyataannya seluruh unsur peta harus dirancang sejak awal sebagai satu kesatuan layout.'},
                {'titleId': 'Skala pecahan, verbal, dan grafis', 'explanationId': 'Skala dapat dinyatakan sebagai pecahan (1:25.000), pernyataan verbal (satu cm mewakili 250 m), dan skala grafis berupa garis bersegmen. Ketiganya setara secara matematis, tetapi skala grafis tetap benar ketika peta diperbesar atau diperkecil.', 'misconception': 'Kesalahan umum membaca skala pecahan sebagai 1 cm = 25.000 cm lalu gagal mengonversi satuan; kedua ruas harus memakai satuan yang sama.'},
                {'titleId': 'Konversi skala dan soal jarak di lapangan', 'explanationId': 'Konversi jarak peta ke jarak lapangan dilakukan dengan mengalikan jarak terukur dengan penyebut skala, misalnya 4 cm pada peta 1:25.000 berarti 1 km di lapangan. Latihan konversi dua arah adalah keterampilan dasar penggunaan peta sebelum masuk ke pengukuran kompleks.', 'misconception': None},
                {'titleId': 'Ketelitian peta dan pernyataan keandalan', 'explanationId': 'Peta yang baik mencantumkan pernyataan ketelitian posisi dan atribut, sumber data, serta tahun pembuatan sebagai dasar kepercayaan pengguna. Tanpa pernyataan ini pengguna sulit menilai apakah peta layak menopang keputusan yang menuntut presisi.', 'misconception': None},
                {'titleId': 'Membaca tepi lembar seri RBI Indonesia', 'explanationId': 'Tepi lembar RBI memuat nomor lembar, skema lembar bertetangga, skala, proyeksi dan datum, sumber data, serta versi revisi. Membaca margin ini melatih mahasiswa menelusuri keterlacakan produk peta resmi dari satu lembar ke seluruh seri.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Komunikasi Kartografis dan Peta sebagai Model',
            'introId': 'Menghadirkan peta sebagai medium komunikasi, termasuk cara ia menyederhanakan dan kadang mengelabui.',
            'subtopics': [
                {'titleId': 'Model komunikasi pengirim-medium-penerima', 'explanationId': 'Model komunikasi memandang peta sebagai medium antara pembuat peta sebagai penyandi pesan ruang dan pengguna sebagai penerima. Keberhasilan komunikasi diukur dari seberapa tepat pesan ruang dipahami, bukan sekadar indahnya tampilan peta.', 'misconception': None},
                {'titleId': 'Penyandian, pemaknaan, dan tugas penggunaan peta', 'explanationId': 'Penyandian mencakup generalisasi data dan pemilihan simbol, sedangkan pengguna memaknai melalui kegiatan membaca, mengukur, dan menafsir sesuai tugas peta seperti inventarisasi, analisis, atau navigasi. Kegagalan di salah satu sisi menimbulkan salah tafsir meski datanya benar.', 'misconception': None},
                {'titleId': 'Penyederhanaan, distorsi, dan kebohongan peta yang disengaja', 'explanationId': 'Setiap peta memuat penyederhanaan dan distorsi yang wajar akibat skala dan proyeksi; namun distorsi juga bisa dipakai sengaja untuk membesar-besarkan fakta. Mahasiswa dilatih membedakan distorsi teknis yang lazim dari manipulasi yang menyesatkan pembaca.', 'misconception': None},
                {'titleId': 'Prinsip penyalahgunaan peta Monmonier', 'explanationId': 'Monmonier mengingatkan bahwa peta dapat dipakai untuk menipu melalui pemilihan data, klasifikasi, simbol, dan sudut pandang yang menguntungkan pembuatnya. Pemahaman ini menjadi dasar sikap kritis terhadap peta publik, iklan properti, dan peta politik.', 'misconception': None},
                {'titleId': 'Keterbacaan dan gagasan bahasa peta', 'explanationId': 'Bahasa peta memakai tanda visual yang harus dibaca cepat dan benar, sehingga keterbacaan menjadi kriteria desain utama. Analogi bahasa ini menuntun pemilihan simbol, huruf, dan warna yang konsisten dalam satu peta maupun satu seri peta.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Tata Kelola Informasi Geospasial di Indonesia',
            'introId': 'Kerangka hukum dan kelembagaan yang memastikan peta resmi Indonesia mutu, saling terhubung, dan keterlacakannya.',
            'subtopics': [
                {'titleId': 'UU No. 4 Tahun 2011 tentang Informasi Geospasial', 'explanationId': 'UU No. 4 Tahun 2011 menjadi dasar hukum penyelenggaraan informasi geospasial nasional, membagi data geospasial dasar dan tematik serta mengatur jaminan mutu dan keterlacakan. Undang-undang ini menyatukan rezim data peta yang sebelumnya tersebar di banyak lembaga.', 'misconception': None},
                {'titleId': 'Peran BIG (Badan Informasi Geospasial)', 'explanationId': 'BIG, yang semula bernama BAKOSURTANAL, ditugaskan menyelenggarakan data geospasial dasar, standar teknis, dan infrastruktur IG nasional. Perannya mencakup produksi peta RBI, DEMNAS, kerangka referensi geodesi, hingga verifikasi dan validasi data tematik.', 'misconception': 'BIG sering dianggap hanya sebagai penghasil peta; sesungguhnya mandatnya mencakup standar, kerangka referensi, dan koordinasi jejaring antarlembaga.'},
                {'titleId': 'IGN dan kerangka jejaring JIGN', 'explanationId': 'Informasi Geospasial Nasional (IGN) diselenggarakan melalui Jejaring Informasi Geospasial Nasional (JIGN) yang menghubungkan penyedia data pusat dan daerah melalui geoportal. Kerangka ini menekan duplikasi data dan mempercepat akses bagi pengguna lintas instansi.', 'misconception': 'IGN kerap disalahpahami sebagai satu basis data raksasa; sesungguhnya IGN adalah jejaring data dan layanan antarlembaga.'},
                {'titleId': 'Standar data SINDBAD dan SINATAS', 'explanationId': 'SINDBAD mengatur standar data geospasial dasar seperti batas wilayah dan lahan, sementara standar tematik SINATAS mengatur data tema tertentu. Standar ini membuat data lintas lembaga dapat saling terhubung, dibandingkan, dan divalidasi.', 'misconception': None},
                {'titleId': 'Lisensi produk peta dan Kebijakan Satu Peta', 'explanationId': 'Produk peta resmi mengikuti aturan lisensi serta verifikasi dan validasi, sedangkan Kebijakan Satu Peta melalui Inpres Nomor 2 Tahun 2018 mewajibkan acuan peta dasar tunggal untuk penataan ruang. Penerapan kebijakan ini menuntut instansi daerah menyetel data mereka ke acuan yang sama.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Konversi skala dan pengukuran jarak', 'task': 'Konversikan skala 1:25.000, 1:50.000, dan 1:250.000 ke pernyataan verbal, lalu ukur jarak dua titik pada lembar RBI dan hitung jarak sebenarnya di lapangan.'},
        {'title': 'Audit unsur peta produk pemerintah', 'task': 'Amati satu peta terbitan instansi pemerintah, periksa kelengkapan unsur (judul, legenda, utara, grid, sumber, skala), lalu tulis temuan beserta saran perbaikan desainnya.'},
        {'title': 'Peta sketsa lingkungan kampus', 'task': 'Gambar peta sketsa kampus atau lingkungan tempat tinggal dengan label lengkap, kemudian bandingkan posisinya dengan peta RBI atau citra satelit untuk menilai akurasi.'},
        {'title': 'Orientasi lapangan dengan peta kertas', 'task': 'Lakukan orientasi peta dengan kompas di sekitar kampus, cocokkan fitur lapangan dengan peta, dan katalogkan satu contoh peta resmi dari dinas setempat beserta metadatanya.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan mengapa peta disebut model realitas, dan sebutkan tiga keputusan abstraksi yang diambil pembuat peta.', 'type': 'esai'},
        {'q': 'Sebutkan enam unsur esensial peta dan jelaskan fungsi masing-masing.', 'type': 'konsep'},
        {'q': 'Jarak dua desa pada peta skala 1:50.000 terukur 7,2 cm. Berapa jarak sebenarnya dalam kilometer?', 'type': 'numerik'},
        {'q': 'Bandingkan fungsi peta topografi, peta kadastral, dan peta bahari beserta contoh produk resminya di Indonesia.', 'type': 'esai'},
        {'q': 'Apa mandat BIG menurut UU No. 4 Tahun 2011 dan bagaimana SINDBAD menopang mutu data geospasial nasional?', 'type': 'konsep'},
    ],
    commonMistakes=[
        'Menganggap peta sebagai potret objektif tanpa menyadari pilihan penyederhanaan dari pembuatnya.',
        'Membaca skala pecahan tanpa menyamakan satuan sehingga konversi jarak keliru.',
        'Mengabaikan unsur peta seperti sumber data dan tahun pembuatan padahal menentukan keandalan.',
        'Mencampuradukkan peta dasar, peta tematik, dan peta kadastral dalam satu pembahasan.',
        'Menganggap semua peta daring dapat dipakai bebas tanpa mengecek lisensi dan status verifikasinya.',
    ],
    conceptualSummary=(
        'Kartografi adalah disiplin yang mengubah realitas geografis menjadi model grafis yang disederhanakan namun tetap setia pada susunan ruangnya. '
        'Kejujuran sebuah peta bertumpu pada keputusan tentang jenis peta, unsur wajib, skala, dan proses komunikasi dari pembuat ke pengguna. '
        'Sejarah kartografi, dari tablet Babilonia hingga seri RBI Indonesia, menunjukkan bahwa tujuan penggunaan selalu membentuk bentuk peta. '
        'Di Indonesia, tata kelola melalui UU No. 4 Tahun 2011, BIG, SINDBAD, dan Kebijakan Satu Peta memastikan mutu serta keterlacakan peta resmi. '
        'Dengan fondasi ini mahasiswa siap membaca, menilai, dan memanfaatkan peta secara kritis dalam pekerjaan geospasial.'
    ),
    competenciesId=[
        'Membaca dan menafsirkan seluruh jenis peta utama',
        'Menghitung dan menerapkan tiga bentuk penyajian skala',
        'Mengaudit kelengkapan peta terhadap standar unsur peta',
        'Menjelaskan kerangka tata kelola informasi geospasial Indonesia',
        'Mengkritisi peta dari sisi akurasi dan potensi distorsi',
    ],
    finalCompetency='Mahasiswa mampu membaca, menilai, dan memanfaatkan berbagai jenis peta secara kritis dalam kerangka tata kelola informasi geospasial Indonesia.',
)
