# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Pembangunan Keruangan mengkaji bagaimana pembangunan terdistribusi di ruang dan bagaimana struktur "
    "keruangan memberi umpan balik pada pertumbuhan. Mahasiswa mempelajari teori-teori klasik pembangunan "
    "keruangan, dari kutub pertumbuhan Perroux, kausalitas kumulatif Myrdal dengan efek menyebar dan menyerap, "
    "model inti-pinggiran Friedmann, hingga pertumbuhan tidak seimbang Hirschman, lalu mengujinya terhadap "
    "pengalaman Indonesia seperti koridor ekonomi MP3EI, program tol laut, warisan transmigrasi, dan ibu kota "
    "baru IKN Nusantara. Materi menjangkau pembangunan wilayah perbatasan, tata kelola metropolitan seperti "
    "Jabodetabek, instrumen kebijakan keruangan, serta perdebatan pemerataan versus efisiensi, kemudian "
    "melatih mahasiswa merumuskan, memantau, dan mengevaluasi strategi pembangunan keruangan wilayah dan koridor."
)
d['deepIntroduction'] = (
    "Peta pembangunan Indonesia tidak pernah rata: kegiatan ekonomi bergerombol di Jawa dan Sumatera timur, "
    "sementara kawasan timur berjuang mengejar dengan basis sumber daya yang berbeda. Geografi pembangunan "
    "keruangan mempelajari pola ini bukan untuk meratap, melainkan untuk memahami mekanismenya: mengapa kegiatan "
    "terkonsentrasi, bagaimana konsentrasi itu menular ke sekitar atau justru menyedot potensi pinggiran, dan "
    "kapan intervensi negara berhasil membalik arah kekuatan pasar. Teori kutub pertumbuhan, kausalitas kumulatif, "
    "dan inti-pinggiran memberi kosakata untuk membaca peta tersebut secara sistematis.\n\n"
    "Indonesia adalah laboratorium besar bagi teori-teori ini. Program MP3EI pernah membagi negeri menjadi enam "
    "koridor ekonomi, tol laut berusaha memangkas biaya logistik kepulauan, transmigrasi meninggalkan lanskap "
    "pemukiman baru di banyak provinsi, dan IKN Nusantara kini menguji gagasan bahwa pemindahan ibu kota dapat "
    "menata ulang geografi pembangunan. Modul ini melatih mahasiswa menilai program-program itu dengan indikator "
    "yang tepat, menimbang dilema pemerataan versus efisiensi, dan pada akhirnya merumuskan strategi keruangan "
    "yang dapat dipantau dan dievaluasi, bukan sekadar dicanangkan."
)
d['objectivesId'] = [
    "Menjelaskan teori struktur keruangan dari kutub pertumbuhan hingga inti-pinggiran",
    "Menganalisis efek menyebar dan menyerap pada wilayah-wilayah Indonesia",
    "Mengevaluasi strategi koridor MP3EI, tol laut, dan IKN Nusantara",
    "Menilai tantangan tata kelola wilayah perbatasan dan metropolitan",
    "Mendebatkan pilihan pemerataan versus efisiensi dalam desain kebijakan keruangan",
    "Merumuskan dan menilai opsi strategi pembangunan keruangan"
]
d['prerequisitesId'] = ["Analisis Wilayah", "Geografi Ekonomi", "Perencanaan Wilayah dan Kota"]
d['conceptsId'] = [
    {"term": "Kutub pertumbuhan", "en": "Growth pole", "def": "Konsentrasi industri penggerak dengan keterkaitan luas yang diyakini mampu menggerakkan pertumbuhan sektor dan wilayah di sekitarnya melalui efek menyebar."},
    {"term": "Efek menyebar dan menyerap", "en": "Spread and backwash effects", "def": "Efek menyebar adalah manfaat pembangunan inti yang menular ke pinggiran, sedangkan efek menyerap adalah penghisapan modal, tenaga kerja, dan peluang dari pinggiran menuju inti."},
    {"term": "Struktur inti-pinggiran", "en": "Core-periphery structure", "def": "Pola ruang pembangunan yang terbagi menjadi inti yang dominan dan pinggiran yang bergantung, diatur oleh arus investasi, keputusan, dan sumber daya yang mengalir sepihak."},
    {"term": "Koridor pembangunan", "en": "Development corridor", "def": "Susunan ruang pembangunan sepanjang poros infrastruktur yang menghubungkan pusat pertumbuhan sehingga arus barang dan investasi dapat mengalir lebih efisien."},
    {"term": "Pembalikan polarisasi", "en": "Polarization reversal", "def": "Fase ketika pertumbuhan mulai menyebar keluar dari inti yang padat menuju pinggiran, umumnya karena mahalnya lahan inti dan kematangan infrastruktur penghubung."},
    {"term": "Tol laut", "en": "Sea toll (tol laut)", "def": "Program pelayaran terjadwal antar pelabuhan untuk memangkas disparitas harga dan menghubungkan kawasan timur Indonesia dengan pasar utama sebagaimana tol jalan menghubungkan kota."},
    {"term": "IKN Nusantara", "en": "IKN Nusantara", "def": "Ibu kota negara baru di Kalimantan yang dirancang sebagai kota hutan berkelanjutan serta instrumen menata ulang beban pembangunan yang menumpuk di Pulau Jawa."},
    {"term": "Pemerataan keruangan", "en": "Spatial equity", "def": "Prinsip distribusi kesempatan dan pelayanan pembangunan yang adil antar wilayah, menjadi tolok ukur menimbang strategi yang cenderung menguntungkan wilayah tertentu."},
    {"term": "Tata kelola metropolitan", "en": "Metropolitan governance", "def": "Susunan kelembagaan yang mengoordinasikan perencanaan dan pelayanan pada kawasan metropolitan yang melintasi banyak batas administratif kota dan kabupaten."}
]
d['theoriesId'] = [
    "Teori kutub pertumbuhan Perroux",
    "Kausalitas kumulatif Myrdal",
    "Model inti-pinggiran Friedmann",
    "Pertumbuhan tidak seimbang Hirschman",
    "Perspektif sistem-dunia Wallerstein"
]
d['applicationsId'] = [
    "Mengevaluasi kinerja koridor MP3EI dengan data PDRB",
    "Menilai dampak tol laut pada pelabuhan Indonesia timur",
    "Menyusun usulan pembangunan perbatasan Kalimantan dan Papua",
    "Menganalisis koordinasi tata kelola metropolitan Jabodetabek"
]
d['indonesiaExamples'] = [
    {"title": "MP3EI dan enam koridor ekonomi", "location": "Nasional, enam koridor dari Sumatera hingga Papua", "detail": "MP3EI yang berlaku 2011 sampai 2025 membagi Indonesia menjadi enam koridor ekonomi dengan pusat-pusat kegiatan masing-masing. Program ini adalah penerapan terbesar gagasan koridor dan kutub pertumbuhan dalam kebijakan Indonesia, sekaligus pelajaran penting bahwa tanpa koordinasi implementasi yang kuat, pusat kegiatan yang direncanakan sulit menjadi penggerak nyata."},
    {"title": "IKN Nusantara sebagai proyek penataan ulang keruangan", "location": "Kalimantan Timur, kawasan Penajam Paser Utara dan Kutai Kartanegara", "detail": "Pemindahan ibu kota ke Kalimantan dirancang untuk meredakan beban Jakarta dan menggeser pusat gravitasi pembangunan. IKN menguji apakah investasi publik sebesar itu mampu memancing efek menyebar ke ekonomi Kalimantan, atau hanya menciptakan inti baru yang menyerap sumber daya sekitarnya."},
    {"title": "Tata kelola Jabodetabek yang melintasi banyak batas", "location": "Jabodetabek, meliputi Jakarta dan sekitarnya", "detail": "Jabodetabek adalah kawasan metropolitan yang kegiatan ekonominya melampaui batas administratif banyak kota dan kabupaten sekaligus. Keberadaan lembaga koordinasi seperti BPTJ memperlihatkan sulitnya pemerintahan metropolitan di Indonesia karena wewenang tetap terpecah antar daerah."},
    {"title": "Tol laut menghubungkan kawasan timur", "location": "Rute pelayaran antar pelabuhan Indonesia timur", "detail": "Program tol laut menetapkan pelayaran terjadwal dari pelabuhan utama Sumatera dan Jawa menuju pelabuhan timur seperti Sorong dan Kupang. Tujuannya memangkas disparitas harga barang yang lama menjadi permasalahan klasik geografi kepulauan Indonesia."}
]
d['internationalExample'] = (
    "Program Interreg Uni Eropa mendanai kerja sama lintas batas antar negara anggota untuk meredam hambatan "
    "perbatasan, contoh nyata kebijakan pembangunan keruangan lintas yurisdiksi. Pengalaman koridor "
    "transportasi dan kawasan metropolitan lintas batas di Eropa sering dipakai sebagai pembanding untuk kasus "
    "Jabodetabek dan kerja sama perbatasan Indonesia-Malaysia."
)
d['topics'] = [
    {
        "topic_id": "I-03-t1",
        "titleId": "Ruang dan Pembangunan",
        "introId": "Sebelum membahas teori, mahasiswa perlu menata cara memandang hubungan ruang dan pembangunan: ruang sebagai panggung atau sebagai aktor, dan pada skala mana hubungan itu dianalisis.",
        "subtopics": [
            {"id": "I-03-t1-s1", "titleId": "Struktur keruangan versus proses keruangan", "explanationId": "Struktur keruangan adalah keadaan sebaran kegiatan pada satu titik waktu, sedangkan proses keruangan adalah kekuatan yang mengubah sebaran itu, seperti migrasi dan investasi. Analisis yang baik membaca keduanya: struktur yang tampak adalah jejak proses yang berjalan.", "misconception": "Menganggap peta sebaran sudah cukup untuk memahami pembangunan; tanpa proses, peta hanya foto sekilas yang mudah disalahartikan."},
            {"id": "I-03-t1-s2", "titleId": "Pendekatan pembangunan teritorial dan fungsional", "explanationId": "Pendekatan teritorial mengelola pembangunan menurut kesatuan ruang yang utuh, sedangkan pendekatan fungsional mengelola menurut jaringan keterkaitan sektor atau koridor. Kebijakan modern umumnya menggabungkan keduanya karena wilayah hidup dalam kedua logika itu sekaligus.", "misconception": "Menganggap kedua pendekatan saling meniadakan; pilihan pendekatan seharusnya menyesuaikan objek kebijakan, bukan paham yang dipegang perencana."},
            {"id": "I-03-t1-s3", "titleId": "Skala dari desa hingga nasional", "explanationId": "Masalah keruangan muncul pada semua skala, dari desa yang kehilangan pemuda karena migrasi, hingga negara yang menghadapi kesenjangan pulau. Teori dan instrumen yang tepat berbeda antar skala, sehingga penentuan skala analisis adalah keputusan metodologis yang serius.", "misconception": "Menganggap kebijakan satu skala cukup menyelesaikan masalah; masalah keruangan biasanya menuntut koordinasi lintas skala."},
            {"id": "I-03-t1-s4", "titleId": "Ruang sebagai pembatas dan sebagai sumber daya", "explanationId": "Ruang dapat menjadi pembatas, misalnya jarak dan medan yang menaikkan biaya, sekaligus sumber daya berupa lokasi, sumber alam, dan aglomerasi. Strategi pembangunan pada dasarnya mengubah ruang pembatas menjadi ruang peluang melalui infrastruktur dan kelembagaan.", "misconception": "Menganggap wilayah periferi pasti tertinggal karena kondisi fisik; banyak wilayah justru bangkit dengan memainkan keunggulan lokasi dan sumber dayanya."},
            {"id": "I-03-t1-s5", "titleId": "Pengukuran struktur keruangan secara empiris", "explanationId": "Struktur keruangan diukur dengan indikator seperti konsentrasi PDRB, indeks aglomerasi, aksesibilitas, dan pemetaan inti-pinggiran dari data sektoral. Pengukuran ini mengubah pernyataan kualitatif tentang timpang menjadi angka yang bisa dipantau dari waktu ke waktu.", "misconception": "Menggantungkan penilaian keruangan pada persepsi saja; tanpa indikator terukur, klaim perbaikan atau kemunduran sulit dibuktikan."}
        ]
    },
    {
        "topic_id": "I-03-t2",
        "titleId": "Kutub Pertumbuhan dan Polarisasi",
        "introId": "Teori kutub pertumbuhan adalah salah satu gagasan paling berpengaruh sekaligus paling banyak disalahpahami dalam kebijakan wilayah. Topik ini membedah isinya dan syarat keberhasilannya.",
        "subtopics": [
            {"id": "I-03-t2-s1", "titleId": "Industri penggerak Perroux", "explanationId": "Perroux mengidentifikasi industri penggerak sebagai kegiatan dengan keterkaitan luas, skala besar, dan kemampuan inovasi yang mendorong sektor lain. Pertumbuhan menurutnya tidak terjadi merata, tetapi bergerombol di sekitar industri-industri tersebut.", "misconception": "Menyamakan industri penggerak dengan sektor dominan; sektor dominan bisa menyerap semua sumber daya tanpa mendorong sektor lain."},
            {"id": "I-03-t2-s2", "titleId": "Efek polarisasi dan penyebaran", "explanationId": "Polarisasi terjadi ketika kegiatan dan penduduk mengerumuni inti yang sudah maju, sedangkan penyebaran terjadi ketika manfaat menular ke sekitar melalui permintaan bahan baku, tenaga kerja, dan pengetahuan. Arah dan kekuatan kedua efek menentukan apakah inti mendongak atau menindas pinggiran.", "misconception": "Menganggap efek penyebaran otomatis terjadi; tanpa keterkaitan dan infrastruktur, polarisasi justru lebih umum terjadi."},
            {"id": "I-03-t2-s3", "titleId": "Perdebatan backwash dan trickling down", "explanationId": "Perdebatan klasik membahas kapan manfaat mulai menetes turun ke pinggiran dan apakah menunggu kekuatan pasar cukup. Myrdal menekankan efek menyerap lebih kuat dulu, sedangkan pendukung keseimbangan bertahap menunggu fase pembalikan polarisasi.", "misconception": "Menganggap manfaat otomatis menetes turun seiring waktu; bukti menunjukkan penyesuaian pasar saja sering tidak cukup mengatasi ketimpangan."},
            {"id": "I-03-t2-s4", "titleId": "Pusat pertumbuhan Boudeville dalam ruang", "explanationId": "Boudeville menerjemahkan gagasan Perroux yang abstrak menjadi pusat pertumbuhan dalam ruang geografis, yaitu kota atau kawasan yang ditetapkan menerima investasi penggerak. Terjemahan inilah yang dipakai kebijakan negara berkembang, termasuk Indonesia, saat menetapkan pusat-pusat kegiatan.", "misconception": "Menganggap penetapan pusat pertumbuhan cukup berbasis ukuran kota; seleksi yang benar harus melihat keterkaitan industri dan posisi jaringan."},
            {"id": "I-03-t2-s5", "titleId": "Kriteria seleksi kutub pertumbuhan", "explanationId": "Seleksi kutub pertumbuhan mempertimbangkan basis ekonomi, keterkaitan antar sektor, kesiapan infrastruktur, posisi aksesibilitas, dan kapasitas kelembagaan lokal. Kriteria yang jelas mencegah penetapan kutub menjadi soal distribusi politik semata.", "misconception": "Menganggap semua kota besar layak menjadi kutub; tanpa keterkaitan industri dan daya beli sekitar, kutub administratif tidak menghasilkan efek penggerak."}
        ]
    },
    {
        "topic_id": "I-03-t3",
        "titleId": "Dinamika Inti-Pinggiran",
        "introId": "Model inti-pinggiran menjelaskan bagaimana dominasi wilayah terbentuk, bertahan, dan bisa berubah. Topik ini menghubungkan model tersebut dengan pemikiran ketergantungan dan pengalaman negara berkembang.",
        "subtopics": [
            {"id": "I-03-t3-s1", "titleId": "Tahapan inti-pinggiran Friedmann", "explanationId": "Friedmann menggambarkan evolusi ruang pembangunan dari wilayah pra-industri, fase tunggal inti dominan, hingga fase integrasi ruang yang lebih seimbang. Tahapan ini membantu menilai di mana suatu negara berada dan intervensi apa yang paling sesuai.", "misconception": "Menganggap tahapan berlaku otomatis di semua negara; jalur pembangunan nyata banyak yang bercabang dan dipengaruhi kebijakan."},
            {"id": "I-03-t3-s2", "titleId": "Pola difusi dari pusat ke bawah", "explanationId": "Inovasi dan keputusan cenderung menyebar dari pusat metropolitan ke pinggiran mengikuti hierarki kota. Pola ini menjelaskan mengapa pinggiran selalu menjadi penerima akhir teknologi dan kebijakan, sehingga penyebaran perlu dikelola secara sadar.", "misconception": "Menganggap difusi berjalan cepat dan merata; jarak, kapasitas serap, dan struktur kekuasaan memperlambat serta memiringkan arah difusi."},
            {"id": "I-03-t3-s3", "titleId": "Pandangan ketergantungan dan sistem-dunia", "explanationId": "Teori ketergantungan dan sistem-dunia memperluas inti-pinggiran ke relasi antar negara, di mana pinggiran menyediakan bahan mentah bagi pabrik inti global. Perspektif ini menjelaskan posisi wilayah sumber daya dalam ekonomi dunia dan risiko jatuh ke lubang nilai tambah rendah.", "misconception": "Menganggap ketergantungan hanya masalah internasional; struktur inti-pinggiran juga berlaku di dalam satu negara antar provinsi."},
            {"id": "I-03-t3-s4", "titleId": "Perdebatan kolonialisme internal", "explanationId": "Konsep kolonialisme internal menuduh hubungan pusat-pinggiran di dalam negara meniru pola eksploitasi kolonial: pinggiran menyerahkan sumber daya dan menerima layanan paling akhir. Konsep ini memengaruhi gagasan otonomi khusus dan afirmasi bagi wilayah tertinggal.", "misconception": "Menganggap tuduhan kolonialisme internal hanya retorika; konsep ini mendorong kebijakan konkret seperti alokasi sumber daya yang menguntungkan pinggiran."},
            {"id": "I-03-t3-s5", "titleId": "Membalik polarisasi", "explanationId": "Pembalikan polarisasi terjadi ketika mahalnya inti dan matangnya jaringan mendorong kegiatan keluar, sebagaimana pergeseran industri tekstil dari Jakarta ke pinggiran Jawa. Kebijakan dapat mempercepat pembalikan melalui infrastruktur penghubung dan insentif relokasi.", "misconception": "Menganggap pembalikan polarisasi bisa dipaksakan di mana saja; tanpa kesiapan lahan, tenaga kerja, dan logistik pinggiran, kegiatan hanya pindah sesaat lalu kembali."}
        ]
    },
    {
        "topic_id": "I-03-t4",
        "titleId": "Koridor dan Megaproyek Indonesia",
        "introId": "Indonesia telah bereksperimen dengan koridor ekonomi, pemukiman transmigrasi, tol laut, dan ibu kota baru. Topik ini menelusuri jejak tersebut sebagai ujian nyata teori pembangunan keruangan.",
        "subtopics": [
            {"id": "I-03-t4-s1", "titleId": "Enam koridor ekonomi MP3EI 2011-2025", "explanationId": "MP3EI membagi Indonesia menjadi enam koridor dengan pusat kegiatan yang berbeda menurut basis sumber daya masing-masing, dari koridor Sumatera hingga koridor Papua. Evaluasi kinerja koridor dilakukan dengan membandingkan pertumbuhan PDRB pusat kegiatan dengan rencana yang dicanangkan.", "misconception": "Menganggap penetapan koridor otomatis menarik investasi; koridor memerlukan proyek konkret, kepastian perizinan, dan kelembagaan yang menjalankan."},
            {"id": "I-03-t4-s2", "titleId": "Warisan transmigrasi dan pemukiman perbatasan", "explanationId": "Program transmigrasi sejak masa kolonial memindahkan penduduk ke pemukiman baru di Sumatera, Kalimantan, Sulawesi, dan Papua, meninggalkan lanskap sosial dan keruangan yang masih terasa. Warisannya membahas pertukaran antara pembukaan kawasan, konflik lahan, dan keberagaman sosial yang terbentuk.", "misconception": "Menganggap transmigrasi hanya cerita lama; pola permukiman, lahan, dan etnis yang dibentuknya masih menentukan dinamika pembangunan banyak kabupaten."},
            {"id": "I-03-t4-s3", "titleId": "Program tol laut", "explanationId": "Tol laut menerapkan pelayaran terjadwal antar pelabuhan untuk menekan biaya logistik kepulauan dan menyamarkan harga antar kawasan. Program ini adalah jawaban langsung atas masalah geografi kepulauan yang selama ini membuat wilayah timur lebih mahal dijangkau.", "misconception": "Menganggap tol laut hanya soal kapal; efektivitasnya bergantung juga pada pelabuhan pendukung, logistik hulu, dan permintaan kargo yang konsisten."},
            {"id": "I-03-t4-s4", "titleId": "Ibu kota baru IKN Nusantara", "explanationId": "IKN Nusantara dirancang di Kalimantan Timur sebagai kota hutan berkelanjutan yang menggeser fungsi administrasi dari Jakarta. Dari kacamata pembangunan keruangan, IKN menguji apakah pemindahan pusat keputusan mampu menata ulang arus investasi dan penduduk antar pulau.", "misconception": "Menganggap IKN pasti menyeimbangkan pembangunan; efek keruangan ibu kota baru bergantung pada keterkaitannya dengan kota-kota Kalimantan, bukan pada keberadaannya sendiri."},
            {"id": "I-03-t4-s5", "titleId": "Metode evaluasi koridor", "explanationId": "Evaluasi koridor membandingkan pertumbuhan pusat kegiatan dengan skenario penanggulangan, mengukur aksesibilitas sebelum dan sesudah, serta menelusuri keterkaitan industri di sepanjang poros. Metode ini memisahkan efek koridor dari angin nasional yang menguntungkan semua wilayah.", "misconception": "Mengukur keberhasilan koridor hanya dari pertumbuhan PDRB pusat kegiatan tanpa membandingkan dengan pertumbuhan yang akan terjadi tanpa koridor."}
        ]
    },
    {
        "topic_id": "I-03-t5",
        "titleId": "Perbatasan dan Tata Kelola Metropolitan",
        "introId": "Dua situasi menguji tata kelola keruangan secara paling keras: wilayah perbatasan yang jauh dari pusat, dan metropolitan yang melampaui batas administratif. Keduanya menuntut kelembagaan lintas yurisdiksi.",
        "subtopics": [
            {"id": "I-03-t5-s1", "titleId": "Program pembangunan kawasan perbatasan Indonesia", "explanationId": "Pembangunan kawasan perbatasan Indonesia difokuskan pada titik perbatasan negara melalui PLBN, akses jalan, dan pelayanan dasar untuk menopang keamanan serta ekonomi lokal. Pendekatan ini berangkat dari pandangan bahwa perbatasan yang mati adalah pintu masuk persoalan, dan perbatasan yang hidup adalah gerbang ekonomi.", "misconception": "Menganggap pembangunan perbatasan hanya urusan pertahanan; ekonomi lintas batas dan pelayanan publik justru menjadi fondasi stabilitas kawasan."},
            {"id": "I-03-t5-s2", "titleId": "Kerja sama lintas batas Sosek Malindo", "explanationId": "Sosek Malindo adalah kerja sama sosial ekonomi Indonesia-Malaysia yang mencakup Kalimantan dan Sumatera, mengoordinasikan konektivitas, perizinan lintas batas, dan pelayanan publik bersama. Kerangka seperti ini menunjukkan bahwa pembangunan perbatasan tidak bisa diselesaikan oleh satu negara sendirian.", "misconception": "Menganggap kerja sama lintas batas hanya kewenangan pusat; praktiknya sangat bergantung pada pemerintah provinsi dan kabupaten yang berbatasan."},
            {"id": "I-03-t5-s3", "titleId": "Tata kelola metropolitan Jabodetabek", "explanationId": "Jabodetabek adalah metropolitan jutaan penduduk yang terbelah menjadi banyak pemerintahan dengan wewenang terpisah. BPTJ dibentuk sebagai lembaga koordinasi untuk perencanaan dan pelayanan lintas batas seperti transportasi, tetapi wewenangnya tetap terbatas oleh otonomi daerah.", "misconception": "Menganggap masalah metropolitan selesai dengan pembentukan lembaga koordinasi; tanpa kekuatan anggaran dan wewenang nyata, koordinasi mudah tergeser kepentingan lokal."},
            {"id": "I-03-t5-s4", "titleId": "Instrumen koordinasi antar yurisdiksi", "explanationId": "Instrumen koordinasi antar daerah mencakup perjanjian kemitraan, lembaga khusus, rencana bersama, dan pembagian biaya pelayanan lintas batas. Pilihan instrumen menentukan siapa yang berhak mengambil keputusan dan siapa menanggung biaya keberhasilan maupun kegagalan.", "misconception": "Menganggap koordinasi cukup dilakukan lewat forum; tanpa instrumen yang mengikat anggaran dan tanggung jawab, keputusan bersama mudah gagal dijalankan."},
            {"id": "I-03-t5-s5", "titleId": "Pemerataan keruangan dalam kebijakan metropolitan", "explanationId": "Kebijakan metropolitan harus menyeimbangkan pusat yang padat dengan pinggiran yang melayani, misalnya melalui transportasi massal, hunian terjangkau, dan pelayanan publik merata. Ketimpangan keruangan di dalam metropolitan sering lebih tajam daripada ketimpangan antar provinsi.", "misconception": "Menganggap pertumbuhan pusat metropolitan otomatis mengangkat seluruh pinggirannya; pinggiran yang miskin infrastruktur justru mengalami kriminalitas dan biaya komuting tinggi."}
        ]
    },
    {
        "topic_id": "I-03-t6",
        "titleId": "Pemerataan versus Efisiensi",
        "introId": "Setiap kebijakan keruangan menimbang dua nilai yang bisa berbenturan: efisiensi menempatkan investasi di tempat paling produktif, pemerataan menempatkannya di tempat paling membutuhkan. Topik ini membahas cara menimbang dan memantau keseimbangan itu.",
        "subtopics": [
            {"id": "I-03-t6-s1", "titleId": "Perdebatan pertumbuhan seimbang dan tidak seimbang", "explanationId": "Pendukung pertumbuhan seimbang ingin investasi tersebar serentak, sedangkan Hirschman berargumen pertumbuhan tidak seimbang lebih realistis karena sumber daya terbatas dan keterkaitan industri hanya hidup di beberapa titik. Perdebatan ini menentukan bentuk strategi wilayah setiap negara berkembang.", "misconception": "Menganggap pilihan ini mutlak satu pihak; strategi yang baik bergerak berurutan, mengkonsentrasi dulu lalu memaksimalkan efek penyebaran."},
            {"id": "I-03-t6-s2", "titleId": "Bobot distribusi dalam kebijakan keruangan", "explanationId": "Bobot distribusi memberi nilai lebih pada manfaat yang jatuh ke wilayah miskin saat menilai proyek, sehingga proyek di pinggiran bisa menang meskipun kinerja finansialnya lebih rendah. Praktik ini menerjemahkan nilai pemerataan ke dalam analisis yang biasanya pro-efisiensi.", "misconception": "Menganggap bobot distribusi merusak kalkulasi ekonomi; bobot justru membuat kalkulasi jujur terhadap tujuan kebijakan yang menyertakan pemerataan."},
            {"id": "I-03-t6-s3", "titleId": "Tarik-menarik alokasi infrastruktur", "explanationId": "Alokasi infrastruktur menghadapi taran firasan nyata: anggaran yang dipakai mengejar merata bisa menghasilkan jaringan kecil di mana-mana yang mahal dirawat, sementara konsentrasi bisa meninggalkan wilayah tertutup. Pilihan alokasi harus dianalisis dengan biaya siklus hidup dan dampak aksesibilitas.", "misconception": "Menganggap alokasi merata selalu paling adil; pelayanan yang buruk di semua tempat bisa lebih tidak adil daripada pelayanan baik yang terkonsentrasi dengan konektivitas baik."},
            {"id": "I-03-t6-s4", "titleId": "Otonomi khusus dan kebijakan afirmasi", "explanationId": "Otonomi khusus memberi tambahan sumber daya dan kewenangan bagi wilayah tertentu sebagai kebijakan afirmasi bagi kesenjangan dan sejarahnya. Efektivitasnya tergantung kapasitas kelembagaan lokal mengelola dana dan menyalurkannya ke pelayanan yang benar.", "misconception": "Menganggap dana afirmasi otomatis memperbaiki kesejahteraan; tanpa kapasitas dan pengawasan, tambahan sumber daya bisa bocor sebelum sampai ke pelayanan."},
            {"id": "I-03-t6-s5", "titleId": "Pemantauan hasil pemerataan keruangan", "explanationId": "Pemerataan keruangan dipantau dengan indikator terpilah seperti ketimpangan antar provinsi, akses pelayanan dasar, dan IPM wilayah pinggiran. Pemantauan yang baik menampilkan tren multi tahun agar program yang baru berjalan tidak dinilai terlalu dini.", "misconception": "Menilai program pemerataan dalam satu tahun; efek kebijakan keruangan baru terasa setelah infrastruktur dan investasi menyebar beberapa tahun."}
        ]
    },
    {
        "topic_id": "I-03-t7",
        "titleId": "Perumusan Strategi",
        "introId": "Topik-teori sebelumnya berakhir di sini: merumuskan strategi pembangunan keruangan yang konkret, terukur, dan siap dievaluasi. Ini keterampilan yang dituntut di lembaga perencanaan.",
        "subtopics": [
            {"id": "I-03-t7-s1", "titleId": "Perencanaan koridor dan pusat pertumbuhan", "explanationId": "Perencanaan koridor menetapkan poros utama, pusat kegiatan di sepanjang poros, dan keterkaitan industri antar pusat. Dokumen yang baik menetapkan bukan hanya lokasi, tetapi juga keterkaitan, fase pembangunan, dan kelembagaan yang menjalankan.", "misconception": "Menganggap koridor cukup digambar di peta; tanpa portofolio proyek dan keterkaitan industri, koridor hanya garis yang tidak menggerakkan apa pun."},
            {"id": "I-03-t7-s2", "titleId": "Strategi keruangan berbasis infrastruktur", "explanationId": "Strategi berbasis infrastruktur memakai jalan, pelabuhan, dan jaringan energi sebagai pengubah geografi biaya yang mendorong kegiatan berpindah. Strategi ini kuat tetapi berisiko: infrastruktur tanpa kesiapan ekonomi lokal bisa membuat pinggiran hanya menjadi jalur lewat, bukan tempat berkembang.", "misconception": "Menganggap membuka jalan otomatis membawa pembangunan; pembangunan menyusul hanya bila ekonomi lokal punya sesuatu untuk dijual dan kemudahan berusaha."},
            {"id": "I-03-t7-s3", "titleId": "Pendekatan klaster dan rantai nilai", "explanationId": "Pendekatan klaster menitikberatkan pengembangan kumpulan kegiatan yang saling mendukung pada satu wilayah, sedangkan rantai nilai menelusuri seluruh proses dari bahan mentah hingga pasar. Keduanya mendorong strategi yang berpijak pada kekuatan lokal nyata, bukan keinginan meniru wilayah lain.", "misconception": "Menganggap klaster cukup dibangun dengan menempatkan industri bersama dalam satu kawasan; klaster yang sehat membutuhkan keterkaitan teknis dan institusi pembelajaran."},
            {"id": "I-03-t7-s4", "titleId": "Perencanaan keruangan dengan skenario dan SWOT", "explanationId": "Skenario menyiapkan wilayah untuk masa depan yang berbeda, sedangkan analisis SWOT memetakan kekuatan, kelemahan, peluang, dan ancaman sebagai titik berangkat strategi. Gabungan keduanya membuat strategi tidak bergantung pada satu asumsi masa depan.", "misconception": "Menganggap SWOT cukup berupa daftar kata; SWOT yang bermanfaat menghubungkan setiap butir dengan implikasi strategi yang konkret."},
            {"id": "I-03-t7-s5", "titleId": "Dari strategi ke program dan proyek", "explanationId": "Strategi hanya bekerja bila diturunkan menjadi program, proyek, indikator, dan penanggung jawab yang jelas dalam dokumen perencanaan dan anggaran. Tahap turun ini sering menjadi titik lemah: banyak strategi berhenti sebagai visi tanpa daftar tindakan yang terukur.", "misconception": "Menganggap strategi selesai saat dokumen ditetapkan; tanpa penerjemahan ke program dan indikator, strategi tidak akan muncul dalam realisasi anggaran."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Pemetaan struktur inti-pinggiran", "task": "Gunakan deret PDRB provinsi untuk memetakan inti dan pinggiran Indonesia, lalu telusuri apakah struktur itu menguat atau melemah antar periode."},
    {"title": "Skoring aksesibilitas alternatif koridor", "task": "Beri skor aksesibilitas beberapa alternatif poros penghubung di suatu wilayah berdasarkan jarak, kondisi infrastruktur, dan pusat kegiatan, kemudian nilai implikasi tiap pilihan."},
    {"title": "Indikator efek menyebar dan menyerap", "task": "Hitung indikator sederhana efek menyebar dan menyerap antar provinsi, misalnya perubahan pangsa migrasi dan investasi, lalu interpretasikan arah kekuatan pasar antar wilayah."},
    {"title": "Wawancara perencana Bappeda", "task": "Wawancarai perencana di Bappeda provinsi tentang cara merumuskan strategi keruangan, bagaimana tarik-menarik efisiensi dan pemerataan dijalankan, dan indikator apa yang dipantau."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan efek menyebar dan efek menyerap dalam kausalitas kumulatif Myrdal, beserta contoh kasus yang menggambarkan keduanya.", "type": "konsep"},
    {"q": "Diberikan data PDRB sektoral provinsi di sepanjang sebuah koridor, hitung perubahan pangsa sektor kunci provinsi tersebut dan interpretasikan arah polarisasinya.", "type": "numerik"},
    {"q": "Mengapa penetapan pusat kegiatan dalam MP3EI tidak otomatis menjadi kutub pertumbuhan? Sebutkan minimal dua syarat yang harus dipenuhi.", "type": "konsep"},
    {"q": "Diskusikan dilema efisiensi versus pemerataan dalam alokasi infrastruktur antar wilayah, dan usulkan cara menimbangnya dalam praktik perencanaan daerah.", "type": "esai"},
    {"q": "Evaluasi strategi tol laut dan IKN Nusantara sebagai instrumen menata ulang geografi pembangunan Indonesia, dengan menyebut kriteria keberhasilan yang pantas dipakai.", "type": "esai"}
]
d['commonMistakes'] = [
    "Menganggap penetapan kawasan atau koridor di peta otomatis menghasilkan kutub pertumbuhan tanpa keterkaitan industri.",
    "Mengukur keberhasilan megaproyek hanya dari pertumbuhan PDRB pusat kegiatan tanpa membandingkan dengan skenario tanpa proyek.",
    "Menyamakan efek menyebar dengan manfaat yang otomatis menetes turun ke wilayah sekitar.",
    "Mengabaikan masalah kelembagaan lintas batas saat menilai tata kelola metropolitan.",
    "Menganggap pilihan efisiensi atau pemerataan bersifat mutlak, padahal strategi yang baik berurutan dan kontekstual."
]
d['conceptualSummary'] = (
    "Pembangunan keruangan menjelaskan mengapa kegiatan ekonomi terkonsentrasi, bagaimana konsentrasi itu menular atau menghisap "
    "potensi pinggiran, dan kapan negara perlu mengubah arah kekuatan pasar. Teori kutub pertumbuhan, kausalitas kumulatif, dan "
    "inti-pinggiran memberi kerangka yang diuji langsung oleh pengalaman Indonesia melalui koridor MP3EI, tol laut, warisan "
    "transmigrasi, dan IKN Nusantara. Tantangan perbatasan dan metropolitan menunjukkan bahwa kelembagaan lintas yurisdiksi sama "
    "pentingnya dengan infrastruktur fisik. Perdebatan efisiensi versus pemerataan mengajarkan bahwa setiap alokasi adalah pilihan "
    "nilai yang harus transparan dan dapat dipantau. Keterampilan akhirnya adalah merumuskan strategi yang diturunkan menjadi "
    "program dan indikator, sehingga strategi benar-benar hidup dalam realisasi anggaran."
)
d['competenciesId'] = [
    "Menerapkan teori kutub pertumbuhan dan inti-pinggiran pada wilayah nyata",
    "Mengevaluasi strategi koridor dan megaproyek keruangan Indonesia",
    "Menganalisis tata kelola wilayah perbatasan dan metropolitan",
    "Menimbang tarik-menarik pemerataan dan efisiensi dalam kebijakan keruangan",
    "Merumuskan strategi pembangunan keruangan dengan indikator pemantauan"
]
d['finalCompetency'] = "Mahasiswa mampu merumuskan, menilai, dan memantau strategi pembangunan keruangan Indonesia dengan landasan teori dan bukti yang kuat."

build('I-03', d)
