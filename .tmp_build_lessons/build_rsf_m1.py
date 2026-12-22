# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "rsf-m1-l1",
    "title": "Radiasi Elektromagnetik dan Interaksi Atmosfer",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan sifat radiasi elektromagnetik dan bagian spektrum yang dipakai penginderaan jauh.",
        "Menguraikan interaksi radiasi dengan atmosfer melalui hamburan dan penyerapan.",
        "Menjelaskan konsep jendela atmosfer dan implikasinya bagi pemilihan band sensor.",
        "Menjelaskan interaksi radiasi dengan objek permukaan serta konsep tanda tangan spektral.",
        "Menghubungkan prinsip fisika dengan tantangan pemantauan wilayah tropis Indonesia."
    ],
    "prerequisites": [
        "Menyelesaikan modul gisf-m1 atau memahami konsep dasar geografi",
        "Pemahaman fisika dasar tentang gelombang dan energi"
    ],
    "keyConcepts": [
        { "term": "Radiasi elektromagnetik", "definition": "Energi yang merambat sebagai gelombang dan menjadi media informasi utama penginderaan jauh, dicirikan oleh panjang gelombang dan frekuensi." },
        { "term": "Panjang gelombang", "definition": "Jarak antara dua puncak gelombang berurutan; rentang panjang gelombang tertentu disebut band pada sensor." },
        { "term": "Hamburan (scattering)", "definition": "Penyebaran radiasi ke segala arah saat bertemu partikel atmosfer; jenisnya bergantung pada perbandingan ukuran partikel dan panjang gelombang." },
        { "term": "Penyerapan (absorption)", "definition": "Proses atmosfer menelan energi radiasi pada rentang gelombang tertentu, terutama oleh uap air, karbon dioksida, dan ozon." },
        { "term": "Jendela atmosfer", "definition": "Rentang panjang gelombang yang lolos atmosfer dengan penyerapan rendah sehingga dipilih sensor untuk mengamati permukaan." },
        { "term": "Tanda tangan spektral", "definition": "Pola pantulan khas suatu objek sepanjang panjang gelombang yang menjadi dasar pengenalan objek dari citra." },
        { "term": "Tepi merah (red edge)", "definition": "Kenaikan pantulan vegetasi sehat yang tajam antara merah dan inframerah dekat, yang menjadi dasar banyak indeks vegetasi." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Radiasi Elektromagnetik dan Spektrum yang Dipakai",
            "level": 1,
            "contentMd": "Penginderaan jauh mengukur energi elektromagnetik yang berinteraksi dengan permukaan bumi. Radiasi elektromagnetik merambat sebagai gelombang, dan panjang gelombangnya menentukan perilakunya: bagaimana ia disebarkan atmosfer, diserap molekul, dan dipantulkan objek. Sensor tidak melihat warna seperti mata manusia secara langsung; sensor mengukur energi pada rentang panjang gelombang tertentu yang disebut band.\n\nBagian spektrum yang paling banyak dipakai meliputi cahaya tampak sekitar 0,4 sampai 0,7 mikrometer; inframerah dekat (NIR) sekitar 0,7 sampai 1,3 mikrometer; inframerah pendek (SWIR) sekitar 1,3 sampai 3,0 mikrometer; inframerah termal sekitar 8 sampai 14 mikrometer; serta gelombang mikro dengan panjang gelombang sentimeter sampai desimeter.\n\nSetiap bagian membawa informasi berbeda. Cahaya tampak membentuk citra yang mirip penglihatan manusia; NIR membawa sinyal kesehatan vegetasi; SWIR peka terhadap kandungan air dan jejak kebakaran; termal menyatakan suhu permukaan; gelombang mikro menembus awan dan mengukur kekasaran permukaan. Pemahaman ini menjelaskan mengapa sensor membawa banyak band: setiap band adalah jendela ke sifat permukaan yang berbeda."
        },
        {
            "id": "s2",
            "heading": "Interaksi Radiasi dengan Atmosfer",
            "level": 1,
            "contentMd": "Sebelum mencapai sensor, radiasi dari matahari harus melewati atmosfer. Dua proses utama mengubahnya: hamburan dan penyerapan. Hamburan (scattering) menyebar energi ke segala arah sehingga sebagian radiasi tidak pernah mencapai permukaan dan sebagian masuk ke sensor dari arah yang bukan target.\n\nJenis hamburan bergantung pada perbandingan ukuran partikel dan panjang gelombang. Hamburan Rayleigh terjadi pada partikel yang jauh lebih kecil dari panjang gelombang, dan kekuatannya menurun tajam pada panjang gelombang lebih panjang; itulah sebabnya langit tampak biru dan citra band biru tampak kabut. Hamburan Mie terjadi pada partikel sebanding dengan panjang gelombang seperti aerosol dan tetesan asap, sehingga citra hari kebakaran tampak buram. Hamburan nonselektif terjadi pada tetesan air besar dan menyebar semua warna sama rata, yang kita rasakan sebagai awan tebal berwarna putih.\n\nPenyerapan (absorption) menghilangkan energi pada rentang tertentu. Uap air menyerap kuat di inframerah, karbon dioksida menyerap pada rentang tertentu, dan ozon menyerap radiasi ultraviolet. Akibatnya, tidak semua bagian spektrum berguna untuk mengamati permukaan; hanya rentang yang lolos itulah yang dipilih produsen sensor."
        },
        {
            "id": "s3",
            "heading": "Jendela Atmosfer dan Pemilihan Band",
            "level": 2,
            "contentMd": "Jendela atmosfer adalah rentang panjang gelombang yang lewat dengan penyerapan rendah. Jendela utama meliputi sebagian besar cahaya tampak dan NIR, beberapa celah di SWIR, dan rentang termal sekitar 8 sampai 14 mikrometer. Sensor disusun agar bandnya jatuh di dalam jendela, karena energi yang diterima pada rentang yang diserap atmosfer lebih banyak menceritakan atmosfer daripada permukaan.\n\nKonsep ini menjelaskan keputusan desain yang mungkin terasa aneh pada pandangan pertama. Band termal Landsat bekerja pada rentang di mana atmosfer relatif transparan terhadap energi suhu bumi. Band SWIR pada Sentinel-2 dipilih pada celah yang menembus asap tipis lebih baik daripada band tampak. Band gelombang mikro pada satelit radar bekerja sama sekali di luar jendela biasa, namun tetap berguna karena awan hampir tidak mengganggunya.\n\nBagi pengguna data, pelajaran praktisnya sederhana namun sering diabaikan: band yang berbeda tidak setara dalam kualitas sinyalnya. Band biru paling rentan kabut atmosfer; NIR dan SWIR lebih bersih; termal memerlukan koreksi khusus. Ketika membandingkan hasil antar band atau antar tanggal, kondisi atmosfer saat akuisisi harus masuk pertimbangan, karena atmosfer yang berbeda mengubah nilai pantulan yang terukur."
        },
        {
            "id": "s4",
            "heading": "Interaksi dengan Permukaan dan Tanda Tangan Spektral",
            "level": 3,
            "contentMd": "Radiasi yang tiba di permukaan mengalami tiga nasib: dipantulkan, diserap, atau ditransmisikan. Perbandingan ketiganya bervariasi menurut panjang gelombang dan sifat objek. Pola pantulan khas objek sepanjang spektrum itulah yang disebut tanda tangan spektral (spectral signature), dan menjadi dasar pengenalan objek dari citra multispektral.\n\nVegetasi sehat memberi contoh paling klasik. Klorofil menyerap kuat cahaya merah untuk fotosintesis, sehingga pantulan merah rendah. Struktur daun memantulkan kuat NIR, sehingga pantulan inframerah dekat tinggi. Di antara keduanya terjadi lonjakan tajam yang disebut tepi merah (red edge). Vegetasi stres kehilangan klorofil sehingga pantulan merah naik dan tepi merah melemah. Perbedaan pantulan merah dan NIR itulah yang dimanfaatkan indeks vegetasi seperti NDVI.\n\nAir menyerap kuat di NIR dan SWIR sehingga tampak gelap pada band tersebut; permukaan air jernih berbeda dari air keruh yang memantulkan lebih banyak di tampak. Tanah dan batuan memiliki pantulan yang naik bertahap menurut panjang gelombang dengan variasi menurut kandungan mineral dan kelembapan. Perkembangan pantulan rendah di SWIR membedakan area terbakar dari vegetasi. Mengenali pola dasar ini memungkinkan mahasiswa membaca citra multispektral dengan logika fisika, bukan dengan menebak warna."
        },
        {
            "id": "s5",
            "heading": "Implikasi bagi Pemantauan Tropis Indonesia",
            "level": 4,
            "contentMd": "Prinsip fisika di atas menemukan ujian nyata di wilayah tropis. Indonesia yang berada di lingkungan lembap dengan konveksi kuat mengalami tutupan awan yang tinggi sepanjang tahun. Sensor pasif optik yang mengandalkan jendela tampak dan inframerah sering gagal memperoleh citra bersih pada tanggal yang diinginkan, sehingga arsip citra per tanggal tertentu dapat memiliki banyak kekosongan awan.\n\nKonsekuensi pemilihan sensor mengikuti fisika. Untuk pemantauan yang tidak boleh berhenti saat musim hujan, seperti pemetaan luapan banjir dan pemantauan kebakaran berbulan hujan, sensor radar pada gelombang mikro menjadi pilihan utama karena awan tidak menghalanginya. Untuk pemantauan atmosfer itu sendiri, satelit geostasioner yang dipakai Badan Meteorologi, Klimatologi, dan Geofisika mengamati wilayah Indonesia berkala sehingga perkembangan konveksi dan asap dapat diikuti.\n\nFisika juga menjelaskan praktik analisis. Koreksi atmosferik diperlukan sebelum membandingkan pantulan antar tanggal, karena kondisi atmosfer yang berbeda mengaburkan perubahan permukaan yang sebenarnya. Masking awan menjadi langkah wajib pada citra tropis. Dan ketika band SWIR digunakan untuk mendeteksi area terbakar, kejayaannya ada karena jejak kebakaran kehilangan kandungan air dan vegetasi. Pemahaman fisika membuat mahasiswa memilih band dan sensor dengan alasan, bukan dengan kebiasaan."
        }
    ],
    "exercise": {
        "title": "Latihan: Menjelaskan Pilihan Band dengan Fisika Radiasi",
        "prompt": "Jawab empat pertanyaan berikut dengan penjelasan fisika yang benar, bukan sekadar kebiasaan: (1) mengapa vegetasi sehat tampak gelap pada band merah dan terang pada band inframerah dekat; (2) mengapa band inframerah pendek (SWIR) efektif untuk memetakan area terbakar; (3) mengapa citra band biru paling rentan tampak kabut pada hari cerah pun; (4) mengapa sensor radar dapat memetakan luapan banjir saat hujan sedangkan sensor optik tidak. Untuk setiap jawaban sebutkan proses atmosfer atau interaksi permukaan yang berperan.",
        "hints": [
            "Pertanyaan 1 dan 2 berkaitan dengan interaksi radiasi di permukaan: penyerapan klorofil, struktur daun, dan kandungan air.",
            "Pertanyaan 3 dan 4 berkaitan dengan interaksi di atmosfer: hamburan Rayleigh, dan sifat gelombang mikro terhadap tetesan awan."
        ],
        "solution": "(1) Klorofil pada daun sehat menyerap kuat radiasi merah untuk fotosintesis sehingga pantulan merah rendah, sedangkan struktur jaringan daun memantulkan kuat inframerah dekat; lonjakan antara keduanya adalah tepi merah, dan selisih pantul itulah yang dipakai indeks vegetasi. (2) Area terbakar kehilangan vegetasi dan kandungan air; pantulan vegetasi hidup di SWIR rendah karena air diserap kuat, sedangkan jejak kebakaran kering memantulkan tinggi di SWIR, sehingga kontras antara area terbakar dan vegetasi sekitar paling tajam pada band itu; asap tipis juga lebih mudah menembus pada SWIR daripada band tampak. (3) Band biru memiliki panjang gelombang paling pendek di antara band tampak sehingga paling kuat terkena hamburan Rayleigh oleh molekul atmosfer; radiasi yang masuk ke sensor dari segala arah mengaburkan permukaan sehingga band biru paling rentan tampak kabut. (4) Radar bekerja pada gelombang mikro yang panjang gelombangnya jauh melebihi ukuran tetesan awan sehingga awan hampir transparan; sinyal mencapai permukaan dan membedakan air tenang yang memantulkan sinyal menjauh dari sensor dengan daratan yang memantulkan lebih banyak; sensor optik pada rentang tampak dan inframerah justru diblokir awan tebal melalui hamburan nonselektif. Pelajaran umum: pemilihan band dan sensor harus dijelaskan dengan mekanisme fisika, bukan dengan kebiasaan melihat contoh."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Badan Meteorologi, Klimatologi, dan Geofisika. Portal data dan informasi atmosfer Indonesia: bmkg.go.id."
    ]
}

L2 = {
    "id": "rsf-m1-l2",
    "title": "Resolusi, Platform, dan Sensor Pasif-Aktif",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan empat jenis resolusi dan tarikan menarik (trade-off) antar resolusi.",
        "Membedakan platform satelit, udara, dan drone beserta kegunaan masing-masing.",
        "Membedakan sensor pasif dan sensor aktif beserta contoh dan implikasinya.",
        "Menjelaskan orbit matahari sinkron dan geostasioner serta pola revisita yang dihasilkan.",
        "Memilih citra yang sesuai untuk kebutuhan analisis tertentu dengan alasan yang bisa dipertanggungjawabkan."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran rsf-m1-l1 tentang radiasi dan interaksi atmosfer",
        "Memahami perbedaan data vektor dan raster pada tingkat dasar"
    ],
    "keyConcepts": [
        { "term": "Resolusi spasial", "definition": "Ukuran objek terkecil yang dapat dibedakan pada citra, lazim disebut sebagai ukuran piksel di permukaan bumi." },
        { "term": "Resolusi spektral", "definition": "Jumlah dan lebar band yang direkam sensor; sensor hiperspektral memiliki banyak band sempit, multispektral sedikit band lebar." },
        { "term": "Resolusi radiometrik", "definition": "Kemampuan sensor membedakan tingkat energi; dinyatakan dalam jumlah tingkat nilai yang dapat direkam." },
        { "term": "Resolusi temporal", "definition": "Frekuensi citra ulang suatu wilayah yang ditentukan oleh orbit dan jumlah satelit." },
        { "term": "Platform", "definition": "Wadah yang membawa sensor, seperti satelit, pesawat, atau drone; ketinggian dan kestabilan platform mempengaruhi citra." },
        { "term": "Sensor pasif", "definition": "Sensor yang mengukur radiasi alami seperti pantulan matahari, sehingga bergantung pada cahaya dan cuaca." },
        { "term": "Sensor aktif", "definition": "Sensor yang memancarkan energinya sendiri seperti radar dan LiDAR sehingga dapat bekerja siang malam dan menembus awan." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Empat Resolusi dan Tarik Menariknya",
            "level": 1,
            "contentMd": "Kualitas citra dijelaskan oleh empat resolusi. Resolusi spasial menyatakan detail ruang, lazim disebut sebagai ukuran piksel seperti 30 meter pada Landsat atau 10 meter pada band tertentu Sentinel-2. Resolusi spektral menyatakan kekayaan informasi gelombang, dari sensor pankromatik satu band, multispektral beberapa band, hingga hiperspektral dengan ratusan band sempit. Resolusi radiometrik menyatakan kehalusan pengukuran energi. Resolusi temporal menyatakan kekerapan citra ulang suatu wilayah.\n\nEmpat resolusi itu menarik satu sama lain. Sensor dengan piksel sangat halus biasanya memiliki cakupan sapuan sempit sehingga revisitanya jarang; sensor dengan cakupan luas dan revisita harian seperti satelit cuaca memiliki piksel kasar. Menambah band menaikkan volume data dan menurunkan kekerapan jika sumber daya tetap. Tidak ada sensor yang menang di semua dimensi sekaligus.\n\nKonsekuensi praktisnya: pemilihan citra adalah pemilihan trade-off yang dijelaskan dengan alasan. Analisis perubahan hutan sepuluh tahun lebih mengutamakan resolusi temporal dan arsip panjang; identifikasi pohon individu mengutamakan resolusi spasial; pemantauan asap harian mengutamakan temporal. Menyatakan prioritas mana yang ditukar dengan apa adalah bagian dari metodologi, bukan sekadar pilihan teknis."
        },
        {
            "id": "s2",
            "heading": "Platform: Satelit, Pesawat, dan Drone",
            "level": 1,
            "contentMd": "Platform adalah wadah sensor, dan tingginya menentukan cakupan serta detail. Satelit mengorbit ratusan hingga puluhan ribu kilometer sehingga mencakup wilayah luas secara berulang; ia ideal untuk pemantauan nasional dan tren jangka panjang. Pesawat terbang pada ketinggian kilometer memberi fleksibilitas waktu dan resolusi halus, kerap dipakai fotogrametri skala kota. Drone terbang rendah memberi resolusi sangat halus dan jadwal yang sepenuhnya di tangan pengguna, tetapi cakupannya kecil per penerbangan.\n\nPerbedaan platform juga memengaruhi regulasi dan biaya. Pengoperasian drone tunduk pada ketentuan penerbangan dan izin wilayah, sedangkan data satelit internasional banyak yang tersedia bebas biaya. Biaya per luasan berubah drastis antar platform: citra satelit gratis paling murah untuk cakupan luas; drone paling efisien untuk lokasi kecil yang butuh detail tinggi.\n\nPilihan yang matang sering menggabungkan platform. Analisis deforestasi provinsi menggunakan arsip satelit; verifikasi lapangan dan pemetaan detail kawasan kritis menggunakan drone; kebutuhan cepat skala kota dapat menggunakan citra pesawat komersial. Platform yang berbeda juga memberi sudut pandang berbeda: satelit memberi kesinambungan waktu, sedangkan drone memberi kesinambungan detail. Memahami peran masing-masing menghindarkan proyek dari kesalahan umum, yaitu memakai satu platform untuk semua pertanyaan."
        },
        {
            "id": "s3",
            "heading": "Sensor Pasif versus Sensor Aktif",
            "level": 2,
            "contentMd": "Sensor pasif mengukur radiasi alami: pantulan matahari pada band tampak dan inframerah, atau radiasi termal bumi. Keunggulannya adalah kemiripan dengan penglihatan manusia dan kekayaan informasi spektral; keterbatasannya adalah ketergantungan pada cahaya dan cuaca. Sensor pasif tidak merekam malam yang gelap dan gagal saat awan tebal menutup permukaan.\n\nSensor aktif memancarkan energi sendiri dan mengukur pantulannya. Radar berbasis gelombang mikro dan LiDAR berbasis pulsa laser adalah contohnya. Karena membawa energinya sendiri, sensor aktif bekerja siang dan malam, dan pada gelombang mikro ia menembus awan. Keterbatasannya adalah citra yang tidak mirip foto dan memerlukan pengolahan khusus, serta pemahaman fisika interaksi sinyal dengan permukaan.\n\nDua jenis sensor saling melengkapi pada wilayah tropis. Sensor pasif optik memberi informasi spektral vegetasi yang kaya saat langit bersih; sensor radar memberi kesinambungan pengamatan saat musim hujan. Proyek yang memantau luapan banjir, misalnya, biasanya menggunakan radar saat hujan dan optik saat cerah untuk konfirmasi. Memahami perbedaan pasif aktif membuat mahasiswa tidak menganggap citra radar sebagai foto, dan tidak menganggap tidak adanya citra optik sebagai tidak adanya data."
        },
        {
            "id": "s4",
            "heading": "Orbit, Revisita, dan Cakupan Sapuan",
            "level": 3,
            "contentMd": "Orbit satelit menentukan pola waktu data. Orbit matahari sinkron membawa satelit melintasi suatu wilayah pada jam lokal yang hampir sama setiap hari, sehingga kondisi penerangan citra konsisten antar tanggal; hampir semua satelit observasi bumi memakainya. Orbit geostasioner menempatkan satelit tetap di atas titik ekuator sehingga ia mengamati piringan bumi yang sama tanpa henti; satelit cuaca seperti Himawari yang dipakai BMKG berada pada orbit ini.\n\nRevisita adalah kekerapan satelit kembali di atas wilayah yang sama. Revisita ditentukan oleh orbit, lebar sapuan (swath), dan jumlah satelit serupa. Satelit dengan sapuan sempit memiliki revisita panjang; dua satelit identik yang beroperasi bersama memotong revisita jadi separuh. Pembandingan jangka panjang juga menuntut konsistensi jam akuisisi, dan di sinilah orbit matahari sinkron memberi nilai besar.\n\nKonsep ini membantu mahasiswa membaca spesifikasi citra dengan bijak. Kalimat bahwa satu satelit memberi citra ulang setiap beberapa hari berlaku untuk cakupan pusatnya, dan bila wilayah menepi atau awan menghalangi, efektifnya lebih jarang. Merencanakan analisis deret waktu berarti merencanakan kekosongan: susun aturan penanganan tanggal tanpa citra, misalnya interpolasi atau penundaan analisis, sejak awal."
        },
        {
            "id": "s5",
            "heading": "Memilih Citra untuk Kebutuhan Tertentu",
            "level": 4,
            "contentMd": "Memilih citra bisa dipandang sebagai tabel keputusan berdasarkan tiga pertanyaan: apa fenomenanya, seberapa detail yang dibutuhkan, dan seberapa sering pengamatannya.\n\nUntuk fenomena yang menyebar dan butuh konteks luas seperti tutupan lahan nasional, citra gratis berresolusi menengah seperti Landsat 30 meter atau Sentinel-2 hingga 10 meter memadai dan arsipnya kaya. Untuk pemantauan cuaca dan asap yang butuh kekerapan tinggi, citra satelit geostasioner yang dikelola BMKG lebih tepat meski pikselnya kasar. Untuk pemantauan yang harus berjalan saat musim hujan seperti luapan banjir, sensor radar menjadi pilihan utama. Untuk inventaris detail tingkat objek seperti kanopi pohon individu, drone atau citra komersial resolusi tinggi lebih tepat.\n\nKeputusan juga harus menyebut keterbatasan. Citra gratis berarti kontrol waktu akuisisi rendah; citra komersial berbiaya berarti keterbatasan anggaran; drone berarti izin operasi dan cakupan sempit. Menuliskan alasan pemilihan citra dalam laporan analisis bukan formalitas: ia membuat kajian dapat direplikasi dan membuat pembaca memahami mengapa kekosongan atau ketelitian tertentu diterima. Praktik pengguna di Indonesia, dari pemantauan kebakaran lahan hingga pemetaan mangrove, menunjukkan bahwa keputusan citra yang dijelaskan dengan baik adalah tanda metodologi yang matang."
        }
    ],
    "exercise": {
        "title": "Latihan: Mencocokkan Kebutuhan dengan Resolusi dan Platform",
        "prompt": "Cocokkan empat kebutuhan berikut dengan pilihan resolusi dan platform yang paling tepat serta satu keterbatasan yang harus diakui: (1) analisis tren deforestasi satu provinsi selama dua puluh tahun; (2) pemantauan luapan banjir harian pada musim hujan; (3) pemantauan awan konvektif dan asap kebakaran setiap jam untuk operasi tanggap; (4) pemetaan detail kanopi mangrove di kawasan konservasi seluas beberapa ratus hektar. Untuk setiap kasus sebutkan alasan pemilihan dan batasannya.",
        "hints": [
            "Tentukan dahulu resolusi mana yang paling tak boleh dikorbankan: temporal untuk tren dan tanggap, spasial untuk detail kanopi.",
            "Ingat bahwa kebutuhan harian saat musim hujan menuntut sensor yang tidak terhalang awan."
        ],
        "solution": "(1) Tren deforestasi dua puluh tahun: citra optik multispektral gratis dengan arsip panjang seperti Landsat 30 meter; alasan: arsip sejak era 1970an memberi kesinambungan waktu dan penerangan konsisten pada orbit matahari sinkron; keterbatasan: piksel 30 meter tidak menangkap pemotongan kecil dan tutupan awan tropis menciptakan kekosongan tanggal. (2) Luapan banjir harian musim hujan: sensor aktif radar pada gelombang mikro; alasan: menembus awan dan bekerja siang malam sehingga pengamatan tidak berhenti; keterbatasan: citra radar tidak mirip foto, membutuhkan pengolahan dan konfirmasi lapangan, dan air tenang versus berombak mengubah sinyal. (3) Pemantauan awan dan asap tiap jam: satelit geostasioner seperti Himawari yang dipakai BMKG; alasan: orbit geostasioner mengamati piringan yang sama berkala tinggi sehingga perkembangan cepat terlihat; keterbatasan: piksel kasar sehingga tidak cocok untuk detail permukaan. (4) Detail kanopi mangrove ratusan hektar: drone atau citra komersial resolusi sangat tinggi; alasan: cakupan kecil dan kebutuhan detail tinggi membuat platform rendah efisien; keterbatasan: perizinan penerbangan dan volume data besar, serta tidak menangkap tren jangka panjang tanpa pengulangan. Pelajaran: setiap pilihan menuntut pengakuan trade-off secara eksplisit dalam metodologi."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press.",
        "Badan Meteorologi, Klimatologi, dan Geofisika. Portal data dan informasi atmosfer Indonesia: bmkg.go.id.",
        "U.S. Geological Survey. EarthExplorer untuk arsip Landsat: earthexplorer.usgs.gov."
    ]
}

MOD = {"moduleId": "rsf-m1", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/rsf-m1.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
