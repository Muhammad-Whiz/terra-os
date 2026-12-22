# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "spdf-m1-l1",
    "title": "Model Vektor: Titik, Garis, dan Poligon",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan model data vektor sebagai representasi objek berbasis koordinat.",
        "Membedakan geometri titik, garis, dan poligon beserta kasus penggunaan dan turunannya.",
        "Menguraikan hubungan antara geometri dan tabel atribut pada satu fitur.",
        "Menilai kekuatan dan keterbatasan model vektor dibandingkan model raster.",
        "Memilih format penyimpanan vektor yang sesuai dengan kebutuhan proyek."
    ],
    "prerequisites": [
        "Menyelesaikan modul gisf-m1 sampai gisf-m3 atau memahami konsep lokasi dan koordinat dasar",
        "Terbiasa menggunakan tabel spreadsheet sederhana"
    ],
    "keyConcepts": [
        { "term": "Model objek", "definition": "Cara memandang dunia sebagai kumpulan objek diskret dengan lokasi, bentuk, dan atribut, yang menjadi dasar model vektor." },
        { "term": "Vertex", "definition": "Titik koordinat pembentuk geometri; garis terdiri atas rangkaian vertex berurutan dan poligon ditutup dari rangkaian vertex." },
        { "term": "Geometri titik, garis, poligon", "definition": "Tiga jenis geometri dasar vektor: titik untuk objek tanpa luas, garis untuk fitur memanjang, poligon untuk area tertutup." },
        { "term": "Atribut", "definition": "Sifat yang melekat pada fitur dan disimpan dalam baris tabel yang terhubung dengan geometrinya." },
        { "term": "Simple Features", "definition": "Standar Open Geospatial Consortium yang membakukan jenis geometri dan operasinya sehingga data dapat dipertukarkan antar perangkat lunak." },
        { "term": "Shapefile", "definition": "Format vektor lama berbasis banyak berkas pendamping yang masih umum dipakai namun memiliki keterbatasan teknis." },
        { "term": "GeoPackage", "definition": "Format vektor dan raster modern berbasis SQLite dalam satu berkas, yang menggantikan shapefile untuk pekerjaan profesional." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Dua Pandangan tentang Dunia",
            "level": 1,
            "contentMd": "Ilmu informasi geografis mengenal dua cara memandang permukaan bumi. Pandangan objek memandang dunia sebagai kumpulan benda diskret: sebuah sumur, satu ruas jalan, satu batas kecamatan. Pandangan medan (field) memandang dunia sebagai nilai yang terus menerus di setiap titik: ketinggian, suhu, kepadatan. Model vektor lahir dari pandangan objek, sedangkan model raster lahir dari pandangan medan.\n\nKonsekuensi praktisnya besar. Ketika fenomena memang diskret, misalnya lokasi panti sosial atau batas desa, vektor menyimpannya efisien dan akurat. Ketika fenomena menyebar tanpa batas tegas, misalnya kabut atau elevasi, paksaan pada bentuk vektor justru mengada ada, karena batas yang digambar akan menyiratkan perubahan mendadak yang tidak sesuai realita.\n\nKeduanya bukan pilihan mutlak, melainkan keputusan pemodelan. Fenomena yang sama bisa dimodelkan dua cara: kepadatan penduduk dapat menjadi poligon kecamatan beratribut jumlah penduduk (vektor), atau permukaan kerapatan hasil interpolasi (raster). Yang menentukan adalah pertanyaan analisis: bila pertanyaannya per kecamatan, model objek lebih pas; bila pertanyaannya ke mana penduduk berkerumun di antara kecamatan, model medan lebih pas."
        },
        {
            "id": "s2",
            "heading": "Tiga Geometri Dasar dan Turunannya",
            "level": 1,
            "contentMd": "Model vektor menyusun semua bentuk dari pasangan koordinat. Geometri titik adalah satu pasangan koordinat yang menyatakan lokasi tanpa dimensi, tepat untuk sumur, menara sinyal, atau lokasi kejadian. Geometri garis adalah rangkaian vertex berurutan yang menyatakan fitur memanjang, tepat untuk jalan, sungai, dan pipa; ia memiliki panjang tetapi tidak memiliki luas. Geometri poligon adalah rangkaian vertex yang ditutup kembali ke titik pertama sehingga membentuk area dengan luas dan keliling.\n\nStandar Simple Features menambahkan turunan yang sering dipakai. Titik majemuk (multipoint) menyimpan banyak titik sebagai satu fitur, misalnya seluruh cabang kantor pos di satu kota. Garis majemuk (multilinestring) menyimpan jaringan terputus sebagai satu fitur, misalnya jalan satu kabupaten yang menyambung banyak ruas. Poligon majemuk (multipolygon) menyimpan area terpisah sebagai satu fitur, contoh klasiknya provinsi kepulauan: satu provinsi terdiri atas banyak pulau tetapi tetap satu baris data.\n\nMemilih geometri yang tepat adalah keputusan analisis, bukan kebiasaan. Menyimpan batas kecamatan sebagai garis menghilangkan sisi dalam antara kecamatan sehingga analisis tumpang tindih tak dapat dilakukan; batas sebaiknya poligon. Sebaliknya, memaksa lokasi kereta sebagai poligon mengada ada bila yang dianalisis adalah stasiun sebagai lokasi akses."
        },
        {
            "id": "s3",
            "heading": "Geometri dan Atribut: Dua Wajah Satu Fitur",
            "level": 2,
            "contentMd": "Fitur vektor selalu terdiri atas dua bagian yang melekat satu sama lain. Bagian geometri menyimpan bentuk dan lokasi: rangkaian koordinat beserta jenis geometrinya. Bagian atribut menyimpan sifat fitur dalam baris tabel: nama, kode wilayah, jumlah penduduk, tanggal survey, dan sebagainya.\n\nHubungan keduanya bersifat satu banding satu pada model fitur modern: setiap baris atribut membawa geometrinya sendiri. Desain itu memudahkan operasi seperti menyaring fitur menurut atribut lalu langsung menggambar hasilnya. Model lama memisahkan geometri dan atribut dalam berkas berbeda yang dihubungkan kunci, dan jejaknya masih terlihat pada struktur shapefile.\n\nKualitas atribut menentukan mutu analisis sama seperti kualitas geometri. Kesalahan umum antara lain menuliskan nama wilayah dengan ejaan tidak konsisten sehingga gabungan data gagal, menyimpan angka sebagai teks sehingga perhitungan salah, dan menumpuk informasi dalam satu kolom, misalnya alamat lengkap dalam satu isian yang tidak bisa dipilah. Kaidah yang baik: satu kolom satu makna, kode wilayah dipakai sebagai kunci penggabungan, dan nama dipakai hanya untuk tampilan. Ketika geometri dan atribut dirancang disiplin, data vektor bisa dipakai lintas proyek dan lintas instansi tanpa dikerjakan ulang."
        },
        {
            "id": "s4",
            "heading": "Kekuatan dan Keterbatasan Model Vektor",
            "level": 3,
            "contentMd": "Kekuatan vektor berangkat dari struktur koordinatnya. Presisi tidak terikat pada ukuran sel karena koordinat dapat disimpan sebanyak yang diperlukan; batas administrasi tetap rapi pada skala apa pun yang datanya dirancang. Struktur geometri jelas secara semantik: sebuah poligon memang menyatakan area, sehingga menghitung luas, panjang, dan tumpang tindih bermakna secara langsung. Ukuran berkas relatif kecil untuk data diskret karena hanya menyimpan vertex, bukan setiap piksel.\n\nKeterbatasannya muncul pada fenomena menyebar dan pada pemrosesan berat. Representasi permukaan kontinu seperti elevasi memerlukan grid atau model khusus, bukan poligon biasa. Operasi yang melibatkan banyak pasangan geometri, misalnya tumpang tindih jutaan fitur, memerlukan indeks spasial dan perencanaan agar tetap cepat. Selain itu, detail geometri menyimpan sesuai pengukuran sumber: data hasil digitasi peta skala 1:250.000 tidak akan menjadi akurat hanya karena ditampilkan pada skala besar.\n\nMembandingkan dengan raster menjelaskan pembagian kerja. Vektor unggul untuk objek diskret, analisis jaringan, administrasi, dan kartografi presisi. Raster unggul untuk data berkontinuitas, analisis per piksel seperti overlay kerawanan, dan citra satelit. Proyek yang sehat sering memakai keduanya: vektor untuk batas dan objek, raster untuk permukaan, dengan operasi konversi yang sadar akan kehilangan informasi."
        },
        {
            "id": "s5",
            "heading": "Format Penyimpanan: Shapefile, GeoPackage, GeoJSON",
            "level": 4,
            "contentMd": "Shapefile adalah format vektor yang paling tua dan paling tersebar. Ia bukan satu berkas melainkan satu keluarga berkas: geometri, indeks, dan atribut tersimpan terpisah, sehingga satu lapisan mudah terpencar saat di salin. Batas teknisnya nyata: nama kolom terbatas, satu shapefile hanya satu jenis geometri, dan kapasitas kolom teks terbatas. Meski begitu, ia masih umum ditemui karena warisan perangkat lama.\n\nGeoPackage adalah format modern berbasis basis data SQLite dalam satu berkas. Ia menyimpan banyak lapisan, mendukung geometri majemuk, memuat indeks spasial, dan aman untuk proyek bersama. Standar ini direkomendasikan untuk pekerjaan profesional dan menjadi format default banyak perangkat terbaru.\n\nGeoJSON adalah format berbasis teks JSON yang menyimpan geometri dan atribut dalam koordinat lintang bujur. Sifatnya yang mudah dibaca peramban menjadikannya baku pada peta web, meski ukurannya besar untuk data rinci dan pengulangan koordinatnya boros. Untuk pertukaran antar sistem, pilihan praktisnya: GeoPackage untuk kerja GIS, GeoJSON untuk web dan API, dan shapefile hanya bila mitra kerja menuntutnya. Apa pun formatnya, standar Simple Features membuat jenis geometri dan operasinya konsisten, sehingga data yang dirancang benar bisa dipindahkan antar format tanpa kehilangan makna."
        },
        {
            "id": "s6",
            "heading": "Praktik Data Vektor di Indonesia",
            "level": 5,
            "contentMd": "Ekosistem data vektor Indonesia memberi contoh nyata anatomi yang dibahas di atas. Peta Rupabumi Indonesia (RBI) terbitan Badan Informasi Geospasial disediakan dalam bentuk vektor yang memuat fitur administrasi, hidrografi, transportasi, dan bangunan dengan atribut berkode, dan dapat ditelusuri melalui portal tanahair.indonesia.go.id. Kode wilayah di dalamnya menjadi kunci penggabungan dengan data statistik.\n\nDataset Rencana Tata Ruang Wilayah (RTRW) daerah merupakan contoh penerapan disiplin geometri dan atribut: pola ruang disimpan sebagai poligon beratribut kelas kawasan, dan pola yang sama diwariskan antar berkas dengan kaidah yang ditetapkan agar lintas kabupaten dapat diperiksa. Komunitas OpenStreetMap Indonesia menyimpan peta dalam model objek murni: setiap gedung, jalan, dan amenity menjadi fitur dengan atribut tag bebas, menunjukkan fleksibilitas dan risiko model objek yang tidak dibakukan.\n\nDari praktik itu mahasiswa dapat menarik tiga kebiasaan kerja. Pertama, selalu catat sumber dan skala asal data vektor karena presisi tidak melebihi pengukuran asalnya. Kedua, gunakan kode wilayah resmi sebagai kunci, bukan nama, ketika menggabungkan data BIG dengan data BPS. Ketiga, simpan pekerjaan dalam GeoPackage dan ekspor ke shapefile atau GeoJSON hanya saat dibutuhkan mitra. Kebiasaan itu menurunkan risiko kerusakan data dan mempercepat kerja bersama."
        }
    ],
    "exercise": {
        "title": "Latihan: Memilih Geometri dan Format Data",
        "prompt": "Tentukan jenis geometri dan format penyimpanan yang paling tepat untuk lima kebutuhan berikut, lengkap dengan alasannya: (1) lokasi seluruh pos kesehatan desa di satu kabupaten untuk analisis jangkauan; (2) batas kecamatan yang akan digabung dengan data penduduk BPS; (3) jaringan pipa air terputus putus milik PDAM; (4) sekumpulan pulau kecil milik satu kabupaten kepulauan yang diperlakukan sebagai satu kesatuan administratif; (5) lapisan batas desa yang akan ditampilkan di peta web interaktif. Sebutkan pula satu risiko yang muncul bila geometri yang dipilih salah.",
        "hints": [
            "Tanyakan dulu pertanyaan analisisnya: apakah fitur akan dihitung luasnya, panjangnya, atau hanya lokasinya, dan apakah ia terputus atau menyatu.",
            "Ingat turunan geometri majemuk (multi) untuk fitur terpisah yang tetap satu baris, dan ingat format mana yang cocok untuk kerja GIS versus web."
        ],
        "solution": "(1) Pos kesehatan adalah objek diskret tanpa luas: geometri titik; format GeoPackage karena kerja analisis di GIS, mudah diindeks. (2) Batas kecamatan untuk penggabungan data dan analisis tumpang tindih: poligon dengan kode wilayah sebagai atribut kunci; format GeoPackage agar atribut kolomnya tak terbatas; kode resmi memudahkan join dengan data BPS. (3) Jaringan pipa terputus putus namun satu kesatuan: geometri garis majemuk (multilinestring) bila diperlakukan satu fitur, atau kumpulan garis per ruas bila analisis per segmen; format GeoPackage. (4) Pulau kecil sebagai satu kesatuan administratif: poligon majemuk (multipolygon), satu baris dengan banyak geometri pulau; format GeoPackage. (5) Batas desa untuk peta web: poligon dalam format GeoJSON dengan koordinat lintang bujur, disederhanakan bila rinci untuk menjaga ukuran berkas. Risiko bila geometri salah: menyimpan batas kecamatan sebagai garis menghilangkan sisi dalam sehingga analisis tumpang tindih dan luas tidak bisa dilakukan; menyimpan stasiun sebagai poligon membuat analisis jangkauan jadi kasar; menyimpan pulau sebagai banyak baris terpisah menyulitkan agregasi per kesatuan administratif. Pilihan geometri adalah keputusan pemodelan yang menentukan analisis mana yang mungkin dilakukan."
    },
    "references": [
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "de Smith, M. J., Goodchild, M. F., & Longley, P. A. (2018). Geospatial Analysis: A Comprehensive Guide to Principles, Techniques and Software Tools (6th ed.). Winchelsea Press.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "QGIS Association. Dokumentasi QGIS tentang format data vektor: docs.qgis.org."
    ]
}

L2 = {
    "id": "spdf-m1-l2",
    "title": "Topologi dan Mutu Geometri Data Vektor",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan konsep topologi dan tiga relasi utamanya: bertetangga, berada di dalam, dan tersambung.",
        "Mengidentifikasi kesalahan geometri umum seperti undershoot, overshoot, sliver, dan celah antar poligon.",
        "Memakai konsep validitas geometri dan alat validasi untuk mengaudit data.",
        "Menjelaskan peran presisi koordinat, datum, dan toleransi snapping dalam mutu data.",
        "Menyusun prosedur kontrol mutu data vektor yang dapat didokumentasikan."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran spdf-m1-l1 tentang geometri titik, garis, dan poligon",
        "Memahami penggunaan tabel atribut dan kunci data"
    ],
    "keyConcepts": [
        { "term": "Topologi", "definition": "Sekumpulan relasi spasial antar fitur yang tidak berubah saat geometri ditarik atau dilenturkan, meliputi ketetanggaan, keberadaan di dalam, dan keterhubungan." },
        { "term": "Struktur arc-node", "definition": "Model penyimpanan vektor bertopologi di mana garis disimpan sebagai arc dengan simpul pembatas (node) yang dibagi antar fitur." },
        { "term": "Undershoot dan overshoot", "definition": "Kesalahan saat garis tidak mencapai garis target atau justru menembusinya, sehingga relasi keterhubungan rusak." },
        { "term": "Sliver polygon", "definition": "Poligon pita kecil yang lahir dari batas ganda hampir bertumpuk, biasanya akibat digitasi dua kali pada batas yang sama." },
        { "term": "Validitas geometri", "definition": "Kesetiaan geometri terhadap aturan standar, misalnya poligon yang tertutup dan tidak saling memotong, yang diuji dengan alat validasi." },
        { "term": "Snapping", "definition": "Proses menarik vertex ke lokasi fitur lain dalam toleransi tertentu agar fitur benar benar saling menyentuh." },
        { "term": "Metadata mutu", "definition": "Keterangan yang mendokumentasikan asal data, presisi, dan keterbatasan, sehingga pengguna dapat menilai kesesuaian data." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Mengapa Topologi Penting",
            "level": 1,
            "contentMd": "Topologi menyimpan relasi antar fitur yang justru tidak tampak pada koordinat mentah: dua batas kecamatan yang bertetangga berbagi garis yang sama, desa berada di dalam kecamatan, dan ruas jalan tersambung membentuk jaringan. Relasi itu invarian terhadap pelenturan: bila batas ditarik dan dilenturkan, keadaan bertetangga tetap benar meski bentuk berubah.\n\nTanpa topologi, kesalahan relasi bisa merayap tanpa disadari. Dua poligon yang tampak menyatu di layar dapat sebenarnya menyisakan celah tipis yang tidak terlihat pada skala tampilan. Analisis yang mengandalkan relasi, misalnya mencari desa yang bersentuhan dengan hutan lindung, akan menghasilkan jawaban salah bila sentuhan itu hanya imajiner di layar.\n\nTopologi juga menekan redundansi. Pada struktur arc-node, batas bersama disimpan sekali dan dibagikan dua poligon, sehingga perbaikan satu batas langsung benar bagi keduanya. Inilah sebabnya data dasar nasional yang disusun untuk analisis, seperti peta administrasi resmi, membutuhkan topologi yang dirawat, bukan sekadar poligon yang tampak bagus."
        },
        {
            "id": "s2",
            "heading": "Struktur Arc-Node dan Relasinya",
            "level": 2,
            "contentMd": "Model arc-node menyusun data garis dan poligon dalam tiga tabel yang saling rujuk. Tabel node menyimpan simpul pembatas; tabel arc menyimpan rangkaian vertex per garis beserta node awal dan node akhir; tabel poligon menyimpan daftar arc pembentuk kelilingnya beserta arah. Dari susunan itu, semua relasi topologis dapat dijawab tanpa menghitung ulang geometri.\n\nTiga relasi utama dapat dibaca langsung. Ketetanggaan (adjacency): dua poligon yang berbagi arc yang sama diketahui bertetangga. Keberadaan di dalam (containment): poligon yang mencakup titik diketahui dari posisi titik terhadap keliling arc. Keterhubungan (connectivity): dua ruas jalan diketahui tersambung bila berbagi node yang sama, dasar dari analisis jaringan seperti rute terpendek.\n\nModel ini menjelaskan mengapa kesalahan kecil koordinat berakibat besar. Node yang bergeser sejengkal membuat dua ruas jalan tak lagi berbagi node, dan rute terpendek menganggap jalan terputus. Analisis jaringan transportasi di kota padat sangat peka terhadap mutu node, sehingga pembersihan node menjadi pekerjaan rutin sebelum analisis. Pemahaman struktur ini juga membantu mahasiswa membaca pesan galat alat GIS: pesan tentang node tanpa pasangan atau arc yang tidak tertutup mengacu langsung ke tabel-tabel relasi."
        },
        {
            "id": "s3",
            "heading": "Kesalahan Geometri yang Sering Dijumpai",
            "level": 3,
            "contentMd": "Digitasi dan pengolahan data menimbulkan kesalahan yang berulang dan dapat dikenali polanya. Mengenali polanya membuat pembersihan menjadi cepat dan sistematis.\n\n- Undershoot: garis berhenti sebelum mencapai garis target sehingga jalan tidak tersambung ke jalan utama atau batas tidak menutup.\n- Overshoot: garis menembus target sehingga ada ekor kecil yang mengganggu relasi dan perhitungan panjang.\n- Sliver: poligon pita tipis lahir karena batas sama didigitasi dua kali dengan penyimpangan kecil.\n- Celah (gap): ruang kecil antara dua poligon yang seharusnya bertetangga, sehingga sum luas kelas tidak sama dengan luas wilayah.\n- Tumpang tindih (overlap): dua poligon saling masuk, sehingga fitur dihitung dua kali pada agregasi.\n- Vertex ganda atau simpul nol: titik yang berulang pada satu lokasi yang mengganggu operasi geometri.\n- Geometri tak sah: poligon yang tidak tertutup atau garis yang saling memotong secara tidak sah menurut standar.\n\nSetiap kesalahan punya penyembuh yang lazim: snapping untuk undershoot dan overshoot, penggabungan atau pembersihan batas ganda untuk sliver, dan alat validasi untuk geometri tak sah. Audit yang baik menjalankan pemeriksaan otomatis seluruh lapisan terlebih dahulu, baru menyentuh kasus yang tersisa secara manual."
        },
        {
            "id": "s4",
            "heading": "Validitas Geometri dan Alat Validasi",
            "level": 4,
            "contentMd": "Validitas geometri berarti kesetiaan bentuk terhadap aturan standar Simple Features: poligon harus tertutup, kelilingnya tidak saling memotong secara tidak sah, dan cincin dalam tidak menyilang cincin luar. Geometri tak sah sering tetap tampak normal di layar, lalu memicu galat justru ketika data diolah di perangkat lain, misalnya saat dilakukan operasi tumpang tindih di basis data.\n\nAlat validasi tersedia di banyak lapisan perangkat. QGIS menyediakan pemeriksaan validitas geometri yang menandai fitur bermasalah dan menyimpan lokasi galatnya. Basis data spasial seperti PostGIS menyediakan fungsi pemeriksaan validitas yang dapat dijalankan sekali atas seluruh tabel serta fungsi perbaikan yang mengubah geometri tak sah menjadi bentuk sah yang terdekat. Menjadikan validasi langkah wajib setiap kali data berpindah perangkat adalah kebiasaan yang murah namun menyelamatkan banyak waktu.\n\nPerbaikan otomatis punya batas: fungsi perbaikan memilih salah satu dari kemungkinan penafsiran, dan pilihan itu kadang bukan yang dimaksud pembuat data. Untuk data krusial seperti batas resmi, hasil perbaikan otomatis harus ditinjau terhadap dokumen sumber. Dokumentasikan jumlah galat yang ditemukan, cara memperbaikinya, dan sisa keterbatasan; laporan semacam itu adalah bagian dari mutu data, bukan pengakuan kegagalan."
        },
        {
            "id": "s5",
            "heading": "Presisi, Datum, dan Toleransi",
            "level": 4,
            "contentMd": "Mutu vektor juga ditentukan oleh presisi koordinat dan kerangka referensinya. Angka koordinat yang tersimpan dengan banyak desimal tidak membuat data akurat; akurasi berasal dari metode pengukuran sumber, misalnya GPS lapangan atau digitasi peta tertentu. Karena itu metadata wajib mencatat asal data dan tingkat kepercayaan lokasinya, agar pengguna tidak memperlakukan data digitasi peta lama seolah hasil pengukuran presisi tinggi.\n\nDatum dan sistem koordinat menjadi pemicu kesalahan yang senyap. Data yang dikira satu datum padahal berbeda akan menghasilkan penyimpangan posisi sistematis yang tidak terdeteksi di layar kecil. Praktik aman: tetapkan sistem koordinat kerja di awal proyek, catat datum pada metadata, dan lakukan transformasi resmi ketika data berpindah kerangka.\n\nToleransi snapping adalah parameter yang harus disadari, bukan dipilih sembarang. Toleransi yang lebih besar daripada presisi data akan menarik vertex ke lokasi yang salah; toleransi yang terlalu kecil membiarkan kesalahan sambungan. Aturan praktis: toleransi sekitar separuh ketelitian terkecil data sumber, dan sama di seluruh proyek. Dokumentasikan toleransi yang dipakai, karena perbaikan batas pada toleransi berbeda antar tahap bisa menghasilkan penyimpangan yang sulit dilacak."
        },
        {
            "id": "s6",
            "heading": "Kontrol Mutu dalam Produksi di Indonesia",
            "level": 5,
            "contentMd": "Praktik kontrol mutu data vektor dapat dipelajari dari alur produksi data resmi di Indonesia. Peta Rupabumi Indonesia (RBI) yang dihasilkan Badan Informasi Geospasial melalui proses kompilasi dan pemeriksaan berlapis sebelum diterbitkan pada skala acuan tertentu, dan pemutakhirannya berlangsung berkala. Lapisan administrasi nasional yang menjadi rujukan banyak instansi menuntut topologi yang bersih karena data itu dipakai lintas proyek, dari statistik hingga tata ruang.\n\nKasus lain yang mendidik adalah audit data pihak ketiga. Instansi sering menerima lapisan hasil kontrak vendor atau hasil pemetaan partisipatif. Audit semacam ini memeriksa validitas geometri, kesesuaian atribut dengan kaidah, kelengkapan metadata, dan keselarasan dengan batas resmi. Temuan audit biasanya berupa kombinasi kesalahan yang sudah kita kenal: undershoot pada jaringan jalan, sliver pada batas yang didigitasi ulang, dan atribut nama yang tidak konsisten. Pelajaran pentingnya: kualitas harus disepakati sebagai kriteria penerimaan pekerjaan, bukan ditemukan setelah data diterima.\n\nUntuk proyek mahasiswa, prosedur kontrol mutu yang ringkas sudah cukup berdampak: jalankan validasi geometri seluruh lapisan, periksa kelengkapan atribut dan kunci, cocokkan kerangka koordinat, lalu tulis satu paragraf keterbatasan data dalam laporan. Empat langkah itu membuat data Anda dapat dipercaya dan dapat dilanjutkan orang lain."
        }
    ],
    "exercise": {
        "title": "Latihan: Mengaudit dan Memperbaiki Data Vektor",
        "prompt": "Anda menerima lapisan batas desa hasil pemetaan partisipatif untuk dijadikan dasar perhitungan luas sawah per desa. Laporan pemeriksaan menemukan: dua pasang batas desa yang didigitasi dua kali sehingga terbentuk poligon pita tipis; satu batas kecamatan yang tidak tertutup; beberapa celah kecil antar poligon desa; satu jalan akses yang tidak menyambung dengan jaringan jalan; dan kolom nama desa yang ditulis dengan tiga variasi ejaan. Klasifikasikan setiap temuan menurut jenis kesalahan yang telah dipelajari, sebutkan penyebab yang paling mungkin, dan urutkan langkah perbaikan beserta urutan pemeriksaan ulangnya.",
        "hints": [
            "Pisahkan masalah geometri (bentuk dan relasi) dari masalah atribut (isi kolom); keduanya diperbaiki dengan alat yang berbeda.",
            "Perbaikan bertahap harus diikuti pemeriksaan ulang karena penyembuhan satu kesalahan bisa menimbulkan kesalahan baru."
        ],
        "solution": "Klasifikasi dan penyebab: (1) poligon pita tipis adalah sliver, disebabkan batas sama didigitasi dua kali; (2) batas kecamatan tidak tertutup adalah kesalahan penutupan poligon, sering berupa undershoot pada ujung batas; (3) celah antar poligon adalah gap, biasanya hasil digitasi sisi batas yang tidak saling menyentuh; (4) jalan yang tidak menyambung adalah undershoot pada node, relasi keterhubungan yang rusak; (5) tiga variasi ejaan nama adalah kesalahan atribut, bukan geometri. Urutan perbaikan: pertama jalankan validasi geometri seluruh lapisan untuk menandai poligon tidak sah dan tutup batas yang belum menutup dengan snapping pada toleransi yang didokumentasikan; kedua bersihkan sliver dengan menggabungkannya ke poligon tetangga sesuai sumber atau menghapus batas ganda; ketiga tutup celah antar desa dengan menyesuaikan vertex pada batas bersama sehingga sum luas desa mendekati luas resmi; keempat perbaiki sambungan jalan dengan menarik node pada toleransi yang sama; kelima normalkan kolom nama desa memakai kode wilayah resmi sebagai kunci dan nama hanya untuk tampilan. Pemeriksaan ulang: jalankan validasi dan pemeriksaan celah tumpang tindih setelah setiap tahap, lalu bandingkan luas total sebelum dan sesudah untuk mendokumentasikan dampak perbaikan; catat sisa keterbatasan pada metadata."
    },
    "references": [
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "de Smith, M. J., Goodchild, M. F., & Longley, P. A. (2018). Geospatial Analysis: A Comprehensive Guide to Principles, Techniques and Software Tools (6th ed.). Winchelsea Press.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "PostGIS Project Steering Committee. Dokumentasi PostGIS tentang validitas geometri: postgis.net.",
        "QGIS Association. Dokumentasi QGIS tentang pemeriksaan validitas geometri: docs.qgis.org."
    ]
}

MOD = {"moduleId": "spdf-m1", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/spdf-m1.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
