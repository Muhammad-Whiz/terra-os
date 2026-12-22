# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-07',
    nameId='Interpretasi Peta dan Citra',
    descriptionId=(
        'Peta dan citra merekam bukti geografis, sedangkan interpretasi mengubah bukti itu menjadi pemahaman. '
        'Mahasiswa menajamkan pembacaan terrain dan geomorfologi dari peta kontur dengan mengenali bentuk vulkanik, karst, fluvial, dan pesisir. '
        'Interpretasi foto udara dilanjutkan dengan stereoskopi, pengukuran paralaks, pergeseran relief, dan skala fotografik, disusul interpretasi citra satelit melalui tujuh elemen visual beserta komposit warna palsu. '
        'Mahasiswa membangun kunci interpretasi, memetakan penggunaan lahan dan tutupan lahan, serta mengintegrasikan bukti peta dan citra dengan pernyataan ketepatan yang jujur. '
        'Praktikum lanskap Indonesia menyoroti sawah terasering, perkebunan, karst Gunung Sewu, lereng vulkanik, dan mangrove.'
    ),
    deepIntroduction=(
        'Setiap peta dan citra adalah rekaman bukti: garis kontur merekam bentuk Bumi, piksel merekam pantulan cahaya permukaan, dan pola merekam aktivitas manusia serta alam. '
        'Interpretasi adalah disiplin membaca bukti itu secara sistematis, dari elemen visual sederhana seperti nada dan tekstur hingga penalaran geomorfologi tentang proses yang membentuk lanskap. '
        'Kemampuan ini menjadikan pekerja geospasial dapat membaca lanskap tanpa mengunjunginya lebih dahulu, dan sebaliknya mengetahui apa yang harus dicari ketika tiba di lapangan.\n\n'
        'Indonesia menawarkan galeri lanskap yang kaya untuk latihan: terasering sawah di Jawa dan Bali, kawasan karst Gunung Sewu yang diakui sebagai UNESCO Global Geopark, kerucut dan kipas lahar gunung api, serta pesisir mangrove yang berubah cepat. '
        'Mahasiswa akan mengukur tinggi melalui paralaks pada pasangan foto udara, mengenali signature sawah dan kebun pada citra Sentinel-2, membangun kunci interpretasi tutupan lahan, dan memverifikasi hasilnya di lapangan. '
        'Penutup mata kuliah menekankan pelaporan interpretasi dengan pernyataan ketepatan dan kepercayaan, karena hasil interpretasi hanya bernilai bila batas keandalannya diketahui.'
    ),
    objectivesId=[
        'Membaca terrain dan bentuk lanskap dari kontur secara sistematis',
        'Mengukur tinggi secara fotogrammetris melalui pengukuran paralaks',
        'Menerapkan tujuh elemen interpretasi pada citra satelit dan udara',
        'Membangun dan menggunakan kunci interpretasi tutupan lahan',
        'Memvalidasi hasil interpretasi dengan bukti lapangan',
        'Menyusun laporan interpretasi dengan pernyataan ketepatan',
    ],
    prerequisitesId=['Pemetaan Topografi', 'Pengantar Penginderaan Jauh'],
    conceptsId=[
        {'term': 'Stereoskopi', 'en': 'stereoscopy', 'def': 'Pembentukan pandangan tiga dimensi dari pasangan foto yang mengambil objek dari dua posisi berbeda, umumnya dengan stereoskop.'},
        {'term': 'Paralaks', 'en': 'parallax', 'def': 'Selisih posisi citra suatu titik antara dua foto sejajar yang menjadi dasar pengukuran tinggi objek secara fotogrametris.'},
        {'term': 'Pergeseran relief', 'en': 'relief displacement', 'def': 'Geseran posisi objek tinggi menjauh dari titik nadir pada foto udara akibat ketinggiannya, yang menyebabkan puncak tampak bergeser.'},
        {'term': 'Kunci interpretasi', 'en': 'interpretation key', 'def': 'Panduan tersusun berisi ciri setiap kelas tutupan lahan atau bentuk untuk menuntun identifikasi secara konsisten.'},
        {'term': 'Nada dan tekstur', 'en': 'tone and texture', 'def': 'Nada adalah kecerahan atau warna fitur pada citra, sedangkan tekstur adalah kesan kasar atau halus pola piksel yang menyusunnya.'},
        {'term': 'Asosiasi', 'en': 'association', 'def': 'Hubungan fitur dengan tetangganya di lanskap yang membantu identifikasi, misalnya menara telekomunikasi yang dekat jalan akses.'},
        {'term': 'Penggunaan dan tutupan lahan (LULC)', 'en': 'land use/land cover (LULC)', 'def': 'Klasifikasi permukaan Bumi menurut penutup fisiknya (tutupan) dan aktivitas manusia yang memanfaatkannya (penggunaan).'},
        {'term': 'Komposit warna palsu', 'en': 'false-color composite', 'def': 'Penampilan citra dengan penempatan pita non-visual seperti inframerah ke kanal warna sehingga pola vegetasi dan air lebih mudah dikenali.'},
    ],
    theoriesId=[
        'Teori pengukuran tinggi paralaks fotogrametris',
        'Model tujuh elemen interpretasi visual',
        'Pengenalan pola berbasis gestalt',
        'Kerangka evaluasi lahan FAO',
    ],
    applicationsId=[
        'Pemetaan penggunaan lahan untuk perencanaan kabupaten',
        'Skiring kerusakan pasca bencana',
        'Pemantauan perkebunan dan hutan',
        'Pemantauan perubahan mangrove',
        'Panduan pengelolaan air tanah kawasan karst',
    ],
    indonesiaExamples=[
        {'title': 'Terasering sawah Jawa dan Bali pada citra', 'location': 'Kawasan pegunungan Jawa tengah-selatan dan Bali', 'detail': 'Terasering sawah menampilkan pola kontur mengikuti lereng dan tekstur halus berpita pada citra, sangat khas dan mudah dibedakan dari kebun. Signature ini menjadi contoh utama latihan interpretasi tutupan lahan di kelas.'},
        {'title': 'Karst Gunung Sewu pada citra dan peta', 'location': 'Yogyakarta, Gunungkidul, Pacitan, dan Wonogiri', 'detail': 'Gunung Sewu, yang diakui UNESCO Global Geopark, menampilkan doline padat dan pola drainase bawah tanah yang khas pada citra serta peta kontur. Kawasan ini menjadi laboratorium lapangan interpretasi geomorfologi karst dan pengelolaan air tanahnya.'},
        {'title': 'Deteksi perubahan mangrove pesisir', 'location': 'Pesisir pantai utara Jawa dan pesisir timur Sumatra', 'detail': 'Citra dua tanggal menampakkan pergeseran batas mangrove akibat konversi tambak maupun program pemulihan. Latihan deteksi perubahan menggunakan komposit warna palsu untuk membedakan mangrove sehat dari area terganggu.'},
        {'title': 'Skiring kerusakan pasca bencana', 'location': 'Area gempa dan tsunami di wilayah Indonesia', 'detail': 'Interpretasi citra sebelum dan sesudah bencana digunakan untuk skiring cepat area rusak sebelum tim lapangan tiba. Kasus ini mencontohkan peran interpretasi dalam tanggap darurat dengan batasan ketepatan yang harus dinyatakan.'},
    ],
    internationalExample='Program National Land Cover Database (NLCD) di Amerika Serikat membangun kelas tutupan lahan nasional melalui interpretasi citra beserta klasifikasi terkomputasi dan penilaian ketepatan yang dipublikasikan, menjadi contoh internasional alur interpretasi ke kelas LULC yang terdokumentasi.',
    topicsContent=[
        {
            'titleId': 'Analisis Peta dan Interpretasi Terrain',
            'introId': 'Membaca peta kontur sebagai rekaman bukti bentuk: pengukuran, pola lembah, dan isyarat stabilitas lereng.',
            'subtopics': [
                {'titleId': 'Pembacaan pengukuran, perbandingan, dan tindanan', 'explanationId': 'Analisis peta dimulai dari pengukuran jarak, luas, dan sudut, dilanjutkan perbandingan antar fitur, serta tindanan (overlay) beberapa lembar. Tiga cara baca ini menghasilkan pengamatan yang dapat dibuktikan, bukan impresi.', 'misconception': None},
                {'titleId': 'Kontur berbentuk V dan bentuk lembah', 'explanationId': 'Kontur berbentuk V menunjuk ke hulu pada lembah dan menjauhi puncak pada punggungan, sehingga arah ujung V adalah petunjuk kunci. Pola ini membantu membedakan lembah dan punggungan pada peta yang rapat.', 'misconception': None},
                {'titleId': 'Punggungan, jarum punggung, dan pelana', 'explanationId': 'Punggungan utama, jarum punggung (spur), dan pelana (saddle) merupakan elemen bentuk yang berulang di lanskap. Mengenali ketiganya mempercepat pembacaan struktur relief secara keseluruhan.', 'misconception': None},
                {'titleId': 'Isyarat kestabilan lereng pada peta', 'explanationId': 'Peta memberi isyarat ketidakstabilan seperti kontur yang tidak rata, tandu tepi jalan, dan pola air yang berubah arah. Isyarat ini merupakan awal investigasi lapangan, bukan kesimpulan akhir.', 'misconception': None},
                {'titleId': 'Pengenalan pola drainase', 'explanationId': 'Pola drainase seperti dentritik, keparalel, dan radiasi mencerminkan material serta struktur bawah permukaan. Pola ini menjadi alat diagnosa geomorfologi klasik langsung dari peta.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Interpretasi Geomorfologis',
            'introId': 'Bentuk khas proses vulkanik, karst, fluvial, pesisir, dan kendali struktur pada peta dan citra.',
            'subtopics': [
                {'titleId': 'Kerucut vulkanik dan fitur lerengnya', 'explanationId': 'Kerucut vulkanik tampil sebagai kontur konsentris dengan alur lereng dan kaki berupa kipas lahar. Mengenali bentuk ini sangat penting di Indonesia yang memiliki banyak gunung api aktif.', 'misconception': None},
                {'titleId': 'Bentuk karst dan depresi tertutup', 'explanationId': 'Karst ditandai depresi tertutup (doline), sungai yang hilirnya di bawah tanah, dan batas lembah tak beraturan. Pola ini dominan di kawasan Gunung Sewu dan kawasan batuan kapur lain di Indonesia.', 'misconception': None},
                {'titleId': 'Teras fluvial dan meander', 'explanationId': 'Teras sungai dan meander menandai sejarah erosi serta deposisi sungai. Bentuk ini menginformasikan kawasan rawan banjir dan potensi air tanah dangkal.', 'misconception': None},
                {'titleId': 'Bentuk pesisir: bar dan jaringan mangrove', 'explanationId': 'Pantai menampilkan bar, teluk, dan jaringan mangrove yang terbaca dari tekstur kontur serta pola kanal. Bentuk pesisir dinamis sehingga tanggal peta sangat menentukan penafsiran.', 'misconception': None},
                {'titleId': 'Kendali struktur atas bentuk lanskap', 'explanationId': 'Alur sungai dan garis punggung sering mengikuti struktur seperti patahan dan sengkalan batuan. Pengenalan kendali struktur menjelaskan pola yang tidak beraturan pada peta dan citra.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Interpretasi Foto Udara',
            'introId': 'Prinsip foto udara: variasi skala, pandangan stereo, pengukuran tinggi, dan koreksi geometri.',
            'subtopics': [
                {'titleId': 'Foto vertikal dan variasi skala', 'explanationId': 'Foto vertikal diambil tegak lurus ke bawah namun tetap mengalami variasi skala karena ketinggian permukaan yang berbeda. Skala foto dihitung dari ketinggian terbang dan jarak fokus dengan selisih relatif.', 'misconception': None},
                {'titleId': 'Stereoskopi dan pandangan tiga dimensi', 'explanationId': 'Stereoskopi memadukan pasangan foto berlebih untuk menampilkan relief tiga dimensi melalui stereoskop. Alat klasik ini tetap menjadi cara terbaik melatih persepsi relief pada foto.', 'misconception': None},
                {'titleId': 'Pengukuran tinggi melalui paralaks', 'explanationId': 'Selisih paralaks antara dua foto menghasilkan pengukuran tinggi objek melalui rumus paralaks sederhana. Latihan pengukuran paralaks adalah inti fotogrametri tingkat pengantar.', 'misconception': None},
                {'titleId': 'Pergeseran relief', 'explanationId': 'Pergeseran relief membuat titik tinggi menjauh dari pusat foto sehingga posisi tepat tidak dapat diambil langsung dari foto. Kesadaran atas gejala ini mencegah salah penempatan fitur saat digitasi.', 'misconception': None},
                {'titleId': 'Mozaik foto dan ortofoto', 'explanationId': 'Mozaik foto menyambung liputan beberapa foto menjadi satu, sedangkan ortofoto mengoreksi pergeseran relief sehingga dapat dipakai sebagai peta. Ortofoto menjadi standar data dasar modern.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Elemen Interpretasi Citra Satelit',
            'introId': 'Tujuh elemen visual interpretasi, komposit warna palsu, dan pengaruh resolusi terhadap pembacaan.',
            'subtopics': [
                {'titleId': 'Nada, tekstur, pola, dan bentuk', 'explanationId': 'Elemen baca citra meliputi nada (terang gelap), tekstur (kasar halus), pola (susunan fitur), dan bentuk (siluet fitur). Empat elemen pertama ini paling sering dipakai dalam interpretasi sehari-hari.', 'misconception': None},
                {'titleId': 'Ukuran, bayangan, letak, dan asosiasi', 'explanationId': 'Ukuran relatif, bayangan, letak (site), dan asosiasi dengan tetangga melengkapi identifikasi fitur. Contoh asosiasi adalah menara jaringan yang biasanya dekat jalan akses dan bangunan kecil.', 'misconception': None},
                {'titleId': 'Komposit warna palsu', 'explanationId': 'Komposit warna palsu menempatkan pita inframerah ke kanal warna sehingga vegetasi tampak merah menyala. Teknik ini memperlihatkan kesehatan vegetasi dan perbedaan tutupan yang tak terlihat mata langsung.', 'misconception': None},
                {'titleId': 'Efek resolusi spasial dan spektral', 'explanationId': 'Resolusi spasial menentukan fitur terkecil yang terbaca, sedangkan resolusi spektral menentukan perbedaan material yang dapat dibedakan. Memilih citra menimbang keduanya menurut tujuan interpretasi.', 'misconception': None},
                {'titleId': 'Penyempurnaan untuk interpretasi visual', 'explanationId': 'Penajaman kontras, pencocokan histogram, dan peregangan pita membantu mata mengenali detail sebelum interpretasi. Penyempurnaan ini tidak mengubah data, hanya memperjelas tampilan.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Interpretasi Penggunaan dan Tutupan Lahan',
            'introId': 'Dari kunci interpretasi hingga signature lahan khas: sawah, perkebunan, dan morfologi perkotaan.',
            'subtopics': [
                {'titleId': 'Membangun kunci interpretasi', 'explanationId': 'Kunci interpretasi menyusun ciri setiap kelas tutupan lahan menjadi urutan pemeriksaan yang dapat diikuti. Kunci yang baik menurunkan perbedaan hasil antar penafsir.', 'misconception': None},
                {'titleId': 'Signature pengenalan sawah', 'explanationId': 'Sawah dikenali dari pola terasering, permukaan air mengkilap saat tanam, dan tekstur halus pada citra. Tanda ini kuat di Jawa dan Bali sepanjang musim tanam.', 'misconception': None},
                {'titleId': 'Tekstur perkebunan versus hutan alami', 'explanationId': 'Perkebunan menampilkan baris teratur dan ukuran kanopi seragam, sedangkan hutan alami teksturnya kasar dan tidak beraturan. Perbedaan ini mendasari pemetaan tutupan hutan dan kawasan perkebunan.', 'misconception': None},
                {'titleId': 'Pola morfologi perkotaan', 'explanationId': 'Morfologi kota tampil dari pola jalan, kepadatan atap, dan tanda industri seperti penyimpanan besar. Bacaan pola ini mendukung klasifikasi penggunaan lahan perkotaan.', 'misconception': None},
                {'titleId': 'Skema klasifikasi LULC', 'explanationId': 'Skema klasifikasi tutupan lahan menetapkan kelas dan definisi agar data antar lembaga dapat dicocokkan. Memahami definisi kelas menentukan akurasi hasil interpretasi.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Kunci Interpretasi dan Integrasi Bukti',
            'introId': 'Menyusun kunci dikotomus, menggabungkan bukti lintas sumber, dan melaporkan hasil dengan jujur.',
            'subtopics': [
                {'titleId': 'Konstruksi kunci dikotomus', 'explanationId': 'Kunci dikotomus memecah pilihan dua arah hingga sampai pada kelas, meniru kunci taksonomi biologi. Struktur ini membuat interpretasi dapat diaudit dan diajarkan.', 'misconception': None},
                {'titleId': 'Menggabungkan bukti peta dan citra', 'explanationId': 'Bukti peta dan citra dipadukan: kontur memberi tinggi, citra memberi tutupan, dan data administratif memberi batas. Integrasi ini menghasilkan penafsiran yang lebih kokoh.', 'misconception': None},
                {'titleId': 'Validasi silang sumber', 'explanationId': 'Ketepatan penafsiran dicek silang dengan sumber independen seperti ortofoto tahun berbeda atau kunjungan lapangan. Validasi silang menurunkan bias yang berasal dari satu sumber saja.', 'misconception': None},
                {'titleId': 'Pernyataan ketepatan dan kepercayaan', 'explanationId': 'Hasil interpretasi dilaporkan bersama pernyataan ketepatan dan tingkat kepercayaan per kelas. Keterbukaan ini wajib agar pengguna mengetahui batas keandalan data.', 'misconception': None},
                {'titleId': 'Melaporkan hasil interpretasi', 'explanationId': 'Laporan interpretasi memuat metode, sumber, tanggal citra, kunci yang dipakai, dan peta hasil. Format ini menjadikan hasil dapat direproduksi oleh pihak lain.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Praktikum Lanskap Indonesia',
            'introId': 'Latihan pada lanskap nyata Indonesia: sawah terasering, perkebunan, karst, vulkanik, dan mangrove.',
            'subtopics': [
                {'titleId': 'Terasering sawah Jawa dan Bali', 'explanationId': 'Teras sawah di Jawa dan Bali menampilkan kontur mengikuti lereng dan tekstur halus berpita pada citra. Praktikum membaca pola ini pada citra dan peta kontur secara bersamaan.', 'misconception': None},
                {'titleId': 'Perkebunan kelapa sawit dan teh', 'explanationId': 'Kebun kelapa sawit tampil sebagai pola baris lebar dengan kanopi besar, sedangkan kebun teh menyusun tekstur halus bergerombol di lereng tinggi. Keduanya menjadi kelas utama lahan perkebunan pada pemetaan nasional.', 'misconception': None},
                {'titleId': 'Karst Gunung Sewu', 'explanationId': 'Karst Gunung Sewu menampilkan doline padat dan sungai bawah tanah yang khas pada citra serta peta. Kawasan ini menjadi laboratorium lapangan geomorfologi karst di Indonesia.', 'misconception': None},
                {'titleId': 'Lereng vulkanik dan kipas lahar', 'explanationId': 'Lereng gunung api menampilkan alur, kipas lahar, dan permukiman yang mengikuti garis risiko. Praktikum membaca hubungan bentuk dengan pola permukiman dan lahan.', 'misconception': None},
                {'titleId': 'Pesisir mangrove dan deteksi perubahan', 'explanationId': 'Pantai mangrove berubah cepat akibat konversi dan pemulihan, dan citra dua tanggal menampakkan pergeseran batasnya. Latihan deteksi perubahan menautkan interpretasi dengan kebijakan pesisir.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Pengukuran tinggi paralaks dengan stereoskop', 'task': 'Gunakan pasangan foto udara dan stereoskop untuk mengukur tinggi beberapa objek melalui selisih paralaks, lalu bandingkan dengan tinggi acuan lapangan.'},
        {'title': 'Kunci interpretasi LULC dari subset Sentinel-2', 'task': 'Bangun kunci interpretasi untuk enam kelas tutupan lahan dari subset citra Sentinel-2, uji kunci tersebut pada area baru, dan laporkan ketepatannya.'},
        {'title': 'Kuis interpretasi terrain dari kontur', 'task': 'Identifikasi bentuk lembah, punggungan, pelana, dan isyarat lereng pada sepuluh potongan peta kontur, lalu tulis penalaran geomorfologis tiap jawaban.'},
        {'title': 'Deteksi perubahan dua tanggal', 'task': 'Lakukan deteksi perubahan tutupan lahan antara dua tanggal citra, tautkan hasilnya dengan bukti lapangan atau berita lokal, dan tulis pernyataan kepercayaan.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan cara mengukur tinggi objek dari pasangan foto udara melalui pengukuran paralaks.', 'type': 'konsep'},
        {'q': 'Sebutkan tujuh elemen interpretasi visual citra dan berikan satu contoh penggunaan masing-masing.', 'type': 'konsep'},
        {'q': 'Sebuah titik memiliki selisih paralaks yang meningkat dibanding titik acuan. Apa makna selisih tersebut terhadap tinggi objek?', 'type': 'konsep'},
        {'q': 'Uraikan langkah membangun kunci interpretasi dikotomus untuk kelas tutupan lahan dan cara memvalidasinya.', 'type': 'esai'},
        {'q': 'Mengapa pernyataan ketepatan dan kepercayaan wajib dalam laporan interpretasi? Berikan contoh pernyataan yang baik.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Menafsirkan bentuk lembah dan punggungan terbalik karena tidak membaca arah ujung kontur V.',
        'Mengambil posisi fitur langsung dari foto udara tanpa koreksi pergeseran relief.',
        'Mengandalkan satu elemen visual seperti warna saja tanpa menimbang asosiasi dan pola.',
        'Memetakan kelas tutupan tanpa memahami definisi skema klasifikasi yang dipakai.',
        'Melaporkan hasil interpretasi tanpa pernyataan ketepatan dan validasi silang.',
    ],
    conceptualSummary=(
        'Interpretasi adalah jembatan antara rekaman bukti pada peta dan citra dengan pemahaman geografis yang bisa dipertanggungjawabkan. '
        'Peta kontur memberi bentuk dan tinggi, foto udara memberi pengukuran fotogrametris melalui paralaks, dan citra satelit memberi tutupan melalui tujuh elemen visual. '
        'Kunci interpretasi dan integrasi bukti lintas sumber menjadikan penafsiran konsisten serta dapat diaudit. '
        'Lanskap Indonesia, dari terasering Jawa dan Bali hingga karst Gunung Sewu dan mangrove pesisir, menyediakan bahan latihan nyata yang beragam. '
        'Disiplin pelaporan dengan pernyataan ketepatan menutup siklus interpretasi sebagai kerja ilmiah yang jujur.'
    ),
    competenciesId=[
        'Membaca terrain dan bentuk lanskap dari kontur',
        'Mengukur tinggi secara fotogrammetris',
        'Menerapkan elemen interpretasi pada citra',
        'Membangun dan menggunakan kunci interpretasi',
        'Memvalidasi interpretasi dengan bukti lapangan',
    ],
    finalCompetency='Mahasiswa mampu menghasilkan interpretasi peta dan citra yang sistematis, tervalidasi lapangan, dan dilaporkan dengan batas ketepatan yang jujur.',
)
