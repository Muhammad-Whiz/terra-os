# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Pembangunan Pedesaan mengkaji paradigma dan praktik perbaikan mata pencaharian perdesaan, dari pendekatan "
    "kebutuhan dasar dan pembangunan perdesaan terpadu hingga pendekatan partisipatif dan penggerakan komunitas. "
    "Mahasiswa menganalisis kemiskinan pedesaan dengan kerangka mata pencaharian berkelanjutan DFID, menelusuri "
    "perubahan agraria, ketenagaan lahan, dan reformasi agraria, serta mempelajari pembangunan desa Indonesia "
    "secara mendalam: dana desa berdasarkan UU 6/2014, warisan PNPM Mandiri, badan usaha milik desa BUMDes, dan "
    "pariwisata desa wisata. Materi menghubungkan infrastruktur pedesaan, sistem penyuluhan pertanian, dan "
    "keterkaitan desa-kota, termasuk konsep agropolitan yang diterapkan di kabupaten-kabupaten Indonesia, dan "
    "ditutup dengan sistem inovasi pedesaan serta metode evaluasi program pembangunan desa."
)
d['deepIntroduction'] = (
    "Desa tidak pernah menjadi objek yang diam: penduduknya bergerak ke kota dan kembali, lahannya berubah "
    "fungsi, dan kebutuhannya ikut modern. Sejarah pembangunan pedesaan adalah sejarah cara negara memandang "
    "desa, dari objek penerima bantuan yang dipilih pakar, menjadi subjek yang menentukan prioritasnya sendiri "
    "melalui partisipasi dan dana yang langsung menurun ke tingkat desa. Memahami pergeseran paradigma ini "
    "penting karena cara memandang desa menentukan cara merancang program, dan program yang salah paradigma "
    "selalu gagal sebelum dana bergerak.\n\n"
    "Indonesia menjadi ruang belajar yang kaya. Reformasi kelembagaan desa melalui UU 6/2014 memberi desa hak "
    "menyelenggarakan pemerintahan dan pengelolaan dana yang jauh lebih besar, melanjutkan warisan gerakan "
    "pemberdayaan PNPM Mandiri dan pendahulunya. Badan usaha milik desa dan desa wisata menguji apakah desa "
    "mampu menjanakan ekonomi lokal, sementara penyuluhan pertanian dan infrastruktur pedesaan menunjukkan "
    "peran negara yang tidak tergantikan. Modul ini melatih mahasiswa membaca mata pencaharian desa dengan "
    "kerangka DFID, membaca perubahan agraria secara kritis, dan merancang program desa yang partisipatif serta "
    "dapat dievaluasi, bukan sekadar dicanangkan."
)
d['objectivesId'] = [
    "Membandingkan paradigma pembangunan pedesaan dari kebutuhan dasar hingga penggerakan komunitas",
    "Menganalisis kemiskinan pedesaan dengan kerangka mata pencaharian berkelanjutan",
    "Mengevaluasi mekanisme Dana Desa, sejarah PNPM, dan BUMDes",
    "Menilai sistem infrastruktur pedesaan dan penyuluhan pertanian",
    "Menerapkan konsep agropolitan dan keterkaitan desa-kota pada kabupaten",
    "Merancang program pembangunan desa yang partisipatif"
]
d['prerequisitesId'] = ["Geografi Manusia", "Pengantar Studi Pembangunan"]
d['conceptsId'] = [
    {"term": "Kerangka mata pencaharian berkelanjutan", "en": "Sustainable livelihoods framework", "def": "Kerangka DFID yang membaca mata pencaharian rumah tangga melalui lima modal manusia, sosial, fisik, alam, dan finansial, dipengaruhi konteks kerentanan dan lembaga."},
    {"term": "Dana Desa", "en": "Dana Desa village fund", "def": "Anggaran yang dialokasikan langsung kepada desa berdasarkan UU 6/2014 untuk mendanai pembangunan dan pemberdayaan yang diprioritaskan lewat musyawarah desa."},
    {"term": "BUMDes", "en": "BUMDes village enterprises", "def": "Badan usaha milik desa yang dirancang mengelola unit usaha komersial desa untuk menggerakkan ekonomi lokal dan menambah pendapatan asli desa."},
    {"term": "PNPM Mandiri", "en": "PNPM Mandiri", "def": "Program Nasional Pemberdayaan Masyarakat yang menjadi puncak program penggerakan komunitas di Indonesia dengan dana blok langsung ke komunitas sebelum berubah menjadi Dana Desa."},
    {"term": "Konsep agropolitan", "en": "Agropolitan concept", "def": "Konsep pembangunan kawasan yang menjadikan kota kecil sebagai pusat layanan pengembangan pertanian desa sekitarnya sehingga desa dan kota tumbuh bersama."},
    {"term": "Pendekatan kebutuhan dasar", "en": "Basic needs approach", "def": "Paradigma pembangunan yang menempatkan pemenuhan kebutuhan dasar seperti pangan, kesehatan, dan pendidikan sebagai tujuan utama program pembangunan."},
    {"term": "Reformasi agraria", "en": "Reformasi agraria", "def": "Kebijakan penyusunan ulang hubungan masyarakat dengan lahan melalui redistribusi dan pengakuan hak yang bertujuan pemerataan akses atas tanah."},
    {"term": "Penyuluh pertanian", "en": "Penyuluh pertanian", "def": "Juru penyuluh yang mempertemukan pengetahuan teknis pertanian dengan petani di lapangan, menjadi jembatan inovasi, informasi pasar, dan organisasi petani."},
    {"term": "Penggerakan komunitas", "en": "Community-driven development", "def": "Model program yang menyerahkan keputusan dan pengelolaan dana kepada komunitas sendiri sehingga pemberdayaan menjadi inti program, bukan efek samping."}
]
d['theoriesId'] = [
    "Pembangunan partisipatif Chambers",
    "Kerangka mata pencaharian DFID",
    "Difusi inovasi Rogers",
    "Model dwi sektor Lewis",
    "Pendekatan agropolitan Friedmann-Douglass"
]
d['applicationsId'] = [
    "Mengevaluasi proyek Dana Desa dengan metrik mata pencaharian",
    "Merancang skema agropolitan untuk kabupaten hortikultura",
    "Latihan pengembangan model bisnis BUMDes",
    "Pemetaan kemiskinan dan sasaran desa"
]
d['indonesiaExamples'] = [
    {"title": "Dana Desa berdasarkan UU 6/2014", "location": "Seluruh desa di Indonesia", "detail": "UU 6/2014 menempatkan desa sebagai kesatuan masyarakat hukum yang mengelola Dana Desa untuk pembangunan dan pemberdayaan sesuai prioritas musyawarah desa. Perubahan terbesarnya bukan jumlah uang, melainkan pergeseran logika: desa tidak lagi menjadi objek program pakar, melainkan pengambil keputusan atas prioritasnya sendiri."},
    {"title": "Warisan PNPM Mandiri dan pendahulunya", "location": "Kabupaten/kota di seluruh Indonesia", "detail": "PNPM Mandiri melanjutkan program pembangunan desa yang memblok dana langsung kepada komunitas untuk proyek yang dipilih musyawarah. Warisan kelembagaan seperti kelompok masyarakat dan bantuan pemberdaya tetap terasa pada praktik desa hingga hari ini, terutama dalam budaya musyawarah alokasi dana."},
    {"title": "Desa wisata Nglanggeran", "location": "Gunungkidul, Daerah Istimewa Yogyakarta", "detail": "Desa wisata Nglanggeran mengembangkan pariwisata berbasis komunitas di kawasan Gunung Api Purba dan perkebunan, dengan masyarakat lokal menjadi pengelola layanan wisata. Kasus ini memperlihatkan bagaimana desa bisa menjanakan ekonomi tanpa kehilangan kendali atas sumber dayanya, sekaligus menuntut kelembagaan yang rapi agar manfaat menyebar."},
    {"title": "Agropolitan di kabupaten Jawa Timur", "location": "Antara lain Kabupaten Malang, Jawa Timur", "detail": "Konsep agropolitan diuji di beberapa kabupaten Jawa Timur dengan menjadikan kota kecil pusat layanan pengembangan pertanian desa sekitarnya, dari perbenihan hingga pemasaran. Pengalaman ini mengajarkan bahwa hubungan desa-kota tidak harus menjadi hubungan penghisapan, tetapi bisa dirancang menjadi hubungan yang saling menguatkan."}
]
d['internationalExample'] = (
    "Gerakan One Village One Product yang lahir di Prefektur Oita, Jepang, mendorong setiap desa mengembangkan "
    "satu produk unggulan dengan dukungan pelatihan dan pemasaran. Gagasan ini diadopsi banyak negara berkembang "
    "termasuk Indonesia dalam program berbasis produk lokal, dan menjadi contoh klasik strategi pembangunan "
    "pedesaan yang membangun dari keunggulan yang sudah ada di desa."
)
d['topics'] = [
    {
        "topic_id": "I-05-t1",
        "titleId": "Paradigma Pembangunan Pedesaan",
        "introId": "Cara negara memandang desa menentukan bentuk programnya. Topik ini menelusuri pergeseran paradigma dari pendekatan kebutuhan dasar hingga penggerakan komunitas beserta kritiknya.",
        "subtopics": [
            {"id": "I-05-t1-s1", "titleId": "Pendekatan kebutuhan dasar", "explanationId": "Pendekatan kebutuhan dasar menempatkan pemenuhan pangan, kesehatan, pendidikan, dan air bersih sebagai ukuran utama keberhasilan pembangunan. Pendekatan ini menggeser fokus dari agregat ekonomi menuju kesejahteraan langsung masyarakat miskin.", "misconception": "Menganggap pendekatan kebutuhan dasar sudah usang; prinsip pemenuhan pelayanan dasar tetap menjadi fondasi banyak program hingga kini."},
            {"id": "I-05-t1-s2", "titleId": "Program pembangunan perdesaan terpadu", "explanationId": "Program terpadu berusaha menggabungkan infrastruktur, pertanian, kesehatan, dan kredit dalam satu paket wilayah. Dalam praktik, program terpadu sering gagal karena terlalu kompleks untuk lembaga lokal dan tergantung donor eksternal.", "misconception": "Menganggap program terpadu otomatis lebih baik; kedalaman program yang lebih menentukan keberhasilan daripada luasnya cakupan."},
            {"id": "I-05-t1-s3", "titleId": "Belokan partisipatif (Chambers)", "explanationId": "Chambers menggeser pertanyaan pembangunan dari melakukan bagi penduduk miskin menjadi belajar bersama penduduk miskin, melalui teknik seperti PRA dan pendekatan yang menjadikan warga analis perkembangan sendiri. Belokan ini mengubah peran perencana dari pengarah menjadi fasilitator.", "misconception": "Menganggap partisipasi hanya teknik pengumpulan data; bagi Chambers, partisipasi adalah pergeseran kekuasaan atas pengetahuan dan keputusan."},
            {"id": "I-05-t1-s4", "titleId": "Penggerakan komunitas", "explanationId": "Penggerakan komunitas menyerahkan keputusan dan pengelolaan dana kepada komunitas melalui musyawarah, dengan dukungan fasilitasi dan transparansi. Model ini terbukti mampu melayani kebutuhan nyata yang sering terlewat oleh program berbasis pakar.", "misconception": "Menganggap model komunitas berarti negara keluar; peran negara bergeser menjadi penyedia aturan, fasilitasi, dan pengawasan kualitas."},
            {"id": "I-05-t1-s5", "titleId": "Kritik terhadap modernisasi dari atas", "explanationId": "Kritik atas pendekatan modernisasi menyoroti program yang ditentukan pusat tanpa memahami keragaman lokal, yang menganggap desa seragam, dan yang mengukur keberhasilan dari fisik semata. Kritik ini menjadi dasar tuntutan desain program yang responsif konteks.", "misconception": "Menganggap kritik ini menolak pembangunan sama sekali; kritik ditujukan pada cara program dirancang, bukan pada kebutuhan pembangunan itu sendiri."}
        ]
    },
    {
        "topic_id": "I-05-t2",
        "titleId": "Kemiskinan Pedesaan dan Mata Pencaharian",
        "introId": "Kemiskinan desa bukan sekadar angka pendapatan, melainkan kerentanan yang menyeluruh. Topik ini melatih cara membaca mata pencaharian desa dengan kerangka DFID dan alat analisisnya.",
        "subtopics": [
            {"id": "I-05-t2-s1", "titleId": "Pentagon mata pencaharian DFID", "explanationId": "Kerangka DFID membaca aset rumah tangga melalui lima modal: manusia, sosial, fisik, alam, dan finansial. Pentagon ini mencegah analisis terjebak pada uang semata, karena kemiskinan sering diakarkan pada hilangnya aset sosial atau alam yang tidak terlihat dalam angka pendapatan.", "misconception": "Menganggap modal hanya berarti uang; di desa, modal sosial seperti kepercayaan dan gotong royong sering lebih menentukan daya tahan daripada tabungan."},
            {"id": "I-05-t2-s2", "titleId": "Konteks kerentanan dan guncangan", "explanationId": "Konteks kerentanan meliputi guncangan seperti gagal panen, kekeringan, harga jatuh, serta tren seperti migrasi dan perubahan iklim. Analisis yang baik memetakan apa yang mengancam mata pencaharian sebelum merancang program yang membangun aset.", "misconception": "Menganggap program pembangunan netral terhadap guncangan; program yang tidak siap kerentanan bisa lenyup saat guncangan datang."},
            {"id": "I-05-t2-s3", "titleId": "Diversifikasi mata pencaharian (Ellis)", "explanationId": "Ellis menunjukkan rumah tangga desa jarang menggantungkan hidup pada satu sumber, melainkan mendiversifikasi pekerjaan, usaha, dan migrasi untuk mengurangi risiko. Diversifikasi bukan tanda gagal bertani, melainkan strategi rasional menghadapi ketidakpastian.", "misconception": "Menganggap diversifikasi berarti meninggalkan pertanian; kebanyakan rumah tangga mempertahankan pertanian sambil menambah sumber lain."},
            {"id": "I-05-t2-s4", "titleId": "Musiman dan strategi bertahan", "explanationId": "Kalender musim menentukan gelombang kerja, pendapatan, dan belanja rumah tangga desa, sehingga strategi bertahan seperti meminjam, menjual ternak kecil, dan bekerja serabutan timbul pada saat sulit. Membaca pola musiman penting agar program datang pada waktu yang tepat.", "misconception": "Menganggap pola belanja rumah tangga stabil sepanjang tahun; desa mengalami masa tenggang yang memengaruhi kesehatan, sekolah, dan utang."},
            {"id": "I-05-t2-s5", "titleId": "Mengukur kemiskinan desa dengan data BPS", "explanationId": "Data kemiskinan BPS dari Susenas memungkinkan pemetaan kemiskinan sampai tingkat kabupaten dan pendugaan tingkat kabupaten/kota. Perencanaan desa perlu memadukan angka statistik dengan pemetaan kesejahteraan lokal karena kemiskinan desa sangat beragam secara ruang.", "misconception": "Menganggap angka kemiskinan kabupaten mewakili seluruh desa; kondisi kemiskinan antar desa dalam satu kabupaten bisa sangat berbeda."}
        ]
    },
    {
        "topic_id": "I-05-t3",
        "titleId": "Perubahan Agraria",
        "introId": "Desa hidup di atas lahan, dan siapa menguasai lahan menentukan siapa mendapatkan manfaat pembangunan. Topik ini membahas struktur agraria, warisan Revolusi Hijau, dan reformasi agraria.",
        "subtopics": [
            {"id": "I-05-t3-s1", "titleId": "Ketenagaan lahan dan struktur agraria", "explanationId": "Struktur agraria mencakup siapa memiliki, menggarap, dan menyewa lahan, termasuk pola lahan sempit yang mendominasi desa Jawa dan lahan luas di luar Jawa. Struktur ini menentukan distribusi manfaat dari setiap program pembangunan desa.", "misconception": "Menganggap program produksi netral terhadap struktur agraria; manfaat program sering mengalir ke pemilik lahan lebih dahulu."},
            {"id": "I-05-t3-s2", "titleId": "Warisan Revolusi Hijau", "explanationId": "Paket Revolusi Hijau membawa bibit unggul, pupuk, dan irigasi yang menaikkan produksi pangan, sekaligus meninggalkan ketergantungan input, utang petani, dan kesenjangan antar petani. Warisan ini masih terasa pada struktur penyuluhan dan kelembagaan pertanian Indonesia.", "misconception": "Menganggap Revolusi Hijau hanya cerita sukses produksi; sisi ketergantungan dan kelembagaannya sama penting dipelajari."},
            {"id": "I-05-t3-s3", "titleId": "Reformasi agraria", "explanationId": "Reformasi agraria mencakup redistribusi lahan dan penataan aset serta akses, dengan tujuan pemerataan kepemilikan dan kepastian hak bagi petani miskin. Implementasinya bergantung pada data hak, kemauan politik, dan kelembagaan yang bersih.", "misconception": "Menganggap reformasi agraria selesai dengan distribusi sertifikat; penataan akses, kredit, dan pasar sama pentingnya bagi keberhasilan."},
            {"id": "I-05-t3-s4", "titleId": "Konsolidasi lahan", "explanationId": "Konsolidasi lahan mengatur ulang kepingan petak yang terpecah menjadi susunan yang lebih efisien dengan partisipasi pemilik. Di Indonesia, konsolidasi dipakai baik untuk pertanian maupun pengembangan permukiman yang lebih tertib.", "misconception": "Menganggap konsolidasi berarti pengambilan lahan; konsolidasi mempertahankan hak pemilik, hanya menata ulang letak petaknya."},
            {"id": "I-05-t3-s5", "titleId": "Komodifikasi dan migrasi desa-kota", "explanationId": "Tanah dan tenaga kerja desa semakin masuk pasar, dengan lahan terjual ke investor dan pemuda berpindah ke kota untuk mencari penghasilan. Komodifikasi dan migrasi saling menguatkan, membentuk desa yang tetap terhubung ekonomi kota melalui kiriman dan kunjungan.", "misconception": "Menganggap migrasi selalu merusak desa; kiriman uang migran sering menjadi sumber pendapatan penting bagi rumah tangga desa."}
        ]
    },
    {
        "topic_id": "I-05-t4",
        "titleId": "Pembangunan Desa Indonesia",
        "introId": "Topik ini masuk ke lembaga desa Indonesia: Dana Desa, warisan PNPM, BUMDes, desa wisata, dan musyawarah desa sebagai jantung prosesnya.",
        "subtopics": [
            {"id": "I-05-t4-s1", "titleId": "Dana Desa UU 6/2014", "explanationId": "UU 6/2014 menetapkan desa sebagai kesatuan masyarakat hukum dan memberi Dana Desa yang dikelola lewat APBDes dengan prioritas dari musyawarah desa. Perubahan ini menurunkan keputusan ke tingkat desa namun juga menuntut kapasitas administrasi dan pengawasan yang tinggi.", "misconception": "Menganggap Dana Desa otomatis memperbaiki kesejahteraan; keberhasilan bergantung pada kualitas perencanaan, pelaksanaan, dan pengawasan di desa."},
            {"id": "I-05-t4-s2", "titleId": "Sejarah PNPM Mandiri dan KDP", "explanationId": "PNPM Mandiri melanjutkan gerakan komunitas yang dimulai dari KDP, dengan dana blok, musyawarah terbuka, dan fasilitasi yang menekankan transparansi. Pengalaman lembaga seperti kelompok masyarakat kemudian menurun ke praktik desa ketika program berubah menjadi Dana Desa.", "misconception": "Menganggap PNPM hanya program bantuan fisik; komponen pemberdayaan dan kelembagaan komunitas justru warisan terpentingnya."},
            {"id": "I-05-t4-s3", "titleId": "Badan usaha milik desa BUMDes", "explanationId": "BUMDes mengelola usaha komersial desa, dari simpan pinjam, warung serba ada, hingga unit distribusi, untuk menggerakkan ekonomi lokal dan menambah pendapatan asli desa. Keberhasilan BUMDes sangat bergantung pada tata kelola, kelayakan usaha, dan pemisahan kas desa dengan kas usaha.", "misconception": "Menganggap setiap desa wajib punya BUMDes yang sukses; unit usaha harus didasarkan kelayakan pasar, bukan kewajiban administratif."},
            {"id": "I-05-t4-s4", "titleId": "Pariwisata desa wisata", "explanationId": "Desa wisata mengemas budaya, alam, dan aktivitas pertanian menjadi produk wisata yang dikelola komunitas, seperti yang berkembang di Yogyakarta, Bali, dan Jawa Barat. Model ini menjanjikan pendapatan berbasis keunggulan lokal, tetapi menuntut kelembagaan agar manfaat tidak mengalir ke perantara luar.", "misconception": "Menganggap desa wisata cocok untuk semua desa; tanpa atraksi nyata, aksesibilitas, dan kelembagaan, pariwisata hanya menjadi tuntutan beban administrasi."},
            {"id": "I-05-t4-s5", "titleId": "Musdes dan RPJMDes", "explanationId": "Musyawarah desa menghasilkan RPJMDes enam tahun dan RKPDes tahunan yang menjadi dasar penggunaan Dana Desa. Kualitas musyawarah menentukan seberapa jauh prioritas benar-benar mencerminkan kebutuhan warga, bukan hanya perencanaan formal.", "misconception": "Menganggap musyawarah desa selesai dalam satu rapat; musyawarah yang bermakna melibatkan persiapan data, dialog kelompok, dan penyaringan usulan yang adil."}
        ]
    },
    {
        "topic_id": "I-05-t5",
        "titleId": "Infrastruktur dan Penyuluhan",
        "introId": "Program desa bertumpu pada infrastruktur yang bekerja dan penyuluhan yang menghubungkan pengetahuan dengan petani. Topik ini membahas keduanya beserta persoalan pemeliharaan.",
        "subtopics": [
            {"id": "I-05-t5-s1", "titleId": "Jalan pedesaan dan sistem irigasi", "explanationId": "Jalan desa dan irigasi adalah fondasi ekonomi pedesaan yang menentukan biaya angkut hasil dan kepastian panen. Kualitas lebih penting daripada kuantitas: jalan yang cepat rusak dan irigasi tanpa perawatan membuat investasi publik hilang dalam beberapa tahun.", "misconception": "Menganggap pembangunan infrastruktur berakhir saat serah terima; nilai sebenarnya baru terwujud bila ada sistem pemeliharaan."},
            {"id": "I-05-t5-s2", "titleId": "Elektrifikasi dan penyediaan air bersih", "explanationId": "Elektrifikasi desa dan air bersih menentukan kesehatan, pendidikan, dan kesempatan usaha keluarga desa. Wilayah terpencil menuntut solusi yang berbeda seperti energi terbarukan dan pengelolaan air berbasis komunitas.", "misconception": "Menganggap solusi satu jenis cukup untuk semua desa; wilayah terpencil memerlukan pendekatan teknologi dan kelembagaan yang berbeda."},
            {"id": "I-05-t5-s3", "titleId": "Sistem penyuluhan pertanian", "explanationId": "Penyuluh pertanian menjadi jembatan antara pengetahuan teknis, kelembagaan, dan pasar dengan petani di lapangan. Efektivitasnya bergantung rasio penyuluh terhadap petani, dukungan operasional, dan kemampuan menyusun kelompok tani yang aktif.", "misconception": "Menganggap penyuluhan hanya sosialisasi teknologi; peran penyuluh modern mencakup pengorganisasian petani dan penyaluran informasi pasar."},
            {"id": "I-05-t5-s4", "titleId": "Layanan informasi desa", "explanationId": "Layanan informasi desa seperti pusat informasi dan layanan digital membantu warga mengakses data harga, layanan publik, dan administrasi. Digitalisasi desa menjanjikan efisiensi, tetapi menuntut kesiapan infrastruktur dan literasi agar tidak memperlebar kesenjangan.", "misconception": "Menganggap layanan digital menggantikan kebutuhan kehadiran petugas; banyak urusan desa tetap memerlukan bantuan personal bagi warga yang tidak akrab teknologi."},
            {"id": "I-05-t5-s5", "titleId": "Pemeliharaan dan pengelolaan komunitas", "explanationId": "Infrastruktur pedesaan bertahan hanya bila ada sistem pemeliharaan yang jelas, termasuk kontribusi komunitas, regu pemelihara, dan anggaran rutin. Pengalaman program menunjukkan desa yang dilibatkan sejak perencanaan lebih siap menjaga aset yang dibangun.", "misconception": "Menganggap pemeliharaan tanggung jawab pusat saja; peran komunitas dan kelembagaan lokal adalah kunci keberlanjutan aset desa."}
        ]
    },
    {
        "topic_id": "I-05-t6",
        "titleId": "Keterkaitan dan Inovasi Pedesaan",
        "introId": "Desa tidak hidup terisolasi: keterkaitan desa-kota, rantai nilai, dan inovasi menentukan arah pembangunannya. Topik ini menutup mata kuliah dengan konsep yang membaca desa dalam jaringan yang lebih luas.",
        "subtopics": [
            {"id": "I-05-t6-s1", "titleId": "Keterkaitan pembangunan desa-kota", "explanationId": "Keterkaitan desa-kota mencakup aliran barang, tenaga kerja, informasi, dan layanan antara desa dan pusat kegiatan terdekat. Kebijakan yang baik membangun keterkaitan yang saling menguatkan, bukan membiarkan aliran hanya berjalan sepihak dari desa ke kota.", "misconception": "Menganggap desa dan kota dua entitas terpisah; perencanaan yang baik melihat keduanya sebagai satu sistem yang saling bergantung."},
            {"id": "I-05-t6-s2", "titleId": "Konsep agropolitan dalam kebijakan Indonesia", "explanationId": "Agropolitan menjadikan kota kecil sebagai pusat layanan pengembangan pertanian desa sekitarnya, dari penyuluhan hingga pengolahan dan pemasaran. Konsep ini diuji di sejumlah kabupaten Indonesia sebagai cara menata keterkaitan desa-kota agar tidak sepihak.", "misconception": "Menganggap agropolitan cukup ditetapkan lewat regulasi; keberhasilan bergantung pada investasi layanan nyata di pusat dan keterkaitan dengan desa."},
            {"id": "I-05-t6-s3", "titleId": "Rantai nilai dan petani kecil", "explanationId": "Rantai nilai memetakan perjalanan produk desa dari hulu hingga pasar, menyingkap posisi tawar petani kecil dan titik nilai tambah yang bisa diambil. Peningkatan posisi petani memerlukan kelembagaan seperti koperasi atau kelompok yang mengelola pengolahan dan pemasaran bersama.", "misconception": "Menganggap produksi lebih banyak otomatis menaikkan pendapatan petani; tanpa penguatan posisi dalam rantai nilai, tambahan produksi justru menekan harga."},
            {"id": "I-05-t6-s4", "titleId": "Sistem inovasi pedesaan", "explanationId": "Sistem inovasi pedesaan memandang perubahan teknologi sebagai hasil interaksi petani, penyuluh, lembaga, dan pasar, bukan penurunan satu arah dari laboratorium. Pendekatan ini menuntut ruang belajar bersama dan penghargaan pada pengetahuan lokal.", "misconception": "Menganggap inovasi hanya datang dari pakar; banyak teknologi efektif di desa lahir dari percobaan dan penyesuaian petani sendiri."},
            {"id": "I-05-t6-s5", "titleId": "Desa digital dan e-commerce pedesaan", "explanationId": "Inisiatif desa digital dan e-commerce pedesaan membuka pasar bagi produk desa melalui platform daring beserta layanan logistik dan pembayaran digital. Kesuksesannya bergantung pada produk yang layak pasarkan, logistik yang mampu, dan literasi pelaku usaha desa.", "misconception": "Menganggap menyambung internet otomatis menaikkan pendapatan desa; nilai jual membutuhkan kualitas produk, kelembagaan, dan akses logistik."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Penilaian pentagon mata pencaharian", "task": "Dari data survei rumah tangga desa, susun penilaian lima modal mata pencaharian, identifikasi modal paling rapuh, dan usulkan intervensi yang menyangga kerentanan tersebut."},
    {"title": "Analisis alokasi APBDes", "task": "Baca dokumen APBDes dan laporan pelaksanaan sebuah desa selama dua tahun, klasifikasikan alokasi ke pembangunan, pemberdayaan, dan operasi, lalu nilai kesesuaiannya dengan prioritas RPJMDes."},
    {"title": "Pemetaan rantai nilai", "task": "Petakan rantai nilai satu produk desa pilihan dari hulu ke pasar, tandai titik nilai tambah dan hambatan, lalu usulkan kelembagaan yang memperkuat posisi petani."},
    {"title": "Kunjungan tinggal desa", "task": "Lakukan kunjungan tinggal ke desa pelaksana Dana Desa, ikuti proses musyawarah dan kunjungan proyek, lalu tulis analisis kualitas partisipasi dengan kerangka partisipasi yang dipelajari."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan paradigma pembangunan pedesaan berbasis pakar dan penggerakan komunitas, beserta implikasinya pada desain program.", "type": "konsep"},
    {"q": "Diberikan data rumah tangga desa, susun penilaian lima modal mata pencaharian dan hitung perubahan pendapatan rumah tangga antar musim berdasarkan tabel yang diberikan.", "type": "numerik"},
    {"q": "Mengapa BUMDes tidak selalu berhasil menggerakkan ekonomi desa? Sebutkan faktor kelembagaan yang menentukan.", "type": "konsep"},
    {"q": "Diskusikan pergeseran dari PNPM Mandiri ke Dana Desa: apa yang bertahan, apa yang berubah, dan apa risikonya bagi kualitas pemberdayaan.", "type": "esai"},
    {"q": "Rancang garis besar program pembangunan desa partisipatif untuk desa dengan basis perkebunan, mencakup perencanaan, pelaksanaan, dan indikator evaluasi.", "type": "esai"}
]
d['commonMistakes'] = [
    "Menganggap mengalirkan dana ke desa otomatis menyelesaikan kemiskinan tanpa memperhatikan kualitas perencanaan dan pengawasan.",
    "Membaca kemiskinan desa hanya dari pendapatan dan mengabaikan modal sosial dan kerentanan musiman.",
    "Menilai keberhasilan infrastruktur desa dari jumlah yang dibangun, bukan dari fungsi dan pemeliharaan.",
    "Menganggap partisipasi selesai begitu musyawarah diadakan, tanpa memeriksa siapa yang suaranya benar-benar terdengar.",
    "Menyalin skema agropolitan atau desa wisata antar wilayah tanpa menyesuaikan basis ekonomi dan kelembagaan lokal."
]
d['conceptualSummary'] = (
    "Pembangunan pedesaan telah berpindah dari menghadirkan bantuan bagi desa menjadi membangun kapasitas desa menentukan nasibnya "
    "sendiri. Kerangka mata pencaharian DFID menyediakan lensa untuk membaca aset dan kerentanan rumah tangga, sementara analisis "
    "agraria mengingatkan bahwa lahan dan hak menentukan distribusi manfaat. Pengalaman Indonesia, dari PNPM Mandiri hingga Dana "
    "Desa dan BUMDes, memperlihatkan bahwa kelembagaan lokal adalah penentu keberhasilan, bukan jumlah dana semata. Infrastruktur "
    "dan penyuluhan tetap fondasi yang tidak tergantikan, sedangkan keterkaitan desa-kota dan inovasi menentukan arah jangka "
    "panjang. Keterampilan yang dibutuhkan adalah merancang program yang partisipatif, memantau hasilnya, dan menolak pola yang "
    "memperlakukan desa seragam."
)
d['competenciesId'] = [
    "Membandingkan paradigma pembangunan pedesaan beserta bentuk programnya",
    "Menganalisis mata pencaharian desa dengan pentagon DFID",
    "Mengevaluasi mekanisme Dana Desa, PNPM, dan BUMDes",
    "Merancang intervensi infrastruktur dan penyuluhan pedesaan",
    "Menerapkan konsep agropolitan dan keterkaitan desa-kota pada kabupaten"
]
d['finalCompetency'] = "Mahasiswa mampu merancang dan mengevaluasi program pembangunan desa yang partisipatif, berpijak pada mata pencaharian nyata, dan berkelanjutan."

build('I-05', d)
