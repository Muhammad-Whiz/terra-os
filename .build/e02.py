# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-02',
    nameId='Proyeksi Peta',
    descriptionId=(
        'Mata kuliah ini membahas persoalan geometri sentral kartografi, yaitu memindahkan Bumi yang melengkung ke bidang peta datar tanpa ilusi. '
        'Mahasiswa membangun keluarga proyeksi dari permukaan yang dapat dibentangkan (silindris, konik, azimutal, kasus tangent dan secant), membandingkan properti yang dipertahankan (konformal, setara-luas, ekuidistan, kompromi), dan mengkuantifikasi distorsi dengan indikatrix Tissot. '
        'Proyeksi utama seperti Mercator, Web Mercator, Transverse Mercator dan UTM, Lambert Conformal Conic, Albers, serta pseudosilindris dipelajari dengan kaitannya dengan tujuan peta. '
        'Modul khas Indonesia membahas zona UTM 46N sampai 54N, proyeksi TM-3 3 derajat, dan relasi antara proyeksi dengan datum DGN95 dan WGS84. '
        'Mahasiswa dituntut mampu menyetel proyeksi dalam proyek SIG dan mengkritisi distorsi peta daring.'
    ),
    deepIntroduction=(
        'Setiap peta datar adalah hasil negosiasi matematis: permukaan Bumi yang melengkung tidak bisa dibentangkan tanpa regangan, sebagaimana kulit jeruk yang robek ketika dipipihkan. '
        'Proyeksi peta adalah aturan matematis yang mengatur regangan itu secara sistematis, sehingga pemeta dapat memilih regangan mana yang dikorbankan dan mana yang dijaga. '
        'Tanpa pemahaman proyeksi, mahasiswa akan mengukur jarak, luas, dan arah pada peta secara buta, dan sering kali mengambil keputusan salah yang tampak benar di layar komputer.\n\n'
        'Bagi Indonesia persoalan ini sangat nyata: wilayah yang membentang dari Sabang sampai Merauke melintasi banyak zona proyeksi, sehingga praktik nasional memakai rangkaian zona TM-3 3 derajat untuk peta RBI dan zona UTM 46N hingga 54N untuk koordinat lapangan, semuanya di atas kerangka referensi DGN95. '
        'Mata kuliah ini melatih mahasiswa memahami teori distorsi melalui indikatrix Tissot, mengenali keluarga proyeksi dari bentuk graticule-nya, menyetel parameter proyeksi dalam QGIS atau ArcGIS, serta mengkritisi penggunaan Web Mercator pada peta daring ketika digunakan untuk menghitung luas. '
        'Hasil akhirnya adalah keputusan proyeksi yang dapat dipertanggungjawabkan, terdokumentasi, dan sesuai tujuan peta.'
    ),
    objectivesId=[
        'Menjelaskan mengapa Bumi tidak dapat diproyeksikan ke bidang tanpa distorsi',
        'Mengklasifikasikan proyeksi menurut keluarga, kasus, dan properti yang dipertahankan',
        'Menganalisis distorsi menggunakan indikatrix Tissot dan faktor skala',
        'Memilih proyeksi yang tepat sesuai bentang wilayah dan tujuan peta',
        'Menyetel zona UTM 46N-54N dan TM-3 di atas datum DGN95 dalam proyek SIG',
        'Mengkritisi distorsi Web Mercator pada peta daring',
    ],
    prerequisitesId=['Pengantar Kartografi', 'Matematika Dasar untuk Geografer'],
    conceptsId=[
        {'term': 'Permukaan dapat dibentangkan', 'en': 'developable surface', 'def': 'Permukaan geometris yang dapat dibentangkan tanpa robek, berupa silinder, kerucut, dan bidang datar, yang menjadi cetakan dasar keluarga proyeksi.'},
        {'term': 'Indikatrix Tissot', 'en': 'Tissot indicatrix', 'def': 'Lingkaran kecil imajiner pada permukaan referensi yang pada peta berubah menjadi elips; arah dan rasio sumbunya menampakkan distorsi sudut dan luas secara lokal.'},
        {'term': 'Proyeksi konformal', 'en': 'conformal projection', 'def': 'Proyeksi yang mempertahankan sudut lokal sehingga bentuk area kecil setia, dengan konsekuensi distorsi luas yang besar menjauh dari garis standar.'},
        {'term': 'Proyeksi setara-luas', 'en': 'equal-area projection', 'def': 'Proyeksi yang menjaga rasio luas antarwilayah sehingga tepat untuk peta statistik dan tematik, dengan pengorbanan bentuk dan sudut.'},
        {'term': 'Proyeksi ekuidistan', 'en': 'equidistant projection', 'def': 'Proyeksi yang menjaga jarak sejati dari satu atau dua titik atau garis tertentu, dipakai untuk kebutuhan pengukuran jarak terarah.'},
        {'term': 'Zona UTM', 'en': 'UTM zone', 'def': 'Bagian Bumi selebar 6 derajat bujur dalam sistem Universal Transverse Mercator, dengan meridian tengah dan faktor skala 0,9996 masing-masing; Indonesia tercakup zona 46N hingga 54N.'},
        {'term': 'Meridian tengah', 'en': 'central meridian', 'def': 'Meridian pusat zona proyeksi yang menjadi garis simetri dan tempat faktor skala ditetapkan, misalnya 0,9996 pada UTM.'},
        {'term': 'Faktor skala', 'en': 'scale factor', 'def': 'Rasio skala sejati pada suatu titik terhadap skala utama proyeksi; nilainya bervariasi menurut posisi dan menjadi dasar koreksi pengukuran.'},
        {'term': 'Datum geodesi', 'en': 'geodetic datum', 'def': 'Kerangka referensi yang menyatukan ellipsoid dengan permukaan Bumi sehingga koordinat memiliki makna posisi nyata, misalnya WGS84 dan DGN95.'},
        {'term': 'DGN95', 'en': 'DGN95', 'def': 'Datum Geodesi Nasional 1995, kerangka referensi geodesi nasional Indonesia yang menjadi acuan koordinat resmi dan menggantikan datum lokal lama.'},
    ],
    theoriesId=[
        'Teori distorsi Tissot',
        'Proyeksi konformal ganda Gauss',
        'Model konstruksi permukaan dapat dibentangkan',
        'Desain proyeksi kompromi (Robinson)',
        'Matematika proyeksi pada working manual Snyder',
    ],
    applicationsId=[
        'Memilih proyeksi untuk peta provinsi dan nasional',
        'Menyetel zona UTM 46N-54N pada proyek SIG',
        'Mereproyeksikan data geospasial vektor dan raster dengan benar',
        'Mengkritisi distorsi Web Mercator pada peta daring',
    ],
    indonesiaExamples=[
        {'title': 'Proyeksi TM-3 pada peta RBI', 'location': 'Nasional, produksi BIG', 'detail': 'Seri Rupabumi Indonesia memakai proyeksi Transverse Mercator zona 3 derajat (TM-3) sehingga setiap lembar berada dalam zona berdistorsi rendah. Kasus ini menunjukkan penerapan langsung teori keluarga proyeksi dan garis standar pada produk resmi nasional.'},
        {'title': 'Pembagian zona UTM 46N sampai 54N', 'location': 'Dari Aceh barat hingga Papua timur', 'detail': 'Koordinat lapangan GNSS di Indonesia rutin dicatat dalam zona UTM 46N sampai 54N sesuai letak proyek. Pada proyek lintas batas zona seperti jalan nasional lintas provinsi, praktik overlap antarzona dipakai agar fitur penting tidak terpotong distorsi tepi zona.'},
        {'title': 'Membandingkan luas Indonesia pada Mercator dan Mollweide', 'location': 'Praktikum kartografi di perguruan tinggi', 'detail': 'Praktikum umum menggambar wilayah Indonesia pada Mercator, Mollweide, dan Robinson lalu membandingkan bentuk serta luasnya. Latihan ini memperlihatkan langsung perbedaan distorsi antarproyeksi pada wilayah yang sama dan melatih sikap kritis terhadap peta daring.'},
        {'title': 'Kebijakan Satu Peta dan penyamaan acuan proyeksi', 'location': 'Instansi penataan ruang pusat dan daerah', 'detail': 'Kebijakan Satu Peta mewajibkan data ruang daerah disetel ke acuan koordinat dan zona yang sama, misalnya TM-3 atau zona UTM yang berlaku, sebelum saling dibandingkan. Kasus ini menempatkan proyeksi sebagai persoalan tata kelola data, bukan sekadar matematika.'},
    ],
    internationalExample='National Geographic Society mengadopsi proyeksi kompromi Robinson pada tahun 1988 sebagai proyeksi peta dunia resminya, mencontohkan desain proyeksi yang menyeimbangkan distorsi bentuk dan luas untuk audiens umum sebelum kemudian beralih ke varian Winkel tripel.',
    topicsContent=[
        {
            'titleId': 'Masalah Proyeksi',
            'introId': 'Topik ini meletakkan akar persoalan: Bumi melengkung, peta datar, dan setiap transisi antara keduanya menimbulkan regangan.',
            'subtopics': [
                {'titleId': 'Membentangkan Bumi sferis ke bidang', 'explanationId': 'Permukaan Bumi yang melengkung tidak dapat dibentangkan ke bidang tanpa regangan, sehingga setiap peta datar selalu membawa deformasi tertentu. Proyeksi adalah aturan matematis untuk mengatur deformasi itu secara sistematis dan terukur.', 'misconception': 'Kesalahan umum menganggap ada peta tanpa distorsi; semua peta datar pasti terdistorsi, hanya letak dan jenisnya yang berbeda.'},
                {'titleId': 'Permukaan dapat dibentangkan: silinder, kerucut, bidang', 'explanationId': 'Permukaan yang dapat dibentangkan berupa silinder, kerucut, dan bidang datar menjadi cetakan dasar proyeksi. Dengan menggulung, membungkus, atau menyentuhkan permukaan ini pada model Bumi, perancang memperoleh keluarga proyeksi yang berbeda karakter.', 'misconception': None},
                {'titleId': 'Robekan, geseran, dan kompresi permukaan', 'explanationId': 'Saat permukaan lengkung dipaksa menjadi datar terjadi robekan (tearing), geseran (shearing), atau kompresi. Jenis deformasi inilah yang membentuk pola distorsi khas tiap proyeksi dan menuntun pemilihannya untuk tujuan tertentu.', 'misconception': None},
                {'titleId': 'Ketidakmungkinan mempertahankan semua properti', 'explanationId': 'Tidak ada proyeksi yang sekaligus mempertahankan bentuk, luas, jarak, dan arah dengan benar; memperbaiki satu properti pasti mengorbankan properti lain. Prinsip ini, yang sering diilustrasikan dengan kulit jeruk, menjadi akal sehat dasar kartografi.', 'misconception': 'Sering disangka ada proyeksi terbaik untuk segala tujuan; kenyataannya proyeksi selalu dipilih sesuai kebutuhan peta.'},
                {'titleId': 'Variasi skala pada lembar peta', 'explanationId': 'Skala pada peta proyeksi tidak seragam: hanya sepanjang garis standar skala sesuai penyebut skala utama, di luar itu skala membesar atau mengecil. Pemetaan variasi skala menjadi dasar analisis distorsi yang lebih rinci.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Keluarga dan Kasus Proyeksi',
            'introId': 'Sistematisasi proyeksi ke dalam keluarga permukaan, kasus tangent-secant, dan aspek orientasi.',
            'subtopics': [
                {'titleId': 'Keluarga silindris, konik, dan azimutal', 'explanationId': 'Keluarga silindris memproyeksikan graticule ke silinder sehingga meridian menjadi garis lurus sejajar; keluarga konik menghasilkan paralel berupa busur konsentris; keluarga azimutal meratakan proyeksi ke bidang dari satu titik pandang. Bentuk graticule langsung mengisyaratkan watak distorsi tiap keluarga.', 'misconception': None},
                {'titleId': 'Kasus tangent versus secant', 'explanationId': 'Pada kasus tangent permukaan proyeksi menyinggung model Bumi di satu garis atau titik standar, sedangkan kasus secant memotongnya di dua garis standar. Kasus secant menyebarkan distorsi lebih merata sehingga banyak dipilih untuk peta regional.', 'misconception': None},
                {'titleId': 'Aspek normal, transverse, dan oblique', 'explanationId': 'Aspek normal menyelaraskan sumbu permukaan proyeksi dengan sumbu Bumi, aspek transverse memutarnya 90 derajat, dan aspek oblique memiringkannya. Pilihan aspek mengatur letak area berdistorsi minim agar sesuai bentuk wilayah yang dipetakan.', 'misconception': None},
                {'titleId': 'Garis standar dan meridian tengah', 'explanationId': 'Garis standar adalah tempat skala sejati terjaga, sedangkan meridian tengah menjadi garis tengah simetri peta. Keduanya merupakan parameter kunci yang harus dilaporkan dalam metadata proyeksi.', 'misconception': None},
                {'titleId': 'Bentuk graticule menurut keluarga', 'explanationId': 'Meridian dan paralel membentuk pola khas: kotak panjang pada Mercator, kipas pada konik, dan lingkaran konsentris pada azimutal polar. Mengenali pola graticule membantu mengidentifikasi proyeksi pada peta yang tidak mencantumkan labelnya.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Properti yang Dipertahankan',
            'introId': 'Empat properti utama yang menjadi alasan pemilihan proyeksi, dan cara mencocokkannya dengan tujuan peta.',
            'subtopics': [
                {'titleId': 'Proyeksi konformal dan kesetiaan sudut', 'explanationId': 'Proyeksi konformal menjaga sudut lokal sehingga bentuk area kecil tetap setia, cocok untuk navigasi dan pemetaan survei. Konsekuensinya luas terdistorsi kuat menjauh dari garis standar.', 'misconception': 'Konformal sering disalahartikan sebagai bentuk keseluruhan tetap benar; yang terjaga hanya sudut dan bentuk pada area sangat kecil.'},
                {'titleId': 'Proyeksi setara-luas', 'explanationId': 'Proyeksi setara-luas menjaga rasio luas antarwilayah sehingga tepat untuk peta statistik dan tematik. Bentuk dan sudut menjadi korban distorsi terutama di tepi peta.', 'misconception': None},
                {'titleId': 'Properti ekuidistan dan azimutal', 'explanationId': 'Proyeksi ekuidistan mempertahankan jarak sejati dari satu atau dua titik atau garis tertentu, dan proyeksi azimutal menjaga arah dari titik pusat. Sifat ini bermanfaat untuk peta rute penerbangan, peta radio, dan peta kutub.', 'misconception': None},
                {'titleId': 'Proyeksi kompromi', 'explanationId': 'Proyeksi kompromi seperti Robinson tidak menjamin satu properti sejati tetapi menyeimbangkan distorsi bentuk dan luas. Peta dunia referensi umum banyak memakainya karena tampilan menyeluruh terlihat wajar bagi pembaca awam.', 'misconception': None},
                {'titleId': 'Mencocokkan properti dengan tujuan peta', 'explanationId': 'Pemilihan properti mengikuti tugas peta: setara-luas untuk data statistik, konformal untuk navigasi dan survei, ekuidistan untuk pengukuran terarah. Membaca tujuan lebih dahulu adalah langkah pertama sebelum memilih proyeksi.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Analisis Distorsi',
            'introId': 'Perangkat untuk mengukur distorsi, dari elips Tissot hingga tabel distorsi, dan penerapannya pada bentang Indonesia.',
            'subtopics': [
                {'titleId': 'Konstruksi dan interpretasi indikatrix Tissot', 'explanationId': 'Indikatrix Tissot menggambar lingkaran kecil imajiner pada permukaan Bumi dan menunjukkan bagaimana lingkaran itu berubah menjadi elips pada peta. Orientasi dan rasio sumbu elips langsung menampakkan distorsi arah dan luas di titik tersebut.', 'misconception': None},
                {'titleId': 'Ukuran distorsi sudut dan luas', 'explanationId': 'Distorsi sudut diukur dari perubahan bentuk dan orientasi elips Tissot, sedangkan distorsi luas dari rasio luas elips terhadap lingkaran asal. Angka-angka ini memungkinkan perbandingan kuantitatif antarproyeksi.', 'misconception': None},
                {'titleId': 'Skala utama dan faktor skala', 'explanationId': 'Skala utama adalah skala pada model referensi, sedangkan faktor skala lokal adalah rasio skala sejati di titik tertentu terhadap skala utama. Pada UTM faktor skala 0,9996 di meridian tengah menyeimbangkan regangan di tepi zona.', 'misconception': 'Faktor skala 0,9996 sering disalahpahami berlaku di seluruh zona; nilainya hanya tepat di meridian tengah dan meningkat ke arah tepi zona.'},
                {'titleId': 'Diagram dan tabel distorsi', 'explanationId': 'Diagram dan tabel distorsi memetakan pola regangan pada lembar peta sehingga pengguna tahu area mana yang paling dapat diandalkan. Pola ini menjadi bahan pertimbangan saat memotong wilayah berbentang luas.', 'misconception': None},
                {'titleId': 'Menilai distorsi untuk bentang luas Indonesia', 'explanationId': 'Indonesia membentang jauh dari barat ke timur sehingga satu proyeksi tunggal menimbulkan distorsi berbeda di ujung barat dan timur. Praktik nasional menyelesaikannya dengan rangkaian zona TM-3 dan UTM per wilayah, bukan satu proyeksi untuk seluruh nusantara.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Proyeksi-Proyeksi Utama',
            'introId': 'Pengenalan proyeksi yang paling sering dijumpai di pekerjaan profesional dan peta publik.',
            'subtopics': [
                {'titleId': 'Mercator dan varian Web Mercator', 'explanationId': 'Mercator klasik dipakai untuk navigasi karena setiap garis lurus adalah garis arah konstan, sedangkan varian Web Mercator menjadi standar peta daring karena komputasi petanya cepat dan konsisten. Keduanya membesar-besarkan area di lintang tinggi seperti Greenland.', 'misconception': 'Web Mercator bukan proyeksi geodetik yang ketat karena dihitung pada bola; penggunaannya untuk hitung luas menghasilkan bias sistematis.'},
                {'titleId': 'Transverse Mercator dan sistem UTM', 'explanationId': 'Transverse Mercator memutar silinder sehingga garis standar mengikuti meridian, menjadi dasar sistem UTM yang membagi Bumi menjadi 60 zona selebar 6 derajat. Sistem ini memberi koordinat bidang yang stabil untuk pemetaan teknis.', 'misconception': None},
                {'titleId': 'Lambert Conformal Conic dan Albers Equal-Area', 'explanationId': 'Lambert Conformal Conic mempertahankan sudut untuk peta lintang menengah, sedangkan Albers Equal-Area menjaga luas untuk peta statistik regional. Keduanya lazim untuk peta wilayah yang membentang dominan timur-barat.', 'misconception': None},
                {'titleId': 'Azimutal Stereographic, Orthographic, dan Gnomonic', 'explanationId': 'Proyeksi azimutal stereografis setia sudut, ortografis menyerupai pandangan Bumi dari jauh, dan gnomonic memproyeksikan dari pusat Bumi sehingga busur lingkaran besar menjadi garis lurus. Masing-masing dipilih untuk kebutuhan kutub, ilustrasi globe, dan navigasi lingkaran besar.', 'misconception': None},
                {'titleId': 'Pseudosilindris Sinusoidal, Mollweide, dan Robinson', 'explanationId': 'Pseudosilindris sinusoidal dan Mollweide menekankan kesetiaan luas untuk peta dunia statistik, sedangkan Robinson merupakan kompromi estetis yang pernah dipakai National Geographic. Keluarga ini menunjukkan spektrum antara ketelitian matematis dan keterbacaan umum.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Memilih dan Menyetel Proyeksi',
            'introId': 'Alur keputusan praktis dari analisis kebutuhan hingga parameter dan metadata.',
            'subtopics': [
                {'titleId': 'Bentang, tujuan, dan prioritas properti', 'explanationId': 'Pemilihan proyeksi dimulai dari tiga pertanyaan: seberapa luas wilayah, untuk apa peta dipakai, dan properti mana yang wajib dipertahankan. Jawaban ketiganya menyaring puluhan opsi menjadi satu atau dua kandidat proyeksi.', 'misconception': None},
                {'titleId': 'Paralel standar dan false easting/northing', 'explanationId': 'Parameter garis standar, false easting, dan false northing menggeser asal koordinat agar nilai selalu positif dan distorsi terkendali. Menyalin parameter ini secara salah akan menggeser seluruh data meskipun nama sistem koordinatnya terlihat sama.', 'misconception': None},
                {'titleId': 'Pemilihan proyeksi untuk kepulauan khatulistiwa', 'explanationId': 'Negara maritim di khatulistiwa seperti Indonesia memanfaatkan rangkaian zona memanjang mengikuti meridian (TM-3 dan UTM) sehingga tiap pulau berada dalam zona berdistorsi rendah. Untuk gambaran nasional satu lembar biasanya dipakai proyeksi kompromi atau pseudosilindris.', 'misconception': None},
                {'titleId': 'Project-on-the-fly dan jebakan CRS', 'explanationId': 'Fitur project-on-the-fly membuat lapisan dengan sistem koordinat berbeda tampak sejajar di layar, tetapi pengukuran tetap salah bila lapisan tidak benar-benar direproyeksikan. Kesalahan klasik lain adalah mencampur datum atau lupa mengonversi derajat ke meter.', 'misconception': 'Tampilan layar yang tampak benar bukan bukti sistem koordinat benar; pengukuran dan metadata harus selalu dicek.'},
                {'titleId': 'Mendokumentasikan proyeksi dalam metadata', 'explanationId': 'Proyeksi, datum, dan parameternya harus dicatat dalam metadata agar data dapat dipakai ulang lintas tim dan lintas tahun. Dokumentasi ini juga menjadi bukti kepatuhan pada keterlacakan data geospasial.', 'misconception': None},
            ],
        },
        {
            'titleId': 'UTM dan Datum untuk Indonesia',
            'introId': 'Praktik koordinat nasional: zona UTM Indonesia, desain zona, kerangka DGN95, dan bahaya pergeseran datum di lapangan.',
            'subtopics': [
                {'titleId': 'Zona UTM 46-54 dan meridian tengahnya', 'explanationId': 'Wilayah Indonesia tercakup zona UTM 46N hingga 54N dengan meridian tengah tiap 6 derajat bujur, dari perairan barat Sumatra hingga Papua. Menentukan zona dari bujur titik adalah keterampilan dasar kerja lapangan.', 'misconception': None},
                {'titleId': 'Lebar zona 6 derajat dan faktor skala 0,9996', 'explanationId': 'Setiap zona UTM selebar 6 derajat bujur dengan faktor skala 0,9996 pada meridian tengah agar regangan di tepi zona tetap dalam batas. Desain ini menjaga kesalahan relatif tetap kecil pada pemetaan berskala besar.', 'misconception': None},
                {'titleId': 'Batas zona dan praktik overlap', 'explanationId': 'Di dekat batas zona, fitur penting kerap dihitung pada zona tetangga (overlap) agar jarak dan sudut tidak terpotong distorsi tepi zona. Praktik ini lazim pada proyek perbatasan dan jaringan jalan lintas provinsi.', 'misconception': None},
                {'titleId': 'WGS84 dan datum Indonesia DGN95', 'explanationId': 'WGS84 menjadi referensi global penerima GNSS, sedangkan DGN95 adalah kerangka referensi geodesi nasional Indonesia yang menyatukan datum lokal lama. Keduanya harus dipahami bersama karena data lapangan dan peta resmi dapat berada pada kerangka berbeda.', 'misconception': 'DGN95 dan WGS84 sering dianggap identik; keduanya berbeda pada tingkat sentimeter hingga meter tergantung wilayah, sehingga transformasi tetap diperlukan untuk pekerjaan presisi.'},
                {'titleId': 'Kesalahan pergeseran datum di lapangan', 'explanationId': 'Pergeseran datum yang tidak disetel pada penerima GPS menghasilkan koordinat yang konsisten salah, kadang ratusan meter bila datum lokal lama terlibat. Verifikasi datum dan zona di awal survei adalah disiplin wajib kerja lapangan.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Menggambar graticule tiga keluarga', 'task': 'Gambar graticule proyeksi silindris, konik, dan azimutal pada kertas grid, lalu tandai letak garis standar dan area berdistorsi besar pada masing-masing gambar.'},
        {'title': 'Visualisasi elips Tissot di QGIS', 'task': 'Gunakan plugin atau data titik di QGIS untuk menampilkan elips Tissot pada proyeksi Mercator dan Mollweide, lalu bandingkan arah serta rasio distorsinya.'},
        {'title': 'Perbandingan luas Indonesia antarproyeksi', 'task': 'Hitung dan bandingkan luas wilayah Indonesia pada proyeksi Mercator, Mollweide, dan satu proyeksi setara-luas, kemudian jelaskan penyebab selisihnya secara matematis.'},
        {'title': 'Identifikasi zona UTM dari koordinat', 'task': 'Dari deretan bujur lintang kota-kota Indonesia, tentukan zona UTM dan meridian tengahnya, hitung posisi grid, dan verifikasi hasilnya di QGIS atau receiver GPS.'},
    ],
    evaluationQuestions=[
        {'q': 'Mengapa tidak ada proyeksi yang dapat mempertahankan seluruh properti sekaligus, dan apa implikasinya bagi pembuatan peta?', 'type': 'esai'},
        {'q': 'Definisikan proyeksi konformal dan setara-luas beserta tujuan pemetaan yang paling sesuai untuk masing-masing.', 'type': 'konsep'},
        {'q': 'Sebuah titik berada pada bujur 117,5 BT di Indonesia. Tentukan zona UTM-nya dan meridian tengah zona tersebut.', 'type': 'numerik'},
        {'q': 'Jelaskan fungsi indikatrix Tissot dalam menganalisis distorsi sebuah peta.', 'type': 'konsep'},
        {'q': 'Kritisi penggunaan Web Mercator untuk menghitung luas lahan pada peta daring, dan usulkan alternatif proyeksi yang tepat.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Mencari satu proyeksi terbaik tanpa menimbang tujuan peta dan properti yang perlu dipertahankan.',
        'Mengukur luas atau jarak pada data Web Mercator lalu menganggap hasilnya nilai sejati.',
        'Menyalin parameter proyeksi seperti garis standar dan false easting tanpa memahami efeknya pada posisi data.',
        'Menyamakan datum dengan proyeksi sehingga konfigurasi sistem koordinat di perangkat lunak keliru.',
        'Lupa memeriksa zona UTM saat survei lapangan sehingga seluruh koordinat bergeser secara konsisten.',
    ],
    conceptualSummary=(
        'Proyeksi peta adalah solusi matematis atas ketidakmungkinan membentangkan Bumi ke bidang datar tanpa deformasi. '
        'Keluarga proyeksi, kasus tangent dan secant, serta properti yang dipertahankan membentuk ruang pilihan yang harus disesuaikan dengan tujuan peta. '
        'Analisis distorsi melalui indikatrix Tissot dan faktor skala menjadikan pemilihan proyeksi sebuah keputusan yang terukur, bukan kebiasaan. '
        'Indonesia menangani bentang kepulauannya dengan zona TM-3 dan UTM 46N hingga 54N di atas kerangka referensi DGN95. '
        'Menguasai logika ini membuat mahasiswa mampu menyetel, mengkritisi, dan mendokumentasikan proyeksi dalam pekerjaan geospasial nyata.'
    ),
    competenciesId=[
        'Mengklasifikasikan proyeksi berdasarkan keluarga, kasus, dan properti',
        'Menguantifikasi distorsi menggunakan indikatrix Tissot',
        'Memilih proyeksi yang dapat dipertanggungjawabkan untuk suatu bentang wilayah',
        'Menyetel konfigurasi koordinat UTM dan DGN95 dalam proyek SIG',
        'Menjelaskan hubungan datum dan proyeksi kepada pihak non-ahli',
    ],
    finalCompetency='Mahasiswa mampu memilih, menyetel, dan mempertanggungjawabkan proyeksi peta sesuai tujuan pemetaan pada wilayah Indonesia.',
)
