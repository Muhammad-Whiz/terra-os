# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Pengembangan Wilayah Berkelanjutan mengintegrasikan batas lingkungan dan tujuan sosial ke dalam strategi "
    "regional. Mahasiswa bekerja dengan kerangka pertumbuhan hijau dan pembangunan rendah karbon, struktur "
    "keruangan yang efisien sumber daya, serta konsep ekonomi sirkular, kemudian menerapkan perangkat perencanaan "
    "Indonesia berupa DDPL (daya dukung dan daya tampung lingkungan) dan KLHS sebagai penilaian lingkungan "
    "strategis. Mata kuliah mencakup penilaian daya dukung lingkungan regional, perencanaan regional berbasis "
    "ekosistem, keterkaitan perkotaan-perdesaan yang berkelanjutan, dan penilaian keberlanjutan rencana, dengan "
    "kasus Indonesia dari kabupaten gambut hingga ekonomi pulau kecil. Kerangka penilaian, sistem indikator, dan "
    "pemantauan mempersiapkan mahasiswa menjadikan pembangunan regional benar-benar berkelanjutan, bukan sekadar "
    "dinyatakan demikian dalam dokumen rencana."
)
d['deepIntroduction'] = (
    "Pembangunan regional yang mengabaikan batas lingkungan akhirnya memangkas pertumbuhannya sendiri: lahan "
    "rusak, air menipis, bencana meningkat, dan investasi mundur. Keberlanjutan bukan hiasan dalam dokumen "
    "rencana, melainkan batas yang menentukan apa yang mungkin. Pertanyaan intinya tidak lagi apakah wilayah "
    "harus berkelanjutan, tetapi bagaimana memasukkan batas lingkungan dan tujuan sosial ke dalam setiap keputusan "
    "keruangan, mulai dari penetapan kawasan, alokasi lahan, hingga desain program infrastruktur.\n\n"
    "Modul ini menempuh jalan dari konsep menuju perangkat yang benar-benar dipakai di Indonesia. Mahasiswa "
    "mengenal kerangka pertumbuhan hijau, agenda rendah karbon termasuk komitmen Indonesia dalam NDC dan agenda "
    "FOLU Net Sink, serta konsep ekonomi sirkular yang mengubah limbah menjadi sumber daya. Di sisi perangkat "
    "domestik, DDPL menjadi alat menghitung daya dukung dan daya tampung lingkungan kawasan, sedangkan KLHS "
    "menjadi pintu pemeriksaan keberlanjutan bagi rencana dan kebijakan. Kasus dari kabupaten gambut hingga pulau "
    "kecil menunjukkan bahwa setiap wilayah menghadapi dilema keberlanjutan yang berbeda, dan keterampilan akhir "
    "yang dituntut adalah membangun indikator serta sistem pemantauan yang membuat keberlanjutan dapat diuji."
)
d['objectivesId'] = [
    "Mengintegrasikan keberlanjutan lemah dan kuat ke dalam strategi regional",
    "Menerapkan kerangka pertumbuhan hijau dan pembangunan rendah karbon",
    "Melakukan penilaian DDPL daya dukung dan daya tampung lingkungan",
    "Menilai rencana regional melalui prosedur KLHS",
    "Merancang ekonomi sirkular dan struktur keruangan efisien sumber daya",
    "Membangun sistem indikator dan pemantauan keberlanjutan"
]
d['prerequisitesId'] = ["Perencanaan Regional", "Geografi Lingkungan", "Statistika"]
d['conceptsId'] = [
    {"term": "DDPL", "en": "DDPL (daya dukung dan daya tampung lingkungan)", "def": "Kemampuan lingkungan menanggung aktivitas manusia, yang dihitung melalui keseimbangan pasokan dan kebutuhan lahan serta air pada suatu kawasan."},
    {"term": "KLHS", "en": "KLHS strategic environmental assessment", "def": "Kajian Lingkungan Hidup Strategis, yaitu instrumen Indonesia untuk menguji keberlanjutan rencana dan kebijakan sebelum keputusan diambil."},
    {"term": "Pertumbuhan hijau", "en": "Green growth", "def": "Model pertumbuhan yang menaikkan pendapatan dan pekerjaan sambil menurunkan tekanan lingkungan, dengan investasi efisiensi dan teknologi bersih."},
    {"term": "Pembangunan rendah karbon", "en": "Low-carbon development", "def": "Strategi pembangunan yang mengurangi intensitas emisi per unit output melalui energi bersih, efisiensi, dan pengelolaan lahan serta hutan."},
    {"term": "Ekonomi sirkular", "en": "Circular economy", "def": "Model ekonomi yang menjaga material tetap berputar dalam penggunaan melalui penggunaan ulang, pemulihan, dan daur ulang, mengurangi pembuangan akhir."},
    {"term": "Triple bottom line", "en": "Triple bottom line", "def": "Kerangka menilai kinerja pembangunan melalui tiga pilar ekonomi, sosial, dan lingkungan secara bersamaan, bukan satu pilar yang mengorbankan yang lain."},
    {"term": "Layanan ekosistem", "en": "Ecosystem services", "def": "Manfaat yang diberikan ekosistem kepada manusia, dari penyediaan pangan dan air, pengaturan iklim dan banjir, hingga nilai budaya."},
    {"term": "Daya dukung", "en": "Carrying capacity", "def": "Batas kemampuan lingkungan menyokong jumlah penduduk dan aktivitas tanpa mengalami degradasi yang tidak dapat dipulihkan."},
    {"term": "Lokalisasi SDGs", "en": "SDGs localization", "def": "Penerjemahan tujuan pembangunan berkelanjutan global ke dalam target, program, dan indikator pada tingkat daerah."}
]
d['theoriesId'] = [
    "Definisi pembangunan berkelanjutan Brundtland",
    "Triple bottom line Elkington",
    "Ekonomi keadaan mantap Daly",
    "Jejak ekologis (Wackernagel dan Rees)",
    "Perdebatan keberlanjutan lemah versus kuat"
]
d['applicationsId'] = [
    "Menyusun indikator DDPL untuk sebuah kabupaten",
    "Penapisan KLHS atas draf RTRW",
    "Sketsa strategi koridor rendah karbon",
    "Pemetaan peluang ekonomi sirkular"
]
d['indonesiaExamples'] = [
    {"title": "Agenda FOLU Net Sink 2030", "location": "Kawasan hutan dan lahan nasional", "detail": "Indonesia menetapkan agenda FOLU Net Sink 2030 yang menargetkan sektor kehutanan dan penggunaan lahan mencapai penyerapan bersih emisi. Agenda ini menuntut kebijakan regional yang menyatukan konservasi hutan, penurunan kebakaran, dan pengembangan ekonomi lokal, sehingga menjadi ujian nyata integrasi keberlanjutan ke perencanaan wilayah."},
    {"title": "KLHS dalam penyusunan RTRW", "location": "Provinsi dan kabupaten/kota penyusun RTRW", "detail": "KLHS wajib dilakukan dalam penyusunan RTRW untuk memastikan rencana ruang mendukung keberlanjutan fungsi lingkungan hidup. Praktiknya memperlihatkan bagaimana penilaian lingkungan struktis dapat mengubah rencana: kawasan rawan disisihkan dari budidaya, kebutuhan kelembagaan ditambahkan, dan indikator keberlanjutan ditetapkan sejak awal."},
    {"title": "Kajian DDPL kabupaten", "location": "Kabupaten-kabupaten di Jawa dan luar Jawa", "detail": "Banyak kabupaten menyusun kajian DDPL untuk mengetahui apakah daya dukung lahan dan air masih menopang penduduk dan aktivitasnya. Hasil kajian sering menjadi dasar perdebatan mengenai arah perkembangan kabupaten: apakah menambah pangan, menahan konversi, atau mengubah struktur ekonomi agar lebih hemat lahan."},
    {"title": "Dilema pembangunan kawasan gambut", "location": "Kalimantan Tengah dan Riau", "detail": "Kawasan gambut di Kalimantan Tengah dan Riau menghadapi dilema klasik: permintaan lahan perkebunan dan permukiman menekan fungsi gambut yang menyimpan karbon dan mengatur air. Pengalaman penanganan kebakaran gambut menunjukkan bahwa pembangunan yang mengabaikan sifat lahan gambut berakhir mahal, sehingga keberlanjutan menjadi prasyarat ekonomi, bukan biaya tambahan."}
]
d['internationalExample'] = (
    "Uni Eropa mewajibkan penilaian lingkungan strategis melalui SEA Directive 2001/42/EC bagi rencana dan program "
    "publik, menjadi standar internasional yang paling mirip dengan KLHS Indonesia. Praktik sustainability appraisal "
    "di Inggris dan pengalaman SEA di negara anggota Uni Eropa sering dipakai sebagai pembanding untuk menilai "
    "seberapa jauh penilaian lingkungan struktis benar-benar mengubah rencana, bukan hanya menjadi lampiran."
)
d['topics'] = [
    {
        "topic_id": "I-09-t1",
        "titleId": "Integrasi Keberlanjutan",
        "introId": "Keberlanjutan membutuhkan definisi yang dapat dioperasikan. Topik ini menata kerangka dasar, dari keberlanjutan lemah dan kuat hingga lokalisasi SDGs dalam perencanaan Indonesia.",
        "subtopics": [
            {"id": "I-09-t1-s1", "titleId": "Keberlanjutan lemah versus kuat", "explanationId": "Keberlanjutan lemah memandang modal alam dapat digantikan modal buatan, sedangkan keberlanjutan kuat menghendaki stok modal alam kritis tetap terjaga. Pilihan filosofis ini menentukan apakah deforestasi bisa diterima selama ada kompensasi, atau justru ditolak karena fungsi ekosistem tidak dapat digantikan.", "misconception": "Menganggap keberlanjutan hanya soal kompensasi ekonomi; modal alam kritis seperti gambut dan hutan bakau tidak dapat digantikan."},
            {"id": "I-09-t1-s2", "titleId": "Triple bottom line", "explanationId": "Triple bottom line menuntut kinerja ekonomi, sosial, dan lingkungan dinilai bersamaan, mengingatkan bahwa pertumbuhan yang mengorbankan dua pilar lain bukan keberhasilan. Dalam praktik regional, kerangka ini menjadi dasar menyusun indikator yang seimbang antar pilar.", "misconception": "Menganggap tiga pilar dapat dijumlahkan menjadi satu skor; keberlanjutan lebih bermakna bila tiap pilar dilaporkan terpisah agar tukar-menukar terlihat."},
            {"id": "I-09-t1-s3", "titleId": "Lokalisasi SDGs dalam perencanaan Indonesia", "explanationId": "Lokalisasi SDGs menerjemahkan tujuan global ke dalam target dan program tingkat daerah, menghubungkan dokumen internasional dengan perencanaan pembangunan daerah. Kualitas lokalisasi bergantung ketersediaan data daerah dan kelembagaan yang menjadikan tujuan keberlanjutan bagian anggaran.", "misconception": "Menganggap SDGs hanya urusan pusat; tanpa penerjemahan ke dokumen daerah, target keberlanjutan tidak akan muncul dalam anggaran."},
            {"id": "I-09-t1-s4", "titleId": "Ekuitas antar generasi di wilayah", "explanationId": "Ekuitas antar generasi menuntut pembangunan kini tidak memangkas kesempatan generasi berikutnya, misalnya dengan menghabiskan akuifer atau menurunkan kesuburan lahan. Dalam perencanaan wilayah, prinsip ini dioperasionalkan melalui penilaian daya dukung dan batas pemanfaatan sumber daya.", "misconception": "Menganggap pertumbuhan kini berdiri sendiri; keputusan keruangan yang berani hari ini menjadi beban permanen bagi generasi berikutnya."},
            {"id": "I-09-t1-s5", "titleId": "Dari perencanaan pertumbuhan ke perencanaan keberlanjutan", "explanationId": "Pergeseran dari perencanaan pertumbuhan ke perencanaan keberlanjutan mengubah ukuran keberhasilan dari output ekonomi menjadi keseimbangan tiga pilar dan ketahanan. Perubahan ini menuntut kelembagaan perencanaan yang memasukkan kajian lingkungan sejak awal, bukan sesudah rencana jadi.", "misconception": "Menganggap keberlanjutan berarti menolak pertumbuhan; tujuannya mengubah arah pertumbuhan agar tidak memangkas dirinya sendiri."}
        ]
    },
    {
        "topic_id": "I-09-t2",
        "titleId": "Pertumbuhan Hijau dan Rendah Karbon",
        "introId": "Pertumbuhan hijau dan agenda rendah karbon mengubah arah investasi wilayah. Topik ini membahas kerangka, komitmen Indonesia, dan peluang sektor yang lahir.",
        "subtopics": [
            {"id": "I-09-t2-s1", "titleId": "Kerangka pertumbuhan hijau", "explanationId": "Kerangka pertumbuhan hijau mengarahkan investasi ke sektor dan teknologi yang menaikkan pendapatan sambil menurunkan tekanan lingkungan, seperti efisiensi energi dan transportasi bersih. Dalam perencanaan wilayah, kerangka ini menjadi dasar memilih sektor prioritas yang layak didorong.", "misconception": "Menganggap pertumbuhan hijau hanya urusan teknologi; kelembagaan, harga sumber daya, dan kebijakan insentif sama menentukannya."},
            {"id": "I-09-t2-s2", "titleId": "Pembangunan regional rendah karbon", "explanationId": "Pembangunan regional rendah karbon menurunkan intensitas emisi wilayah melalui struktur keruangan yang hemat perjalanan, energi bersih, dan pengelolaan lahan. Ukurannya bukan emisi absolut semata, melainkan emisi per unit output yang menunjukkan arah struktural.", "misconception": "Menganggap rendah karbon identik dengan menghentikan industri; tujuannya mengubah cara produksi dan struktur ruang, bukan menghentikan kegiatan."},
            {"id": "I-09-t2-s3", "titleId": "NDC Indonesia dan agenda FOLU Net Sink", "explanationId": "Komitmen Indonesia dalam NDC menetapkan target penurunan emisi nasional, dengan agenda FOLU Net Sink 2030 menjadikan sektor kehutanan dan lahan penyerap bersih. Agenda ini menuntut perencanaan daerah mengarahkan pemanfaatan lahan yang mendukung penurunan emisi dan penyerapan.", "misconception": "Menganggap target iklim hanya urusan pusat; pencapaian target bergantung keputusan pemanfaatan lahan di tingkat kabupaten."},
            {"id": "I-09-t2-s4", "titleId": "Potensi keruangan energi terbarukan", "explanationId": "Energi terbarukan sangat bergantung geografi: potensi panas bumi terkonsentrasi di jalur vulkanik, energi surya kuat di wilayah timur, dan energi air mengikuti sungai. Pemetaan potensi ini menjadi dasar menata sistem energi wilayah yang sesuai sumber daya lokal.", "misconception": "Menganggap solusi energi seragam untuk semua wilayah; keunggulan sumber daya terbarukan sangat berbeda antar kawasan."},
            {"id": "I-09-t2-s5", "titleId": "Pekerjaan hijau dan sektor baru", "explanationId": "Transisi hijau melahirkan pekerjaan baru di energi terbarukan, pengelolaan limbah, dan jasa efisiensi, sekaligus menggeser pekerjaan di sektor konvensional. Perencanaan wilayah perlu menyiapkan keterampilan tenaga kerja agar transisi tidak meninggalkan wilayah yang bergantung sektor lama.", "misconception": "Menganggap transisi hijau otomatis menghasilkan pekerjaan; peluang pekerjaan membutuhkan pelatihan, kelembagaan, dan permintaan yang nyata."}
        ]
    },
    {
        "topic_id": "I-09-t3",
        "titleId": "Struktur Keruangan Efisien Sumber Daya",
        "introId": "Bentuk kota dan wilayah menentukan penggunaan energi dan lahan. Topik ini membahas pilihan struktur keruangan yang hemat sumber daya dan ekonomi sirkular regional.",
        "subtopics": [
            {"id": "I-09-t3-s1", "titleId": "Pembangunan padat versus tersebar", "explanationId": "Pembangunan padat menghemat lahan, perjalanan, dan jaringan utilitas, sedangkan pembangunan tersebar menaikkan biaya infrastruktur dan emisi perjalanan. Namun kepadatan yang buruk kualitasnya menimbulkan masalah kesehatan dan ruang terbuka, sehingga kualitas padat menjadi kuncinya.", "misconception": "Menganggap kepadatan otomatis buruk; kepadatan yang tertata justru salah satu strategi utama efisiensi sumber daya perkotaan."},
            {"id": "I-09-t3-s2", "titleId": "Prinsip transit-oriented development", "explanationId": "Transit-oriented development mengonsentrasikan kepadatan dan kegiatan di sekitar simpul transportasi massal agar kebutuhan perjalanan terpenuhi tanpa mobil pribadi. Prinsip ini menyatukan perencanaan ruang dan transportasi menjadi satu keputusan keberlanjutan.", "misconception": "Menganggap TOD cukup membangun properti dekat stasiun; TOD menuntut desain lingkungan yang memudahkan berjalan kaki dan layanan yang lengkap."},
            {"id": "I-09-t3-s3", "titleId": "Aliran sumber daya kota-pedesaan", "explanationId": "Kota dan desa terhubung aliran pangan, air, material, dan energi yang sering sepihak: kota mengonsumsi, desa menyediakan. Mengelola aliran ini secara sadar, misalnya melalui pasar lokal dan daur ulang kompos, memperkuat keseimbangan dan mengurangi jejak lingkungan kota.", "misconception": "Menganggap kota dapat berdiri sendiri tanpa lingkungannya; jejak ekologis kota membentang jauh melampaui batas administratifnya."},
            {"id": "I-09-t3-s4", "titleId": "Simbiosis industri dan kawasan eco-industrial", "explanationId": "Simbiosis industri menghubungkan limbah satu pabrik menjadi bahan baku pabrik lain, sebagaimana diterapkan pada kawasan eco-industrial. Konsep ini mengubah limbah dari biaya pembuangan menjadi aliran bahan baku yang menurunkan biaya dan tekanan lingkungan.", "misconception": "Menganggap simbiosis industri terbentuk sendiri; kecocokan aliran material membutuhkan pemetaan peluang dan fasilitasi kelembagaan."},
            {"id": "I-09-t3-s5", "titleId": "Ekonomi sirkular regional", "explanationId": "Ekonomi sirkular regional mengorganisasi sirkulasi material pada skala wilayah, dari pengumpulan, pemulihan, hingga pasar material sekunder. Skala regional memungkinkan kelembagaan dan logistik sirkular yang tidak layak pada skala satu kota saja.", "misconception": "Menganggap sirkular hanya urusan daur ulang; sirkular mencakup desain produk, pemanjangan umur pakai, dan sistem pemulihan yang menyeluruh."}
        ]
    },
    {
        "topic_id": "I-09-t4",
        "titleId": "Daya Dukung dan Ekosistem",
        "introId": "Batas lingkungan dioperasionalkan melalui DDPL dan perencanaan berbasis ekosistem. Topik ini melatih perhitungan daya dukung dan strategi berbasis DAS.",
        "subtopics": [
            {"id": "I-09-t4-s1", "titleId": "DDPL: daya dukung dan daya tampung lingkungan", "explanationId": "DDPL menghitung kemampuan lingkungan menanggung aktivitas melalui perbandingan pasokan dan kebutuhan lahan serta air. Hasilnya menunjukkan kawasan berimbang atau terlampaui, menjadi dasar kebijakan pengendalian penduduk, konversi lahan, dan permintaan air.", "misconception": "Menganggap DDPL hanya perhitungan tanah; komponen air, kemampuan menampung limbah, dan kondisi kritis kawasan ikut menentukan hasilnya."},
            {"id": "I-09-t4-s2", "titleId": "Penilaian daya dukung lingkungan regional", "explanationId": "Penilaian regional menyusun daya dukung tiap satuan lahan dan air lalu mengagregasinya ke skala kabupaten atau provinsi. Analisis terpisah per satuan penting karena agregat bisa menyembunyikan satuan yang sudah terlampaui dengan satuan lain yang masih longgar.", "misconception": "Membaca rata-rata daya dukung regional sebagai keadaan semua satuan; kawasan kritis bisa tersembunyi di balik rata-rata."},
            {"id": "I-09-t4-s3", "titleId": "Perencanaan regional berbasis ekosistem", "explanationId": "Perencanaan berbasis ekosistem menempatkan fungsi ekosistem sebagai fondasi keputusan keruangan, misalnya menjaga koridor hewan dan daerah resapan sebelum menetapkan budidaya. Pendekatan ini mengubah ekosistem dari beban yang diabaikan menjadi aset yang dirancang.", "misconception": "Menganggap kawasan lindung cukup sebagai payung; fungsi ekosistem bekerja pada jaringan dan proses yang melintasi kawasan administratif."},
            {"id": "I-09-t4-s4", "titleId": "Strategi regional berbasis DAS", "explanationId": "Strategi berbasis DAS menyusun kebijakan sepanjang satuan daerah aliran sungai karena air, sedimentasi, dan banjir bergerak mengikuti DAS, bukan batas kabupaten. Koordinasi antardaerah di dalam DAS menjadi prasyarat keberhasilan strategi ini.", "misconception": "Menganggap pengelolaan banjir dapat diselesaikan satu kabupaten; perubahan di hulu memengaruhi hilir lintas batas."},
            {"id": "I-09-t4-s5", "titleId": "Degradasi lahan dan restorasi", "explanationId": "Degradasi lahan akibat deforestasi, erosi, dan penurunan kesuburan menurunkan daya dukung wilayah secara perlahan. Program restorasi seperti revegetasi dan pemulihan gambut membalik arah degradasi, namun menuntut waktu panjang dan kelembagaan yang berkelanjutan.", "misconception": "Menganggap restorasi selesai saat tanam selesai; keberhasilan diukur dari pemulihan fungsi ekosistem, bukan jumlah tanaman."}
        ]
    },
    {
        "topic_id": "I-09-t5",
        "titleId": "Kerangka Penilaian",
        "introId": "Keberlanjutan harus dinilai secara sistematis agar tidak menjadi slogan. Topik ini melatih KLHS, penilaian keberlanjutan rencana, dan indikator pemantauan.",
        "subtopics": [
            {"id": "I-09-t5-s1", "titleId": "KLHS sebagai penilaian lingkungan strategis", "explanationId": "KLHS menilai keberlanjutan rencana dan kebijakan sebelum keputusan diambil, dengan kemampuan mampu memengaruhi isi rencana karena dilakukan lebih awal daripada penilaian lingkungan proyek. Nilai KLHS bergantung pada integrasinya ke proses perencanaan, bukan sekadar kepatuhan dokumen.", "misconception": "Menganggap KLHS dokumen formalitas; nilai penilaian struktis justru terletak pada pengaruhnya terhadap pilihan dalam rencana."},
            {"id": "I-09-t5-s2", "titleId": "Penilaian keberlanjutan rencana", "explanationId": "Penilaian keberlanjutan mengeksaminasi rencana terhadap kriteria ekonomi, sosial, dan lingkungan secara sistematis, termasuk alternatif yang dipilih dan yang dibuang. Transparansi alternatif adalah syarat kejujuran penilaian, karena rencana selalu menyimpan tukar-menukar.", "misconception": "Menilai hanya rencana final; penilaian yang bermakna menyertakan alternatif yang ditolak beserta alasannya."},
            {"id": "I-09-t5-s3", "titleId": "Sistem indikator dan dasbor", "explanationId": "Sistem indikator keberlanjutan memilih ukuran yang mewakili tiga pilar, menetapkan baseline, dan menyusun dasbor pemantauan berkala. Indikator yang baik sedikit, jelas, dan terhubung keputusan, bukan panjang daftar yang tidak dibaca siapa pun.", "misconception": "Mengumpulkan indikator sebanyak mungkin; sistem yang terlalu besar menjadi mahal dan tidak digunakan dalam keputusan."},
            {"id": "I-09-t5-s4", "titleId": "Valuasi lingkungan dalam analisis biaya-manfaat", "explanationId": "Valuasi lingkungan memberi nilai ekonomi pada layanan ekosistem seperti pengaturan air dan penyimpanan karbon agar dimasukkan dalam analisis biaya-manfaat. Tanpa valuasi, manfaat lingkungan selalu tampak nol dan proyek ekstraktif selalu tampak lebih menguntungkan.", "misconception": "Menganggap nilai lingkungan tidak dapat dihitung; valuasi memang tidak sempurna, tetapi kehadirannya lebih baik daripada menganggap nol."},
            {"id": "I-09-t5-s5", "titleId": "Penilaian keberlanjutan partisipatif", "explanationId": "Penilaian partisipatif melibatkan masyarakat menimbang alternatif dan indikator keberlanjutan sehingga pilihan mencerminkan nilai lokal. Partisipasi juga meningkatkan legitimasi keputusan yang sering menyentuh cara hidup dan mata pencaharian warga.", "misconception": "Menganggap penilaian struktis cukup dilakukan pakar; keputusan yang menyentuh mata pencaharian membutuhkan dialog dengan yang terdampak."}
        ]
    },
    {
        "topic_id": "I-09-t6",
        "titleId": "Penerapan Kasus Indonesia",
        "introId": "Topik penutup menghadapkan seluruh perangkat pada kasus nyata Indonesia: KLHS RTRW, kajian kabupaten, strategi rendah karbon, gambut, dan pulau kecil.",
        "subtopics": [
            {"id": "I-09-t6-s1", "titleId": "KLHS dalam penyusunan RTRW", "explanationId": "KLHS dalam penyusunan RTRW menguji apakah rencana ruang mendukung keberlanjutan fungsi lingkungan hidup, dari fungsi lindung hingga pemanfaatan yang berkelanjutan. Pengalaman daerah menunjukkan KLHS paling efektif bila terlibat sejak penyusunan alternatif pola ruang, bukan sesudah draf jadi.", "misconception": "Menganggap KLHS selesai saat laporan diterima; hasil KLHS harus ditindaklanjuti dengan perubahan isi rencana dan indikator pemantauan."},
            {"id": "I-09-t6-s2", "titleId": "Kajian daya dukung kabupaten", "explanationId": "Kajian daya dukung kabupaten memperlihatkan keseimbangan lahan dan air terhadap penduduk serta aktivitas, sering memunculkan satuan kawasan yang sudah terlampaui. Implikasi kajiannya menuntut kebijakan konkret: pengendalian konversi, peningkatan produktivitas, atau pengaturan permintaan air.", "misconception": "Menyusun kajian DDPL tanpa rencana tindak lanjut; kajian yang tidak menghasilkan kebijakan hanya menjadi arsip."},
            {"id": "I-09-t6-s3", "titleId": "Strategi kabupaten rendah karbon", "explanationId": "Strategi kabupaten rendah karbon mengintegrasikan target penurunan emisi ke perencanaan daerah melalui pemanfaatan lahan, energi, dan transportasi. Tantangan utamanya adalah menyelaraskan target nasional dengan anggaran dan prioritas daerah yang sering berbeda.", "misconception": "Menganggap strategi rendah karbon bertentangan dengan tujuan pembangunan; desain yang baik mencari langkah yang menyatukan keduanya."},
            {"id": "I-09-t6-s4", "titleId": "Dilema pembangunan wilayah gambut", "explanationId": "Wilayah gambut menghadapi dilema: permintaan perkebunan dan permukiman menekan fungsi gambut yang menyimpan karbon dan mengatur air. Pengalaman kebakaran gambut menunjukkan biaya mengabaikan sifat lahan jauh lebih besar daripada biaya pemanfaatan yang sesuai, seperti perkebunan berpotensi pada gambut dangkal atau ekonomi berbasis hutan gambut.", "misconception": "Menganggap gambut hanya persoalan konservasi; gambut juga menyimpan peluang ekonomi bila dikelola sesuai karakteristiknya."},
            {"id": "I-09-t6-s5", "titleId": "Perencanaan pesisir dan pulau kecil", "explanationId": "Pulau kecil menghadapi batas daya dukung yang ketat: air tawar terbatas, lahan sempit, dan kerentanan iklim tinggi. Perencanaan pulau kecil menuntut kesatuan pengelolaan darat-laut, dari airtanah, terumbu, hingga pariwisata, agar pembangunan tidak memangkas fondasi hidupnya.", "misconception": "Menganggap pulau kecil dapat mengandalkan impor untuk semua kebutuhan; ketergantungan penuh meningkatkan kerentanan saat logistik terganggu."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Perhitungan daya dukung berbasis lahan", "task": "Hitung daya dukung lahan sebuah kabupaten menggunakan formula berbasis lahan dengan data yang diberikan, identifikasi satuan yang terlampaui, dan usulkan kebijakan koreksi."},
    {"title": "Konstruksi indikator keberlanjutan", "task": "Susun satu set indikator keberlanjutan untuk kabupaten pilihan yang seimbang antar tiga pilar, tetapkan baseline, dan desain dasbor pemantauan yang sederhana."},
    {"title": "Matriks perbandingan skenario", "task": "Bandingkan dua skenario pengembangan wilayah menggunakan matriks kriteria keberlanjutan, dokumentasikan tukar-menukar antar pilar, dan rekomendasikan skenario yang dapat dibela."},
    {"title": "Kunjungan kawasan eco-industrial atau fasilitas limbah", "task": "Kunjungi kawasan eco-industrial atau fasilitas pengolahan limbah terpadu, catat aliran material dan kelembagaan simbiosisnya, lalu tulis analisis peluang penerapan di wilayah lain."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan keberlanjutan lemah dan keberlanjutan kuat beserta implikasinya bagi kebijakan pemanfaatan lahan.", "type": "konsep"},
    {"q": "Diberikan data pasokan dan kebutuhan lahan serta air sebuah kabupaten, hitung indeks daya dukung dan tentukan status keberlanjutannya menurut kriteria yang diberikan.", "type": "numerik"},
    {"q": "Apa perbedaan penilaian lingkungan proyek dan KLHS, dan mengapa KLHS lebih efektif memengaruhi keputusan keruangan?", "type": "konsep"},
    {"q": "Diskusikan dilema pembangunan wilayah gambut di Indonesia dan usulkan strategi pemanfaatan yang sejalan dengan prinsip keberlanjutan kuat.", "type": "esai"},
    {"q": "Dari tabel manfaat dan biaya yang diberikan, masukkan nilai layanan ekosistem yang diberikan, lalu hitung ulang rasio biaya-manfaat proyek dan interpretasikan perubahan keputusannya.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menganggap keberlanjutan selesai dengan menuliskan tujuan dalam dokumen rencana tanpa indikator dan anggaran.",
    "Menghitung daya dukung regional dari rata-rata saja sehingga satuan kawasan yang terlampaui tersembunyi.",
    "Memperlakukan KLHS sebagai lampiran formal yang tidak mengubah isi rencana.",
    "Menganggap layanan ekosistem bernilai nol karena sulit diuang sehingga analisis biaya-manfaat bias terhadap proyek ekstraktif.",
    "Menyalin strategi rendah karbon antarwilayah tanpa memperhatikan struktur ekonomi dan sumber daya lokal."
]
d['conceptualSummary'] = (
    "Pengembangan wilayah berkelanjutan mengubah batas lingkungan dari catatan kaki menjadi fondasi keputusan keruangan. "
    "Kerangka keberlanjutan lemah versus kuat menetapkan pilihan nilai, sementara DDPL dan KLHS menjadi perangkat Indonesia yang "
    "mengoperasionalkannya dalam perencanaan wilayah. Pertumbuhan hijau, agenda rendah karbon termasuk FOLU Net Sink, dan ekonomi "
    "sirkular menunjukkan bahwa keberlanjutan dapat menjadi arah investasi, bukan hanya pembatasan. Kasus kabupaten gambut dan pulau "
    "kecil menegaskan bahwa setiap wilayah menghadapi dilema keberlanjutan yang berbeda dan membutuhkan jawaban yang berbeda. "
    "Keterampilan intinya adalah membangun indikator, dasbor, dan penilaian partisipatif yang membuat keberlanjutan dapat diuji "
    "sepanjang waktu."
)
d['competenciesId'] = [
    "Mengintegrasikan kriteria keberlanjutan ke strategi regional",
    "Melakukan penilaian daya dukung DDPL",
    "Menilai rencana melalui prosedur KLHS",
    "Merancang inisiatif pertumbuhan hijau dan rendah karbon regional",
    "Membangun sistem indikator pemantauan keberlanjutan"
]
d['finalCompetency'] = "Mahasiswa mampu merancang dan menilai strategi pembangunan regional yang keberlanjutannya dapat diuji melalui perangkat DDPL, KLHS, dan sistem indikator."

build('I-09', d)
