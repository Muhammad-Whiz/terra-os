# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Analisis Wilayah membekali mahasiswa untuk mendeskripsikan, mendiagnosis, dan membandingkan wilayah "
    "menggunakan perangkat ilmu regional. Mata kuliah ini mengembangkan konsep wilayah beserta tipologinya, "
    "kemudian melatih metode analisis inti seperti analisis basis ekonomi dengan location quotient, "
    "dekomposisi shift-share, dan pengantar analisis input-output. Mahasiswa belajar menghitung dan "
    "menafsirkan akun pendapatan regional, khususnya Produk Domestik Regional Bruto (PDRB) yang dipublikasikan "
    "BPS, serta mengukur ketimpangan dengan indeks Williamson dan koefisien variasi. Arus barang, penduduk, "
    "dan modal antarwilayah mendapat perhatian tersendiri. Materi dikaitkan dengan isu kebijakan Indonesia, "
    "termasuk penetapan kawasan perdesaan dan perkotaan, kawasan KAPET dan KEK, serta teori pertumbuhan "
    "regional yang menjadi dasar strategi pembangunan."
)
d['deepIntroduction'] = (
    "Wilayah-wilayah di Indonesia tidak pernah tumbuh serentak dan seimbang. Ada wilayah yang didorong oleh "
    "sektor pertambangan dan industri, ada pula wilayah yang mengandalkan pertanian lahan basah atau "
    "perdagangan lintas batas. Analisis wilayah hadir untuk mengubah kekaguman atau kegelisahan atas perbedaan "
    "itu menjadi diagnosis yang terukur: sektor apa yang menjadi penggerak suatu daerah, apakah pertumbuhannya "
    "berasal dari keunggulan daya saing atau hanya dari angin nasional yang menguntungkan, seberapa besar "
    "jarak pendapatan antarwilayah, dan ke arah mana arus barang serta modal mengalir. Tanpa kerangka "
    "analitik, pembicaraan tentang pembangunan wilayah mudah jatuh pada klaim tanpa bukti; dengan kerangka "
    "analitik, setiap argumen dapat diuji terhadap data.\n\n"
    "Modul ini menempuh jalur yang sistematis dari konsep menuju keterampilan komputasi. Mahasiswa pertama "
    "menata ulang cara memandang wilayah, yaitu wilayah formal yang homogen, wilayah fungsional yang "
    "mengorganisasi arus di sekitar simpul, dan wilayah perencanaan yang dibangun untuk kepentingan kebijakan. "
    "Selanjutnya dilatih seperangkat teknik klasik ilmu regional: location quotient untuk membaca basis "
    "ekonomi, analisis shift-share untuk membedah pertumbuhan, input-output untuk menelusuri keterkaitan "
    "antar sektor, dan indeks ketimpangan untuk menilai pemerataan. Seluruh teknik dilatih dengan data resmi "
    "PDRB BPS agar mahasiswa terbiasa bekerja pada data yang sama dengan data yang digunakan perumus kebijakan, "
    "dari RPJMD provinsi hingga penjabaran RPJMN."
)
d['objectivesId'] = [
    "Menjelaskan konsep wilayah formal, fungsional, dan perencanaan beserta implikasinya",
    "Menghitung location quotient dan multiplier basis ekonomi dari data PDRB BPS",
    "Mendekomposisi pertumbuhan regional ke dalam komponen share nasional, struktur industri, dan daya saing",
    "Menyusun dan menafsirkan tabel input-output sederhana beserta multiplier regional",
    "Mengukur ketimpangan regional dengan indeks Williamson, koefisien variasi, dan tipologi Klassen",
    "Menerapkan hasil analisis regional untuk menjawab persoalan kebijakan keruangan dan pembangunan Indonesia"
]
d['prerequisitesId'] = ["Geografi Ekonomi", "Statistika Dasar", "Pengantar Pembangunan Regional"]
d['conceptsId'] = [
    {"term": "Wilayah dan regionalisasi", "en": "Region and regionalization", "def": "Wilayah adalah kesatuan ruang yang dibatasi menurut kriteria tertentu, sedangkan regionalisasi adalah proses menetapkan batas-batas kesatuan tersebut berdasarkan atribut, arus, atau tujuan perencanaan."},
    {"term": "Location quotient (LQ)", "en": "Location quotient (LQ)", "def": "Rasio konsentrasi suatu sektor di wilayah terhadap porsi sektor yang sama di tingkat nasional; LQ di atas satu menandakan sektor berperan lebih besar di wilayah tersebut daripada rata-rata nasional."},
    {"term": "Tenaga kerja basis dan non-basis", "en": "Basic and non-basic employment", "def": "Kegiatan basis melayani permintaan di luar wilayah sehingga menarik pendapatan masuk, sedangkan kegiatan non-basis melayani pasar lokal; perbandingan keduanya menghasilkan multiplier basis ekonomi."},
    {"term": "Dekomposisi shift-share", "en": "Shift-share decomposition", "def": "Teknik membagi pertumbuhan sektor regional menjadi tiga komponen: share nasional, struktur industri, dan shift kompetitif, sehingga sumber pertumbuhan dapat dilacak."},
    {"term": "Invers Leontief", "en": "Leontief inverse", "def": "Matriks (I minus A) invers pada analisis input-output yang menjumlahkan seluruh dampak langsung dan tak langsung perubahan permintaan akhir terhadap output sektor-sektor perekonomian."},
    {"term": "PDRB", "en": "GRDP (Produk Domestik Regional Bruto)", "def": "Nilai tambah bruto seluruh lapangan usaha di suatu wilayah yang dihitung BPS pada harga berlaku dan harga konstan, menjadi acuan utama besaran ekonomi regional."},
    {"term": "Indeks Williamson", "en": "Williamson index", "def": "Koefisien variasi tertimbang penduduk untuk mengukur ketimpangan PDRB per kapita antarwilayah, semakin tinggi nilainya semakin timpang sebaran pendapatan wilayah."},
    {"term": "Tipologi Klassen", "en": "Klassen typology", "def": "Klasifikasi wilayah ke dalam empat kuadran berdasarkan pertumbuhan ekonomi dan posisi PDRB per kapita, umumnya maju-cepak, maju-lambat, tertinggal-cepak, dan tertinggal-lambat."},
    {"term": "Kawasan KAPET dan KEK", "en": "KAPET and KEK zones", "def": "KAPET adalah kawasan pengembangan ekonomi terpadu untuk mempercepat pembangunan kawasan timur Indonesia, sedangkan KEK adalah kawasan ekonomi khusus dengan fasilitas fiskal dan kepabeanan tertentu untuk menarik investasi."}
]
d['theoriesId'] = [
    "Teori basis ekspor (Douglass North)",
    "Kausalitas kumulatif (Gunnar Myrdal)",
    "Teori kutub pertumbuhan (Francois Perroux)",
    "Model inti-pinggiran (John Friedmann)",
    "Hipotesis konvergensi neoklasik"
]
d['applicationsId'] = [
    "Menyusun profil LQ dan shift-share provinsi dari data PDRB BPS",
    "Mengidentifikasi sektor unggulan untuk strategi RPJMD provinsi",
    "Menilai kandidat KAPET di kawasan timur Indonesia",
    "Membangun dasbor ketimpangan untuk pemantauan RPJMN"
]
d['indonesiaExamples'] = [
    {"title": "Konsentrasi pertambangan batu bara Kalimantan Timur", "location": "Kalimantan Timur, terutama kawasan Sangatta dan Kutai Timur", "detail": "Sektor pertambangan dan penggalian Kalimantan Timur memiliki location quotient yang jauh di atas satu terhadap struktur nasional karena wilayah ini menjadi salah satu pusat produksi batu bara terbesar di Indonesia. Analisis LQ membantu menunjukkan ketergantungan basis ekonomi provinsi pada satu sektor, sekaligus memperingatkan risiko bila harga komoditas turun."},
    {"title": "Penetapan KAPET di Kawasan Timur Indonesia", "location": "Antara lain KAPET Manado-Bitung, KAPET Palu, dan KAPET Merauke", "detail": "Melalui Undang-Undang Nomor 47 Tahun 2009 pemerintah menetapkan sejumlah kawasan pengembangan ekonomi terpadu untuk menyeimbangkan pembangunan timur Indonesia. Pilihan lokasinya meniru logika kutub pertumbuhan: menempatkan investasi terkonsentrasi pada simpul yang diharapkan menular ke sekitarnya."},
    {"title": "KEK Sei Mangkei dan KEK Mandalika", "location": "Sumatera Utara dan Nusa Tenggara Barat", "detail": "KEK Sei Mangkei berorientasi industri pengolahan sawit, sedangkan KEK Mandalika berorientasi pariwisata. Keduanya menunjukkan bahwa instrumen kawasan khusus di Indonesia dipilih sesuai basis ekonomi lokal, dan analisis regional menjadi dasar penilaian kesesuaian sektor yang ditetapkan."},
    {"title": "Pemantauan ketimpangan PDRB per kapita antarprovinsi", "location": "Nasional, perbandingan Jawa dengan luar Jawa", "detail": "BPS menerbitkan PDRB per kapita seluruh provinsi sehingga dasbor ketimpangan dapat dibangun setiap tahun. Latihan umum di kelas ini adalah menghitung indeks Williamson antarprovinsi dan menelusuri apakah pertumbuhan wilayah penerima proyek strategis nasional benar-benar memperkecil jarak dengan provinsi kaya."}
]
d['internationalExample'] = (
    "Bureau of Economic Analysis Amerika Serikat menerbitkan tabel input-output nasional dan akun regional "
    "negara bagian yang menjadi standar latihan analisis regional di banyak negara. Praktik serupa dijalankan "
    "Eurostat untuk akun regional Uni Eropa, sehingga teknik LQ, shift-share, dan input-output yang dipelajari "
    "modul ini dapat diterapkan pada data statistik resmi hampir semua negara maju."
)
d['topics'] = [
    {
        "topic_id": "I-01-t1",
        "titleId": "Konsep Wilayah dan Tipologi",
        "introId": "Sebelum menghitung apa pun, analisis wilayah menuntut kejelasan: wilayah apa yang sedang dibicarakan dan bagaimana batasnya ditetapkan. Topik ini menata perbedaan cara mendefinisikan wilayah dan persoalan batas yang menyertainya.",
        "subtopics": [
            {"id": "I-01-t1-s1", "titleId": "Wilayah formal (homogen) versus wilayah fungsional (nodal)", "explanationId": "Wilayah formal didefinisikan oleh keseragaman satu atau lebih atribut, misalnya iklim, jenis tanah, atau struktur pendapatan. Wilayah fungsional didefinisikan oleh keterkaitan: arus barang, orang, dan jasa yang terorganisasi di sekitar simpul seperti kota atau pelabuhan.", "misconception": "Menganggap kedua jenis wilayah dapat dipertukarkan; padahal wilayah formal bisa saja berisi beberapa wilayah fungsional, dan sebaliknya."},
            {"id": "I-01-t1-s2", "titleId": "Wilayah perencanaan versus wilayah administratif di Indonesia", "explanationId": "Wilayah administratif seperti provinsi dan kabupaten/kota memiliki batas legal dan lembaga pemerintahan yang jelas. Wilayah perencanaan seperti koridor ekonomi atau wilayah pembangunan dibentuk untuk tujuan analisis dan strategi, sehingga sering melintasi batas administratif.", "misconception": "Menganggap seluruh data dan kebijakan otomatis tersedia pada skala wilayah perencanaan, padahal statistik resmi kebanyakan diterbitkan per unit administratif."},
            {"id": "I-01-t1-s3", "titleId": "Penetapan batas kawasan perdesaan dan kawasan perkotaan", "explanationId": "Delineasi kawasan perdesaan dan perkotaan dalam dokumen ruang memakai kriteria seperti kepadatan penduduk, intensitas bangunan, ketergantungan pada pertanian, dan tingkat pelayanan infrastruktur. Batasnya ditetapkan dalam proses perencanaan ruang dan menjadi dasar penerapan kebijakan yang berbeda antara kawasan kota dan desa.", "misconception": "Menyamakan kawasan perkotaan dengan batas administratif kota; di lapangan kawasan perkotaan sering melampaui batas kota atau berada di dalam wilayah kabupaten."},
            {"id": "I-01-t1-s4", "titleId": "Kawasan KAPET dan KEK", "explanationId": "KAPET ditetapkan untuk mempercepat pembangunan kawasan timur Indonesia dengan pendekatan kawasan terpadu, sedangkan KEK ditetapkan per kawasan dengan fasilitas fiskal, kepabeanan, dan perizinan tertentu. Keduanya merupakan instrumen wilayah untuk menarik investasi ke lokasi yang dipilih secara strategis.", "misconception": "Menganggap KAPET dan KEK identik; KAPET berorientasi pemerataan kawasan timur, sedangkan KEK berorientasi kawasan ekonomi khusus yang dapat berada di mana pun."},
            {"id": "I-01-t1-s5", "titleId": "Kriteria delineasi regional dan masalah batas", "explanationId": "Pemilihan kriteria delineasi, apakah berbasis atribut, arus, atau fungsi, menentukan bentuk hasil regionalisasi. Batas wilayah sering kabur, tumpang tindih, dan berubah seiring waktu, sehingga analisis perlu menyatakan secara eksplisit kriteria dan implikasi batas yang dipakai.", "misconception": "Menganggap batas wilayah bersifat alami dan tetap; batas regional pada dasarnya adalah konstruksi analitis yang bergantung pada tujuan."}
        ]
    },
    {
        "topic_id": "I-01-t2",
        "titleId": "Analisis Basis Ekonomi dan Location Quotient",
        "introId": "Analisis basis ekonomi menjawab pertanyaan klasik: dari mana pendapatan suatu wilayah berasal. Location quotient menjadi alat paling populer untuk menjawabnya menggunakan data ketenagakerjaan atau PDRB sektoral.",
        "subtopics": [
            {"id": "I-01-t2-s1", "titleId": "Kegiatan basis versus non-basis", "explanationId": "Kegiatan basis memproduksi barang dan jasa untuk permintaan di luar wilayah sehingga menarik pendapatan baru masuk, misalnya ekspor batu bara atau jasa pariwisata lintas daerah. Kegiatan non-basis melayani pasar lokal seperti warung, penjualan ritel, dan layanan dasar, dan sebagian besarnya hidup dari perputaran pendapatan basis.", "misconception": "Menganggap sektor besar selalu berarti sektor basis; sektor besar bisa sekadar mencerminkan besarnya pasar lokal."},
            {"id": "I-01-t2-s2", "titleId": "Rumus location quotient dan interpretasinya", "explanationId": "LQ dihitung sebagai rasio porsi sektor di wilayah terhadap porsi sektor yang sama di tingkat nasional, baik memakai tenaga kerja maupun PDRB. Nilai LQ di atas satu menandakan sektor relatif terkonsentrasi dan menjadi kandidat kegiatan basis, sementara nilai jauh di bawah satu menandakan wilayah mengimpor fungsi sektor tersebut.", "misconception": "Menafsirkan LQ tepat satu sebagai berhenti; nilai mendekati satu berarti struktur sektor wilayah mirip rata-rata nasional, bukan sektor tidak penting."},
            {"id": "I-01-t2-s3", "titleId": "Agregasi, cross-hauling, dan jebakan lain LQ", "explanationId": "Agregasi sektor yang terlalu luas dapat menyembunyikan spesialisasi sekaligus kelemahan di dalamnya, sedangkan cross-hauling membuat wilayah mengekspor dan mengimpor produk sejenis secara bersamaan sehingga LQ menyesatkan. Asumsi konsumsi lokal yang proporsional juga jarang benar di wilayah kecil yang sangat terbuka.", "misconception": "Menganggap LQ tinggi otomatis berarti sektor ekspor murni; sektor padat pemerintah atau pendidikan juga bisa LQ tinggi tanpa menjadi basis ekspor komersial."},
            {"id": "I-01-t2-s4", "titleId": "Estimasi multiplier basis ekonomi", "explanationId": "Multiplier basis diperoleh dari rasio total kegiatan terhadap kegiatan basis, dan menunjukkan berapa kegiatan lokal yang ditopang setiap tambahan pekerjaan basis. Angka ini dipakai untuk menaksir dampak perluasan permintaan eksternal terhadap keseluruhan perekonomian wilayah.", "misconception": "Menganggap multiplier bersifat konstan untuk semua situasi; nilai multiplier bergantung struktur ekonomi dan tingkat kebocoran pendapatan ke luar wilayah."},
            {"id": "I-01-t2-s5", "titleId": "Penerapan pada tabel PDRB sektoral provinsi", "explanationId": "Data PDRB provinsi BPS yang disusun menurut lapangan usaha memungkinkan perhitungan LQ untuk seluruh sektor sekaligus. Hasilnya biasanya dipetakan menjadi profil sektor unggulan yang dibandingkan antar provinsi atau antar tahun untuk melihat perubahan basis ekonomi.", "misconception": "Membandingkan LQ antar tahun tanpa memperhatikan revisi definisi sektor dan revisi data BPS yang cukup sering terjadi."}
        ]
    },
    {
        "topic_id": "I-01-t3",
        "titleId": "Analisis Shift-Share",
        "introId": "Pertumbuhan suatu sektor daerah bisa disebabkan angin nasional, keberuntungan struktur industri, atau daya saing lokal. Shift-share memisahkan ketiga penyebab itu sehingga strategi daerah dapat ditujukan pada penyebab yang benar.",
        "subtopics": [
            {"id": "I-01-t3-s1", "titleId": "Komponen share nasional", "explanationId": "Komponen share nasional menjelaskan bagian pertumbuhan sektor regional yang mengikuti pertumbuhan ekonomi nasional secara keseluruhan. Komponen ini dianggap tidak dapat dikendalikan pemerintah daerah karena berakar pada siklus ekonomi makro.", "misconception": "Menganggap seluruh pertumbuhan daerah adalah prestasi pemerintah daerah; sebagian besar bisa merupakan efek angkutan ekonomi nasional."},
            {"id": "I-01-t3-s2", "titleId": "Komponen struktur industri (industrial mix)", "explanationId": "Komponen industrial mix mengukur keberuntungan daerah memiliki porsi besar pada sektor-sektor yang sedang tumbuh cepat secara nasional, atau sengsara memiliki porsi besar pada sektor yang melambat. Komponen ini menyoroti betapa pentingnya komposisi sektor, bukan hanya kinerja lokal.", "misconception": "Menyamakan industrial mix dengan daya saing; komponen ini murni mencerminkan struktur, bukan kemampuan daerah bersaing."},
            {"id": "I-01-t3-s3", "titleId": "Komponen shift kompetitif (regional shift)", "explanationId": "Komponen competitive shift menangkap selisih pertumbuhan sektor daerah terhadap sektor yang sama secara nasional setelah share nasional dan struktur industri dipisahkan. Nilai positif diartikan sebagai keunggulan lokal, sedangkan nilai negatif menunjukkan ketertinggalan daya saing yang perlu didiagnosis lebih lanjut.", "misconception": "Menganggap shift kompetitif positif selalu berarti keunggulan produktivitas; bisa juga bersumber dari faktor sumber daya atau kebijakan bersifat sementara."},
            {"id": "I-01-t3-s4", "titleId": "Varian shift-share dinamis dan ekstensi", "explanationId": "Shift-share dinamis menjalankan perhitungan per periode pendek sehingga perubahan struktur dapat dilacak, termasuk varian jendela bergerak dan ekstensi yang memasukkan interaksi antar wilayah atau antar sektor. Varian-varian ini mengurangi bias agregasi dari perhitungan sekali jalan sepanjang periode panjang.", "misconception": "Menganggap hasil shift-share statis akurat untuk periode panjang; struktur perekonomian bisa berubah di tengah periode sehingga hasil sekali hitung menyesatkan."},
            {"id": "I-01-t3-s5", "titleId": "Kebutuhan data dari deret waktu sektoral BPS", "explanationId": "Analisis shift-share menuntut deret waktu PDRB sektoral provinsi dan nasional dengan klasifikasi sektor yang konsisten. Perubahan klasifikasi lapangan usaha dan revisi data BPS harus dirapikan terlebih dahulu agar komponen pertumbuhan tidak bercampur artefak data.", "misconception": "Langsung menghitung dari data mentah tanpa harmonisasi klasifikasi; perpindahan klasifikasi sektor dapat menghasilkan komponen shift semu."}
        ]
    },
    {
        "topic_id": "I-01-t4",
        "titleId": "Dasar-Dasar Analisis Input-Output",
        "introId": "Perekonomian wilayah adalah jaringan transaksi antar sektor. Analisis input-output memodelkan jaringan itu secara eksplisit sehingga dampak perubahan permintaan dapat ditelusuri sepanjang rantai produksi.",
        "subtopics": [
            {"id": "I-01-t4-s1", "titleId": "Struktur tabel input-output dan matriks transaksi", "explanationId": "Tabel input-output memuat matriks transaksi antarsektor di kuadran tengah, permintaan akhir di kuadran kanan, dan nilai tambah beserta impor di kuadran bawah. Struktur ini memastikan identitas bahwa output setiap sektor habis terbagi ke antar permintaan menengah dan akhir.", "misconception": "Menganggap tabel input-output hanya catatan statistik; tabel ini sebenarnya model ketergantungan teknis antar sektor yang dapat disimulasikan."},
            {"id": "I-01-t4-s2", "titleId": "Koefisien teknis langsung dan tak langsung", "explanationId": "Koefisien teknis langsung menunjukkan berapa input dari sektor lain yang dibutuhkan per unit output suatu sektor, diperoleh dengan membagi transaksi antarsektor dengan output total sektor penerima. Dampak tak langsung muncul ketika sektor pemasok juga membutuhkan input dari sektor lain, sehingga efek menjalar berlapis.", "misconception": "Menjumlahkan koefisien langsung lalu menyebutnya dampak total; dampak total baru lengkap setelah efek tak langsung dijumlahkan lewat invers Leontief."},
            {"id": "I-01-t4-s3", "titleId": "Invers Leontief dan multiplier output", "explanationId": "Invers Leontief, yaitu invers dari matriks identitas dikurangi matriks koefisien teknis, menjumlahkan seluruh efek langsung dan tak langsung per unit permintaan akhir. Elemen kolomnya dibaca sebagai multiplier output sektor yang menerima tambahan permintaan satu unit.", "misconception": "Menganggap multiplier output sama dengan multiplier pendapatan; multiplier output menghitung nilai produksi bruto, bukan nilai tambah atau upah."},
            {"id": "I-01-t4-s4", "titleId": "Multiplier pendapatan rumah tangga dan tenaga kerja", "explanationId": "Dengan menambah baris upah dan tenaga kerja ke dalam model, tabel input-output dapat menghasilkan multiplier pendapatan rumah tangga dan multiplier kesempatan kerja per sektor. Angka ini penting untuk menimbang efek sosial dari kebijakan atau investasi di sektor tertentu.", "misconception": "Mengabaikan perbedaan dampak padat tenaga kerja antar sektor; dua sektor dengan multiplier output sama bisa memberi dampak pekerjaan yang sangat berbeda."},
            {"id": "I-01-t4-s5", "titleId": "Tabel input-output antarwilayah dan multiregional", "explanationId": "Model antarwilayah memperluas tabel nasional dengan blok transaksi antar wilayah sehingga kebocoran dan perambatan antar daerah dapat dilacak. Model multiregional memperlakukan aliran barang antar wilayah lebih fleksibel dan lebih realistis untuk negara kepulauan seperti Indonesia.", "misconception": "Menganggap tabel wilayah tunggal cukup untuk wilayah yang sangat terbuka; sebagian besar dampaknya justru bocor ke wilayah lain."}
        ]
    },
    {
        "topic_id": "I-01-t5",
        "titleId": "Akuntansi Pendapatan Regional",
        "introId": "Data PDRB adalah bahan baku hampir seluruh analisis regional di Indonesia. Topik ini melatih cara membaca, memeriksa, dan menghubungkan akun regional dengan indikator perencanaan.",
        "subtopics": [
            {"id": "I-01-t5-s1", "titleId": "Pengukuran PDRB oleh BPS: harga berlaku dan harga konstan", "explanationId": "BPS menerbitkan PDRB pada harga berlaku (ADHB) untuk melihat struktur sektor, dan pada harga konstan untuk mengukur pertumbuhan riil tanpa pengaruh inflasi. Analisis yang benar memakai harga konstan untuk pertumbuhan dan harga berlaku untuk komposisi.", "misconception": "Menghitung pertumbuhan ekonomi dari PDRB ADHB sehingga pertumbuhan riil ikut tergelembung inflasi."},
            {"id": "I-01-t5-s2", "titleId": "Dekomposisi sektoral dan perbandingan per kapita", "explanationId": "PDRB didekomposisi ke lapangan usaha untuk melihat sektor penggerak, kemudian dibagi penduduk menjadi PDRB per kapita untuk perbandingan antarwilayah. Perbandingan per kapita lebih informatif untuk kesejahteraan, tetapi tetap bukan ukuran distribusi pendapatan di dalam wilayah.", "misconception": "Menyamakan PDRB per kapita tinggi dengan masyarakat makmur; sektor kapital intensif seperti pertambangan dapat mendorong PDRB per kapita tanpa menyebar ke rumah tangga."},
            {"id": "I-01-t5-s3", "titleId": "Arus antarwilayah barang, orang, dan modal", "explanationId": "Selain produksi, keterkaitan wilayah tercermin dalam arus barang dagang, pergerakan penduduk dan komuting, serta aliran investasi. Data arus ini jauh lebih jarang daripada data PDRB, sehingga analisis harus mengombinasikan sumber seperti statistik angkutan, migrasi, dan penanaman modal.", "misconception": "Menganggap arus antarwilayah dapat dibaca langsung dari PDRB; arus memerlukan sumber data yang berbeda dan sering hanya tersedia sebagian."},
            {"id": "I-01-t5-s4", "titleId": "Keterbatasan data dan pemeriksaan konsistensi", "explanationId": "Data PDRB tunduk pada revisi, perubahan klasifikasi, dan perbedaan metodologi antar periode, sehingga analisis yang cermat memeriksa konsistensi sebelum menyimpulkan. Pemeriksaan sederhana antara lain menguji jumlah antar provinsi terhadap PDB nasional dan menelusuri catatan kaki metodologi BPS.", "misconception": "Memperlakukan angka PDRB sebagai kebenaran final tanpa memeriksa tahun acuan, klasifikasi, dan status revisi data."},
            {"id": "I-01-t5-s5", "titleId": "Menghubungkan PDRB dengan indikator perencanaan", "explanationId": "Dalam praktik, PDRB dihubungkan dengan target RPJMD dan RPJMN bersama indikator lain seperti pengangguran, kemiskinan, dan IPM. Analisis regional yang baik menerjemahkan temuan PDRB menjadi implikasi target perencanaan, bukan berhenti pada deskripsi sektor.", "misconception": "Menganggap PDRB satu-satunya ukuran keberhasilan pembangunan; target perencanaan Indonesia selalu mencakup dimensi sosial dan lingkungan."}
        ]
    },
    {
        "topic_id": "I-01-t6",
        "titleId": "Teori Pertumbuhan Regional",
        "introId": "Teknik pengukuran perlu kerangka teori agar temuan tidak menggantung. Topik ini memperkenalkan teori-teori utama yang menjelaskan mengapa wilayah bertumbuh berbeda dan bagaimana kebijakan dapat meresponsnya.",
        "subtopics": [
            {"id": "I-01-t6-s1", "titleId": "Teori basis ekspor", "explanationId": "Teori basis ekspor memandang permintaan eksternal sebagai mesin pertumbuhan wilayah: pendapatan dari ekspor berputar di lokal melalui multiplier. Implikasinya, strategi pembangunan difokuskan pada pengembangan sektor yang mampu menjual ke luar wilayah.", "misconception": "Menganggap semua sektor sama penting bagi pertumbuhan; menurut teori ini, sektor basis adalah penggerak utama sedangkan sektor lokal mengikutinya."},
            {"id": "I-01-t6-s2", "titleId": "Konvergensi neoklasik", "explanationId": "Hipotesis konvergensi neoklasik memperkirakan wilayah miskin bertumbuh lebih cepat karena imbal hasil modal lebih tinggi dan faktor produksi bergerak menuju keseimbangan. Pengujian empiris biasanya memakai regresi konvergensi beta dan sigma pada data antar wilayah.", "misconception": "Menganggap konvergensi terjadi otomatis; bukti empiris menunjukkan konvergensi sering lambat, berhenti, atau berbalik menjadi divergensi."},
            {"id": "I-01-t6-s3", "titleId": "Kausalitas kumulatif Myrdal", "explanationId": "Myrdal berpendapat kekuatan pasar justru memperlebar jarak antar wilayah: wilayah menarik modal dan tenaga kerja dari pinggiran (backwash) sementara manfaat yang menyebar (spread) terbatas. Proses kumulatif ini menjelaskan mengapa ketimpangan bisa bertahan lama tanpa intervensi kebijakan.", "misconception": "Menganggap efek menyebar otomatis sekuat efek menyerap; dalam banyak kasus backwash mendominasi terutama pada tahap awal pembangunan."},
            {"id": "I-01-t6-s4", "titleId": "Kutub pertumbuhan Perroux", "explanationId": "Perroux menekankan pertumbuhan berawal dari industri penggerak yang punya banyak keterkaitan dan mampu mendorong sektor lain di sekitarnya. Penerapan wilayah dari ide ini melahirkan kebijakan kutub dan pusat pertumbuhan di banyak negara, termasuk program kawasan terpadu di Indonesia.", "misconception": "Menyamakan kutub pertumbuhan dengan kota besar mana pun; menurut Perroux, kutub ditentukan oleh sifat industri penggerak, bukan sekadar ukuran kota."},
            {"id": "I-01-t6-s5", "titleId": "Awal ekonomi geografi baru", "explanationId": "Krugman membangun ekonomi geografi baru dengan memasukan hasil naik seiring skala dan biaya transportasi ke dalam model formal, menjelaskan mengapa kegiatan terkonsentrasi pada inti dan pinggiran tertinggal. Model ini memberi dasar mikro pada teori-teori polarisasi klasik.", "misconception": "Menganggap konsentrasi kegiatan hanya akibat kebijakan pemerintah; model geografi baru menunjukkan konsentrasi dapat muncul sendiri dari kekuatan pasar."}
        ]
    },
    {
        "topic_id": "I-01-t7",
        "titleId": "Pengukuran Ketimpangan Regional",
        "introId": "Ketimpangan antarwilayah tidak bisa dinyatakan dengan selisih kasar semata. Kelompok indeks yang dipelajari di sini memberi ukuran yang bisa dibandingkan antar waktu dan antar wilayah, plus cara menelusuri sumber ketimpangan.",
        "subtopics": [
            {"id": "I-01-t7-s1", "titleId": "Koefisien variasi Williamson", "explanationId": "Indeks Williamson adalah koefisien variasi PDRB per kapita antarwilayah yang diboboti penduduk, sehingga wilayah kecil tidak mendominasi ukuran ketimpangan. Nilainya tinggi pada tahap awal pembangunan dan cenderung menurun setelah proses pembangunan menguat di wilayah pinggiran.", "misconception": "Menghitung variasi tanpa pembobotan penduduk lalu menyebutnya indeks Williamson; tanpa bobot, wilayah kecil yang ekstrem mendominasi angka."},
            {"id": "I-01-t7-s2", "titleId": "Kurva Lorenz dan ukuran tipe Gini antarwilayah", "explanationId": "Kurva Lorenz mengurutkan wilayah menurut PDRB kumulatif terhadap penduduk kumulatif, dan luas antara kurva dengan garis diagonal menghasilkan ukuran tipe Gini antarwilayah. Ukuran ini intuitif untuk menyampaikan sebaran pendapatan wilayah kepada pengambil kebijakan.", "misconception": "Menggunakan ukuran Gini antarrumah tangga dan Gini antarwilayah secara tertukar; keduanya mengukur objek distribusi yang berbeda."},
            {"id": "I-01-t7-s3", "titleId": "Dekomposisi entropi Theil", "explanationId": "Indeks Theil berasal dari konsep entropi informasi dan keunggulan utamanya dapat didekomposisi ke dalam ketimpangan antar kelompok wilayah dan di dalam kelompok. Dengan dekomposisi ini, misalnya, ketimpangan nasional dapat dipilah menjadi ketimpangan antar pulau dan di dalam tiap pulau.", "misconception": "Menganggap indeks Theil sama dengan indeks Gini; properti dekomposisi dan bobotnya berbeda sehingga hasil dan interpretasi keduanya tidak identik."},
            {"id": "I-01-t7-s4", "titleId": "Tipologi Klassen wilayah cepat dan tertinggal", "explanationId": "Tipologi Klassen menempatkan wilayah pada kuadran pertumbuhan ekonomi dan posisi PDRB per kapita, menghasilkan kombinasi wilayah maju dan cepat tumbuh, maju namun lambat, tertinggal namun cepat, dan tertinggal serta lambat. Tipologi ini praktis untuk memilah strategi: wilayah lambat di kuadran tinggi butuh dorongan berbeda dengan wilayah lambat di kuadran bawah.", "misconception": "Menganggap wilayah tertinggal pasti lambat tumbuh; wilayah basis kecil bisa tumbuh cepat dari angka dasar yang rendah."},
            {"id": "I-01-t7-s5", "titleId": "Pemantauan ketimpangan antar provinsi Indonesia", "explanationId": "Ketersediaan PDRB, IPM, dan kemiskinan per provinsi memungkinkan pemantauan ketimpangan berkala sebagai bagian pemantauan RPJMN. Praktik yang baik menampilkan beberapa indeks sekaligus, misalnya Williamson dan Theil, karena setiap indeks menyoroti aspek ketimpangan yang berbeda.", "misconception": "Menyimpulkan tren ketimpangan dari satu indeks dan satu tahun saja; ketimpangan perlu dibaca sebagai tren multi-indikator dan multi-periode."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Tabel location quotient provinsi", "task": "Ambil data PDRB sektoral sebuah provinsi dari portal BPS, hitung LQ seluruh lapangan usaha pada lembar kerja, lalu tulis profil sektor unggulan beserta jebakan interpretasi yang ditemukan."},
    {"title": "Shift-share dinamis sektoral", "task": "Jalankan dekomposisi shift-share dinamis pada deret PDRB sektoral provinsi pilihan, pisahkan share nasional, industrial mix, dan competitive shift, kemudian bahas sektor mana yang benar-benar punya keunggulan lokal."},
    {"title": "Model input-output dua sektor", "task": "Bangun tabel input-output dua sektor sederhana, hitung matriks koefisien teknis, invers Leontief, dan multiplier output, lalu simulasikan dampak tambahan permintaan akhir pada salah satu sektor."},
    {"title": "Kunjungan sumber data BPS", "task": "Lakukan kunjungan ke kantor BPS provinsi atau portal webnya untuk mengunduh serangkaian PDRB dan catat perbedaan harga berlaku, harga konstan, revisi, serta cara lembaga menyusun data."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan wilayah formal dan wilayah fungsional beserta satu contoh nyata masing-masing di Indonesia.", "type": "konsep"},
    {"q": "Diberikan data tenaga kerja sektoral provinsi dan nasional, hitung LQ sektor manufaktur provinsi tersebut dan interpretasikan hasilnya dengan menyebut minimal satu jebakan LQ.", "type": "numerik"},
    {"q": "Apa perbedaan komponen industrial mix dan competitive shift pada analisis shift-share, dan mengapa pembedaan itu penting bagi kebijakan daerah?", "type": "konsep"},
    {"q": "Diskusikan bagaimana hasil analisis basis ekonomi dan tipologi Klassen dapat digunakan bersama untuk menyusun prioritas RPJMD sebuah provinsi.", "type": "esai"},
    {"q": "Dari tabel input-output dua sektor beserta matriks koefisien teknis yang diberikan, hitung invers Leontief dan multiplier output, lalu jelaskan makna angka yang diperoleh.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menganggap LQ di atas satu otomatis berarti sektor basis ekspor tanpa memeriksa cross-hauling dan efek agregasi sektor.",
    "Menghitung pertumbuhan ekonomi dari PDRB harga berlaku padahal pertumbuhan riil harus memakai harga konstan.",
    "Menghitung indeks Williamson tanpa bobot penduduk sehingga wilayah kecil yang ekstrem mendominasi hasil.",
    "Menganggap penetapan kutub atau pusat pertumbuhan administratif pasti menumbuhkan wilayah sekitar tanpa syarat keterkaitan industri.",
    "Membandingkan PDRB antarwilayah atau antarwaktu tanpa memeriksa revisi data dan perubahan klasifikasi lapangan usaha."
]
d['conceptualSummary'] = (
    "Analisis wilayah mengubah pertanyaan luas tentang perbedaan antarwilayah menjadi diagnosis yang terukur dan dapat diuji. "
    "Konsep wilayah formal, fungsional, dan perencanaan menetapkan objek analisis, sementara LQ, shift-share, dan input-output "
    "menyediakan mesin pengukur basis ekonomi, sumber pertumbuhan, dan keterkaitan sektor. Akuntansi PDRB BPS memberi bahan baku "
    "data yang sama dengan yang dipakai perumus kebijakan, dan indeks Williamson, Theil, serta tipologi Klassen menyediakan bahasa "
    "untuk membicarakan pemerataan. Teori basis ekspor sampai geografi baru menempatkan angka-angka itu dalam kerangka sebab-akibat "
    "agar rekomendasi tidak berhenti pada deskripsi. Kombinasi keterampilan ini membuat mahasiswa mampu mendiagnosis wilayah dan "
    "menerjemahkan temuan menjadi argumen kebijakan yang jelas."
)
d['competenciesId'] = [
    "Menghitung location quotient dan multiplier basis dari data PDRB resmi",
    "Menjalankan dekomposisi shift-share dan model input-output dasar secara mandiri",
    "Mengukur ketimpangan dengan indeks Williamson, koefisien variasi, dan tipologi Klassen",
    "Menetapkan jenis wilayah dengan kriteria kuantitatif yang dapat dipertanggungjawabkan",
    "Mendiagnosis masalah regional dengan data BPS untuk audiens kebijakan"
]
d['finalCompetency'] = "Mahasiswa mampu menghasilkan diagnosis regional yang terukur, berbasis data resmi, dan siap dipakai sebagai dasar strategi pembangunan daerah."

build('I-01', d)
