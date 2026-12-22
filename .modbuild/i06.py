# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Ekonomi Regional menerapkan penalaran ekonomi pada wilayah dan pembangunan keruangan. Mahasiswa meninjau "
    "model pertumbuhan regional neoklasik, basis ekspor, dan Keynesian beserta ekonomi geografi baru Krugman, "
    "kemudian mengkaji ekonomi aglomerasi dan klaster industri menggunakan kasus Indonesia seperti klaster "
    "perabot Jepara, batik Pekalongan, dan tekstil Bandung. Materi mencakup daya saing dan produktivitas regional, "
    "keuangan publik regional berupa struktur APBD serta sistem transfer DAU, DAK, dan DID dalam desentralisasi "
    "fiskal, pasar tenaga kerja regional, dan perdagangan antarwilayah. Metode pemodelan ekonomi regional dan "
    "evaluasi kebijakan, termasuk difference-in-differences, mempersiapkan mahasiswa menilai intervensi "
    "pembangunan regional secara kuantitatif dan rigor."
)
d['deepIntroduction'] = (
    "Mengapa kegiatan ekonomi menumpuk di beberapa tempat dan mengosongkan tempat lain? Ekonomi regional "
    "menjawab pertanyaan itu dengan bahasa ekonomi yang disiplin: imbal hasil modal, skala, biaya transportasi, "
    "eksternalitas pengetahuan, dan kekuatan pasar tenaga kerja. Berbeda dengan ekonomi makro yang menganggap "
    "wilayah seragam, ekonomi regional membuka ruang dan menjadikan jarak sebagai variabel, sehingga teori "
    "pertumbuhan yang berlaku nasional harus diuji ulang ketika data dipilah antar provinsi dan antar kabupaten. "
    "Hasilnya sering mengejutkan: teori yang menjanjikan konvergensi bisa bertahan, juga gagal, tergantung "
    "kekuatan aglomerasi yang bekerja.\n\n"
    "Modul ini menghubungkan teori dengan praktik fiskal dan kebijakan Indonesia. Mahasiswa belajar membaca "
    "struktur APBD dan sistem transfer DAU, DAK, serta DID yang menjadi jantung desentralisasi fiskal, "
    "menganalisis klaster industri nyata seperti perabot Jepara dan batik Pekalongan, serta menerapkan alat "
    "evaluasi kebijakan seperti difference-in-differences untuk menilai program pembangunan regional. Tujuannya "
    "bukan sekadar memahami teori, melainkan membekali mahasiswa dengan keterampilan menjawab pertanyaan kebijakan "
    "yang benar-benar diajukan di lembaga perencanaan: program ini efektifkah, dan untuk wilayah mana."
)
d['objectivesId'] = [
    "Menjelaskan teori pertumbuhan regional neoklasik, basis ekspor, dan ekonomi geografi baru",
    "Menganalisis ekonomi aglomerasi dengan kasus klaster Indonesia",
    "Menafsirkan struktur APBD dan transfer DAU, DAK, serta DID",
    "Mengukur daya saing dan produktivitas regional",
    "Menaksir multiplier regional dan model pertumbuhan ekonometrik",
    "Merancang evaluasi kebijakan dengan metode difference-in-differences"
]
d['prerequisitesId'] = ["Mikroekonomi", "Analisis Wilayah", "Statistika"]
d['conceptsId'] = [
    {"term": "Ekonomi aglomerasi", "en": "Agglomeration economies", "def": "Manfaat efisiensi yang muncul ketika kegiatan ekonomi berkumpul di satu tempat, melalui pembagian infrastruktur, pasar tenaga kerja, dan pertukaran pengetahuan."},
    {"term": "Multiplier regional", "en": "Regional multiplier", "def": "Rasio yang menunjukkan seberapa besar total kegiatan ekonomi yang ditimbulkan setiap tambahan permintaan awal di suatu wilayah, mencerminkan kekuatan keterkaitan lokal."},
    {"term": "Transfer DAU, DAK, dan DID", "en": "DAU, DAK, and DID transfers", "def": "Skema dana transfer dari pusat kepada daerah yang terdiri atas dana umum untuk menutup celah fiskal, dana khusus yang terikat program, dan dana insentif bagi daerah berkinerja."},
    {"term": "APBD", "en": "APBD budget", "def": "Anggaran Pendapatan dan Belanja Daerah yang memuat penerimaan daerah dan belanja program, menjadi instrumen utama kebijakan fiskal pemerintah provinsi dan kabupaten/kota."},
    {"term": "PAD", "en": "Own-source revenue (PAD)", "def": "Pendapatan asli daerah yang diperoleh dari pajak, retribusi, dan aset, menjadi ukuran kemampuan daerah membiayai dirinya sendiri di luar transfer."},
    {"term": "Klaster industri", "en": "Industrial cluster", "def": "Kumpulan perusahaan dan lembaga terkait yang terkonsentrasi secara geografis dan saling mendukung dalam rantai nilai yang sama."},
    {"term": "Daya saing regional", "en": "Regional competitiveness", "def": "Kemampuan wilayah menghasilkan pendapatan dan pekerjaan secara berkelanjutan, yang dicerminkan produktivitas, biaya usaha, dan kualitas lingkungan investasi."},
    {"term": "Efek pasar domestik", "en": "Home market effect", "def": "Kecenderungan industri bertempat lebih dekat ke pasar yang besar, karena skala ekonomi dan biaya transportasi membuat permintaan besar menarik produksi."},
    {"term": "Difference-in-differences", "en": "Difference-in-differences", "def": "Metode evaluasi yang membandingkan perubahan kelompok yang menerima program dengan kelompok yang tidak, sehingga efek program terpisah dari tren umum."}
]
d['theoriesId'] = [
    "Pertumbuhan neoklasik (Solow)",
    "Teori basis ekspor",
    "Ekonomi geografi baru Krugman",
    "Teori klaster Porter",
    "Pertumbuhan endogen Romer"
]
d['applicationsId'] = [
    "Pemetaan profil klaster perabot Jepara dengan data perusahaan",
    "Analisis kecukupan dana transfer untuk kabupaten",
    "Evaluasi program insentif sebuah provinsi",
    "Peramalan regional untuk penyusunan RPJMD"
]
d['indonesiaExamples'] = [
    {"title": "Klaster perabot kayu Jepara", "location": "Kabupaten Jepara, Jawa Tengah", "detail": "Jepara adalah salah satu klaster perabot kayu terbesar di Indonesia dengan ribuan unit usaha kecil dan menengah yang terkonsentrasi bersama pemasok kayu, pengrajin, dan eksportir. Klaster ini memperlihatkan kerja ekonomi aglomerasi: keterampilan menyebar antar pekerja, pemasok berkelipatan mengikuti konsentrasi permintaan, dan reputasi merek tempat menarik pembeli nasional maupun luar negeri."},
    {"title": "Klaster batik Pekalongan", "location": "Pekalongan, Jawa Tengah", "detail": "Pekalongan dikenal sebagai kota batik dengan konsentrasi usaha batik tulis dan printing yang membentang dari sentra industri hingga pasar batik. Kasus ini menunjukkan bagaimana pengetahuan khas batik menurun antar generasi pekerja dan bagaimana rantai nilai dari pewarna hingga e-commerce terbentuk di satu kota kecil."},
    {"title": "Klaster tekstil dan pakaian jadi Bandung", "location": "Bandung dan sekitarnya, Jawa Barat", "detail": "Kawasan Bandung menjadi pusat industri tekstil dan pakaian jadi yang terbentuk sejak masa kolonial dan kemudian berkembang dengan perkotaan kreatif. Dinamika klaster ini menunjukkan pertukaran antara warisan industri besar, usaha kecil desain, dan pasar mode lokal yang cepat berubah."},
    {"title": "Desentralisasi fiskal dengan DAU dan DAK", "location": "Seluruh provinsi dan kabupaten/kota Indonesia", "detail": "Sejak era desentralisasi fiskal berdasarkan UU 33/2004, pemerintah daerah bergantung pada DAU untuk menutup celah fiskal dan DAK untuk program nasional tertentu. Analisis kecukupan transfer menjadi pekerjaan ekonomi regional yang nyata: daerah dengan PAD lemah menanggung risiko pelayanan jika transfer berubah, sementara skema insentif mendorong kinerja fiskal."}
]
d['internationalExample'] = (
    "Distrik industri Emilia-Romagna di Italia menjadi rujukan klasik Marshallian tentang konsentrasi usaha kecil "
    "yang saling mendukung dalam rantai nilai yang sama, lengkap dengan lembaga pelatihan dan penelitian bersama. "
    "Kasus ini sering dibandingkan dengan klaster kerajinan Indonesia seperti Jepara dan Pekalongan untuk membahas "
    "syarat klaster yang sehat dan peran kebijakan dalam memperkuatnya."
)
d['topics'] = [
    {
        "topic_id": "I-06-t1",
        "titleId": "Teori Pertumbuhan Regional",
        "introId": "Pertama-tama mahasiswa menata model-model pertumbuhan yang dipakai ekonom regional, dan cara mengujinya dengan data PDRB antarwilayah.",
        "subtopics": [
            {"id": "I-06-t1-s1", "titleId": "Pertumbuhan neoklasik dan konvergensi", "explanationId": "Model neoklasik memperkirakan wilayah dengan modal per pekerja rendah bertumbuh lebih cepat karena imbal hasil modal lebih tinggi, menghasilkan konvergensi pendapatan antarwilayah. Pengujian empirisnya dilakukan dengan regresi konvergensi beta dan pengukuran dispersi sigma.", "misconception": "Menganggap konvergensi pasti terjadi; aglomerasi dan mobilitas tenaga kerja terampil bisa menghambat konvergensi justru pada wilayah maju."},
            {"id": "I-06-t1-s2", "titleId": "Model basis ekspor dan Keynesian regional", "explanationId": "Model basis ekspor menempatkan permintaan luar wilayah sebagai penggerak, sedangkan model Keynesian regional menekankan efek pengeluaran melalui multiplier lokal. Keduanya menjelaskan sensitivitas ekonomi daerah terhadap pasar eksternal dan kebijakan pengeluaran publik.", "misconception": "Menganggap multiplier sama untuk semua daerah; multiplier bergantung pada seberapa banyak permintaan yang dapat dipenuhi produsen lokal."},
            {"id": "I-06-t1-s3", "titleId": "Dasar pertumbuhan endogen (Romer)", "explanationId": "Pertumbuhan endogen menempatkan pengetahuan dan inovasi sebagai hasil keputusan ekonomi yang menghasilkan hasil naik tanpa habis. Untuk wilayah, ini berarti investasi pada riset, pendidikan, dan jejaring pengetahuan menentukan pertumbuhan jangka panjang, bukan hanya akumulasi modal fisik.", "misconception": "Menganggap pengetahuan otomatis tersedia untuk semua wilayah; arus pengetahuan dibatasi jarak dan kemampuan menyerap."},
            {"id": "I-06-t1-s4", "titleId": "Verdoorn dan pertumbuhan produktivitas", "explanationId": "Hukum Verdoorn menyebut pertumbuhan output berhubungan dengan pertumbuhan produktivitas karena skala dan pembelajaran. Hubungan ini menjelaskan mengapa wilayah yang tumbuh cepat sering juga menjadi lebih efisien, memperkuat keunggulannya.", "misconception": "Menganggap produktivitas hanya naik lewat teknologi; perluasan pasar dan spesialisasi pekerja juga menaikkan produktivitas."},
            {"id": "I-06-t1-s5", "titleId": "Menguji model pertumbuhan dengan panel PDRB", "explanationId": "Data panel PDRB antarwilayah memungkinkan menguji model pertumbuhan secara empiris dengan mengendalikan efek tetap wilayah dan waktu. Praktik yang baik memeriksa kepekaan hasil terhadap pilihan periode, satuan wilayah, dan kontrol variabel.", "misconception": "Menganggap hasil regresi panel langsung membuktikan kausalitas; pilihan spesifikasi dan kemungkinan simultanitas harus dibahas."}
        ]
    },
    {
        "topic_id": "I-06-t2",
        "titleId": "Ekonomi Geografi Baru",
        "introId": "Ekonomi geografi baru menjadikan biaya transportasi dan hasil naik seiring skala sebagai mesin pembentukan inti-pinggiran. Topik ini membedah mesin itu dan relevansinya bagi negara kepulauan.",
        "subtopics": [
            {"id": "I-06-t2-s1", "titleId": "Hasil naik dan biaya transportasi", "explanationId": "Ekonomi geografi baru berdiri di atas dua kekuatan: hasil naik seiring skala yang mendorong konsentrasi produksi, dan biaya transportasi yang menghambat perdagangan jauh. Kombinasi keduanya menjelaskan mengapa kegiatan tidak tersebar merata meskipun preferensi mirip.", "misconception": "Menganggap hasil naik selalu mendorong konsentrasi; bila biaya transportasi sangat tinggi, produksi justru mendekati konsumen dan menyebar."},
            {"id": "I-06-t2-s2", "titleId": "Model inti-pinggiran Krugman", "explanationId": "Model Krugman memperlihatkan bagaimana kombinasi skala, biaya transportasi, dan berbagi tenaga kerja menghasilkan keseimbangan inti-pinggiran tanpa campur tangan kebijakan. Model ini memberi dasar formal bagi temuan geografis bahwa kegiatan menumpuk di beberapa tempat.", "misconception": "Menganggap model menebak lokasi pasti; model menjelaskan kekuatan yang bekerja, sedangkan lokasi nyata juga ditentukan sejarah dan kebijakan."},
            {"id": "I-06-t2-s3", "titleId": "Efek pasar domestik", "explanationId": "Efek pasar domestik menyebut industri cenderung berlokasi dekat pasar besar agar menghemat biaya angkut sambil menikmati skala. Efek ini menjelaskan mengapa industri konsumsi menumpuk di wilayah berpenduduk banyak seperti Jawa.", "misconception": "Menganggap efek pasar domestik berlaku sama untuk semua industri; industri dengan nilai berat rendah lebih terikat pasar, sedangkan industri elektronik lebih bebas."},
            {"id": "I-06-t2-s4", "titleId": "Kekuatan aglomerasi versus dispersi", "explanationId": "Kekuatan aglomerasi menarik kegiatan ke satu tempat, sedangkan kekuatan dispersi seperti sewa lahan tinggi dan macet mendorong kegiatan keluar. Keseimbangan kedua kekuatan menentukan ukuran kota dan sebaran industri, termasuk kapan pinggiran mulai berkembang.", "misconception": "Menganggap aglomerasi tak terbatas menguntungkan; kekuatan dispersi akhirnya menahan konsentrasi dan membuka peluang wilayah pinggiran."},
            {"id": "I-06-t2-s5", "titleId": "Relevansi bagi ekonomi kepulauan", "explanationId": "Untuk negara kepulauan seperti Indonesia, biaya logistik laut menjadi variabel penentu yang bisa mengubah seluruh struktur inti-pinggiran. Penurunan biaya laut lewat tol laut atau pelabuhan baru berpotensi menggeser lokasi kegiatan ke kawasan yang semula terlalu jauh.", "misconception": "Menganggap model kontinental langsung cocok untuk kepulauan; arus laut, jadwal pelayaran, dan kapasitas pelabuhan menambah lapisan biaya yang berbeda dari darat."}
        ]
    },
    {
        "topic_id": "I-06-t3",
        "titleId": "Aglomerasi dan Klaster",
        "introId": "Ekonomi aglomerasi menjadi bahasa umum untuk membahas mengapa industri menumpuk. Topik ini membedah jenis eksternalitas dan membaca klaster industri nyata Indonesia.",
        "subtopics": [
            {"id": "I-06-t3-s1", "titleId": "Eksternalitas MAR dan Jacobs", "explanationId": "Eksternalitas MAR menekankan pertukaran pengetahuan di dalam industri yang sama, sedangkan eksternalitas Jacobs menekankan keragaman industri di satu kota yang memancing inovasi silang. Debat empiris menunjukkan keduanya bekerja bergantung industri dan fase perkembangan.", "misconception": "Menganggap salah satu eksternalitas selalu lebih baik; konsentrasi spesialisasi menguntungkan industri matang, keragaman menguntungkan industri muda."},
            {"id": "I-06-t3-s2", "titleId": "Teori klaster Porter", "explanationId": "Porter menggambarkan klaster sebagai ekosistem perusahaan, pemasok, lembaga pelatihan, dan pemerintah yang saling memperkuat daya saing. Kebijakan klaster menitikberatkan penguatan keterkaitan dan kelembagaan bersama, bukan sekadar menumpuk industri di satu kawasan.", "misconception": "Menganggap kawasan industri otomatis menjadi klaster; tanpa keterkaitan teknis dan kelembagaan, kawasan hanya kumpulan bangunan."},
            {"id": "I-06-t3-s3", "titleId": "Klaster perabot Jepara", "explanationId": "Klaster perabot Jepara memperlihatkan pembagian kerja yang rinci antar pengrajin, pemasok kayu, perajin ukir, dan eksportir, dengan pengetahuan keterampilan yang menurun antar generasi. Tantangan klaster ini adalah pasokan kayu legal, kualitas desain, dan nilai tambah produk di hilir.", "misconception": "Menganggap ukuran klaster menjamin daya saing; Jepara memperlihatkan risiko klaster yang bergantung satu komoditas dan pasar ekspor tunggal."},
            {"id": "I-06-t3-s4", "titleId": "Klaster batik Pekalongan", "explanationId": "Pekalongan menggabungkan batik tulis berkelas dunia dengan produksi batik printing berskala besar dan pasar batik yang menyatukan penjual seluruh Jawa. Klaster ini menunjukkan pembagian pasar yang rapi antar skala usaha dan pentingnya kelembagaan pasar sebagai simpul pertukaran informasi.", "misconception": "Menganggap klaster kerajinan tidak bisa berinovasi; adaptasi desain dan saluran e-commerce di Pekalongan membuktikan klaster tradisional bisa cepat berganti cara jual."},
            {"id": "I-06-t3-s5", "titleId": "Klaster tekstil dan pakaian Bandung", "explanationId": "Bandung memperlihatkan klaster tekstil-pakaian yang berevolusi dari pabrik besar menjadi ekosistem desain, produksi kecil, dan pasar mode urban. Evolusi ini menggambarkan pergantian inti klaster: dari skala pabrik menjadi kreativitas dan kecepatan desain.", "misconception": "Menganggap klaster industri matang pasti merosot; klaster bisa berubah inti kegiatannya bila kelembagaan kreatif dan pasar ikut berkembang."}
        ]
    },
    {
        "topic_id": "I-06-t4",
        "titleId": "Daya Saing Regional",
        "introId": "Daya saing menjadi bahasa kebijakan yang umum, tetapi sering dipakai tanpa definisi. Topik ini menata ukuran daya saing dan pilihan kebijakan tempat.",
        "subtopics": [
            {"id": "I-06-t4-s1", "titleId": "Indikator dan peringkat daya saing", "explanationId": "Daya saing wilayah diukur dengan indikator produktivitas, biaya usaha, infrastruktur, dan kualitas kelembagaan, kerap dikemas menjadi peringkat komposit. Peringkat berguna sebagai pemantik diskusi, tetapi pembacaannya harus hati-hati karena bobot indikator menyimpan pilihan nilai.", "misconception": "Menganggap peringkat komposit adalah ukuran objektif final; perubahan bobot bisa mengubah urutan wilayah secara drastis."},
            {"id": "I-06-t4-s2", "titleId": "Analisis produktivitas dan biaya", "explanationId": "Analisis produktivitas membandingkan output per tenaga kerja atau modal antarwilayah, sedangkan analisis biaya melihat biaya listrik, lahan, dan logistik. Kombinasi keduanya menunjukkan keunggulan nyata wilayah, bukan sekadar murah semata.", "misconception": "Menganggap biaya murah selalu keunggulan; wilayah dengan biaya murah tapi produktivitas rendah bisa lebih mahal secara keseluruhan."},
            {"id": "I-06-t4-s3", "titleId": "Pemikiran spesialisasi cerdas", "explanationId": "Spesialisasi cerdas mendorong wilayah memilih arah spesialisasi berdasarkan kekuatan yang sudah ada dan potensi keterkaitan masa depan, bukan meniru wilayah lain. Prinsip ini penting untuk provinsi yang selalu berlomba memilih industri yang sama tanpa dasar.", "misconception": "Menganggap spesialisasi berarti satu sektor saja; spesialisasi cerdas mencakup kombinasi sektor terkait yang memanfaatkan basis lokal."},
            {"id": "I-06-t4-s4", "titleId": "Penilaian iklim investasi", "explanationId": "Iklim investasi wilayah mencakup kepastian izin, ketersediaan lahan siap pakai, infrastruktur, dan kelembagaan penindakan. Penilaian yang serius melampaui daftar kemudahan izin, karena kepastian jangka panjang lebih menentukan keputusan investasi besar.", "misconception": "Menganggap iklim investasi selesai dengan insentif fiskal; kepastian lahan dan infrastruktur sering lebih menentukan daripada insentif."},
            {"id": "I-06-t4-s5", "titleId": "Kebijakan berbasis tempat versus kebijakan ke-tempat-nyata-tak-tengar", "explanationId": "Kebijakan berbasis tempat menargetkan program pada wilayah tertentu berdasar kebutuhan atau potensinya, sedangkan kebijakan ke-tempat-nyata-tak-tengar berlaku seragam di mana pun investor berada. Perdebatan keduanya menentukan desain banyak program pembangunan regional modern.", "misconception": "Menganggap salah satu pendekatan pasti lebih efektif; bukti menunjukkan keberhasilan bergantung desain program dan kesiapan wilayah target."}
        ]
    },
    {
        "topic_id": "I-06-t5",
        "titleId": "Keuangan Publik Regional",
        "introId": "Desentralisasi fiskal memberi daerah kewenangan dan sumber daya, sekaligus ketergantungan pada transfer. Topik ini membedah struktur APBD dan skema transfer yang menentukan kemampuan pelayanan daerah.",
        "subtopics": [
            {"id": "I-06-t5-s1", "titleId": "APBD provinsi dan kabupaten/kota", "explanationId": "APBD memuat pendapatan, belanja, dan pembiayaan daerah, dengan belanja yang mencerminkan prioritas pelayanan publik. Analisis APBD membandingkan komposisi belanja antar daerah untuk membaca prioritas nyata di balik dokumen.", "misconception": "Membaca APBD hanya dari nominal belanja; komposisi antar fungsi dan kualitas realisasi jauh lebih informatif."},
            {"id": "I-06-t5-s2", "titleId": "Transfer DAU, DAK, dan DID", "explanationId": "DAU menutup celah fiskal daerah, DAK mendanai program nasional tertentu dengan syarat, dan DID memberi insentif bagi daerah berkinerja. Ketiganya membentuk arsitektur fiskal yang menyeimbangkan pemerataan dan dorongan kinerja.", "misconception": "Menganggap transfer DAU tanpa batas penggunaan berarti bebas; DAU tetap terikat pada kewajiban pelayanan dasar dan standar."},
            {"id": "I-06-t5-s3", "titleId": "Desentralisasi fiskal UU 33/2004", "explanationId": "UU 33/2004 menetapkan pembagian kewenangan fiskal antar pemerintahan, termasuk pajak daerah, bagi hasil, dan umum. Kerangka ini menentukan seberapa besar daerah dapat membiayai prioritasnya sendiri dan seberapa besar bergantung pusat.", "misconception": "Menganggap desentralisasi berarti kemandirian penuh; hampir semua daerah tetap bergantung transfer karena penerimaan sendiri terbatas."},
            {"id": "I-06-t5-s4", "titleId": "Celah fiskal dan pendapatan asli daerah", "explanationId": "Celah fiskal adalah selisih kebutuhan belanja dengan kemampuan penerimaan daerah, yang dihitung untuk menentukan DAU. Pendapatan asli daerah menjadi ukuran usaha pemerintah daerah, tetapi harus dibaca hati-hati karena potensi pajak antardaerah sangat berbeda.", "misconception": "Menganggap PAD rendah berarti daerah tidak berusaha; potensi fiskal sangat dipengaruhi struktur ekonomi wilayah yang tidak sepenuhnya bisa diubah pemerintah daerah."},
            {"id": "I-06-t5-s5", "titleId": "Desain hibah berbasis kinerja", "explanationId": "Hibah berbasis kinerja memberi tambahan dana bagi daerah yang mencapai indikator hasil tertentu, mengubah alur transfer dari pembagian rutin menjadi dorongan kinerja. Desainnya menuntut indikator yang adil dan terukur agar tidak hanya menguntungkan daerah yang sudah unggul.", "misconception": "Menganggap insentif kinerja otomatis memperbaiki pelayanan; tanpa dukungan kapasitas, daerah lemah justru semakin tertinggal dalam perlombaan insentif."}
        ]
    },
    {
        "topic_id": "I-06-t6",
        "titleId": "Pasar Tenaga Kerja dan Perdagangan",
        "introId": "Wilayah terhubung lewat manusia dan barang. Topik ini membahas migrasi, upah, komuting, dan arus perdagangan antarwilayah yang menyusun perekonomian ruang.",
        "subtopics": [
            {"id": "I-06-t6-s1", "titleId": "Pola migrasi antarwilayah", "explanationId": "Migrasi antarwilayah di Indonesia mengalir mengikuti peluang pekerjaan, dari desa ke kota besar dan dari Jawa ke Sumatera, Kalimantan, dan Papua. Migrasi menyusun ulang pasar tenaga kerja kedua wilayah sekaligus, dengan kiriman uang menjadi aliran penting bagi desa asal.", "misconception": "Menganggap migrasi selalu kerugian wilayah asal; kiriman dan pengetahuan balik sering menjadi sumber modal penting bagi desa."},
            {"id": "I-06-t6-s2", "titleId": "Analisis upah dan pengangguran regional", "explanationId": "Upah dan pengangguran regional mencerminkan struktur sektor, migrasi, dan mobilitas lokal. Perbedaan upah antarwilayah yang bertahan menandakan hambatan mobilitas atau perbedaan produktivitas yang perlu dibedakan secara empiris.", "misconception": "Menganggap pengangguran wilayah tinggi otomatis berarti lemah ekonomi; wilayah dengan pertumbuhan cepat juga bisa punya pengangguran tinggi karena aliran pencari kerja."},
            {"id": "I-06-t6-s3", "titleId": "Komuting dan wilayah tenaga kerja", "explanationId": "Komuting membentuk wilayah tenaga kerja yang melintasi batas administratif, seperti perjalanan harian dari Bekasi dan Bogor ke Jakarta. Pengukuran komuting penting untuk merencanakan transportasi dan memahami pasar kerja metropolitan secara nyata.", "misconception": "Menganggap pasar tenaga kerja berhenti di batas kota; di metropolitan, pasar kerja nyata justru melampaui batas administratif."},
            {"id": "I-06-t6-s4", "titleId": "Perdagangan antarwilayah dan arus komoditas", "explanationId": "Perdagangan antarwilayah menyusun spesialisasi: wilayah timur mengirim komoditas mentah, kawasan industri mengirim barang jadi. Data arus komoditas membantu menelusuri ketergantungan dan peluang pengolahan di wilayah asal.", "misconception": "Menganggap arus komoditas mentah pasti merugikan wilayah asal; peluangnya terletak pada pengolahan downstream yang menambah nilai sebelum dikirim."},
            {"id": "I-06-t6-s5", "titleId": "Margin transportasi dalam akun regional", "explanationId": "Margin transportasi adalah biaya angkut yang masuk dalam harga barang di titik konsumsi, dan menjelaskan disparitas harga antarwilayah di negara kepulauan. Memahami margin membantu menilai efek infrastruktur laut terhadap harga pangan wilayah timur.", "misconception": "Menganggap harga barang antardaerah hanya berbeda karena produksi; biaya angkut dan rantai perantara sering lebih besar perannya."}
        ]
    },
    {
        "topic_id": "I-06-t7",
        "titleId": "Pemodelan dan Evaluasi Kebijakan",
        "introId": "Bagian terakhir melatih alat yang dipakai ekonom regional profesional: model ekonometrik, hubungan input-output dengan CGE, evaluasi difference-in-differences, dan analisis biaya-manfaat.",
        "subtopics": [
            {"id": "I-06-t7-s1", "titleId": "Model ekonometrik regional", "explanationId": "Model ekonometrik regional menghubungkan PDRB, penduduk, investasi, dan variabel kebijakan dalam sistem persamaan yang dapat dipakai meramal dan menilai skenario. Kualitas model bergantung kualitas data wilayah yang sering terbatas dan tunduk revisi.", "misconception": "Menganggap model kompleks selalu lebih baik; model sederhana dengan data yang bersih sering lebih dapat dipertahankan daripada model besar dengan data rapuh."},
            {"id": "I-06-t7-s2", "titleId": "Keterkaitan input-output dan CGE", "explanationId": "Model input-output mencatat keterkaitan teknis antarsektor secara rinci, sedangkan CGE menambahkan perilaku harga dan penyesuaian pasar. Gabungan keduanya memungkinkan menilai dampak kebijakan dengan memperhitungkan batas sumber daya dan respons harga.", "misconception": "Menganggap hasil input-output adalah dampak final; tanpa penyesuaian harga, dampak yang dihitung cenderung menggelembungkan efek."},
            {"id": "I-06-t7-s3", "titleId": "Evaluasi difference-in-differences", "explanationId": "Difference-in-differences membandingkan perubahan hasil antar kelompok yang menerima program dan yang tidak, sebelum dan sesudah program. Metode ini populer karena relatif mudah dilakukan dengan data panel, asalkan asumsi tren paralel dapat dibela.", "misconception": "Menganggap perbedaan sebelum-sesudah sudah cukup; tanpa kelompok kontrol, perubahan bisa sekadar tren umum yang tidak terkait program."},
            {"id": "I-06-t7-s4", "titleId": "Penapisan biaya-manfaat proyek", "explanationId": "Analisis biaya-manfaat menilai proyek regional dengan menghitung manfaat terhadap biaya sepanjang siklus hidup, termasuk efek yang sulit diuang seperti waktu tempuh dan polusi. Penapisan awal membantu memilih proyek yang layak didalami sebelum anggaran besar dibelanjakan.", "misconception": "Menghitung hanya biaya konstruksi; biaya operasi dan pemeliharaan sering lebih besar daripada biaya awal sepanjang umur proyek."},
            {"id": "I-06-t7-s5", "titleId": "Skenario peramalan PDRB", "explanationId": "Peramalan PDRB menyusun skenario pertumbuhan berdasarkan asumsi investasi, harga komoditas, dan kebijakan yang berlaku. Skenario yang baik menyajikan rentang hasil dengan asumsi eksplisit, bukan satu angka yang diklaim pasti.", "misconception": "Membaca peramalan sebagai kepastian; nilai terpenting ramalan adalah konsistensi asumsi dan rentang ketidakpastiannya."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Pemetaan profil klaster", "task": "Gunakan data ketenagakerjaan atau data unit usaha untuk memetakan profil klaster satu industri pilihan, misalnya perabot Jepara, lalu identifikasi keterkaitan hulu-hilir dan celah kelembagaan."},
    {"title": "Analisis kecukupan dana transfer", "task": "Hitung celah fiskal dan rasio ketergantungan transfer beberapa kabupaten dari data APBD yang dipublikasikan, lalu bahas implikasi pelayanan publik bila transfer berubah."},
    {"title": "Regresi konvergensi beta antarprovinsi", "task": "Jalankan regresi konvergensi beta antarprovinsi dari data PDRB per kapita, interpretasikan koefisien, dan uji kepekaan hasil terhadap pilihan periode."},
    {"title": "Estimasi multiplier regional sederhana", "task": "Estimasi multiplier regional sederhana dari tabel input-output atau data basis ekonomi, lalu simulasi dampak perubahan permintaan akhir pada salah satu sektor wilayah."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan eksternalitas MAR dan Jacobs dalam ekonomi aglomerasi, beserta contoh industri yang cocok masing-masing.", "type": "konsep"},
    {"q": "Diberikan data PDRB per kapita antarprovinsi dua periode, hitung laju pertumbuhan dan uji kecenderungan konvergensi sederhana menggunakan regresi beta.", "type": "numerik"},
    {"q": "Apa perbedaan fungsi DAU, DAK, dan DID dalam desentralisasi fiskal Indonesia, dan mengapa pembedaan itu penting bagi pelayanan daerah?", "type": "konsep"},
    {"q": "Diskusikan kekuatan dan kelemahan klaster perabot Jepara sebagai contoh aglomerasi Marshallian, beserta kebijakan yang dapat memperkuat klaster tersebut.", "type": "esai"},
    {"q": "Rancang evaluasi difference-in-differences untuk program insentif investasi provinsi, dengan menyebut kelompok perlakuan, kontrol, dan asumsi yang harus diuji.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menganggap konvergensi antarwilayah pasti terjadi tanpa menguji data empirisnya.",
    "Membaca hasil analisis input-output sebagai dampak final tanpa mempertimbangkan penyesuaian harga dan batas sumber daya.",
    "Menganggap kawasan industri otomatis menjadi klaster tanpa keterkaitan teknis dan kelembagaan.",
    "Menghitung celah fiskal daerah tanpa memperhitungkan perbedaan potensi penerimaan antarwilayah.",
    "Melakukan evaluasi program hanya dengan perbandingan sebelum-sesudah tanpa kelompok kontrol."
]
d['conceptualSummary'] = (
    "Ekonomi regional menjadikan jarak dan kepadatan variabel utama dalam penalaran ekonomi, sehingga pertumbuhan tidak lagi dibaca "
    "sebagai proses tanpa tempat. Teori neoklasik, basis ekspor, dan ekonomi geografi baru menawarkan penjelasan yang dapat diuji "
    "dengan data PDRB antarwilayah, sedangkan ekonomi aglomerasi menjelaskan konsentrasi industri sebagaimana tampak pada klaster "
    "Jepara, Pekalongan, dan Bandung. Keuangan publik regional menghubungkan teori dengan kemampuan daerah melayani melalui APBD dan "
    "transfer DAU, DAK, serta DID. Pasar tenaga kerja dan arus perdagangan menyusun keterkaitan antarwilayah yang menentukan spesialisasi. "
    "Alat evaluasi seperti difference-in-differences membuat mahasiswa mampu menjawab pertanyaan kebijakan dengan bukti, bukan opini."
)
d['competenciesId'] = [
    "Menjelaskan model pertumbuhan regional dan menguji konvergensi empiris",
    "Menganalisis klaster dan aglomerasi dengan kasus Indonesia",
    "Menafsirkan struktur APBD dan dana transfer",
    "Memodelkan ekonomi regional dengan multiplier dan ekonometrika",
    "Merancang evaluasi kebijakan pembangunan regional"
]
d['finalCompetency'] = "Mahasiswa mampu menganalisis ekonomi wilayah secara kuantitatif dan mengevaluasi kebijakan pembangunan regional dengan bukti yang dapat dipertahankan."

build('I-06', d)
