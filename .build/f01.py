# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='F-01',
    nameId='Pengantar Sistem Informasi Geografis',
    descriptionId=(
        'Mata kuliah pintu masuk ini mendefinisikan sistem informasi geografis sebagai sistem terpadu perangkat keras, perangkat lunak, data, manusia, dan prosedur. '
        'Mahasiswa menelusuri sejarah SIG dari Canada Geographic Information System (CGIS) melalui paket desktop hingga ekosistem sumber terbuka dan awan saat ini, serta meninjau fungsi inti input, penyimpanan, analisis, dan keluaran. '
        'Domain penerapan dieksplorasi dengan contoh Indonesia seperti perencanaan kota, pertanian, kesehatan, kebencanaan, dan kehutanan. '
        'Siklus hidup proyek SIG dan konsep infrastruktur data spasial (SDI) dipelajari bersama kerangka IGN, JIGN, dan UU No. 4 Tahun 2011. '
        'Mata kuliah ditutup dengan peta karier dan ekosistem geospasial Indonesia, termasuk latihan penggunaan Ina Geoportal.'
    ),
    deepIntroduction=(
        'Sistem Informasi Geografis (SIG) adalah disiplin yang menyatukan data, perangkat, manusia, dan metode untuk menjawab pertanyaan bertanda lokasi: di mana, mengapa di sana, dan bagaimana bila berubah. '
        'Kekuatan SIG bukan pada peta yang indah saja, melainkan pada kemampuan menghubungkan lapisan data yang berbeda sumber menjadi jawaban untuk keputusan: menempatkan fasilitas kesehatan, menilai risiko banjir, atau menyusun pola ruang kota. '
        'Mata kuliah ini membuka pintu menuju disiplin itu dengan mendefinisikan komponen, sejarah, fungsi, dan domain penerapannya secara sistematis.\n\n'
        'Konteks Indonesia memberikan kerangka kerja yang jelas: UU No. 4 Tahun 2011 menyusun penyelenggaraan Informasi Geospasial Nasional (IGN), BIG mengelola data dasar dan standar, sementara Jejaring Informasi Geospasial Nasional (JIGN) menghubungkan lembaga melalui geoportal seperti Ina Geoportal. '
        'Mahasiswa akan membangun proyek QGIS pertamanya, mendigitasi fitur sederhana, menyusun layout peta, dan menjelajahi layanan Ina Geoportal, disertai kunjungan atau wawancara ke unit SIG instansi perencanaan setempat. '
        'Dengan fondasi ini mahasiswa dapat memahami tempat SIG dalam birokrasi data Indonesia sekaligus peluang kariernya, dari analis hingga pengembang.'
    ),
    objectivesId=[
        'Menjelaskan komponen SIG dan sejarah perkembangannya secara akurat',
        'Menjalankan SIG desktop untuk proyek dasar yang lengkap',
        'Mengidentifikasi solusi SIG untuk persoalan berbagai sektor',
        'Menavigasi ekosistem geospasial Indonesia berbasis IGN dan JIGN',
        'Merencanakan proyek SIG kecil dari akhir ke akhir',
        'Mengenali jalur karier dan sertifikasi di bidang SIG',
    ],
    prerequisitesId=['Pengantar Geografi'],
    conceptsId=[
        {'term': 'Komponen SIG', 'en': 'GIS components', 'def': 'Lima unsur yang menyusun SIG berfungsi: perangkat keras, perangkat lunak, data, manusia, dan prosedur.'},
        {'term': 'Georeferencing', 'en': 'georeferencing', 'def': 'Syarat bahwa setiap data yang masuk SIG menyimpan acuan lokasi nyata sehingga dapat dipadukan dengan data lain.'},
        {'term': 'Metadata', 'en': 'metadata', 'def': 'Data tentang data: sumber, tanggal, mutu, batas penggunaan, dan pemilik yang menjadikan dataset dapat dinilai dan dipakai ulang.'},
        {'term': 'Infrastruktur data spasial', 'en': 'spatial data infrastructure', 'def': 'Kerangka kebijakan, standar, data, teknologi, dan kelembagaan yang memungkinkan data spasial dibagi antar lembaga secara efisien.'},
        {'term': 'IGN', 'en': 'IGN (Informasi Geospasial Nasional)', 'def': 'Informasi Geospasial Nasional, keseluruhan data dan layanan geospasial nasional yang penyelenggaraannya diatur UU No. 4 Tahun 2011.'},
        {'term': 'Geoportal', 'en': 'geoportal', 'def': 'Simpulan web yang menyediakan katalog, pencarian, dan akses layanan data geospasial, seperti Ina Geoportal untuk Indonesia.'},
        {'term': 'Siklus hidup proyek SIG', 'en': 'GIS project lifecycle', 'def': 'Rangkaian tahap proyek SIG dari definisi masalah, akuisisi data, desain analisis, pengiriman produk, hingga pemeliharaan.'},
        {'term': 'Interoperabilitas', 'en': 'interoperability', 'def': 'Kemampuan sistem dan data dari pihak berbeda untuk bekerja bersama melalui standar format dan layanan yang disepakati.'},
    ],
    theoriesId=[
        'Representasi spasial berbasis lapisan',
        'SIG sebagai sistem pendukung keputusan',
        'Kerangka kelembagaan SDI',
        'Paradigma GIScience Goodchild',
    ],
    applicationsId=[
        'Skiring izin penggunaan lahan',
        'Pemetaan aksesibilitas fasilitas kesehatan',
        'Dukungan pemantauan sawah',
        'Pemetaan batas desa',
        'Perencanaan kesiapsiagaan bencana',
    ],
    indonesiaExamples=[
        {'title': 'Ina Geoportal sebagai simpul IGN', 'location': 'Jejaring Informasi Geospasial Nasional, dikelola BIG', 'detail': 'Ina Geoportal menyediakan katalog dan layanan data geospasial dari banyak lembaga sehingga pengguna dapat mencari, menilai, dan mengakses data resmi. Latihan mata kuliah menjadikannya objek praktik navigasi SDI nyata di Indonesia.'},
        {'title': 'Unit SIG di Bappeda kabupaten/kota', 'location': 'Bappeda dan dinas teknis daerah', 'detail': 'Unit SIG pemerintah daerah menyusun peta tematik, memverifikasi data ruang, dan menyiapkan dokumen penataan ruang. Wawancara atau kunjungan ke unit ini memperlihatkan praktik kerja SIG pada birokrasi nyata.'},
        {'title': 'QGIS di laboratorium kampus', 'location': 'Program studi geografi, geodesi, dan teknik lingkungan di Indonesia', 'detail': 'Banyak perguruan tinggi di Indonesia menggunakan QGIS pada laboratorium pengajaran SIG karena lisensinya terbuka dan komunitas lokalnya aktif. Praktikum pertama mata kuliah ini membangun proyek QGIS dari data publik.'},
        {'title': 'Peta batas desa untuk pemerintahan desa', 'location': 'Desa-desa di berbagai provinsi', 'detail': 'Pemetaan batas desa mendukung administrasi pemerintahan dan alokasi anggaran daerah. Kasus ini memperlihatkan penerapan SIG pada level pemerintahan paling dekat dengan masyarakat.'},
    ],
    internationalExample='INSPIRE, direktif infrastruktur data spasial Uni Eropa, mewajibkan negara anggota menyediakan data lingkungan melalui layanan dan metadata yang seragam, menjadi contoh internasional penyelenggaraan SDI lintas negara yang terstandar.',
    topicsContent=[
        {
            'titleId': 'Definisi dan Komponen SIG',
            'introId': 'Apa itu SIG: definisi sistem dan ilmu, lima komponen, batasan dengan disiplin tetangga, dan syarat georeferensi.',
            'subtopics': [
                {'titleId': 'Definisi sistem versus ilmu', 'explanationId': 'SIG dapat dipandang sebagai sistem teknologi yang menyimpan dan menganalisis data spasial, maupun sebagai ilmu (GIScience) yang mengkaji prinsip di baliknya. Kedua pandangan melengkapi: sistem bekerja di atas prinsip yang dikaji ilmunya.', 'misconception': None},
                {'titleId': 'Perangkat keras, lunak, data, manusia, prosedur', 'explanationId': 'SIG yang bekerja menyatukan lima komponen: perangkat keras, perangkat lunak, data, manusia, dan prosedur. Kegagalan proyek SIG biasanya berasal dari komponen manusia dan prosedur, bukan teknologinya.', 'misconception': None},
                {'titleId': 'SIG versus CAD, penginderaan jauh, kartografi', 'explanationId': 'CAD mengelola desain geometri tanpa analisis atribut kaya, penginderaan jauh mengumpulkan data dari sensor, dan kartografi menyajikan informasi; SIG menyatukan ketiganya untuk pengelolaan dan analisis data bertanda lokasi. Pemahaman batasan ini mencegah kebingungan peran alat.', 'misconception': None},
                {'titleId': 'Data geografis versus data spasial', 'explanationId': 'Data spasial menyatakan geometri dan lokasi, sedangkan data geografis menambahkan acuan pada Bumi dan atribut tematik yang maknanya terikat tempat. Perbedaan halus ini penting saat menilai kualitas dan kegunaan dataset.', 'misconception': None},
                {'titleId': 'Syarat georeferencing', 'explanationId': 'Setiap data yang masuk SIG harus menyimpan acuan lokasi nyata melalui sistem koordinat yang dideklarasikan. Tanpa georeferensi, lapisan tidak dapat dipadukan dan analisis kehilangan makna.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Sejarah SIG',
            'introId': 'Perjalanan dari CGIS era 1960-an hingga era geospasial web dan awan.',
            'subtopics': [
                {'titleId': 'CGIS dan asal-usul 1960-an', 'explanationId': 'Canada Geographic Information System (CGIS) dibangun pada 1960-an untuk mengelola inventaris lahan luas dan dianggap sistem SIG pertama. Penciptaannya menetapkan pola dasar: digitasi, lapisan, dan analisis tindanan.', 'misconception': None},
                {'titleId': 'Eksperimen tindanan dan sistem informasi lahan', 'explanationId': 'Era awal menandai eksperimen tindanan peta untuk penilaian lahan dan lahirnya sistem informasi lahan pada lembaga perencanaan. Konsep tindanan ini tetap menjadi operasi inti SIG hingga kini.', 'misconception': None},
                {'titleId': 'Era SIG desktop', 'explanationId': 'Komputer pribadi membawa SIG keluar dari pusat komputasi nasional ke meja analis, melahirkan paket desktop yang populer pada 1980-1990-an. Demokratisasi ini memperluas penggunaan SIG ke pemerintah daerah dan akademik.', 'misconception': None},
                {'titleId': 'Bangkitnya SIG sumber terbuka', 'explanationId': 'Komunitas sumber terbuka membangun GRASS, QGIS, PostGIS, dan ekosistemnya yang kini dipakai luas termasuk di Indonesia. Opsi terbuka menurunkan hambatan biaya bagi lembaga kecil dan pendidikan.', 'misconception': None},
                {'titleId': 'Era geospasial web dan awan', 'explanationId': 'Peta daring, layanan tile, dan platform awan mengubah cara data disimpan, dilayani, dan dikonsumsi publik. Era ini menempatkan SIG di jantung layanan sehari-hari seperti navigasi dan logistik.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Fungsi Inti SIG',
            'introId': 'Empat fungsi klasik SIG dan cara mereka terintegrasi dalam alur kerja.',
            'subtopics': [
                {'titleId': 'Input dan enkode data', 'explanationId': 'Fungsi input mencakup digitasi, impor berkas, pengambilan layanan, dan penyiapan atribut. Kualitas input menentukan batas kualitas seluruh analisis berikutnya.', 'misconception': None},
                {'titleId': 'Penyimpanan dan manajemen basis data', 'explanationId': 'Penyimpanan menyusun data dalam struktur yang efisien dengan kebijakan versi, keamanan, dan metadata. Basis data menjadi tulang punggung SIG organisasi berskala besar.', 'misconception': None},
                {'titleId': 'Analisis: kueri, tindanan, pemodelan', 'explanationId': 'Analisis meliputi kueri atribut dan spasial, tindanan lapisan, serta pemodelan skenario. Di sinilah SIG menghasilkan nilai yang tidak mungkin diberikan peta statis.', 'misconception': None},
                {'titleId': 'Keluaran: peta, laporan, layanan', 'explanationId': 'Keluaran SIG berbentuk peta cetak, laporan, dasbor, dan layanan web yang menyalurkan hasil kepada pengguna keputusan. Pilihan format mengikuti kebutuhan audiens.', 'misconception': None},
                {'titleId': 'Integrasi alur kerja', 'explanationId': 'Nilai SIG muncul ketika keempat fungsi terangkai menjadi alur kerja yang dapat diulang dan diaudit. Dokumentasi alur menjadi bagian dari mutu kerja profesional.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Domain Penerapan',
            'introId': 'Ruang kerja SIG lintas sektor dengan contoh Indonesia yang nyata.',
            'subtopics': [
                {'titleId': 'Perencanaan kota dan wilayah', 'explanationId': 'SIG mendukung penyusunan RTRW dan RDTR, analisis kesesuaian lahan, serta pemantauan kepatuhan ruang. Peta pola ruang resmi di Indonesia disusun dan dipelihara melalui alur SIG.', 'misconception': None},
                {'titleId': 'Pertanian dan sumber daya lahan', 'explanationId': 'SIG mendampingi pemetaan lahan sawah, pemantauan musim tanam, dan evaluasi kesesuaian tanaman. Kombinasi citra dan data statistik menjadi dasar kebijakan pangan.', 'misconception': None},
                {'titleId': 'Kesehatan dan epidemiologi spasial', 'explanationId': 'SIG memetakan distribusi kasus, akses ke fasilitas kesehatan, dan kerentanan populasi. Peta menjadi alat penargetan program kesehatan publik.', 'misconception': None},
                {'titleId': 'Manajemen bencana', 'explanationId': 'SIG menyusun peta risiko, mendukung tanggap darurat, dan memantau pemulihan pasca bencana. Peta risiko resmi Indonesia disusun pada kerangka kawasan rawan bencana.', 'misconception': None},
                {'titleId': 'Kehutanan dan perikanan-kelautan', 'explanationId': 'SIG memantau tutupan hutan, perubahan kawasan, dan potensi perikanan laut. Data lintas lembaga diintegrasikan untuk kebijakan sumber daya alam.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Siklus Hidup Proyek SIG',
            'introId': 'Cara proyek SIG dikelola dari masalah hingga pemeliharaan.',
            'subtopics': [
                {'titleId': 'Definisi masalah dan kebutuhan pengguna', 'explanationId': 'Proyek SIG dimulai dari definisi masalah dan pendengaran kebutuhan pengguna, bukan dari teknologi. Kesalahan umum adalah membangun sistem tanpa memahami proses organisasi.', 'misconception': None},
                {'titleId': 'Akuisisi dan evaluasi data', 'explanationId': 'Data diperoleh dari survei, citra, lembaga resmi, atau layanan daring lalu dievaluasi mutu, lisensi, dan kesesuaiannya. Keputusan data sering menentukan biaya proyek terbesar.', 'misconception': None},
                {'titleId': 'Desain analisis', 'explanationId': 'Desain analisis menetapkan metode, urutan operasi, dan kriteria penilaian hasil. Desain yang terdokumentasi menjadikan analisis dapat direproduksi.', 'misconception': None},
                {'titleId': 'Pengiriman produk', 'explanationId': 'Produk diserahkan sebagai peta, laporan, dasbor, atau layanan sesuai kesepakatan pengguna. Pelatihan pengguna sering bagian dari pengiriman yang baik.', 'misconception': None},
                {'titleId': 'Pemeliharaan, pemutakhiran, dan pembiayaan', 'explanationId': 'Sistem SIG hidup bila data diperbarui, mutu dijaga, dan biaya operasional direncanakan. Banyak proyek gagal berlanjut karena pembiayaan pemeliharaan tidak dipikirkan sejak awal.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Konsep Infrastruktur Data Spasial',
            'introId': 'Kerangka pembagian data antar lembaga: komponen SDI, metadata, IGN, JIGN, dan UU No. 4 Tahun 2011.',
            'subtopics': [
                {'titleId': 'Komponen SDI: data, metadata, clearinghouse', 'explanationId': 'SDI menyusun data yang saling melengkapi, metadata yang menjelaskan, dan simpul distribusi (clearinghouse) yang melayani akses. Tiga komponen ini menjadikan data dibagi tanpa duplikasi.', 'misconception': None},
                {'titleId': 'Standar metadata dan katalog', 'explanationId': 'Standar metadata menetapkan kolom wajib seperti sumber, tanggal, dan mutu, sedangkan katalog memudahkan pencarian. Tanpa metadata, data yang tersedia sulit dinilai dan dipakai ulang.', 'misconception': None},
                {'titleId': 'IGN (Informasi Geospasial Nasional)', 'explanationId': 'IGN adalah keseluruhan data dan layanan geospasial nasional Indonesia yang penyelenggaraannya diatur UU No. 4 Tahun 2011. BIG menjadi penyelenggara data dasar serta standar di dalam kerangka ini.', 'misconception': None},
                {'titleId': 'Jejaring JIGN dan simpul geoportal', 'explanationId': 'JIGN menghubungkan lembaga pusat dan daerah sebagai simpulan penyedia data melalui geoportal. Jejaring ini menekan duplikasi dan mempercepat akses data bagi pengguna.', 'misconception': None},
                {'titleId': 'Kerangka kelembagaan UU No. 4 Tahun 2011', 'explanationId': 'UU No. 4 Tahun 2011 membagi peran pusat dan daerah, mengatur data dasar dan tematik, serta menuntut jaminan mutu dan keterlacakan. Kerangka ini menjadi dasar kerja hukum seluruh praktisi geospasial Indonesia.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Karier dan Ekosistem Indonesia',
            'introId': 'Peran, jalur karier, sertifikasi, praktik Ina Geoportal, dan unit SIG pemerintah daerah.',
            'subtopics': [
                {'titleId': 'Peran: analis, teknisi, pengembang, manajer', 'explanationId': 'Ekosistem SIG membutuhkan analis data, teknisi pemetaan, pengembang sistem, dan manajer proyek. Memahami peran membantu mahasiswa menempatkan minat dan keterampilannya.', 'misconception': None},
                {'titleId': 'Jalur karier di pemerintahan dan industri', 'explanationId': 'Karier SIG tersedia di pemerintahan, konsultan, telekomunikasi, energi, dan startup data. Jalur berkembang dari teknisi menuju analis hingga arsitek sistem.', 'misconception': None},
                {'titleId': 'Opsi sertifikasi profesional', 'explanationId': 'Sertifikasi tersedia dari lembaga profesional, vendor perangkat lunak, dan program pengakuan kompetensi nasional. Sertifikasi melengkapi portofolio karya yang lebih berbicara.', 'misconception': None},
                {'titleId': 'Praktik penggunaan Ina Geoportal', 'explanationId': 'Praktik mencari, menilai, dan mengakses data melalui Ina Geoportal melatih navigasi ekosistem IGN. Keterampilan ini menjadi kebutuhan harian pekerja geospasial Indonesia.', 'misconception': None},
                {'titleId': 'Unit SIG pemerintah daerah', 'explanationId': 'Unit SIG di pemerintah daerah mengelola data ruang untuk perencanaan, kebencanaan, dan layanan publik. Pemahaman kerjanya membantu lulusan masuk pasar kerja utama SIG Indonesia.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Proyek QGIS pertama', 'task': 'Bangun proyek QGIS lengkap dari data publik: tambahkan lapisan, simbolkan, kueri atribut, dan susun satu layout peta yang dihasilkan sebagai PDF.'},
        {'title': 'Digitasi fitur sederhana dari citra', 'task': 'Digitasi fitur jalan dan bangunan dari citra dasar pada area kampus, isi atribut dasar, dan tulis catatan sumber data.'},
        {'title': 'Menjelajahi Ina Geoportal', 'task': 'Cari dua dataset tematik di Ina Geoportal, nilai kelengkapan metadata dan lisensinya, lalu muat layanannya ke QGIS dan laporkan temuan.'},
        {'title': 'Wawancara unit SIG instansi', 'task': 'Wawancarai unit SIG di kantor perencanaan setempat mengenai alur data, tantangan mutu, dan perangkat yang dipakai, lalu tulis ringkasan pembelajaran.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan lima komponen SIG dan beri contoh kegagalan proyek yang berakar pada komponen non-teknis.', 'type': 'esai'},
        {'q': 'Apa perbedaan SIG, CAD, dan penginderaan jauh dalam fokus kerjanya?', 'type': 'konsep'},
        {'q': 'Uraikan siklus hidup proyek SIG dan posisi pemeliharaan di dalamnya.', 'type': 'esai'},
        {'q': 'Apa komponen SDI dan bagaimana kerangka IGN serta JIGN mewujudkannya di Indonesia?', 'type': 'konsep'},
        {'q': 'Rancang garis besar proyek SIG kecil untuk satu masalah nyata di kampus Anda, dari masalah hingga keluaran.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Menganggap SIG sama dengan perangkat lunaknya dan mengabaikan data, manusia, dan prosedur.',
        'Memulai proyek dari teknologi sebelum mendefinisikan masalah dan kebutuhan pengguna.',
        'Menggabungkan lapisan tanpa memverifikasi georeferensi dan sistem koordinatnya.',
        'Mengabaikan metadata dan lisensi data yang diunduh dari portal resmi.',
        'Membangun sistem tanpa rencana pemeliharaan sehingga data cepat usang.',
    ],
    conceptualSummary=(
        'SIG adalah sistem terpadu perangkat keras, lunak, data, manusia, dan prosedur untuk mengelola serta menganalisis data bertanda lokasi. '
        'Sejarahnya dari CGIS hingga era web menunjukkan evolusi dari inventaris lahan menuju infrastruktur data yang dibagi antar lembaga. '
        'Nilai SIG muncul pada fungsi analisis yang menyatukan lapisan data untuk menjawab pertanyaan kebijakan lintas sektor. '
        'Di Indonesia, kerangka IGN, JIGN, dan UU No. 4 Tahun 2011 menyediakan aturan main bagi seluruh praktisi. '
        'Pengertian siklus hidup proyek dan peta karier menuntun mahasiswa menuju kontribusi profesional di ekosistem geospasial nasional.'
    ),
    competenciesId=[
        'Mengoperasikan SIG desktop untuk proyek dasar',
        'Menjelaskan komponen dan sejarah SIG secara akurat',
        'Mengidentifikasi solusi SIG untuk persoalan sektor',
        'Menavigasi ekosistem geospasial Indonesia',
        'Merencanakan proyek SIG kecil dari akhir ke akhir',
    ],
    finalCompetency='Mahasiswa mampu merencanakan dan menjalankan proyek SIG dasar secara utuh dalam kerangka ekosistem geospasial Indonesia.',
)
