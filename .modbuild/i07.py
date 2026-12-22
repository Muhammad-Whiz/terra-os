# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Geografi Infrastruktur menganalisis infrastruktur sebagai jaringan yang menyusun aksesibilitas, pembangunan, "
    "dan kerentanan. Mahasiswa memetakan dan mengukur sistem transportasi, energi, air, dan telekomunikasi "
    "menggunakan indeks konektivitas, analisis aksesibilitas, potensial gravitasi, dan isokron. Materi mengkaji "
    "keterkaitan infrastruktur dan pembangunan, lalu berhadapan dengan tantangan kepulauan Indonesia: jalan tol "
    "Trans-Sumatera, jaringan tol Jawa, program tol laut, gerbang utama seperti pelabuhan Patimban dan bandara "
    "Kualanamu, serta pembangunan infrastruktur ibu kota baru IKN Nusantara. Perencanaan dan penilaian proyek, "
    "skema kemitraan pemerintah dengan badan usaha KPBU, ketahanan jaringan layanan kritis terhadap bencana, "
    "dan penyediaan infrastruktur pedesaan serta last mile melengkapi alur analisis dari ilmu jaringan menuju kebijakan."
)
d['deepIntroduction'] = (
    "Infrastruktur jarang disorot ketika bekerja, tetapi langsung terasa ketika hilang: listrik padam, jalan "
    "putus, jaringan seluler mati, atau pelabuhan macet. Dari kacamata geografi, infrastruktur adalah jaringan "
    "simpul dan rambatan yang menentukan siapa dekat dengan apa, berapa biaya menjangkau pasar, dan seberapa "
    "tangguh sebuah wilayah menghadapi gangguan. Bahasa jaringan ini mengubah pertanyaan kualitatif tentang "
    "keterpencilan menjadi pengukuran yang presisi: indeks konektivitas, matriks jarak terpendek, potensial "
    "gravitasi, dan peta isokron yang menunjukkan wilayah yang dapat dijangkau dalam rentang waktu tertentu.\n\n"
    "Tidak ada tempat yang menguji geografi infrastruktur seperti Indonesia: ribuan pulau, punggung pegunungan "
    "di Jawa, dan kawasan timur yang terpencar. Program-program besar nasional, dari jalan tol Trans-Sumatera "
    "dan jaringan tol Jawa, tol laut yang menghubungkan pelabuhan, gerbang utama Patimban dan Kualanamu, hingga "
    "penyusunan infrastruktur IKN Nusantara, semuanya dapat dibaca sebagai keputusan tentang jaringan. Modul ini "
    "melatih mahasiswa mengukur jaringan, menimbang proyek dengan analisis biaya-manfaat dan skema KPBU, "
    "menilai ketahanan jaringan layanan kritis menghadapi bencana, serta merancang strategi penyediaan pedesaan "
    "dan last mile yang sering terlupakan dalam perencanaan."
)
d['objectivesId'] = [
    "Memetakan jaringan infrastruktur transportasi, energi, air, dan telekomunikasi",
    "Menghitung indeks konektivitas dan aksesibilitas wilayah",
    "Menganalisis celah infrastruktur kepulauan dan program unggulan nasional",
    "Menilai proyek infrastruktur dengan kerangka analisis biaya-manfaat dan KPBU",
    "Menilai ketahanan infrastruktur terhadap bencana",
    "Merancang strategi penyediaan infrastruktur pedesaan dan last mile"
]
d['prerequisitesId'] = ["Geografi Ekonomi", "Metode Kuantitatif", "Dasar-Dasar GIS"]
d['conceptsId'] = [
    {"term": "Aksesibilitas", "en": "Accessibility", "def": "Kemudahan suatu lokasi dijangkau dari lokasi lain, yang diukur dengan jarak, waktu tempuh, atau biaya, menjadi ukuran inti geografi infrastruktur."},
    {"term": "Indeks konektivitas", "en": "Connectivity index", "def": "Ukuran hubungan simpul dan rambatan dalam jaringan, antara lain indeks alfa, beta, dan gamma yang menunjukkan seberapa terhubung suatu jaringan."},
    {"term": "Isokron", "en": "Isochrone", "def": "Garis atau wilayah yang menghubungkan titik-titik yang dapat dijangkau dalam waktu tempuh yang sama dari sebuah simpul, digunakan untuk memetakan jangkauan layanan."},
    {"term": "Potensial gravitasi", "en": "Gravity potential", "def": "Ukuran daya tarik kumulatif suatu lokasi berdasarkan jumlah bobot di seluruh lokasi lain dibagi jarak, mencerminkan keterhubungan ke pasar dan layanan."},
    {"term": "Tol laut", "en": "Sea toll (tol laut)", "def": "Program pelayaran terjadwal antar pelabuhan untuk menurunkan biaya logistik kepulauan, menghadirkan jaringan angkut laut yang teratur bagi wilayah timur Indonesia."},
    {"term": "KPBU", "en": "KPBU public-private partnership", "def": "Kemitraan pemerintah dengan badan usaha untuk membiayai dan mengoperasikan proyek infrastruktur, disertai pembagian risiko dan dukungan viabilitas pemerintah."},
    {"term": "Infrastruktur layanan kritis", "en": "Lifeline infrastructure", "def": "Jaringan infrastruktur vital seperti air, listrik, rumah sakit, dan jalur evakuasi yang harus tetap bekerja saat bencana untuk menyelamatkan nyawa."},
    {"term": "Celah infrastruktur", "en": "Infrastructure gap", "def": "Selisih antara kebutuhan layanan infrastruktur dengan pasokan yang tersedia, baik kuantitas maupun kualitas, yang menjadi dasar perencanaan investasi."},
    {"term": "Resiliensi", "en": "Resilience", "def": "Kemampuan jaringan infrastruktur menyerap gangguan, tetap berfungsi pada kapasitas minimal, dan pulih cepat setelah kejadian bencana."}
]
d['theoriesId'] = [
    "Model gravitasi interaksi",
    "Teori tempat pusat Christaller",
    "Analisis jaringan (Haggett)",
    "Biaya transportasi dalam ekonomi geografi baru",
    "Hipotesis pertumbuhan berbasis infrastruktur"
]
d['applicationsId'] = [
    "Pemeringkatan akses kecamatan terhadap data infrastruktur BPS",
    "Analisis hierarki pelabuhan dengan data pelayaran",
    "Menilai program jalan pedesaan",
    "Pemetaan resiliensi jaringan layanan kritis"
]
d['indonesiaExamples'] = [
    {"title": "Jalan tol Trans-Sumatera", "location": "Poros utara-selatan dan timur-barat Sumatera", "detail": "Jalan tol Trans-Sumatera dirancang sebagai tulang punggung memanjang yang menghubungkan kota-kota utama Sumatera dari Lampung hingga Aceh. Dari kacamata jaringan, proyek ini menambah rambatan berkecepatan tinggi pada jaringan pulau yang selama ini didominasi jalan nasional bergerombol di pesisir timur."},
    {"title": "Program tol laut dan hierarki pelabuhan", "location": "Rute pelayaran nasional, terutama kawasan timur Indonesia", "detail": "Tol laut menghubungkan pelabuhan besar dengan pelabuhan timur seperti Sorong dan Kupang melalui jadwal pelayaran tetap. Program ini mengubah hierarki pelabuhan: simpul yang diberi layanan langsung memperoleh penurunan biaya logistik, sementara pelabuhan yang dilewati bergantung keterhubungan sekunder."},
    {"title": "Pelabuhan Patimban dan bandara Kualanamu", "location": "Subang, Jawa Barat dan Deli Serdang, Sumatera Utara", "detail": "Patimban dibangun sebagai pelabuhan kontainer besar di pesisir utara Jawa Barat untuk melengkapi gerbang Jawa, sementara Kualanamu menjadi bandara hub utama Sumatera. Keduanya memperlihatkan logika simpul gerbang: investasi terkonsentrasi pada lokasi yang menghubungkan kawasan luas dengan jaringan global."},
    {"title": "Interkoneksi jaringan transmisi listrik Sumatera", "location": "Sumatera, jaringan transmisi PLN antar pulau bagian", "detail": "Interkoneksi jaringan transmisi listrik Sumatera menghubungkan sistem kelistrikan provinsi-provinsi pulau menjadi satu jaringan yang dapat berbagi cadangan. Kasus ini menunjukkan logika jaringan energi yang berbeda dari jalan: nilai jaringan naik drastis ketika pulau-pulau sistem terhubung karena keandalan dan efisiensi pembangkit."}
]
d['internationalExample'] = (
    "Jaringan Trans-European Transport Networks (TEN-T) Uni Eropa memprioritaskan koridor dan gerbang utama "
    "lintas negara anggota dengan standar kelayakan yang seragam. Kerangka TEN-T sering dibandingkan dengan "
    "perencanaan jaringan transportasi Indonesia karena keduanya harus menyatukan wilayah yang berbeda "
    "kondisinya di bawah satu kerangka jaringan nasional."
)
d['topics'] = [
    {
        "topic_id": "I-07-t1",
        "titleId": "Jenis dan Jaringan Infrastruktur",
        "introId": "Sebelum mengukur, mahasiswa perlu mengenali anatomi jaringan: jenis-jenisnya, simpul dan rambatannya, siklus hidupnya, serta sumber data pemetaannya.",
        "subtopics": [
            {"id": "I-07-t1-s1", "titleId": "Sistem transportasi, energi, air, dan telekomunikasi", "explanationId": "Empat sistem utama infrastruktur memiliki logika jaringan yang berbeda: transportasi mengalirkan manusia dan barang, energi dan air mengalirkan kemasan fisik lewat rambatan tetap, sementara telekomunikasi mengalirkan informasi nyaris bebas jarak. Perbedaan logika ini menentukan cara pengukuran dan prioritas kebijakan tiap sistem.", "misconception": "Menganggap semua infrastruktur bekerja dengan logika sama; jaringan informasi hampir tidak bergantung jarak, sedangkan jaringan air dan energi sangat bergantung kabel dan pipa fisik."},
            {"id": "I-07-t1-s2", "titleId": "Simpul, rambatan, dan hierarki jaringan", "explanationId": "Jaringan tersusun dari simpul seperti pelabuhan, stasiun, dan terminal, serta rambatan seperti jalan, rel, dan kabel, yang membentuk hierarki dari jalur utama ke jalur akses. Hierarki ini menjelaskan mengapa gangguan pada satu rambatan utama bisa melumpuhkan wilayah luas.", "misconception": "Menganggap semua rambatan sama penting; kehilangan satu rambatan trunk jauh lebih mengganggu daripada kehilangan banyak rambatan akses."},
            {"id": "I-07-t1-s3", "titleId": "Topologi dan ukuran jaringan", "explanationId": "Topologi jaringan seperti garis, ranting, bintang, dan kisi menentukan keandalan dan efisiensinya: jaringan garis rentan patah, sedangkan kisi menyediakan jalur cadangan. Ukuran jaringan seperti derajat simpul dan sentralitas membantu menentukan simpul vital yang kegagalannya paling merugikan.", "misconception": "Menganggap jaringan padat selalu lebih baik; kepadatan menaikkan biaya pemeliharaan, sehingga pilihan topologi adalah penimbangan keandalan dan anggaran."},
            {"id": "I-07-t1-s4", "titleId": "Siklus hidup infrastruktur dan penyusutan", "explanationId": "Infrastruktur memiliki siklus hidup dari perencanaan, pembangunan, operasi, pemeliharaan, hingga rehabilitasi atau pembongkaran. Penyusutan aset yang diabaikan membuat banyak jaringan tua terlanjur rusak sebelum dana rehabilitasi datang.", "misconception": "Menganggap infrastruktur selesai saat pembangunan berakhir; biaya pemeliharaan sepanjang umur sering melampaui biaya awal."},
            {"id": "I-07-t1-s5", "titleId": "Sumber data pemetaan jaringan", "explanationId": "Pemetaan jaringan memadukan data resmi seperti basis data jalan dan peta jaringan utilitas, data terbuka OpenStreetMap, serta citra satelit untuk melengkapi kekosongan. Kualitas analisis jaringan sangat bergantung kebenaran geometri dan atribut jaringan yang dipakai.", "misconception": "Menganggap peta jaringan terbuka selalu lengkap; banyak rambatan utilitas dan akses desa tidak tercatat sehingga perlu verifikasi lapangan."}
        ]
    },
    {
        "topic_id": "I-07-t2",
        "titleId": "Analisis Aksesibilitas",
        "introId": "Aksesibilitas adalah bahasa kerja geografi infrastruktur. Topik ini melatih indeks konektivitas, matriks jarak, potensial gravitasi, dan isokron beserta penerapannya di kota Indonesia.",
        "subtopics": [
            {"id": "I-07-t2-s1", "titleId": "Indeks konektivitas alfa, beta, gamma", "explanationId": "Indeks konektivitas membandingkan jumlah rambatan dengan jumlah simpul: indeks beta menghitung rata-rata rambatan per simpul, gamma menyatakan rasio terhadap jaringan maksimal, dan alfa menghitung keberadaan sirkuit. Indeks ini cepat membandingkan kematangan jaringan antar wilayah.", "misconception": "Menganggap indeks konektivitas tinggi selalu baik; jaringan yang padat bisa tidak efisien jika rambatannya menghubungkan simpul yang salah."},
            {"id": "I-07-t2-s2", "titleId": "Matriks Shimbel dan jalur terpendek", "explanationId": "Matriks Shimbel mencatat jumlah langkah terpendek antar simpul sehingga simpul dengan jumlah langkah kumulatif terkecil dianggap paling mudah dijangkau. Analisis ini menjadi dasar menilai lokasi strategis dan memprioritaskan perbaikan rambatan.", "misconception": "Menganggap langkah sama dengan jarak; matriks langkah mengabaikan panjang fisik dan kualitas rambatan, sehingga perlu dilengkapi jarak terbobot."},
            {"id": "I-07-t2-s3", "titleId": "Potensial gravitasi dan isokron", "explanationId": "Potensial gravitasi menjumlahkan bobot semua lokasi lain dibagi jaraknya, memberi ukuran keterhubungan kumulatif suatu simpul, sementara isokron memetakan wilayah yang dapat dijangkau dalam waktu tertentu. Keduanya lebih kaya daripada indeks topologi karena memasukkan bobot dan waktu tempuh nyata.", "misconception": "Menghitung potensial gravitasi tanpa memilih definisi jarak; hasil sangat sensitif terhadap jarak jalan, jarak langsung, atau waktu tempuh yang dipakai."},
            {"id": "I-07-t2-s4", "titleId": "Aksesibilitas di kota-kota Indonesia", "explanationId": "Kota Indonesia memperlihatkan kontras aksesibilitas yang tajam antara kawasan dekat simpul transportasi dan pinggiran yang terputus oleh sungai atau jalan sempit. Analisis isokron di kota seperti Jakarta dan Bandung menyingkap perbedaan waktu tempuh pulang-pergi yang jauh melampaui perbedaan jarak fisik.", "misconception": "Menganggap aksesibilitas hanya soal jarak; macet dan keterbatasan moda membuat dua titik berdekatan bisa sangat lambat dijangkau."},
            {"id": "I-07-t2-s5", "titleId": "Analisis pemerataan aksesibilitas", "explanationId": "Analisis pemerataan memeriksa seberapa merata aksesibilitas antar kelompok wilayah atau kelompok penduduk, misalnya waktu tempuh ke rumah sakit bagi kawasan miskin. Ukuran pemerataan ini menghubungkan analisis jaringan dengan keadilan keruangan.", "misconception": "Menganggap rata-rata aksesibilitas kota baik berarti semua penduduk dilayani; rata-rata bisa menyembunyikan pinggiran yang sangat terisolasi."}
        ]
    },
    {
        "topic_id": "I-07-t3",
        "titleId": "Infrastruktur dan Pembangunan",
        "introId": "Mengapa infrastruktur dikaitkan dengan pertumbuhan? Topik ini membedah saluran efeknya, dari produktivitas, eksternalitas jaringan, hingga penanggulangan kemiskinan.",
        "subtopics": [
            {"id": "I-07-t3-s1", "titleId": "Keterkaitan pertumbuhan dan produktivitas", "explanationId": "Infrastruktur menaikkan produktivitas dengan menurunkan biaya logistik, memperluas pasar, dan mempercepat perputaran modal. Efeknya paling besar pada wilayah yang sebelumnya terputus, sebagaimana tampak pada pelabuhan dan jalan yang membuka kawasan pertanian baru.", "misconception": "Menganggap setiap rupiah infrastruktur menghasilkan pertumbuhan sama; dampak bergantung pada keseimbangan dengan kebutuhan ekonomi lokal."},
            {"id": "I-07-t3-s2", "titleId": "Eksternalitas jaringan", "explanationId": "Eksternalitas jaringan berarti nilai suatu infrastruktur naik ketika lebih banyak pengguna dan simpul terhubung, sebagaimana jaringan telekomunikasi dan pelabuhan. Konsekuensinya, infrastruktur awal sering tidak layak komersial padahal nilai sosialnya besar.", "misconception": "Menganggap infrastruktur dapat selalu diserahkan pasar; tanpa dukungan awal, jaringan yang bergantung eksternalitas jarang terbangun."},
            {"id": "I-07-t3-s3", "titleId": "Menarik masuk investasi swasta", "explanationId": "Infrastruktur publik menarik investasi swasta dengan menurunkan risiko dan biaya usaha, misalnya jalan akses yang membuat kawasan industri layak dibangun. Efek menarik masuk ini menjadi argumen utama program infrastruktur nasional yang mahal.", "misconception": "Menganggap infrastruktur otomatis menarik investasi; tanpa kesiapan lahan, perizinan, dan permintaan, jalan baru hanya menjadi jalur lewat."},
            {"id": "I-07-t3-s4", "titleId": "Infrastruktur dan penanggulangan kemiskinan", "explanationId": "Program infrastruktur pedesaan terbukti mengurangi kemiskinan melalui akses pasar hasil panen, layanan kesehatan, dan sekolah. Ukuran yang tepat bukan panjang jalan, melainkan perubahan biaya dan waktu akses penduduk miskin ke layanan kritis.", "misconception": "Mengukur dampak anti kemiskinan dari volume pembangunan; dampak muncul ketika layanan benar-benar digunakan oleh penduduk miskin."},
            {"id": "I-07-t3-s5", "titleId": "Aglomerasi dan biaya transportasi", "explanationId": "Infrastruktur transportasi memengaruhi aglomerasi dengan mengubah biaya transportasi: menurunkan biaya dapat memperkuat konsentrasi di pusat besar atau justru mendorong penyebaran ke pinggiran, tergantung kekuatan skala lokal. Analisis ini penting saat menilai efek tol dan pelabuhan baru.", "misconception": "Menganggap infrastruktur selalu menyebar pembangunan; pada banyak kasus, jaringan lebih baik justru memperkuat dominasi inti."}
        ]
    },
    {
        "topic_id": "I-07-t4",
        "titleId": "Tantangan Kepulauan Indonesia",
        "introId": "Geografi kepulauan Indonesia menuntut strategi jaringan khusus. Topik ini menelusuri program-progam unggulan nasional sebagai jawaban atas tantangan itu.",
        "subtopics": [
            {"id": "I-07-t4-s1", "titleId": "Jalan tol Trans-Sumatera", "explanationId": "Jalan tol Trans-Sumatera menyusun poros memanjang yang memotong waktu tempuh antar kota utama Sumatera yang selama ini bergantung jalan nasional padat. Dari analisis jaringan, proyek ini menambah rambatan cepat yang mengubah hierarki simpul di sepanjang poros.", "misconception": "Menganggap tol otomatis menurunkan biaya logistik seluruh Sumatera; manfaatnya terkonsentrasi di sepanjang poros, sedangkan akses ke poros tetap menjadi hambatan."},
            {"id": "I-07-t4-s2", "titleId": "Kejenuhan jaringan tol Jawa", "explanationId": "Jaringan tol Jawa yang paling lengkap nasional justru mengalami kejenuhan pada koridor utama karena permintaan yang terus tumbuh. Kasus ini memperlihatkan batas solusi jalan: kapasitas harus dipadukan manajemen permintaan dan transportasi massal.", "misconception": "Menganggap menambah jalan selalu menyelesaikan macet; kemampuan menarik permintaan baru bisa mengisi kembali kapasitas yang ditambah."},
            {"id": "I-07-t4-s3", "titleId": "Tol laut dan hierarki pelabuhan", "explanationId": "Tol laut menyusun jadwal pelayaran tetap dari pelabuhan utama menuju pelabuhan timur, memperkenalkan hierarki layanan seperti jaringan bus di laut. Pelabuhan yang dilayani langsung memperoleh keunggulan biaya, sementara pelabuhan sekunder bergantung jaringan penghubungnya.", "misconception": "Menganggap tol laut menyelesaikan logistik timur sepenuhnya; efektivitas bergantung juga kargo hulu, terminal penghubung, dan permintaan yang stabil."},
            {"id": "I-07-t4-s4", "titleId": "Pelabuhan Patimban dan bandara Kualanamu", "explanationId": "Patimban dan Kualanamu adalah simpul gerbang yang diinvestasikan besar karena perannya menghubungkan kawasan luas dengan jaringan global. Pilihan lokasi kedua simpul menggambarkan logika sentralitas: menempatkan gerbang dekat pasar dan kawasan produksi yang dilayani.", "misconception": "Menganggap simpul gerbang selesai dengan bangunan; keberhasilannya bergantung keterhubungan belakang, yaitu akses jalan, rel, dan perairan menuju simpul."},
            {"id": "I-07-t4-s5", "titleId": "Penyusunan infrastruktur IKN Nusantara", "explanationId": "Pembangunan IKN Nusantara menuntut penyusunan infrastruktur dari nol di kawasan Kalimantan Timur, mencakup jalan, air, energi, dan telekomunikasi dengan standar kota hutan. Kasus ini unik karena jaringan direncanakan serentak, memberi pelajaran tentang perancangan jaringan yang menyeluruh.", "misconception": "Menganggap IKN hanya proyek gedung pemerintahan; nilai kebijakannya justru pada jaringan infrastruktur dan keterhubungannya dengan kota-kota sekitar."}
        ]
    },
    {
        "topic_id": "I-07-t5",
        "titleId": "Perencanaan dan Penilaian Proyek",
        "introId": "Proyek infrastruktur mahal dan jangka panjang, sehingga penilaian yang serius wajib. Topik ini melatih peramalan permintaan, analisis biaya-manfaat, KPBU, dan pengamanan proyek.",
        "subtopics": [
            {"id": "I-07-t5-s1", "titleId": "Dasar peramalan permintaan", "explanationId": "Peramalan permintaan proyek infrastruktur menaksir arus penumpang atau kargo berdasarkan demografi, ekonomi, dan perilaku perjalanan. Kesalahan peramalan adalah sumber utama proyek mubazir, sehingga rentang ketidakpastian wajib diungkap sejak awal.", "misconception": "Menganggap ramalan permintaan adalah angka tunggal; ramalan yang jujur menyajikan skenario dan sensitivitas terhadap asumsi."},
            {"id": "I-07-t5-s2", "titleId": "Analisis biaya-manfaat dan tingkat pengembalian ekonomi", "explanationId": "Analisis biaya-manfaat membandingkan manfaat sosial dengan biaya sepanjang umur proyek, menghasilkan tingkat pengembalian ekonomi yang menjadi dasar penapisan prioritas. Poin kritisnya adalah konsistensi harga dan penghitungan manfaat yang tidak dianggap dua kali.", "misconception": "Menghitung manfaat dua kali, misalnya nilai lahan naik dan waktu tempuh berkurang yang sering saling tumpang tindih."},
            {"id": "I-07-t5-s3", "titleId": "Penilaian multi kriteria", "explanationId": "Penilaian multi kriteria melengkapi analisis moneter dengan menimbang kriteria lingkungan, sosial, dan keamanan yang sulit diuang. Metode ini transparan bila bobot kriteria dinyatakan dan didiskusikan bersama pemangku kepentingan.", "misconception": "Menganggap skor multi kriteria objektif; bobot menyimpan nilai yang harus dinyatakan, bukan disembunyikan dalam rumus."},
            {"id": "I-07-t5-s4", "titleId": "Skema KPBU dan dukungan viabilitas", "explanationId": "Skema KPBU membiayai proyek bersama badan usaha dengan pembagian risiko, disertai dukungan viabilitas pemerintah bagi proyek yang tidak seimbang secara komersial namun bernilai sosial. Keberhasilan KPBU bergantung kepastian perjanjian dan pengelolaan risiko yang jujur.", "misconception": "Menganggap KPBU berarti pemerintah bebas biaya; tanggung jawab publik tetap ada, misalnya melalui dukungan viabilitas dan jaminan ketersediaan."},
            {"id": "I-07-t5-s5", "titleId": "Pengamanan dan pembebasan lahan", "explanationId": "Pengamanan sosial dan pembebasan lahan sering menjadi jalur kritis proyek infrastruktur, karena keterlambatan lahan lebih umum daripada keterlambatan konstruksi. Proses yang baik menyertakan penggantian yang adil, dialog berkelanjutan, dan rencana penghidupan bagi penduduk terdampak.", "misconception": "Menganggap pembebasan lahan selesai dengan pembayaran; tanpa kepastian penghidupan baru, penduduk terdampak bisa jatuh miskin dan proyek mendapat penolakan."}
        ]
    },
    {
        "topic_id": "I-07-t6",
        "titleId": "Resiliensi dan Penyediaan Pedesaan",
        "introId": "Bagian penutup membahas dua kacamata yang sering diabaikan: infrastruktur saat bencana, dan infrastruktur di tempat yang dianggap tidak menguntungkan.",
        "subtopics": [
            {"id": "I-07-t6-s1", "titleId": "Desain infrastruktur tahan bencana", "explanationId": "Desain tahan bencana menempatkan aset pada lokasi yang lebih aman, menaikkan standar konstruksi pada zona risiko, dan menyediakan jalur cadangan. Investasi mitigasi jauh lebih murah daripada biaya pemulihan setelah bencana besar.", "misconception": "Menganggap standar bencana hanya urusan teknis; penempatan aset dan redundansi jaringan adalah keputusan perencanaan yang lebih menentukan."},
            {"id": "I-07-t6-s2", "titleId": "Jaringan layanan kritis pasca gempa dan banjir", "explanationId": "Pengalaman gempa dan banjir di Indonesia menunjukkan jaringan layanan kritis seperti air, listrik, dan rumah sakit menentukan laju penyelamatan. Analisis jaringan dapat menguji skenario gagal simpul untuk menemukan titik rapuh yang harus ditambah keandalannya.", "misconception": "Menganggap keandalan per aset cukup; yang menentukan adalah keandalan jaringan, karena satu rambatan kritis bisa melumpuhkan seluruh layanan."},
            {"id": "I-07-t6-s3", "titleId": "Jalan pedesaan dan layanan universal", "explanationId": "Layanan universal menuntut jalan desa dan akses dasar tersedia untuk semua permukiman, meskipun biaya per pengguna tinggi di wilayah terpencil. Program ini dijustifikasi sebagai hak pelayanan publik, bukan proyek komersial, sehingga kriteria keberhasilannya adalah akses, bukan laba.", "misconception": "Menilai jalan desa dengan kriteria komersial; nilai jalan desa terletak pada akses layanan dan pasar, bukan pada kemampuan menghasilkan penerimaan."},
            {"id": "I-07-t6-s4", "titleId": "Telekomunikasi last mile", "explanationId": "Last mile telekomunikasi adalah segmen terakhir menuju pengguna yang sering paling mahal di wilayah terpencil. Solusi seperti tower berbagi, jaringan komunitas, dan satelit membantu menjangkau wilayah yang tidak layak menjangkau dengan jaringan konvensional.", "misconception": "Menganggap jangkauan sinyal sama dengan layanan; kualitas, kapasitas, dan harga layanan menentukan apakah akses benar-benar bermanfaat."},
            {"id": "I-07-t6-s5", "titleId": "Pemeliharaan dan pengelolaan aset", "explanationId": "Pengelolaan aset infrastruktur menyusun data kondisi, prioritas pemeliharaan, dan anggaran berkala agar jaringan tetap berfungsi. Tanpa disiplin ini, investasi besar terlanjur merusak dalam beberapa tahun dan kebutuhan pembangunan baru terus diulang.", "misconception": "Menganggap pemeliharaan bisa menunggu anggaran kembang; keterlambatan pemeliharaan menaikkan biaya perbaikan berkali lipat di kemudian hari."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Indeks jaringan di QGIS", "task": "Bangun lapisan jaringan jalan sebuah kecamatan di QGIS, hitung indeks konektivitas dan matriks jarak terpendek antar simpul, lalu identifikasi simpul paling sentral dan rambatan paling kritis."},
    {"title": "Peta isokron dari routing OpenStreetMap", "task": "Gunakan routing OpenStreetMap untuk membuat peta isokron waktu tempuh ke layanan kesehatan terdekat, lalu analisis wilayah yang tertinggal dari pemerataan akses."},
    {"title": "Lembar biaya-manfaat sederhana segmen tol", "task": "Susun lembar kerja biaya-manfaat sederhana untuk satu segmen jalan tol, hitung manfaat waktu dan biaya operasi kendaraan, serta uji sensitivitas terhadap asumsi lalu lintas."},
    {"title": "Survei lapangan pelabuhan atau terminal", "task": "Lakukan observasi di sebuah pelabuhan atau terminal, catat aliran arus, simpul penghubung, dan hambatan logistik, kemudian kaitkan temuan dengan analisis jaringan yang dipelajari."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan indeks konektivitas alfa, beta, dan gamma beserta makna praktisnya untuk jaringan jalan antar kota.", "type": "konsep"},
    {"q": "Diberikan matriks jarak antar lima simpul, hitung potensial gravitasi tiap simpul dengan parameter yang diberikan dan tentukan simpul paling sentral.", "type": "numerik"},
    {"q": "Mengapa tol laut mengubah hierarki pelabuhan di Indonesia timur? Jelaskan dengan bahasa jaringan simpul dan rambatan.", "type": "konsep"},
    {"q": "Diskusikan pilihan antara pembangunan jalan tol baru dan pemeliharaan jaringan eksisting, dari kacamata siklus hidup dan kriteria biaya-manfaat.", "type": "esai"},
    {"q": "Dari data lalu lintas dan biaya yang diberikan, hitung nilai sekarang manfaat dan biaya sebuah proyek jalan, lalu tentukan tingkat pengembalian ekonominya.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menghitung indeks konektivitas tanpa memperhatikan bobot jarak dan fungsi rambatan, sehingga jaringan kasar dan rinci dinilai sama.",
    "Menganggap pembangunan infrastruktur selesai saat serah terima tanpa memikirkan pemeliharaan sepanjang umur.",
    "Menganggap jalan atau pelabuhan baru otomatis menurunkan harga di seluruh wilayah tanpa melihat akses penghubungnya.",
    "Menghitung manfaat proyek dua kali, misalnya kenaikan nilai lahan dan penghematan waktu yang saling terkait.",
    "Mengukur layanan universal dari panjang jaringan yang dibangun, bukan dari akses nyata penduduk ke layanan."
]
d['conceptualSummary'] = (
    "Geografi infrastruktur membaca negara sebagai jaringan simpul dan rambatan yang menentukan akses, biaya, dan ketahanan. "
    "Indeks konektivitas, matriks jarak, potensial gravitasi, dan isokron menyediakan bahasa pengukuran yang mengubah klaim keterpencilan "
    "menjadi angka yang bisa dipantau. Pengalaman Indonesia, dari tol Trans-Sumatera dan jaringan tol Jawa hingga tol laut, Patimban, "
    "Kualanamu, dan IKN, menunjukkan bahwa keputusan jaringan adalah keputusan pembangunan jangka panjang. Penilaian proyek harus "
    "jujur terhadap ketidakpastian permintaan dan biaya pemeliharaan sepanjang umur, termasuk skema KPBU yang membagi risiko. "
    "Resiliensi layanan kritis dan penyediaan pedesaan mengingatkan bahwa jaringan dinilai dari kemampuannya melayani semua penduduk, "
    "terutama saat bencana dan di tempat yang paling sulit dijangkau."
)
d['competenciesId'] = [
    "Memetakan jaringan infrastruktur dan menghitung indeks konektivitas",
    "Mengukur aksesibilitas dengan metode gravitasi dan isokron",
    "Menilai celah infrastruktur kepulauan dan program nasional",
    "Menilai proyek dengan kerangka biaya-manfaat dan KPBU",
    "Mengevaluasi resiliensi infrastruktur dan penyediaan pedesaan"
]
d['finalCompetency'] = "Mahasiswa mampu menganalisis, menilai, dan merancang kebijakan infrastruktur dengan bahasa jaringan yang terukur dan berpijak pada kebutuhan layanan publik."

build('I-07', d)
