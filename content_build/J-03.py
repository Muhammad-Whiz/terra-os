# Authored Indonesian content for module J-03 (Quantitative Methods and Data Analysis)
MODULE = {
    "descriptionId": "Metode Kuantitatif dan Analisis Data membawa mahasiswa melampaui statistik pengantar menuju analisis multivariat dan spasial. Materi mencakup desain riset kuantitatif, tingkat pengukuran, penyiapan dan pembersihan data, serta pembangunan indeks komposit yang lazim dalam praktik perencanaan Indonesia seperti IPM dan Indeks Desa Membangun. Teknik multivariat inti berupa analisis faktor dan PCA, analisis gugus (cluster), analisis diskriminan, dan multidimensional scaling diajarkan dengan aplikasi geografis. Materi dilanjutkan statistik spasial: analisis pola titik, autokorelasi spasial (Moran's I, Geary's C, LISA), regresi tergeokoreksi (GWR), dan metode interpolasi. Penekanan diberikan pada alur kerja yang dapat direplikasi di R, Python, dan GeoDa agar analisis dapat dijalankan ulang, diaudit, dan dikembangkan oleh pihak lain.",
    "deepIntroduction": [
        "Analisis kuantitatif geografi modern tidak berhenti pada uji rata-rata; kompleksitas fenomena wilayah menuntut teknik yang mampu mengelola banyak variabel sekaligus dan menghormati struktur spasial data. Mata kuliah ini membangun dua kemampuan besar. Pertama, kemampuan mereduksi banyak indikator menjadi informasi yang bermakna melalui analisis faktor, PCA, analisis gugus, dan pembangunan indeks komposit, keahlian yang langsung dipakai dalam praktik indeks pembangunan Indonesia seperti IPM, IKP, dan IDM. Kedua, kemampuan menganalisis keruangan: pola titik diuji terhadap randomness lengkap, autokorelasi diukur dengan Moran's I dan Geary's C, klaster lokal dipetakan lewat LISA, dan hubungan yang berubah menurut tempat dimodelkan dengan GWR.",
        "Keunikan mata kuliah ini adalah tuntutan replikabilitas. Setiap latihan diselesaikan dengan skrip R atau Python serta GeoDa, sehingga hasil tidak lagi tergantung klik manual yang tidak terdokumentasi. Mahasiswa belajar menyusun kamus data, membersihkan dan mendokumentasikan dataset, memvalidasi permukaan interpolasi dengan cross-validation, dan mengemas seluruh alur kerja agar dapat dijalankan ulang orang lain. Kasus riil seperti pemetaan titik panas kebakaran lahan dari data satelit, pengelompokan desa menurut profil penghidupan, dan interpolasi curah hujan menjadi bahan latihan yang menghubungkan teknik dengan kebutuhan kebijakan wilayah Indonesia."
    ],
    "objectivesId": [
        "Menyiapkan, membersihkan, dan mendokumentasikan dataset kuantitatif",
        "Membangun indeks komposit dengan standardisasi yang kokoh",
        "Menerapkan teknik multivariat pada masalah geografis",
        "Mengukur pola titik dan autokorelasi spasial secara kuantitatif",
        "Menghasilkan analisis yang dapat direplikasi di R, Python, dan GeoDa"
    ],
    "prerequisitesId": ["Statistik Geografi", "Dasar SIG"],
    "conceptsId": [
        {"term": "PCA dan analisis faktor", "en": "principal component analysis and factor analysis", "def": "Teknik mereduksi banyak variabel berkorelasi menjadi komponen/faktor yang lebih sedikit namun tetap informatif. PCA memaksimalkan varians, sedangkan analisis faktor memodelkan struktur latent di balik indikator."},
        {"term": "analisis gugus", "en": "cluster analysis", "def": "Teknik mengelompokkan unit observasi berdasarkan kemiripan karakteristiknya, baik hierarkis maupun k-means. Dalam geografi, clustering sering dipakai menyingkap tipologi desa atau kawasan."},
        {"term": "indeks komposit", "en": "composite index", "def": "Indikator gabungan yang menyintesis beberapa dimensi menjadi satu angka, misalnya IPM yang memadukan pendidikan, kesehatan, dan pengeluaran. Mutu indeks bergantung pada standardisasi, pembobotan, dan agregasi yang bisa dipertanggungjawabkan."},
        {"term": "Moran's I", "en": "Moran's I", "def": "Statistik autokorelasi spasial global yang mengukur kesamaan nilai antar lokasi bertetangga. Nilai positif berarti clustering nilai serupa, negatif berarti pola berselang-seling."},
        {"term": "LISA", "en": "local indicators of spatial association", "def": "Indikator autokorelasi lokal yang memetakan klaster tinggi-tinggi, rendah-rendah, serta outlier tinggi-rendah dan rendah-tinggi pada tiap wilayah. Peta LISA menunjukkan letak pasti klaster, bukan hanya keberadaan global."},
        {"term": "indeks tetangga terdekat", "en": "nearest neighbor index", "def": "Rasio jarak tetangga terdekat teramati terhadap jarak yang diharapkan pada pola acak, dipakai menguji apakah titik-titik cenderung berkelompok, teratur, atau acak. Model Clark-Evans adalah rujukan klasiknya."},
        {"term": "kriging", "en": "kriging", "def": "Metode interpolasi geostatistik yang memodelkan struktur autokorelasi (variogram) untuk memperkirakan nilai di lokasi tak teramati sekaligus menyertakan kepastiannya. Kriging menjadi standar pemetaan variabel lingkungan kontinu."},
        {"term": "GWR", "en": "geographically weighted regression", "def": "Regresi yang mengizinkan koefisien berubah menurut lokasi sehingga hubungan lokal dapat dipetakan. GWR menjawab keterbatasan OLS global ketika proses tidak stasioner di ruang."},
        {"term": "alur kerja dapat direplikasi", "en": "reproducible workflow", "def": "Rangkaian analisis yang dijalankan lewat skrip terdokumentasi sehingga orang lain dapat menjalankan ulang dan memverifikasi hasil. Praktik ini meningkatkan kredibilitas dan keberlanjutan riset kuantitatif."}
    ],
    "theoriesId": [
        "Hukum pertama geografi Tobler: segala hal saling berkaitan, tetapi hal yang dekat lebih berkaitan daripada yang jauh, menjadi fondasi konsep autokorelasi spasial dan bobot tetangga.",
        "Randomness lengkap spasial (CSR): standar pembanding pola titik acak yang menjadi hipotesis nol dalam analisis pola, sebagaimana dibahas O'Sullivan dan Unwin.",
        "Model tetangga terdekat Clark-Evans: model acak untuk menguji apakah distribusi titik cenderung mengelompok atau teratur, menjadi alat klasik ekologi dan geografi.",
        "Geostatistik Matheron: teori estimasi variabel regionalisasi berbasis variogram yang melahirkan kriging, lahir dari praktik pertambangan Prancis.",
        "Tradisi ekologi faktorial: tradisi riset kota tahun 1950-1960-an yang memakai analisis faktor atas indikator sosial untuk menyingkap struktur sosial ruang kota."
    ],
    "applicationsId": [
        "Membangun indeks kerentanan komposit tingkat kecamatan",
        "Pengelompokan desa menurut profil penghidupan rumah tangga",
        "Kajian pola titik kebakaran lahan atau kriminalitas kota",
        "Peta interpolasi curah hujan wilayah",
        "Analisis LISA peta kemiskinan atau kepadatan antar kabupaten"
    ],
    "indonesiaExamples": [
        {"title": "Indeks Pembangunan Manusia (IPM) BPS sebagai indeks komposit", "location": "Nasional, dihitung BPS hingga tingkat kabupaten/kota", "detail": "IPM memadukan tiga dimensi: umur harapan hidup saat lahir, harapan dan rata-rata lama sekolah, serta pengeluaran per kapita yang disesuaikan. Kasus ini menjadi contoh nyata standardisasi min-max dan agregasi geometrik dalam kebijakan Indonesia. Mahasiswa membedah bagaimana pilihan metode memengaruhi peringkat daerah."},
        {"title": "Indeks Desa Membangun (IDM) Kemendesa", "location": "Nasional, program Kemendesa PDT", "detail": "IDM menggabungkan ketahanan sosial (IKS), ketahanan ekonomi (IKE), dan ketahanan lingkungan/ketahanan tempat (IKL) untuk mengklasifikasikan desa dari sangat tertinggal sampai maju mandiri. Kasus ini memperlihatkan pembangunan indeks komposit pada skala puluhan ribu desa dengan data pendataan desa. Mahasiswa belajar bagaimana bobot dan kategori memengaruhi kebijakan intervensi."},
        {"title": "Indeks Kerawanan Pangan (IKP) Badan Pangan Nasional", "location": "Nasional, dihitung Badan Pangan Nasional", "detail": "IKP menggabungkan indikator ketersediaan, akses, dan pemanfaatan pangan untuk mengklasifikasikan kabupaten/kota dari sangat rentan sampai tahan pangan. Kasus ini contoh riil penggunaan z-score dan pembobotan pada data antar wilayah. Analisis sering dilanjutkan dengan pengelompokan kabupaten yang punya profil kerawanan mirip."},
        {"title": "Analisis pola titik hotspot kebakaran lahan dari data satelit", "location": "Nasional, data hotspot KLHK/BRIN (misalnya Sumatra dan Kalimantan)", "detail": "Titik panas kebakaran dari sensor satelit dianalisis dengan kernel density, indeks tetangga terdekat, dan Ripley's K untuk menyingkap apakah kejadian mengelompok dan pada jarak mana klaster terbentuk. Peta kepadatan hotspot menjadi alat prioritisasi patroli karhutla. Kasus ini menghubungkan teknik pola titik dengan kebutuhan operasional nyata."}
    ],
    "internationalExample": "Peta kejadian kolera John Snow tahun 1854 di Soho, London, menjadi contoh klasik analisis pola titik: penumpukan kasus di sekitar pompa air Broad Street menuntun penemuan sumber penularan. Kasus ini diakui sebagai awal analisis keruangan kesehatan dan menginspirasi teknik pola titik modern seperti kernel density.",
    "topics": [
        {
            "topic_id": "J-03-t1",
            "titleId": "Desain dan Penyiapan Data",
            "introId": "Topik pembuka memastikan data siap dianalisis: desain yang tepat, pengukuran yang jelas, dan kebersihan data yang terdokumentasi. Kualitas analisis tidak pernah lebih baik daripada kualitas data.",
            "subtopics": [
                {"id": "J-03-t1-s1", "titleId": "Desain riset kuantitatif", "explanationId": "Desain kuantitatif menentukan bagaimana data dikumpulkan agar inferensi sah: survei lintas seksi, desain panel, kuasi-eksperimen, atau data sekunder agregat. Pilihan desain menentukan teknik analisis yang tersedia dan batas klaimnya. Mahasiswa memetakan desain riset pada pertanyaan kebijakan wilayah yang dihadapinya."},
                {"id": "J-03-t1-s2", "titleId": "Tingkat pengukuran dan skala", "explanationId": "Tingkat nominal, ordinal, interval, dan rasio menentukan operasi statistik yang sah, misalnya modus untuk nominal dan rata-rata untuk rasio. Kesalahan memperlakukan data ordinal sebagai interval dapat merusak interpretasi. Praktiknya, mahasiswa mengaudit kolom dataset survei lapangan dan menandai tingkat pengukuran tiap variabel."},
                {"id": "J-03-t1-s3", "titleId": "Pembersihan data dan data hilang", "explanationId": "Pembersihan mencakup konsistensi format, duplikat, dan penanganan nilai hilang yang harus dinyatakan polanya (MCAR, MAR, MNAR). Opsi perlakuan berupa penghapusan, imputasi sederhana, atau model imputasi lanjutan, dan keputusan harus didokumentasikan. Data hilang yang tidak sistematis di geografi sering berkaitan dengan lokasi terpencil."},
                {"id": "J-03-t1-s4", "titleId": "Transformasi dan outlier", "explanationId": "Transformasi log atau akar menstabilkan varians dan mendekatkan distribusi ke normal, sedangkan outlier harus diselidiki apakah kesalahan pencatatan atau kejadian nyata. Menghapus outlier tanpa alasan kuat merusak validitas; menyimpannya tanpa diagnosa juga berbahaya. Kasus umum: luas terbakar yang skewed berat memakai transformasi log."},
                {"id": "J-03-t1-s5", "titleId": "Kamus data dan dokumentasi", "explanationId": "Kamus data merinci tiap variabel: nama, definisi, satuan, tingkat pengukuran, sumber, dan catatan kualitas. Dokumentasi menjadikan dataset dapat dipakai ulang dan audit lintas peneliti. Mahasiswa menyusun kamus data untuk dataset survei desa yang dikumpulkan sendiri.", "misconception": "Menganggap dokumentasi kerja tambahan yang opsional; tanpa kamus data, dataset cepat menjadi tidak bisa dipahami bahkan oleh pembuatnya sendiri."}
            ]
        },
        {
            "topic_id": "J-03-t2",
            "titleId": "Pembangunan Indeks Komposit",
            "introId": "Topik ini membahas logika indeks gabungan dari standardisasi, pembobotan, hingga praktik indeks Indonesia. Mahasiswa menguasai keputusan metodologis di balik angka indeks.",
            "subtopics": [
                {"id": "J-03-t2-s1", "titleId": "Logika indeks komposit", "explanationId": "Indeks komposit menyintesis banyak indikator menjadi satu skor untuk memudahkan perbandingan antar wilayah dan komunikasi kebijakan. Kelemahan utamanya adalah kehilangan informasi dimensi, sehingga indeks harus disertai sub-indeks. Mahasiswa menganalisis trade-off antara keringkasan dan kaya informasi pada indeks IPM."},
                {"id": "J-03-t2-s2", "titleId": "Standardisasi: z-score dan min-max", "explanationId": "Z-score memusatkan data pada rata-rata nol dengan simpangan baku satu, sedangkan min-max menaruh data pada rentang 0-1. Pilihan memengaruhi hasil agregasi, terutama ketika terdapat outlier yang mengheret min-max. Latihan menstandardisasi dataset indikator desa dan membandingkan dampaknya ke peringkat."},
                {"id": "J-03-t2-s3", "titleId": "Skema pembobotan", "explanationId": "Bobot bisa ditetapkan pakar (normatif), data-driven lewat PCA, atau partisipatif, dan setiap pendekatan membawa asumsi berbeda. Pembobotan seimbang sederhana sering dipilih ketika tak ada dasar kuat untuk bobot berbeda. Mahasiswa menguji sensitivitas peringkat wilayah terhadap perubahan bobot."},
                {"id": "J-03-t2-s4", "titleId": "Membangun indeks berbasis PCA", "explanationId": "PCA dapat menghasilkan bobot statistik dari struktur korelasi indikator, mengurangi subjektivitas pembobotan. Komponen pertama lazim dipakai sebagai skor indeks setelah arah dan interpretasi dipastikan. Mahasiswa membangun indeks kinerja kecamatan dengan PCA dan mengecek kewajarannya."},
                {"id": "J-03-t2-s5", "titleId": "Indeks Indonesia: IPM, IKP, dan IDM", "explanationId": "Indonesia punya keluarga indeks komposit mapan: IPM BPS untuk pembangunan manusia, IKP Badan Pangan Nasional untuk kerawanan pangan, dan IDM Kemendesa untuk ketercapaian desa. Membedah dokumen metodologi resmi memberi contoh standardisasi, bobot, dan kategori yang dipakai riil. Mahasiswa mereplikasi versi sederhana indeks tersebut dengan data terbuka."}
            ]
        },
        {
            "topic_id": "J-03-t3",
            "titleId": "Teknik Multivariat",
            "introId": "Topik ini melatih teknik untuk banyak variabel sekaligus, dari reduksi dimensi hingga klasifikasi. Setiap teknik dihubungkan dengan kasus geografis riil.",
            "subtopics": [
                {"id": "J-03-t3-s1", "titleId": "Analisis faktor dan PCA", "explanationId": "Analisis faktor memodelkan variabel teramati sebagai fungsi faktor latent, sedangkan PCA menyusun kombinasi linear yang memaksimalkan varians. Keduanya dipakai mengurangi dimensi sebelum analisis lanjutan dan menyingkap struktur indikator sosial-ekonomi. Keputusan jumlah komponen memakai kriteria eigenvalue dan interpretasi substantif."},
                {"id": "J-03-t3-s2", "titleId": "Clustering hierarkis dan k-means", "explanationId": "Clustering hierarkis menyusun dendrogram dari penggabungan bertahap, sedangkan k-means mempartisi data ke k gugus berdasarkan jarak ke centroid. Aplikasi geografis umum: menyingkap tipologi desa menurut profil penghidupan atau kota menurut struktur ekonomi. Pemilihan metrik jarak dan standarisasi variabel sangat menentukan hasil."},
                {"id": "J-03-t3-s3", "titleId": "Analisis diskriminan", "explanationId": "Analisis diskriminan membangun fungsi yang memisahkan kelompok yang sudah diketahui, misalnya desa berstatus maju mandiri versus berkembang, untuk klasifikasi dan penjelasan pemisah. Keluarannya meliputi fungsi diskriminan dan tingkat klasifikasi benar. Teknik ini sering dibandingkan dengan pendekatan klasifikasi modern."},
                {"id": "J-03-t3-s4", "titleId": "Multidimensional scaling (MDS)", "explanationId": "MDS menyusun representasi dua dimensi yang menjaga struktur kemiripan antar unit sehingga peta konseptual wilayah dapat dibaca. Berbeda dari PCA, MDS hanya butuh matriks jarak/kemiripan. Latihan: menyusun peta kemiripan kecamatan menurut profil kegiatan ekonominya."},
                {"id": "J-03-t3-s5", "titleId": "Interpretasi dan validasi solusi", "explanationId": "Solusi multivariat harus divalidasi: stabilitas terhadap sampel, konsistensi dengan teori, dan interpretasi substantif yang dapat dibaca dari loading. Kriteria statistik saja tidak cukup; solusi yang tak bermakna untuk geografi harus ditolak. Mahasiswa dilatih menulis interpretasi solusi PCA gugus dalam bahasa pembangunan wilayah.", "misconception": "Menganggap keluaran software otomatis sahih; solusi multivariat selalu butuh validasi substantif dan pemeriksaan stabilitas."}
            ]
        },
        {
            "topic_id": "J-03-t4",
            "titleId": "Analisis Pola Titik",
            "introId": "Topik ini melatih pengukuran pola lokasi kejadian (titik) dan pengujian terhadap pola acak. Aplikasinya meliputi kebakaran, kriminalitas, dan fasilitas.",
            "subtopics": [
                {"id": "J-03-t4-s1", "titleId": "Analisis kuadrat", "explanationId": "Analisis kuadrat membandingkan frekuensi titik per sel grid dengan distribusi acuan acak, menghasilkan statistik varian-rasio yang menguji pengelompokan. Hasilnya sensitif terhadap ukuran sel, sehingga beberapa ukuran sel diuji. Teknik ini sederhana namun edukatif untuk memahami logika pengujian pola."},
                {"id": "J-03-t4-s2", "titleId": "Statistik tetangga terdekat", "explanationId": "Indeks tetangga terdekat membandingkan jarak tetangga terdekat teramati dengan harapan acak ala Clark-Evans; nilai di bawah satu mengindikasikan clustering. Uji statistiknya disertai z-score untuk menilai signifikansi. Kelemahan utamanya adalah hanya melihat skala jarak terdekat."},
                {"id": "J-03-t4-s3", "titleId": "Permukaan kepadatan kernel", "explanationId": "Kernel density mengubah titik kejadian menjadi permukaan kepadatan kontinu yang memetakan intensitas di ruang, dipakai luas untuk hotspot kebakaran dan kriminalitas. Pilihan bandwidth mengendalikan halus-kasar permukaan dan harus diuji. Peta kepadatan biasanya dilaporkan bersama metode bandwidth yang dipakai."},
                {"id": "J-03-t4-s4", "titleId": "Fungsi K Ripley", "explanationId": "Ripley's K mengevaluasi pengelompokan pada berbagai jarak sekaligus sehingga dapat menjawab pada jarak mana pola mengelompok atau teratur. Transformasi L sering dipakai mempermudah interpretasi. Latihan: menganalisis pola titik fasilitas kesehatan dalam kota pada berbagai radius."},
                {"id": "J-03-t4-s5", "titleId": "Pengujian terhadap randomness lengkap spasial", "explanationId": "Semua pengujian pola titik berangkat dari hipotesis nol randomness lengkap (CSR) dengan proses Poisson homogen. Simulasi Monte Carlo sering dipakai membangun envelope acuan saat asumsi homogen diragukan. Mahasiswa belajar menyatakan hipotesis nol dan menafsirkan envelope secara tepat."}
            ]
        },
        {
            "topic_id": "J-03-t5",
            "titleId": "Autokorelasi Spasial dan GWR",
            "introId": "Topik inti spasial ini mengukur kebergantungan tetangga dan memodelkan hubungan yang berubah menurut tempat. Mahasiswa berlatih di GeoDa dan R.",
            "subtopics": [
                {"id": "J-03-t5-s1", "titleId": "Moran's I dan Geary's C", "explanationId": "Moran's I menguji autokorelasi global dengan bobot tetangga, sedangkan Geary's C lebih sensitif pada variasi lokal dan bernilai di bawah satu saat autokorelasi positif. Uji signifikansi memakai distribusi normal aproksimasi atau randomisasi. Peta kemiskinan atau kepadatan antar kabupaten sering menghasilkan Moran's I positif yang signifikan."},
                {"id": "J-03-t5-s2", "titleId": "Klaster dan outlier LISA", "explanationId": "LISA memecah autokorelasi global menjadi kontribusi lokal per wilayah sehingga muncul peta high-high, low-low, high-low, dan low-high. Klaster high-high pada peta kemiskinan menandai prioritas intervensi, sementara outlier menandai anomali yang layak ditelusuri lapangan. Mahasiswa memetakan LISA di GeoDa pada data BPS."},
                {"id": "J-03-t5-s3", "titleId": "Bobot spasial dan tetangga", "explanationId": "Bobot spasial formalisasi definisi tetangga: contiguity queen/rook, k nearest neighbors, atau jarak terpotong (distance band). Pilihan tetangga memengaruhi hasil uji dan model, sehingga analisis sensitivitas bobot menjadi praktik wajib. Struktur bobot disimpan sebagai matriks bobot yang dapat dibangun di GeoDa dan R."},
                {"id": "J-03-t5-s4", "titleId": "Pengantar regresi tergeokoreksi (GWR)", "explanationId": "GWR membangun regresi lokal di tiap lokasi dengan bobot jarak sehingga koefisien berubah menurut tempat. Peta koefisien lokal menyingkap proses yang tidak stasioner, misalnya efek akses jalan terhadap kemiskinan berbeda antar kawasan. Bandwidth optimal dipilih lewat kriteria AIC atau cross-validation."},
                {"id": "J-03-t5-s5", "titleId": "Kesadaran model spatial lag dan spatial error", "explanationId": "Ketika autokorelasi residual signifikan, OLS menjadi tidak efisien dan standar error menyesatkan, sehingga model spatial lag (lag endogenous) atau spatial error diimbangkan. Uji LM dan Moran's I pada residual memandu pemilihan model. Mahasiswa berkenalan dengan ekonometrik spasial sebagai lanjutan dari diagnosa regresi."}
            ]
        },
        {
            "topic_id": "J-03-t6",
            "titleId": "Interpolasi dan Replikabilitas",
            "introId": "Topik penutup menghubungkan pemetaan interpolasi dengan disiplin alur kerja yang dapat diulang. Fokus akhirnya adalah kredibilitas dan auditabilitas analisis.",
            "subtopics": [
                {"id": "J-03-t6-s1", "titleId": "Metode IDW dan spline", "explanationId": "Inverse distance weighting menginterpolasi dengan bobot berbanding balik jarak, sedangkan spline menyusun permukaan halus yang melewati kontrol. Keduanya cepat dan intuitif tetapi tidak menyertakan estimasi ketidakpastian. Pilihan power dan parameter kehalusan harus didokumentasi karena mengubah hasil peta."},
                {"id": "J-03-t6-s2", "titleId": "Dasar-dasar kriging", "explanationId": "Kriging memodelkan variogram struktur spasial lalu menaksir nilai di lokasi tanpa data dengan bobot optimal dan variance estimasi. Varian ordinary kriging paling umum dipakai untuk curah hujan dan tinggi permukaan. Keunggulannya adalah lapisan ketidakpastian yang dapat dilaporkan."},
                {"id": "J-03-t6-s3", "titleId": "Validasi silang permukaan", "explanationId": "Cross-validation menyembunyikan sebagian titik, memprediksinya dengan model, lalu menilai kesalahan seperti MAE dan RMSE. Perbandingan IDW versus kriging pada data curah hujan sering memakai validasi silang ini. Praktiknya, mahasiswa memilih metode terbaik berdasarkan ukuran kesalahan, bukan selera peta."},
                {"id": "J-03-t6-s4", "titleId": "Alur kerja berskrip di R dan Python", "explanationId": "Seluruh proses dari baca data, pembersihan, analisis, sampai peta ditulis dalam skrip R atau Python sehingga dapat dijalankan ulang identik. Penggunaan kontrol versi dan penataan folder menjaga jejak audit. Mahasiswa menyerahkan latihan dalam bentuk proyek berskrip, bukan sekadar berkas output."},
                {"id": "J-03-t6-s5", "titleId": "GeoDa dan analisis literasi", "explanationId": "GeoDa menyediakan antarmuka yang cepat untuk ESDA seperti Moran scatterplot dan LISA, memudahkan eksplorasi sebelum pemodelan berskrip. Analisis literasi menggabungkan narasi, kode, dan hasil dalam satu dokumen agar logika analisis transparan. Kombinasi keduanya membiasakan standar sains terbuka sejak tingkat S1-S2."}
            ]
        }
    ],
    "practicalExercises": [
        {"title": "Menyiapkan dataset dan kamus data", "task": "Ambil dataset survei lapangan kelas atau data BPS, lakukan audit tingkat pengukuran, pembersihan missing data, dan transformasi yang perlu, lalu serahkan dataset bersih beserta kamus data dan log pembersihan."},
        {"title": "Membangun indeks komposit kecamatan", "task": "Susun indeks kerentanan komposit untuk kecamatan di satu kabupaten dengan standardisasi min-max atau z-score, tetapkan bobot dan uji sensitivitas peringkatnya, lalu bandingkan hasil dengan indeks resmi yang ada."},
        {"title": "PCA dan clustering di R", "task": "Jalankan PCA atas 10-15 indikator desa/kecamatan, tentukan jumlah komponen, lakukan k-means atau hierarchical clustering, dan interpretasikan tipologi wilayah yang muncul dalam memo dua halaman."},
        {"title": "Analisis spasial LISA dan kriging", "task": "Di GeoDa/R, hitung Moran's I dan petakan LISA untuk satu indikator BPS antar kabupaten; selanjutnya interpolasi data curah hujan stasiun memakai IDW dan kriging, bandingkan hasil cross-validation, dan tulis kesimpulan metode terbaik."}
    ],
    "evaluationQuestions": [
        {"q": "Jelaskan perbedaan Moran's I global dan LISA serta bagaimana peta LISA digunakan untuk kebijakan prioritisasi wilayah.", "type": "konsep"},
        {"q": "Kritisi pembangunan satu indeks komposit daerah dari sisi standardisasi, pembobotan, agregasi, dan uji sensitivitas; susun rekomendasi perbaikan metodologisnya.", "type": "esai"},
        {"q": "Suatu kecamatan memiliki skor mentah 72 pada indikator dengan rata-rata 60 dan simpangan baku 8. Hitunglah z-score-nya dan jelaskan maknanya.", "type": "numerik"},
        {"q": "Jelaskan mengapa autokorelasi spasial membuat asumsi independensi OLS dilanggar dan bagaimana model spatial lag/spatial error menanganinya.", "type": "konsep"},
        {"q": "Susunlah argumen mengapa analisis kuantitatif geografi harus diproduksi dengan alur kerja yang dapat direplikasi, dengan mengaitkan pada praktik sains terbuka dan audit kebijakan.", "type": "esai"}
    ],
    "commonMistakes": [
        "Membangun indeks komposit tanpa uji sensitivitas bobot sehingga peringkat wilayah mudah berubah.",
        "Memperlakukan data ordinal seperti interval saat standardisasi dan analisis multivariat.",
        "Mengabaikan autokorelasi spasial sehingga OLS dan uji statistik klasik dipakai pada data yang tidak independen.",
        "Membuat peta interpolasi tanpa membandingkan metode lewat cross-validation.",
        "Menyimpan hasil analisis tanpa skrip dan kamus data sehingga tidak dapat direplikasi atau diaudit."
    ],
    "conceptualSummary": "Metode kuantitatif geografi modern memadukan analisis multivariat dan statistik spasial dengan disiplin data yang terdokumentasi. Pembangunan indeks komposit seperti IPM, IKP, dan IDM menunjukkan bahwa standardisasi, bobot, dan agregasi adalah keputusan metodologis yang menentukan kebijakan. Teknik PCA, clustering, dan diskriminan menyusun tipologi wilayah, sementara pola titik, Moran's I, LISA, dan GWR menyingkap struktur keruangan fenomena. Interpolasi memperluas data titik menjadi permukaan yang harus divalidasi secara objektif. Pada akhirnya, kredibilitas analisis bergantung pada alur kerja yang dapat direplikasi dan diaudit oleh pihak lain.",
    "competenciesId": [
        "Menyiapkan dan membersihkan dataset untuk analisis multivariat",
        "Membangun indeks komposit yang kokoh dengan standardisasi dan pembobotan",
        "Menerapkan teknik faktor, gugus, dan diskriminan pada data geografis",
        "Mengukur autokorelasi spasial dan menafsirkan peta LISA",
        "Menghasilkan analisis berskrip yang dapat direplikasi di R atau Python"
    ],
    "finalCompetency": "Mahasiswa mampu menjalankan analisis multivariat dan statistik spasial yang dapat direplikasi, termasuk membangun indeks komposit dan menafsirkan autokorelasi spasial untuk kebutuhan kebijakan wilayah."
}
