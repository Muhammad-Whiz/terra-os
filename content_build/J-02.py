# Authored Indonesian content for module J-02 (Statistical Geography)
MODULE = {
    "descriptionId": "Statistik Geografi membangun literasi statistik yang menopang riset geografi kuantitatif. Materi meninjau statistik deskriptif untuk data geografis, distribusi frekuensi, distribusi sampling, dan logika inferensi statistik. Mahasiswa dilatih menerapkan uji parametrik (uji-t, ANOVA), alternatif non-parametrik (chi-kuadrat, Mann-Whitney, Kruskal-Wallis), korelasi, serta regresi sederhana dan berganda dengan diagnosa asumsi. Praktik melaporkan hasil statistik sesuai standar akademik dilengkapi kajian jebakan khas geografi seperti masalah unit area yang dapat dimodifikasi (MAUP) dan fallasi ekologis. Kerja laboratorium mingguan memakai SPSS, R, dan Python statsmodels pada data riil seperti tabel sosial-ekonomi BPS dan hasil survei lapangan mahasiswa, sehingga fondasi statistik siap mendukung analisis spasial lanjutan.",
    "deepIntroduction": [
        "Statistik adalah bahasa yang membuat klaim geografis dapat diuji. Tanpa statistik, pernyataan seperti daerah perkotaan lebih padat penduduknya atau kabupaten dengan jalan lebih baik tumbuh lebih cepat hanya berhenti sebagai opini. Mata kuliah ini melatih perjalanan lengkap: merangkum data dengan statistik deskriptif yang tepat, memahami distribusi sampling dan logika inferensi, memilih uji parametrik atau non-parametrik sesuai karakter data, hingga membangun regresi beserta diagnosa asumsinya. Mahasiswa juga dilatih menafsirkan p-value dan interval kepercayaan secara jujur, keterampilan yang sering keliru bahkan di kalangan peneliti berpengalaman.",
        "Ciri khas mata kuliah ini adalah penyatuan teori, perangkat lunak, dan konteks geografis Indonesia. Laboratorium mingguan memakai SPSS, R, dan Python statsmodels pada data riil BPS seperti tabel kemiskinan, pendidikan, dan PDRB kabupaten/kota, serta hasil survei lapangan mahasiswa sendiri. Jebakan khas geografi diberi perhatian khusus: fallasi ekologis yang menjebak penafsiran data agregat, dan MAUP yang mengubah kesimpulan begitu batas area berubah dari kecamatan ke kabupaten. Pada akhir kuliah, mahasiswa mampu bukan hanya menjalankan uji statistik, tetapi memutuskan uji mana yang sah, mendesain data yang layak diuji, dan melaporkan hasil sesuai konvensi akademik."
    ],
    "objectivesId": [
        "Merangkum data geografis dengan statistik deskriptif yang tepat",
        "Menerapkan uji parametrik dan non-parametrik secara benar",
        "Menafsirkan korelasi serta regresi sederhana dan berganda",
        "Memeriksa asumsi dan mendesain diagnosa masalah model",
        "Melaporkan hasil statistik sambil menghindari jebakan statistik geografis"
    ],
    "prerequisitesId": ["Matematika Dasar", "Pengantar Metode Penelitian"],
    "conceptsId": [
        {"term": "tendensi sentral dan dispersi", "en": "central tendency and dispersion", "def": "Tendensi sentral (rata-rata, median, modus) merangkum nilai khas data, sedangkan dispersi (simpangan baku, varians, rentang) mengukur sebarannya. Keduanya wajib dilaporkan bersama karena rata-rata yang sama bisa menyembunyikan sebaran sangat berbeda."},
        {"term": "p-value", "en": "p-value", "def": "Probabilitas memperoleh data se ekstrem yang diamati bila hipotesis nol benar. p-value kecil menandakan bukti menolak hipotesis nol, bukan probabilitas hipotesis nol yang benar."},
        {"term": "interval kepercayaan", "en": "confidence interval", "def": "Rentang yang memuat parameter populasi dengan tingkat keyakinan tertentu, misalnya 95 persen. Interval memberi gambaran presisi estimasi lebih informatif daripada hanya nilai p."},
        {"term": "ANOVA", "en": "analysis of variance", "def": "Teknik menguji perbedaan rata-rata lebih dari dua kelompok dengan memecah variasi total menjadi antar kelompok dan dalam kelompok. ANOVA satu faktor membandingkan beberapa wilayah atau perlakuan sekaligus."},
        {"term": "uji non-parametrik", "en": "non-parametric test", "def": "Uji yang tidak menuntut asumsi distribusi normal, biasanya bekerja pada peringkat atau frekuensi, seperti chi-kuadrat, Mann-Whitney, dan Kruskal-Wallis. Dipilih ketika data ordinal, sampel kecil, atau asumsi parametrik dilanggar."},
        {"term": "multikolinearitas", "en": "multicollinearity", "def": "Kondisi variabel penjelas dalam regresi saling berkorelasi kuat sehingga koefisien menjadi tidak stabil dan sulit ditafsirkan. Deteksinya umumnya memakai nilai VIF yang tinggi."},
        {"term": "fallasi ekologis", "en": "ecological fallacy", "def": "Kesalahan menarik kesimpulan tentang individu dari data agregat wilayah. Contoh klasiknya adalah menyimpulkan perilaku penduduk hanya dari rata-rata kabupaten."},
        {"term": "MAUP", "en": "modifiable areal unit problem", "def": "Masalah statistik geografis ketika hasil analisis berubah mengikuti pemilihan unit area dan skala zonasi, misalnya kesimpulan berbeda pada data kecamatan versus kabupaten. Peneliti harus menguji sensitivitas terhadap unit area."},
        {"term": "diagnosa regresi", "en": "regression diagnostic", "def": "Pemeriksaan asumsi regresi melalui residual: normalitas, homoskedastisitas, independensi, dan linearitas. Diagnosa yang baik mencegah model yang tampak pas tapi tidak valid."}
    ],
    "theoriesId": [
        "Teorema limit terpusat: distribusi rata-rata sampel mendekati normal saat ukuran sampel membesar, menjadi dasar penggunaan uji statistik pada data geografis yang tidak normal per unit.",
        "Teori kuadrat terkecil Gauss-Markov: estimator OLS bersifat BLUE ketika asumsi terpenuhi, sehingga pemenuhan asumsi regresi bukan formalitas melainkan syarat optimality.",
        "Kerangka pengujian Neyman-Pearson: pengujian hipotesis dirancang dengan tipe kesalahan I dan II serta ukuran sampel, menjelaskan mengapa signifikansi harus disikapi bersama kekuatan uji.",
        "Analisis data eksploratif Tukey (EDA): pendekatan memahami data melalui grafik dan ringkasan sebelum uji formal, menuntun praktik memvisualisasi distribusi data geografis lebih dahulu."
    ],
    "applicationsId": [
        "Menguji perbedaan tata guna lahan antar kelompok desa dengan uji statistik",
        "Regresi pendorong PDRB kabupaten/kota dengan data BPS",
        "Uji chi-kuadrat pada tabulasi silang hasil survei sosial",
        "ANOVA untuk data lintasan tanah atau iklim antar transek",
        "Laporan hasil statistik untuk bab hasil skripsi"
    ],
    "indonesiaExamples": [
        {"title": "Regresi pendorong PDRB kabupaten/kota dengan data BPS", "location": "Nasional, data BPS tingkat kabupaten/kota", "detail": "Mahasiswa membangun model regresi PDRB terhadap variabel seperti modal manusia (rata-rata lama sekolah), infrastruktur jalan, dan urbanisasi menggunakan tabel BPS yang dipublikasikan. Latihan ini menunjukkan cara data resmi Indonesia dipakai untuk menjawab pertanyaan pembangunan. Diagnosa model dilakukan penuh agar koefisien dapat ditafsirkan dengan jujur."},
        {"title": "Chi-kuadrat pada tabulasi silang data Survei Sosial Ekonomi (Susenas)", "location": "Nasional, data BPS Susenas", "detail": "Hubungan antara karakteristik rumah tangga, misalnya tingkat pendidikan kepala rumah tangga dan akses sanitasi, dapat diuji dengan chi-kuadrat atas tabulasi silang Susenas. Kasus ini melatih membaca tabel kontingensi dan menafsirkan hasil pada data sosial resmi. Mahasiswa juga belajar memahami batas penafsiran agregat."},
        {"title": "MAUP pada perbandingan kemiskinan kecamatan versus kabupaten", "location": "Indonesia, data kemiskinan BPS", "detail": "Peta dan statistik kemiskinan Indonesia disajikan pada unit kabupaten/kota, tetapi pola bisa berubah ketika dianalisis di kecamatan atau desa. Kasus ini memperlihatkan MAUP secara nyata: agregasi yang berbeda menghasilkan kesimpulan berbeda tentang lokasi kemiskinan. Mahasiswa dilatih menyatakan batas agregasi dalam setiap laporan."},
        {"title": "Uji perbedaan curah hujan antar stasiun BMKG pada praktikum", "location": "Stasiun meteorologi BMKG di berbagai wilayah Indonesia", "detail": "Data curah hujan bulanan dari beberapa stasiun BMKG menjadi bahan latihan ANOVA atau uji Mann-Whitney pada praktikum. Kasus ini mengajarkan penanganan data lingkungan riil yang sering tidak normal dan punya musiman. Mahasiswa belajar memilih uji sesuai sifat data, bukan sesuai kebiasaan."}
    ],
    "internationalExample": "Penelitian klasik W. S. Robinson tahun 1950 di Amerika Serikat memperlihatkan fallasi ekologis: korelasi antar negara bagian tentang buta huruf dan imigrasi berbeda jauh dari korelasi antar individu. Kasus ini menjadi rujukan internasional abadi bahwa data agregat wilayah tidak boleh dipakai untuk menyimpulkan perilaku individu.",
    "topics": [
        {
            "topic_id": "J-02-t1",
            "titleId": "Fondasi Statistik Deskriptif",
            "introId": "Topik pembuka melatih cara merangkum data geografis secara jujur sebelum pengujian formal. Deskripsi yang tepat menentukan mutu seluruh analisis berikutnya.",
            "subtopics": [
                {"id": "J-02-t1-s1", "titleId": "Ukuran tendensi sentral", "explanationId": "Rata-rata, median, dan modus merangkum data dengan cara berbeda: rata-rata sensitif terhadap outlier, median lebih tahan terhadap ekstrem. Data distribusi pendapatan antar kabupaten sering lebih adil dirangkum median karena ekor panjang. Mahasiswa belajar memilih ukuran sesuai bentuk distribusi, bukan menghitung semuanya tanpa menafsirkan."},
                {"id": "J-02-t1-s2", "titleId": "Ukuran dispersi dan variabilitas", "explanationId": "Simpangan baku, varians, rentang, dan koefisien variasi mengukur sebaran data. Dua kecamatan dengan rata-rata pendapatan sama bisa sangat berbeda pemerataannya, dan dispersi menangkap perbedaan itu. Pada konteks geografi, dispersi antar wilayah juga menjadi pintu masuk analisis ketimpangan.", "misconception": "Melaporkan rata-rata tanpa ukuran sebaran; pembaca tidak dapat menilai apakah rata-rata itu mewakili seluruh wilayah."},
                {"id": "J-02-t1-s3", "titleId": "Skewness dan kurtosis", "explanationId": "Skewness mengukur kemencengan distribusi dan kurtosis mengukur ketajaman ekornya, keduanya krusial sebelum memilih uji parametrik. Distribusi luas sawah per desa yang miring ke kanan menuntut transformasi atau uji non-parametrik. Mahasiswa belajar membaca nilai dan bentuknya pada histogram dan grafik Q-Q."},
                {"id": "J-02-t1-s4", "titleId": "Distribusi frekuensi dan grafik", "explanationId": "Tabel frekuensi, histogram, boxplot, dan grafik lintasan mengungkap pola yang tersembunyi dalam tabel angka. EDA ala Tukey menuntut visualisasi lebih dahulu sebelum uji formal. Praktiknya, mahasiswa memplot distribusi data survei lapangan dan mengidentifikasi outlier yang layak ditelusuri ke lapangan."},
                {"id": "J-02-t1-s5", "titleId": "Mendeskripsikan distribusi data spasial", "explanationId": "Data geografis membawa koordinat dan kecenderungan tetangga, sehingga deskripsi memerlukan peta dan statistik spasial dasar seperti kernel density. Statistik klasik berasumsi pengamatan independen, sementara data ruang sering berkorelasi spasial. Mahasiswa mengenali batas ini sejak awal agar tidak menyalahgunakan uji klasik pada data ruang."}
            ]
        },
        {
            "topic_id": "J-02-t2",
            "titleId": "Dasar-Dasar Inferensi",
            "introId": "Topik ini menjelaskan bagaimana sampel digunakan untuk menyimpulkan populasi. Logika inferensi dan kesalahan tipe I/II menjadi inti diskusi.",
            "subtopics": [
                {"id": "J-02-t2-s1", "titleId": "Distribusi sampling", "explanationId": "Distribusi sampling adalah distribusi statistik sampel seperti rata-rata di banyak sampel yang mungkin. Konsep ini menjelaskan mengapa hasil sampel berfluktuasi dan bagaimana kesimpulan populasi dibangun. Pada praktik survei wilayah, memahami distribusi sampling mencegah kesimpulan berlebihan dari satu sampel kecil."},
                {"id": "J-02-t2-s2", "titleId": "Penerapan teorema limit terpusat", "explanationId": "Teorema limit terpusat membuat rata-rata sampel mendekati normal ketika sampel cukup besar meskipun data dasarnya tidak normal. Ini menjadi alasan uji parametrik tetap dapat dipakai pada banyak data geografis dengan sampel besar. Mahasiswa menghitung kesalahan baku dan menafsirkan konsekuensinya pada data riil."},
                {"id": "J-02-t2-s3", "titleId": "Interval kepercayaan", "explanationId": "Interval kepercayaan memberi rentang estimasi parameter beserta presisinya, misalnya interval 95 persen untuk rata-rata luas lahan terbakar per kecamatan. Interval yang lebar menandakan data sedikit atau sebaran tinggi. Melaporkan interval bersama estimasi titik adalah standar laporan modern yang lebih jujur daripada hanya p-value."},
                {"id": "J-02-t2-s4", "titleId": "Logika pengujian hipotesis", "explanationId": "Pengujian dimulai dari hipotesis nol dan alternatif, memilih statistik uji, menetapkan taraf signifikansi, lalu mengambil keputusan. Yang ditolak adalah hipotesis nol, bukan bukti bahwa hipotesis alternatif pasti benar. Mahasiswa melatih menulis hipotesis dua arah dan satu arah yang sesuai teori.", "misconception": "Mengartikan p-value sebagai probabilitas hipotesis nol benar; makna sebenarnya adalah probabilitas data se ekstrem itu bila hipotesis nol benar."},
                {"id": "J-02-t2-s5", "titleId": "Kesalahan tipe I dan tipe II", "explanationId": "Tipe I menolak hipotesis nol yang sebenarnya benar, tipe II gagal menolak hipotesis nol yang salah. Taraf alpha mengendalikan tipe I, sedangkan kekuatan uji dan ukuran sampel mengendalikan tipe II. Dalam konteks geografi, kesimpulan kebijakan dari sampel kecil sering menjadi korban tipe II.", "misconception": "Menganggap kesalahan tipe I satu-satunya risi; riset dengan kekuatan uji rendah justru sering mengalami tipe II."}
            ]
        },
        {
            "topic_id": "J-02-t3",
            "titleId": "Uji Parametrik",
            "introId": "Topik ini melatih uji-t dan ANOVA dengan pemeriksaan asumsi yang disiplin. Mahasiswa menjalankan analisis penuh di SPSS, R, dan Python.",
            "subtopics": [
                {"id": "J-02-t3-s1", "titleId": "Uji-t satu dan dua sampel", "explanationId": "Uji-t satu sampel membandingkan rata-rata sampel dengan nilai acuan, sedangkan uji-t dua sampel independen membandingkan dua wilayah atau kelompok. Contoh latihan: membandingkan rata-rata ketinggian muka air banjir antar dua kawasan. Hasilnya dilaporkan bersama statistik uji, derajat bebas, dan interval kepercayaan."},
                {"id": "J-02-t3-s2", "titleId": "Perbandingan berpasangan (paired)", "explanationId": "Uji-t berpasangan dipakai ketika unit yang sama diukur dua kali, misalnya sebelum dan sesudah intervensi irigasi pada desa yang sama. Desain berpasangan menekan variabilitas antar unit sehingga lebih sensitif. Mahasiswa belajar membedakan desain independen dan berpasangan karena salah memilih menurunkan validitas."},
                {"id": "J-02-t3-s3", "titleId": "ANOVA satu faktor dan faktorial", "explanationId": "ANOVA satu faktor menguji perbedaan rata-rata lebih dari dua kelompok, misalnya tiga jenis tutupan lahan, sedangkan ANOVA faktorial menilai dua faktor sekaligus beserta interaksinya. Analisisnya berangkat dari pemecahan variasi total. Mahasiswa menjalankan latihan ANOVA pada data transek tanah atau iklim.", "misconception": "Menganggap ANOVA signifikan berarti semua pasang kelompok berbeda; signifikansi keseluruhan baru menunjukkan ada perbedaan, lokasinya perlu uji lanjutan."},
                {"id": "J-02-t3-s4", "titleId": "Prosedur post-hoc", "explanationId": "Uji post-hoc seperti Tukey HSD atau Bonferroni menandai pasangan kelompok mana yang berbeda setelah ANOVA signifikan. Pemilihan prosedur memengaruhi pengendalian kesalahan tipe I akibat perbandingan berganda. Laporan menyebut prosedur post-hoc yang dipakai beserta alasan teknisnya."},
                {"id": "J-02-t3-s5", "titleId": "Pemeriksaan asumsi: normalitas dan homoskedastisitas", "explanationId": "Sebelum uji parametrik, asumsi normalitas diperiksa lewat Shapiro-Wilk atau grafik Q-Q dan homogenitas varians lewat Levene. Pelanggaran ringan pada sampel besar bisa ditoleransi, sedangkan pelanggaran berat menuntut transformasi atau uji non-parametrik. Praktik ini menjaga hasil uji tidak mengandung artefak metode."}
            ]
        },
        {
            "topic_id": "J-02-t4",
            "titleId": "Uji Non-Parametrik",
            "introId": "Topik ini menyajikan alternatif ketika asumsi parametrik dilanggar. Mahasiswa belajar kapan non-parametrik lebih tepat dipilih.",
            "subtopics": [
                {"id": "J-02-t4-s1", "titleId": "Chi-kuadrat goodness-of-fit dan independensi", "explanationId": "Chi-kuadrat goodness-of-fit menguji kesesuaian frekuensi teramati dengan distribusi acuan, sedangkan chi-kuadrat independensi menguji hubungan dua variabel kategorik pada tabel kontingensi. Contoh: hubungan jenis pekerjaan dan pilihan moda transportasi di hasil survei. Syarat utamanya adalah frekuensi harapan yang cukup besar."},
                {"id": "J-02-t4-s2", "titleId": "Uji Mann-Whitney U", "explanationId": "Mann-Whitney U adalah padanan non-parametrik uji-t dua sampel independen yang bekerja pada peringkat. Uji ini tepat untuk data ordinal seperti skor persepsi atau data numerik tidak normal dengan sampel kecil. Interpretasi dilaporkan pada median dan distribusi, bukan rata-rata yang terdistorsi."},
                {"id": "J-02-t4-s3", "titleId": "Uji Kruskal-Wallis", "explanationId": "Kruskal-Wallis memperluas Mann-Whitney untuk lebih dari dua kelompok, menjadi alternatif ANOVA satu faktor pada data tidak normal. Setelah signifikan, perbandingan pasangan lanjutan memakai prosedur non-parametrik. Latihan umumnya membandingkan skor kualitas lingkungan antar tiga kawasan."},
                {"id": "J-02-t4-s4", "titleId": "Uji Wilcoxon signed-rank", "explanationId": "Wilcoxon signed-rank adalah padanan non-parametrik uji-t berpasangan yang membandingkan dua pengukuran pada unit sama menggunakan perbedaan berperingkat. Contoh: menilai perubahan kualitas udara sebelum dan sesudah kebijakan pada stasiun sama. Uji ini sensitif terhadap arah perbedaan, bukan hanya tanda."},
                {"id": "J-02-t4-s5", "titleId": "Kapan uji non-parametrik lebih disukai", "explanationId": "Non-parametrik dipilih saat data ordinal, sampel kecil, outlier berat, atau asumsi normalitas dan homoskedastisitas gagal. Harganya adalah kehilangan sedikit kekuatan statistik bila data sebenarnya memenuhi asumsi parametrik. Keputusan yang baik selalu didahului diagnosa data, bukan pilihan otomatis."}
            ]
        },
        {
            "topic_id": "J-02-t5",
            "titleId": "Korelasi dan Regresi",
            "introId": "Topik ini naik ke analisis hubungan antar variabel, dari korelasi hingga regresi berganda. Fokusnya bukan sekadar angka, tetapi penafsiran yang disiplin.",
            "subtopics": [
                {"id": "J-02-t5-s1", "titleId": "Korelasi Pearson dan Spearman", "explanationId": "Pearson mengukur hubungan linear dua variabel numerik, sedangkan Spearman mengukur hubungan monotonik melalui peringkat dan cocok untuk data ordinal atau tidak normal. Korelasi tidak berarti kausalitas, dan kehadiran variabel tersembunyi harus diwaspadai. Mahasiswa belajar melaporkan koefisien beserta signifikansi dan grafik pencarnya."},
                {"id": "J-02-t5-s2", "titleId": "Regresi linear sederhana", "explanationId": "Regresi sederhana memodelkan hubungan linear satu prediktor dengan respons, menghasilkan kemiringan yang menyatakan perubahan rata-rata respons per satu unit prediktor. Latihan klasik: memodelkan luas permukiman terhadap jarak ke pusat kota. Kualitas model dinilai lewat R kuadrat dan pola residual.", "misconception": "Menafsirkan R kuadrat tinggi sebagai bukti kausalitas; R kuadrat hanya mengukur kesesuaian linear, bukan mekanisme sebab-akibat."},
                {"id": "J-02-t5-s3", "titleId": "Regresi berganda dengan variabel dummy", "explanationId": "Regresi berganda memuat beberapa prediktor sekaligus, dan variabel dummy memasukkan kategori seperti jenis wilayah atau tipe desa. Koefisien ditafsirkan sebagai efek murni variabel lain dikendalikan (ceteris paribus). Mahasiswa menyusun model PDRB dengan prediktor sosial-ekonomi dan dummy kawasan."},
                {"id": "J-02-t5-s4", "titleId": "Asumsi, residual, dan multikolinearitas", "explanationId": "Diagnosa regresi memeriksa normalitas residual, homoskedastisitas, independensi, linearitas, serta multikolinearitas lewat VIF. Residual bermotif sistematis menandakan model salah bentuk atau ada struktur spasial yang belum ditangani. Pada data wilayah, autokorelasi residual sering muncul dan menjadi pintu masuk ekonometrik spasial."},
                {"id": "J-02-t5-s5", "titleId": "Prediksi dan interpretasi", "explanationId": "Model yang baik dapat dipakai memprediksi nilai respons untuk wilayah baru dengan memperhatikan rentang data. Interpretasi harus menyebut satuan, arah, ketidakpastian, dan batas ekstrapolasi. Mahasiswa berlatih menulis paragraf interpretasi model yang siap masuk bab pembahasan skripsi."}
            ]
        },
        {
            "topic_id": "J-02-t6",
            "titleId": "Pelaporan Hasil dan Jebakan Statistik Geografi",
            "introId": "Topik penutup melatih pelaporan akademik dan kesadaran akan jebakan khas data geografis. Laboratorium lintas perangkat menjadi puncaknya.",
            "subtopics": [
                {"id": "J-02-t6-s1", "titleId": "Penyajian tabel statistik", "explanationId": "Tabel akademik memuat label jelas, satuan, ukuran sampel, statistik uji, derajat bebas, nilai p, dan interval kepercayaan bila relevan. Format kampus atau jurnal harus diikuti konsisten, dan tabel tidak boleh menggantikan narasi penafsiran. Mahasiswa berlatih menata tabel hasil survei lapangan sendiri."},
                {"id": "J-02-t6-s2", "titleId": "Menafsirkan p-value dengan benar", "explanationId": "p-value menyatakan probabilitas data se ekstrem yang diamati bila hipotesis nol benar, bukan peluang hipotesis benar atau ukuran kepentingan efek. Signifikansi tanpa ukuran efek dapat menyesatkan, apalagi pada sampel besar. Laporan modern menyarankan ukuran efek dan interval kepercayaan menyertai p-value.", "misconception": "Menyatakan hasil tidak signifikan berarti tidak ada efek; bisa jadi uji kurang kuat (power rendah) atau sampel terlalu kecil."},
                {"id": "J-02-t6-s3", "titleId": "Fallasi ekologis", "explanationId": "Fallasi ekologis terjadi ketika data agregat wilayah dipakai menyimpulkan perilaku individu, seperti menyimpulkan warga kabupaten tertentu lebih terdidik hanya dari rata-rata pendidikan wilayah. Kasus klasik Robinson 1950 memperlihatkan korelasi agregat bisa berbeda dari korelasi individual. Peneliti geografi wajib menyatakan level analisisnya dengan tegas."},
                {"id": "J-02-t6-s4", "titleId": "Masalah unit area yang dapat dimodifikasi (MAUP)", "explanationId": "MAUP menyatakan bahwa statistik dan pola berubah mengikuti pemilihan unit area dan skala, sebagaimana dibahas Openshaw. Contoh nyata: peta kemiskinan BPS bisa terlihat berbeda antar agregasi kecamatan dan kabupaten. Strategi mitigasi mencakup uji sensitivitas unit area dan penggunaan unit yang bermakna fungsional."},
                {"id": "J-02-t6-s5", "titleId": "Praktik perangkat lunak: SPSS, R, dan Python statsmodels", "explanationId": "Mahasiswa menyelesaikan satu latihan yang sama di SPSS, R, dan Python statsmodels agar memahami logika di balik tombol dan fungsi. Replication exercise menegaskan bahwa hasil analisis harus dapat direplikasi siapa pun dengan kode yang terdokumentasi. Kebiasaan menyimpan skrip dan data menjadi fondasi sains terbuka di mata kuliah lanjutan."}
            ]
        }
    ],
    "practicalExercises": [
        {"title": "Laboratorium deskriptif dan eksploratif", "task": "Ambil satu tabel sosial-ekonomi BPS tingkat kabupaten/kota, buat ringkasan tendensi sentral, dispersi, skewness, histogram, dan boxplot, lalu tulis tiga paragraf temuan eksploratif."},
        {"title": "Uji hipotesis pada data survei lapangan", "task": "Gunakan hasil survei mahasiswa (minimal 30 responden), rumuskan dua hipotesis, jalankan uji yang sesuai (uji-t, chi-kuadrat, atau Mann-Whitney) di SPSS/R, dan laporkan lengkap dengan asumsi serta ukuran efek."},
        {"title": "Regresi dan diagnosa model", "task": "Bangun regresi berganda PDRB kabupaten/kota dengan data BPS, lakukan diagnosa residual dan VIF, perbaiki model berdasarkan diagnosa, dan tulis interpretasi koefisien siap bab pembahasan."},
        {"title": "Eksperimen MAUP mini", "task": "Hitung rata-rata dan distribusi satu indikator pada dua agregasi berbeda (kecamatan versus kabupaten/kota), bandingkan peta dan pola, lalu tulis memo mengenai dampak MAUP pada kesimpulan."}
    ],
    "evaluationQuestions": [
        {"q": "Jelaskan perbedaan uji parametrik dan non-parametrik serta kriteria pemilihannya pada data geografis.", "type": "konsep"},
        {"q": "Kritisi laporan penelitian yang menyatakan hubungan dua variabel wilayah kausal hanya berdasar korelasi Pearson yang tinggi; sertakan penjelasan fallasi ekologis dan MAUP.", "type": "esai"},
        {"q": "Data curah hujan lima titik (mm): 120, 150, 130, 160, 140. Hitunglah rata-rata dan simpangan baku sampelnya.", "type": "numerik"},
        {"q": "Jelaskan makna p-value yang benar dan mengapa signifikansi tanpa ukuran efek dapat menyesatkan.", "type": "konsep"},
        {"q": "Susunlah argumen akademik mengapa hasil statistik wilayah harus disertai uji sensitivitas unit area, dengan contoh data BPS pada dua agregasi berbeda.", "type": "esai"}
    ],
    "commonMistakes": [
        "Melaporkan rata-rata tanpa ukuran sebaran dan grafik distribusi.",
        "Memakai uji parametrik tanpa memeriksa asumsi normalitas dan homoskedastisitas.",
        "Menafsirkan p-value sebagai probabilitas hipotesis nol benar.",
        "Menyimpulkan kausalitas dari korelasi, dan menyimpulkan perilaku individu dari data agregat wilayah.",
        "Mengabaikan MAUP sehingga kesimpulan wilayah berubah begitu batas area berubah."
    ],
    "conceptualSummary": "Statistik geografi menegaskan bahwa klaim wilayah yang kredibel lahir dari deskripsi jujur, inferensi disiplin, dan model yang didiagnosa. Pemilihan uji parametrik atau non-parametrik harus berangkat dari sifat data dan pemeriksaan asumsi, bukan kebiasaan. Korelasi dan regresi membuka kemampuan eksplanasi, tetapi menuntut kehati-hatian pada kausalitas, asumsi, dan struktur spasial. Jebakan khas geografi seperti fallasi ekologis dan MAUP mengingatkan bahwa unit analisis wilayah membawa konsekuensi penafsiran. Penguasaan pelaporan akademik dan replikasi lintas perangkat membuat mahasiswa siap menghadapi analisis spasial lanjutan.",
    "competenciesId": [
        "Menghitung dan menafsirkan statistik deskriptif data geografis",
        "Memilih dan menjalankan uji parametrik serta non-parametrik secara tepat",
        "Membangun dan mendesain diagnosa model regresi berganda",
        "Mendeteksi jebakan statistik geografis seperti MAUP dan fallasi ekologis",
        "Melaporkan hasil statistik sesuai standar akademik"
    ],
    "finalCompetency": "Mahasiswa mampu menjalankan analisis statistik geografis yang valid, dari deskripsi data hingga regresi berganda yang didiagnosa, dan melaporkannya secara akademik tanpa terjebak fallasi ekologis dan MAUP."
}
