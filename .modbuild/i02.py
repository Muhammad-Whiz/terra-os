# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Perencanaan Wilayah dan Kota memperkenalkan teori, kelembagaan, dan teknik perencanaan pembangunan serta "
    "tata ruang. Mahasiswa membandingkan teori-teori besar perencanaan, dari model rasional komprehensif, "
    "inkremental, komunikatif, hingga advokasi, dan menelusuri evolusi perencanaan kota dari garden city dan "
    "master plan modernis ke perencanaan spasial strategis. Materi merinci kerangka perencanaan Indonesia, "
    "termasuk kaskade RPJPN-RPJMN dan hierarki RTRW-RDTR berdasarkan UU 26/2007, beserta proses partisipatif "
    "Musrenbang. Praktik mencakup proyeksi penduduk, analisis kebutuhan lahan, penilaian kapasitas "
    "infrastruktur, instrumen zonasi seperti KDB, KDH, dan KLB, serta evaluasi rencana, sehingga mahasiswa "
    "siap bekerja di pemerintah, konsultan perencanaan, dan komunitas."
)
d['deepIntroduction'] = (
    "Kota dan wilayah jarang tumbuh rapi tanpa arahan. Tanpa perencanaan, permukiman merayap ke bantaran sungai, "
    "jalan kandas oleh pertumbuhan kendaraan, dan ruang publik kalah oleh lahan komersial. Namun perencanaan "
    "bukan sekadar menggambar denah indah; ia adalah seni dan ilmu menyusun keputusan kolektif tentang penggunaan "
    "ruang di tengah kepentingan yang berbenturan. Modul ini menempatkan mahasiswa pada kedua sisi itu: sisi "
    "teoretis yang menjelaskan bagaimana perencanaan berpikir dan berubah sepanjang sejarah, dan sisi teknis "
    "yang mengajarkan perhitungan proyeksi penduduk, kebutuhan lahan, dan kapasitas infrastruktur yang menjadi "
    "fondasi setiap rencana yang layak.\n\n"
    "Konteks Indonesia menjadi poros pembelajaran. Mahasiswa akan berpindah dari teori universal ke kerangka "
    "nasional yang nyata: UU 25/2004 tentang Sistem Perencanaan Pembangunan Nasional yang membentuk kaskade "
    "RPJPN, RPJMN, dan RPJMD, serta UU 26/2007 tentang Penataan Ruang yang menegakkan hierarki RTRW dan RDTR. "
    "Musrenbang dilatih bukan sebagai seremoni, melainkan sebagai mekanisme partisipasi yang menentukan "
    "prioritas pembangunan dari tingkat kelurahan hingga kota. Pada akhirnya mahasiswa dituntut mampu menyusun "
    "aturan zonasi, mengevaluasi rencana, dan membaca celah implementasi yang membuat banyak rencana baik "
    "berhenti di atas kertas."
)
d['objectivesId'] = [
    "Membandingkan teori perencanaan rasional, inkremental, komunikatif, dan advokasi",
    "Menelusuri sejarah perencanaan dari garden city hingga perencanaan spasial strategis",
    "Menavigasi hierarki perencanaan Indonesia RPJPN-RPJMN-RTRW-RDTR",
    "Melakukan analisis proyeksi penduduk, kebutuhan lahan, dan kapasitas infrastruktur",
    "Menyusun aturan kontrol pengembangan menggunakan instrumen KDB, KDH, dan KLB",
    "Mengorganisasi dan mengevaluasi proses perencanaan partisipatif Musrenbang"
]
d['prerequisitesId'] = ["Geografi Manusia", "Dasar Kartografi dan GIS", "Geografi Indonesia"]
d['conceptsId'] = [
    {"term": "Perencanaan rasional komprehensif", "en": "Rational comprehensive planning", "def": "Model perencanaan yang menyusun tujuan, alternatif, dan evaluasi secara lengkap dan sistematis sebelum mengambil keputusan, meskipun dalam praktik sering dipersingkat oleh keterbatasan informasi dan waktu."},
    {"term": "Inkrementalisme terpecah-pecah", "en": "Disjointed incrementalism", "def": "Pendekatan Lindblom yang memandang kebijakan terwujud lewat langkah-langkah kecil berturut-turut dan negosiasi antar pihak, bukan lewat rancangan besar yang lengkap sekaligus."},
    {"term": "Hierarki RTRW/RDTR", "en": "RTRW/RDTR hierarchy", "def": "Susunan dokumen penataan ruang Indonesia dari RTRW provinsi dan kabupaten/kota ke arah RDTR yang lebih rinci, yang menjadi dasar kontrol penggunaan ruang pada tingkat petak lahan."},
    {"term": "Musrenbang", "en": "Musrenbang", "def": "Musyawarah perencanaan pembangunan yang menampung aspirasi masyarakat dan instansi untuk disaring menjadi usulan prioritas dalam dokumen perencanaan dari tingkat kelurahan hingga provinsi."},
    {"term": "KDB, KDH, dan KLB", "en": "KDB, KDH, and FAR", "def": "Instrumen kontrol zonasi berupa koefisien dasar bangunan, koefisien dasar hijau, dan koefisien lantai bangunan yang mengatur seberapa padat dan seberapa hijau kawasan boleh dibangun."},
    {"term": "Master plan versus rencana strategis", "en": "Master plan versus strategic plan", "def": "Master plan menitikberatkan denah ruang jangka panjang yang rinci, sedangkan rencana strategis menitikberatkan visi, prioritas, dan tindakan yang adaptif terhadap perubahan."},
    {"term": "Tangga partisipasi", "en": "Participation ladder", "def": "Kerangka yang mengelompokkan derajat keterlibatan masyarakat dalam perencanaan, dari manipulasi dan informasi hingga kemitraan dan kontrol warga sepenuhnya."},
    {"term": "Celah implementasi rencana", "en": "Plan implementation gap", "def": "Jarak antara isi rencana yang ditetapkan dengan realisasi pembangunan di lapangan, biasanya akibat lemahnya penegakan, anggaran, dan koordinasi antar lembaga."},
    {"term": "Agenda Kota Baru", "en": "New Urban Agenda", "def": "Kerangka komitmen internasional yang lahir dari konferensi Habitat III untuk memandu pembangunan kota yang inklusif, aman, tangguh, dan berkelanjutan."}
]
d['theoriesId'] = [
    "Model rasional komprehensif",
    "Inkrementalisme terpecah-pecah Lindblom",
    "Perencanaan advokasi Davidoff",
    "Perencanaan kolaboratif Healey",
    "Teori implementasi Faludi"
]
d['applicationsId'] = [
    "Menyusun peta zonasi kecamatan dengan QGIS",
    "Menyimulasikan siklus Musrenbang tingkat kelurahan",
    "Mengevaluasi implementasi RTRW sebuah kota",
    "Latihan perencanaan lingkungan gaya kampung improvement"
]
d['indonesiaExamples'] = [
    {"title": "Kaskade perencanaan nasional RPJPN dan RPJMN", "location": "Bappenas, tingkat nasional", "detail": "Indonesia menerapkan kaskade perencanaan pembangunan dari RPJPN dua puluh tahun, RPJMN lima tahun, hingga dokumen daerah. Memahami kaskade ini penting bagi perencana karena setiap RTRW dan proyek strategis harus dapat menunjukkan keterhubungannya dengan target nasional yang berlaku."},
    {"title": "Musrenbang kelurahan sebagai pintu aspirasi", "location": "Kelurahan dan kota di seluruh Indonesia", "detail": "Musrenbang tingkat kelurahan dilaksanakan setiap tahun untuk menampung usulan pembangunan warga yang kemudian disaring pada tingkat yang lebih tinggi. Praktik ini menghadirkan dilema nyata perencanaan partisipatif: banyak usulan lahir dari kebutuhan mendesak, tetapi saringan teknis dan anggaran menentukan mana yang masuk dokumen resmi."},
    {"title": "Kampung Improvement Program Surabaya", "location": "Surabaya, Jawa Timur", "detail": "Kampung Improvement Program yang dicanangkan di Surabaya pada 1970-an menjadi contoh perencanaan lingkungan kampung yang murah dan efektif melalui perbaikan jalan, drainase, dan layanan dasar. Program ini diadopsi luas oleh kota-kota lain dan menjadi rujukan klasik perencanaan partisipatif di negara berkembang."},
    {"title": "RTRW dan peraturan zonasi DKI Jakarta", "location": "DKI Jakarta", "detail": "RTRW DKI Jakarta yang ditetapkan melalui peraturan gubernur menetapkan pola ruang beserta peraturan zonasi yang membatasi KDB, KDH, dan KLB di tiap zona. Kasus Jakarta memperlihatkan bagaimana instrumen zonasi diuji oleh tekanan pembangunan vertikal dan kebutuhan ruang terbuka di kota yang sangat padat."}
]
d['internationalExample'] = (
    "Sistem perencanaan plan-led di Inggris yang dipandu National Planning Policy Framework menempatkan dokumen "
    "rencana lokal sebagai dasar keputusan pengembangan, berbeda dengan sistem berbasis zonasi ala Amerika "
    "Serikat. Perbandingan keduanya menjadi rujukan klasik untuk memahami pilihan desain sistem perencanaan, "
    "termasuk pilihan Indonesia yang menggabungkan dokumen rencana dengan aturan zonasi pada tingkat RDTR."
)
d['topics'] = [
    {
        "topic_id": "I-02-t1",
        "titleId": "Teori dan Praktik Perencanaan",
        "introId": "Perencanaan bukan kegiatan netral tanpa gagasan; ia diwarnai teori tentang pengetahuan, kekuasaan, dan cara keputusan dibuat. Topik ini memperkenalkan aliran-aliran utama dan kritiknya.",
        "subtopics": [
            {"id": "I-02-t1-s1", "titleId": "Model perencanaan rasional komprehensif", "explanationId": "Model rasional komprehensif memandang perencanaan sebagai rangkaian langkah: merumuskan tujuan, memetakan seluruh alternatif, menakar dampak, dan memilih opsi terbaik. Model ini ideal secara logika namun sulit dipenuhi karena informasi tidak pernah lengkap dan preferensi terus berubah.", "misconception": "Menganggap model rasional selalu buruk karena tidak realistis; model ini tetap berguna sebagai standar berpikir sistematis yang dipakai sebagian."},
            {"id": "I-02-t1-s2", "titleId": "Inkrementalisme dan muddling through (Lindblom)", "explanationId": "Lindblom berargumen kebijakan nyata terbentuk lewat langkah kecil yang berturut-turut, uji coba, dan negosiasi antar pihak yang berkepentingan. Inkrementalisme dihargai karena sederhana dan aman, tetapi dikritik karena melanggengkan status quo dan mengabaikan perubahan besar yang diperlukan.", "misconception": "Menyamakan inkrementalisme dengan lemahnya perencanaan; bagi Lindblom, langkah kecil yang teruji bisa jadi lebih rasional daripada rancangan besar yang salah."},
            {"id": "I-02-t1-s3", "titleId": "Perencanaan komunikatif dan kolaboratif", "explanationId": "Aliran komunikatif, yang diilhami antara lain Habermas dan dikembangkan Healey, memandang perencanaan sebagai proses berdiskusi dan berbagi pengetahuan antar aktor. Kualitas rencana ditentukan kualitas percakapan, kejujuran argumen, dan kesempatan semua pihak terdengar.", "misconception": "Menganggap perencanaan komunikatif berarti semua rapat wajib disetujui bersama; perencana tetap perlu mengambil siklus keputusan ketika diskusi buntu."},
            {"id": "I-02-t1-s4", "titleId": "Perencanaan advokasi dan keadilan (Davidoff)", "explanationId": "Davidoff mengusulkan perencana bekerja seperti pengacara: mengadvokasi kepentingan kelompok yang lemah dengan menyusun rencana alternatif atas namanya. Gagasan ini melahirkan tradisi equity planning yang menempatkan keadilan distribusi sebagai ukuran utama rencana.", "misconception": "Menganggap netralitas perencana selalu lebih baik; Davidoff justru menunjukkan netralitas sering menyimpan pilihan yang menguntungkan kelompok kuat."},
            {"id": "I-02-t1-s5", "titleId": "Perencanaan transaktif dan mixed scanning", "explanationId": "Perencanaan transaktif menekankan pembelajaran bersama antara perencana dan masyarakat melalui dialog yang jujur, sedangkan mixed scanning menggabungkan tinjauan luas berkasar dengan pemeriksaan rinci pada keputusan strategis. Keduanya menawarkan jalan tengah antara rasionalitas penuh dan inkrementalisme murni.", "misconception": "Menganggap mixed scanning rumit tanpa manfaat; teknik ini justru praktis karena membatasi analisis rinci hanya pada keputusan yang benar-benar menentukan arah."}
        ]
    },
    {
        "topic_id": "I-02-t2",
        "titleId": "Sejarah dan Sistem Perencanaan",
        "introId": "Instrumen perencanaan hari ini adalah warisan perjuangan intelektual satu abad. Menelusuri sejarahnya membantu mahasiswa memahami mengapa sistem Indonesia berbentuk seperti sekarang.",
        "subtopics": [
            {"id": "I-02-t2-s1", "titleId": "Warisan garden city dan CIAM", "explanationId": "Gagasan garden city Howard menghubungkan kota dan pedesaan dalam unit terencana berukuran terbatas, sementara CIAM mempromosikan kota fungsional yang dipisahkan menurut fungsi kerja, hunian, dan rekreasi. Keduanya membentuk dasar perencanaan modernis abad dua puluh meskipun kritiknya juga banyak.", "misconception": "Menganggap pemisahan fungsi kota selalu benar; warisan CIAM kini justru banyak dikritik karena memencotak kota dan memperpanjang perjalanan."},
            {"id": "I-02-t2-s2", "titleId": "Master plan pasca perang dan kritiknya", "explanationId": "Setelah Perang Dunia II banyak negara menyusun master plan komprehensif yang memetakan penggunaan lahan jangka panjang secara rinci. Kritik yang muncul menyoroti rencana yang kaku, mengabaikan dinamika ekonomi, dan sering gagal karena realisasi menyimpang jauh dari gambar awal.", "misconception": "Menganggap master plan rinci menjamin realisasi; tanpa instrumen implementasi dan penegakan, rencana rinci justru cepat usang."},
            {"id": "I-02-t2-s3", "titleId": "Belokan perencanaan spasial strategis", "explanationId": "Sejak akhir abad dua puluh, banyak wilayah beralih ke perencanaan spasial strategis yang menitikberatkan visi bersama, prioritas tindakan, dan fleksibilitas terhadap perubahan. Pendekatan ini cocok pada lingkungan yang cepat berubah dan menuntut koordinasi banyak aktor.", "misconception": "Menganggap rencana strategis berarti tanpa peta; pendekatan strategis tetap memerlukan dukungan keruangan, hanya saja fokusnya pada struktur dan prioritas, bukan rincian petak."},
            {"id": "I-02-t2-s4", "titleId": "Sistem plan-led versus zoning-led", "explanationId": "Sistem plan-led menjadikan dokumen rencana lokal dasar penilaian setiap usulan pengembangan, sedangkan sistem zoning-led menjadikan aturan zonasi sebagai penentu hak penggunaan lahan. Indonesia menggabungkan keduanya: RTRW memandu arah, RDTR dan peraturan zonasi mengikat tingkat petak.", "misconception": "Menganggap satu sistem selalu lebih baik; plan-led lebih fleksibel namun bisa tidak pasti, zoning-led lebih pasti namun kaku terhadap perubahan."},
            {"id": "I-02-t2-s5", "titleId": "Tingkatan skala dari nasional hingga lingkungan", "explanationId": "Sistem perencanaan bekerja pada banyak tingkatan, dari kebijakan nasional, rencana wilayah, rencana kota, hingga desain lingkungan dan petak. Koordinasi antar tingkatan, dikenal sebagai konsistensi vertikal, menjadi masalah klasik yang dijawab dengan hierarki dokumen seperti di Indonesia.", "misconception": "Menganggap tiap tingkatan bekerja sendiri; tanpa konsistensi vertikal, rencana nasional mudah bertabrakan dengan rencana daerah."}
        ]
    },
    {
        "topic_id": "I-02-t3",
        "titleId": "Kerangka Perencanaan Indonesia",
        "introId": "Indonesia memiliki dua jalur perencanaan yang harus bertemu: jalur perencanaan pembangunan berbasis rencana induk anggaran, dan jalur penataan ruang berbasis dokumen ruang. Topik ini merinci kedua jalur itu.",
        "subtopics": [
            {"id": "I-02-t3-s1", "titleId": "Sistem perencanaan pembangunan nasional UU 25/2004", "explanationId": "UU 25/2004 menetapkan Sistem Perencanaan Pembangunan Nasional yang menghubungkan rencana jangka panjang, jangka menengah, dan anggaran melalui Musrenbang. Sistem ini menegaskan prinsip bahwa pembangunan harus direncanakan partisipatif dan terpadu lintas level pemerintahan.", "misconception": "Menganggap sistem perencanaan nasional hanya urusan Bappenas; dalam praktik, sistem ini memandatkan proses yang wajib dijalankan sampai ke kelurahan dan desa."},
            {"id": "I-02-t3-s2", "titleId": "Kaskade RPJPN, RPJMN, dan RPJMD", "explanationId": "RPJPN memandu dua puluh tahun, RPJMN menerjemahkannya menjadi target lima tahun, dan RPJMD mengadaptasi target nasional ke tingkat daerah. Konsistensi antar dokumen ini menjadi dasar sinkronisasi program, proyek, dan anggaran di seluruh tingkat pemerintahan.", "misconception": "Menganggap RPJMD bebas menentukan arah sendiri; dokumen daerah wajib mengaitkan dengan RPJMN agar program nasional dan daerah tidak berjalan berlawanan."},
            {"id": "I-02-t3-s3", "titleId": "UU 26/2007 tentang penataan ruang", "explanationId": "UU 26/2007 menjadi payung penataan ruang Indonesia dengan menegaskan peran RTRW dan RDTR, konfirmasi kesesuaian ruang, dan sanksi penggunaan ruang yang melanggar. Undang-undang ini kemudian direvisi sebagian melalui paket regulasi Cipta Kerja yang menyederhanakan perizinan.", "misconception": "Menganggap penataan ruang hanya membatasi; UU 26/2007 juga mendorong pemanfaatan ruang melalui insentif dan kemudahan bagi investasi yang sesuai rencana."},
            {"id": "I-02-t3-s4", "titleId": "Hierarki RTRW dan RDTR", "explanationId": "RTRW menetapkan struktur dan pola ruang tingkat provinsi atau kabupaten/kota, sedangkan RDTR menurunkannya menjadi petak lahan dengan aturan zonasi terinci. Hierarki ini menjamin bahwa keputusan di tingkat petak tetap selaras dengan arah strategis wilayah.", "misconception": "Menganggap RDTR hanya pelengkap administratif; RDTR-lah dokumen yang benar-benar dipakai untuk mengeluarkan izin dan konfirmasi kesesuaian ruang."},
            {"id": "I-02-t3-s5", "titleId": "Tahapan Musrenbang dalam perencanaan partisipatif", "explanationId": "Musrenbang berjalan berjenjang dari kelurahan, kecamatan, kota/kabupaten, hingga provinsi, dengan saringan usulan pada tiap tingkat. Mekanisme ini menautkan aspirasi warga dengan dokumen rencana dan pokok-pokok pikiran anggaran tahun berikutnya.", "misconception": "Menganggap Musrenbang sekadar seremoni tahunan; bila dijalankan sungguh-sungguh, Musrenbang adalah alat pemilah prioritas paling demokratis dalam sistem Indonesia."}
        ]
    },
    {
        "topic_id": "I-02-t4",
        "titleId": "Analisis Perencanaan",
        "introId": "Setiap rencana yang layak dibangun di atas sejumlah analisis dasar. Topik ini melatih analisis kuantitatif yang paling sering dipakai perencana sebelum menyusun alternatif.",
        "subtopics": [
            {"id": "I-02-t4-s1", "titleId": "Proyeksi penduduk dan analisis demografi", "explanationId": "Proyeksi penduduk memperkirakan jumlah, komposisi, dan sebaran penduduk masa depan dengan metode seperti pertumbuhan geometris, matematis, dan komponen kohor. Hasil proyeksi menjadi dasar hampir semua kebutuhan, dari hunian, sekolah, sampai pasokan air.", "misconception": "Memperlakukan proyeksi sebagai ramalan pasti; proyeksi adalah skenario berasumsi yang wajib menyertakan rentang ketidakpastian dan dipakai sebagai dasar pembicaraan."},
            {"id": "I-02-t4-s2", "titleId": "Keseimbangan kebutuhan dan pasokan lahan", "explanationId": "Analisis kebutuhan lahan menaksir permintaan ruang untuk hunian, industri, perdagangan, dan fasilitas publik berdasarkan standar per kapita, lalu membandingkannya dengan pasokan lahan yang tersedia dan layak. Ketimpangan keduanya memandu keputusan pengembangan atau pengisian kembali kawasan terbangun.", "misconception": "Menghitung kebutuhan lahan tanpa memperhitungkan kekosongan dan pembangunan ulang; kota yang padat sering cukup mengaktifkan stok lahan yang ada."},
            {"id": "I-02-t4-s3", "titleId": "Penilaian kapasitas infrastruktur", "explanationId": "Penilaian kapasitas memeriksa seberapa besar beban yang mampu ditanggung jalan, jaringan air, drainase, listrik, dan layanan sampah pada kawasan rencana. Kawasan hanya boleh dikembangkan bila kapasitas infrastrukturnya cukup atau direncanakan bertambah bersamaan dengan pembangunan.", "misconception": "Menganggap infrastruktur selalu bisa menyusul pembangunan; keterlambatan infrastruktur justru sumber utama permasalahan lingkungan kota di banyak wilayah."},
            {"id": "I-02-t4-s4", "titleId": "Penapisan daya dukung lingkungan", "explanationId": "Penapisan daya dukung memeriksa kesesuaian rencana terhadap kondisi fisik seperti kemiringan, risiko bencana, dan kesesuaian tanah. Penapisan ini menyaring lokasi yang tidak layak sejak awal sehingga analisis lanjutan tidak membuang tenaga pada pilihan yang bermasalah.", "misconception": "Menganggap daya dukung hanya soal kesehatan tanah; untuk perencanaan kota, risiko bencana dan banjir sering menjadi penapis paling menentukan."},
            {"id": "I-02-t4-s5", "titleId": "Pembangunan skenario dan penilaian alternatif", "explanationId": "Perencana menyusun beberapa skenario pengembangan dengan kombinasi kebijakan yang berbeda, lalu menilai dampak dan biaya masing-masing dengan kriteria yang transparan. Praktik ini menjaga keputusan tetap terbuka untuk diperdebatkan dan dapat dijelaskan kepada publik.", "misconception": "Menyusun satu skenario favorit lalu mencari data pendukungnya; kebiasaan ini menghancurkan kredibilitas proses perencanaan."}
        ]
    },
    {
        "topic_id": "I-02-t5",
        "titleId": "Zonasi dan Kontrol Pengembangan",
        "introId": "Rencana hanya bekerja bila diterjemahkan menjadi aturan yang mengikat. Topik ini memperkenalkan instrumen kontrol pengembangan lahan dan bangunan yang dipakai perencana setiap hari.",
        "subtopics": [
            {"id": "I-02-t5-s1", "titleId": "Peraturan zonasi dan ordinansi", "explanationId": "Peraturan zonasi menerjemahkan pola ruang menjadi ketentuan yang mengikat tiap zona, meliputi fungsi yang diizinkan, dibatasi, dan dilarang. Peraturan ini menjadi jembatan antara dokumen rencana yang luas dan keputusan perizinan yang spesifik.", "misconception": "Menganggap zonasi hanya membatasi fungsi; zonasi modern juga mengatur bentuk bangunan, aksesibilitas, dan kewajiban menyediakan ruang tertentu."},
            {"id": "I-02-t5-s2", "titleId": "Kontrol KDB, KDH, dan KLB", "explanationId": "KDB membatasi perentakan lahan yang boleh ditutup bangunan, KDH menjamin proporsi ruang hijau, dan KLB mengatur kepadatan ruang lantai. Ketiganya bersama ketinggian dan garis tepi menjadi bahasa teknis yang menentukan bentuk fisik kota.", "misconception": "Menganggap KLB tinggi selalu buruk atau selalu baik; KLB adalah alat yang tepat atau salah tergantung kesiapan infrastruktur dan tujuan kawasan."},
            {"id": "I-02-t5-s3", "titleId": "Standar pemecahan lahan dan petak", "explanationId": "Standar pemecahan lahan mengatur ukuran minimum petak, lebar jalan akses, dan ketersediaan fasilitas bersama saat lahan dibagi untuk pengembangan. Standar ini mencegah munculnya petak sempit yang sulit dilayani infrastruktur dan sulit berkembang sehat.", "misconception": "Menganggap standar petak hanya urusan privat developer; pemecahan lahan liar di kawasan padat menghasilkan lingkungan yang mahal diperbaiki oleh negara."},
            {"id": "I-02-t5-s4", "titleId": "Izin bangunan dan PBG", "explanationId": "Persetujuan Bangunan Gedung menggantikan perizinan klasik menjadi persetujuan berbasis kesesuaian rencana dan kaidah keselamatan, disusul penerbitan sertifikat laik fungsi. Sistem ini menggeser perhatian dari sekadar kelengkapan dokumen ke kelayakan teknis bangunan.", "misconception": "Menganggap PBG hanya ganti nama izin; perubahan itu mengubah cara penilaian, dari administratif menjadi berbasis kinerja keselamatan dan kesesuaian ruang."},
            {"id": "I-02-t5-s5", "titleId": "Insentif dan hak pengembangan", "explanationId": "Selain larangan, kontrol pengembangan dapat memakai insentif seperti pembebasan biaya keterjangkauan, penukaran hak bangun, atau kelonggaran KLB bagi pengembang yang menyediakan manfaat publik. Instrumen insentif memakai kepentingan pasar untuk mencapai tujuan perencanaan.", "misconception": "Menganggap kontrol pengembangan identik dengan larangan; pemberlakuan insentif yang dirancang baik sering lebih efektif daripada pembatasan semata."}
        ]
    },
    {
        "topic_id": "I-02-t6",
        "titleId": "Partisipasi dan Implementasi",
        "introId": "Rencana terbaik pun gagal bila prosesnya ditolak masyarakat atau implementasinya tertinggal. Topik ini menutup mata kuliah dengan disiplin partisipasi, pemantauan, dan pembelajaran dari celah implementasi.",
        "subtopics": [
            {"id": "I-02-t6-s1", "titleId": "Musrenbang di tingkat kelurahan dan kota", "explanationId": "Musrenbang tingkat kelurahan menampung usulan langsung warga, sementara tingkat kota menyaring usulan dengan kriteria teknis dan fiskal. Memahami keduanya membantu perencana menjelaskan mengapa usulan yang valid tetapi bisa tidak masuk prioritas tahun berjalan.", "misconception": "Menganggap hasil voting Musrenbang otomatis mengikat anggaran; hasil Musrenbang adalah usulan yang masih harus lolos penyaringan teknis dan ketersediaan anggaran."},
            {"id": "I-02-t6-s2", "titleId": "Pemetaan komunitas dan keterampilan fasilitasi", "explanationId": "Pemetaan komunitas melibatkan warga menggambar pengetahuan lokal tentang lingkungan, masalah, dan sumber daya mereka, sementara fasilitator menjaga dialog tetap adil bagi semua kelompok. Keterampilan ini menentukan kualitas partisipasi jauh lebih daripada formalitas rapat.", "misconception": "Menganggap kehadiran warga sama dengan partisipasi; tanpa fasilitasi yang baik, suara kelompok kuat mendominasi dan kelompok rentan terdiam."},
            {"id": "I-02-t6-s3", "titleId": "Metode evaluasi dan pemantauan rencana", "explanationId": "Evaluasi rencana memeriksa kesesuaian realisasi terhadap dokumen, efektivitas pencapaian tujuan, dan dampak yang dihasilkan. Pemantauan berkala dengan indikator yang jelas membuat rencana bisa disesuaikan sebelum kesalahan menjadi mahal.", "misconception": "Menganggap evaluasi hanya dilakukan saat rencana habis masa berlakunya; pemantauan rutin justru alat koreksi paling murah."},
            {"id": "I-02-t6-s4", "titleId": "Celah implementasi dan masalah penegakan", "explanationId": "Celah implementasi muncul ketika pembangunan menyimpang dari rencana akibat lemahnya penegakan, perubahan politik, atau anggaran yang tidak konsisten. Analisis celah ini penting agar perbaikan ditujukan pada akar masalah kelembagaan, bukan sekadar memperbarui dokumen.", "misconception": "Menganggap masalah implementasi selalu karena dokumen kurang baik; sering kali dokumen baik namun penegakan dan koordinasi yang gagal."},
            {"id": "I-02-t6-s5", "titleId": "Komitmen Agenda Kota Baru", "explanationId": "Agenda Kota Baru yang lahir dari Habitat III memandu kota menuju pembangunan inklusif, aman, tangguh, dan berkelanjutan. Komitmen internasional ini menginspirasi standar perencanaan nasional, misalnya penekanan pada aksesibilitas, hunian terjangkau, dan ketahanan iklim.", "misconception": "Menganggap Agenda Kota Baru hanya dokumen diplomasi; banyak negara menerjemahkannya menjadi pedoman praktis perencanaan kota yang mengikat."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Proyeksi penduduk dan kebutuhan lahan", "task": "Hitung proyeksi penduduk kecamatan pilihan dengan metode geometris dan komponen, turunkan kebutuhan lahan hunian dan fasilitas berstandar, lalu bandingkan dengan pasokan lahan yang tersedia."},
    {"title": "Digitalisasi peta zonasi", "task": "Digitalkan sebagian peta zonasi kota ke dalam QGIS beserta tabel atribut KDB, KDH, dan KLB, kemudian hasilkan peta tematik yang menyoroti zona dengan kontrol paling ketat."},
    {"title": "Penilaian perbandingan skenario", "task": "Susun dua skenario pengembangan kawasan dengan kombinasi kebijakan berbeda, nilai dampaknya dengan matriks kriteria transparan, dan presentasikan rekomendasi yang dapat dipertahankan."},
    {"title": "Observasi Musrenbang nyata", "task": "Amati satu Musrenbang kelurahan sungguhan, catat mekanisme saringan usulan dan dinamika kekuasaan dalam rapat, kemudian evaluasi kualitas partisipasi menggunakan tangga partisipasi."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan model perencanaan rasional komprehensif dan inkrementalisme Lindblom, beserta kelemahan utama masing-masing.", "type": "konsep"},
    {"q": "Diberikan data penduduk kecamatan selama beberapa sensus, hitung proyeksi penduduk dengan metode geometris dan tentukan kebutuhan lahan hunian menggunakan standar yang diberikan.", "type": "numerik"},
    {"q": "Jelaskan fungsi KDB, KDH, dan KLB dalam peraturan zonasi, dan mengapa ketiganya harus dibaca bersama saat menilai kepadatan kawasan.", "type": "konsep"},
    {"q": "Diskusikan mengapa banyak RTRW baik di Indonesia gagal diimplementasikan, dan usulkan strategi perbaikan yang berpijak pada masalah kelembagaan.", "type": "esai"},
    {"q": "Bagaimana kaskade RPJPN-RPJMN-RPJMD berhubungan dengan hierarki RTRW-RDTR dalam praktik penyusunan rencana di sebuah kabupaten?", "type": "esai"}
]
d['commonMistakes'] = [
    "Menganggap perencanaan berarti membuat denah indah tanpa memahami proses politik dan kelembagaan di baliknya.",
    "Memperlakukan proyeksi penduduk sebagai ramalan pasti tanpa skenario dan rentang ketidakpastian.",
    "Menyusun kebutuhan lahan dari standar tanpa memeriksa stok lahan kosong dan potensi pengisian kembali kawasan terbangun.",
    "Menganggap Musrenbang selesai begitu rapat berakhir, tanpa menelusuri nasib usulan pada penyaringan tingkat berikutnya.",
    "Mengabaikan kapasitas infrastruktur ketika menetapkan KLB tinggi di kawasan yang jaringannya sudah kritis."
]
d['conceptualSummary'] = (
    "Perencanaan wilayah dan kota berdiri di atas dua kaki: gagasan dan teknik. Teori perencanaan menjelaskan bagaimana "
    "keputusan ruang dibuat dan untuk siapa, sedangkan analisis penduduk, lahan, dan infrastruktur menjamin rencana berdiri "
    "di atas angka yang dapat dipertanggungjawabkan. Kerangka Indonesia memaksa kedua kaki itu bertemu dalam kaskade "
    "perencanaan pembangunan dan hierarki penataan ruang yang mengikat sampai tingkat petak. Instrumen zonasi seperti KDB, "
    "KDH, dan KLB menerjemahkan rencana menjadi aturan yang bekerja, sementara Musrenbang menjaga legitimasi sosialnya. "
    "Kesadaran atas celah implementasi membuat perencana yang baik tidak berhenti pada dokumen, tetapi mengawal rencana "
    "sampai berubah menjadi ruang."
)
d['competenciesId'] = [
    "Menjelaskan dan membandingkan teori-teori utama perencanaan",
    "Menavigasi kerangka perencanaan pembangunan dan penataan ruang Indonesia",
    "Melakukan analisis penduduk, kebutuhan lahan, dan kapasitas",
    "Menyusun skema zonasi dan mengevaluasi implementasi rencana",
    "Memfasilitasi proses perencanaan partisipatif seperti Musrenbang"
]
d['finalCompetency'] = "Mahasiswa mampu menyusun dan mengawal rencana wilayah dan kota yang tepat secara teknis, sah secara kelembagaan, dan sah secara sosial dalam konteks Indonesia."

build('I-02', d)
