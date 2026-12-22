# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "carto-m1-l1",
    "title": "Peta sebagai Sistem Simbol dan Variabel Visual",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan peta sebagai sistem tanda yang menerjemahkan data geografis menjadi simbol grafis.",
        "Menyebutkan tujuh variabel visual kartografi dan mendeskripsikan peran masing-masing dalam penyampaian informasi.",
        "Menautkan level pengukuran data (nominal, ordinal, interval, rasio) dengan pilihan variabel visual yang sah.",
        "Menjelaskan konsep figur-latar dan hierarki visual sebagai penopang keterbacaan peta.",
        "Mengidentifikasi kesalahan simbologi yang sering muncul pada peta tematik."
    ],
    "prerequisites": [
        "Menyelesaikan modul gisf-m1 sampai gisf-m3 atau memahami dasar berpikir spasial",
        "Terbiasa membaca peta cetak atau peta digital dalam kehidupan sehari-hari"
    ],
    "keyConcepts": [
        { "term": "Semiotika kartografis", "definition": "Pendekatan yang memandang peta sebagai sistem tanda, di mana simbol mewakili objek atau fenomena geografis berdasarkan kemiripan, hubungan kausal, atau kesepakatan." },
        { "term": "Variabel visual", "definition": "Sifat grafis yang dapat dimanipulasi untuk membedakan simbol: lokasi, ukuran, bentuk, orientasi, tekstur, rona, dan kecerahan." },
        { "term": "Level pengukuran", "definition": "Tingkatan sifat data (nominal, ordinal, interval, rasio) yang menentukan operasi statistik dan variabel visual yang sah digunakan." },
        { "term": "Figur-latar (figure-ground)", "definition": "Prinsip persepsi yang memisahkan objek yang ditonjolkan (figur) dari latar belakang peta sehingga informasi utama mudah terlihat." },
        { "term": "Hierarki visual", "definition": "Peringkat kepentingan elemen peta yang dicapai melalui perbedaan ukuran, ketebalan, kontras, dan posisi." },
        { "term": "Keterbacaan", "definition": "Mudahnya simbol peta dilihat, dibedakan, dan diinterpretasi oleh pengguna pada ukuran dan media yang dimaksud." },
        { "term": "Legenda", "definition": "Bagian peta yang menerjemahkan simbol menjadi makna, sekaligus kesepakatan formal antara pembuat dan pembaca peta." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Peta sebagai Sistem Tanda",
            "level": 1,
            "contentMd": "Peta bukan potret dunia, melainkan representasi yang dibangun dari tanda. Lingkaran biru di peta bukan air, tetapi tanda yang menyatakan adanya mata air atau sumur pada lokasi itu. Sains yang mempelajari hubungan antara tanda dan makna disebut semiotika (semiotics), dan kartografi menerapkannya agar setiap simbol dirancang secara sadar, bukan seadanya.\n\nDalam semiotika kartografis dikenal tiga jenis tanda. Pertama, ikon (icon), tanda yang menyerupai objek yang diwakilinya, misalnya simbol segitiga kecil untuk puncak gunung. Kedua, indeks (index), tanda yang berhubungan kausal atau fisik dengan objeknya, misalnya panah pada peta laut untuk arah arus. Ketiga, simbol konvensional, yang maknanya dibangun lewat kesepakatan, misalnya warna merah untuk zona kerawanan tinggi. Sebagian besar simbologi peta modern bertumpu pada kesepakatan, karena itu legenda menjadi jembatan wajib antara pembuat dan pembaca peta.\n\nMengapa hal ini penting? Simbol yang buruk tidak hanya kurang estetis, tetapi menyesatkan. Warna merah yang dipakai untuk hutan lindung akan membuat pembaca mengira wilayah itu berbahaya. Pemahaman peta sebagai sistem tanda memaksa perancang mempertanyakan setiap simbol: apa yang diwakilinya, apakah mudah diingat, dan apakah maknanya sejalan dengan pengetahuan umum pembaca peta."
        },
        {
            "id": "s2",
            "heading": "Tujuh Variabel Visual",
            "level": 1,
            "contentMd": "Kartografer Jacques Bertin memperkenalkan gagasan bahwa informasi dapat dikodekan lewat sifat grafis yang terpisah dari isi simbolnya. Gagasan itu berkembang menjadi daftar variabel visual (visual variables) yang menjadi bahasa dasar desain peta.\n\n- Lokasi (location): posisi simbol di ruang peta; variabel paling mendasar karena selalu hadir pada setiap simbol.\n- Ukuran (size): besar kecilnya simbol; andal untuk data kuantitatif karena dapat dibuat proporsional dengan nilai.\n- Bentuk (shape): bentuk geometris simbol titik seperti lingkaran, segitiga, atau bintang; cocok untuk data kategorik.\n- Orientasi (orientation): arah kemiringan simbol garis atau arsiran; membantu membedakan kelas pada simbol area.\n- Tekstur (texture): kerapatan corak atau arsiran; dapat menyatakan gradasi pada simbol area.\n- Rona (hue): jenis warna seperti merah, hijau, biru; efektif untuk membedakan kategori.\n- Kecerahan atau nilai (value): tingkat terang gelap warna; variabel paling andal untuk data berurutan.\n\nDaftar modern kadang menambahkan saturasi atau kepekatan warna sebagai variabel kedelapan. Yang perlu digarisbawahi, variabel visual bukan sekadar pilihan selera. Setiap variabel memiliki afinitas dengan jenis data tertentu, dan tugas kartografer adalah memasangkan keduanya secara benar agar peta menyampaikan struktur data, bukan sekadar terlihat menarik."
        },
        {
            "id": "s3",
            "heading": "Menautkan Data dengan Variabel Visual",
            "level": 2,
            "contentMd": "Level pengukuran data menjadi penentu sah tidaknya sebuah variabel visual dipakai. Data nominal hanya membedakan kategori tanpa urutan, misalnya jenis penggunaan lahan; untuknya tepat memakai rona berbeda atau bentuk simbol berbeda. Data ordinal memiliki urutan tanpa jarak pasti, misalnya tingkat kerawanan rendah, sedang, dan tinggi; untuknya gunakan kecerahan bertahap pada satu rona atau tekstur yang makin rapat. Data interval dan rasio memiliki jarak yang bermakna, misalnya suhu dan kepadatan penduduk; untuknya sah memakai ukuran simbol proporsional atau gradasi kecerahan yang berkelanjutan.\n\nContoh kasus: kepadatan penduduk per kecamatan bersifat rasio, sehingga peta dapat memakai simbol lingkaran yang luasnya proporsional dengan jumlah penduduk, atau choropleth dengan gradasi dari terang ke gelap. Membandingkan kelas tutupan lahan seperti sawah, hutan, dan permukiman bersifat nominal, sehingga rona berbeda yang kecerahannya seimbang lebih tepat daripada memakai ukuran.\n\nKesalahan klasik terjadi ketika pemetaan ini diputus koneksi. Menggunakan ukuran simbol untuk data nominal melanggar logika karena tidak ada nilai yang bisa dibandingkan. Memakai deret warna pelangi untuk data ordinal menyamarkan urutan yang justru menjadi inti informasi. Aturan praktisnya sederhana: pertama identifikasi level pengukuran, baru pilih variabel visual yang afinitasnya sesuai."
        },
        {
            "id": "s4",
            "heading": "Figur-Latar dan Hierarki Visual",
            "level": 3,
            "contentMd": "Mata manusia secara otomatis memisahkan objek yang dilihatnya dari latar belakang. Kartografi memanfaatkan kecenderungan itu melalui prinsip figur-latar (figure-ground): informasi yang ingin ditonjolkan diperlakukan sebagai figur, sedangkan elemen pendukung diperlakukan sebagai latar.\n\nTeknik membangun figur-latar antara lain memberi kontras tinggi pada figur, menempatkannya di depan, mengukurnya lebih besar, serta menyurutkan latar menjadi redup dan rendah detail. Peta dasar yang ramai justru menghalangi figur, karena itu peta tematik sering memudarkan peta dasar menjadi abu-abu netral atau menyederhanakannya menjadi garis tipis.\n\nHierarki visual melengkapi prinsip figur-latar. Elemen peta diberi peringkat: data tematik menempati posisi teratas, diikuti batas administrasi, jaringan jalan, hidrografi, dan akhirnya ornamen. Pada peta zona kerawanan bencana gunung api, zona merah dan oranye harus menonjol di atas kontur dan jaringan jalan yang dibiarkan tipis dan pucat. Perancang yang tidak menyusun hierarki menghasilkan peta datar yang semua bagiannya berlomba menarik perhatian, sehingga pembaca tidak tahu harus melihat apa dahulu. Latihan mental yang berguna: tutup peta sejenak, lalu tanyakan apa yang pertama kali terlihat. Jawabannya harus sama dengan pesan utama peta."
        },
        {
            "id": "s5",
            "heading": "Kesalahan Simbologi yang Sering Terjadi",
            "level": 4,
            "contentMd": "Kesalahan simbologi jarang terjadi karena ketidaktahuan, lebih sering karena kebiasaan menyalin gaya tanpa menilai data. Beberapa kesalahan yang paling sering dijumpai antara lain.\n\n- Memakai ukuran simbol untuk data nominal, sehingga pembaca mengira ada perbedaan nilai padahal hanya ada perbedaan kategori.\n- Memakai deret warna pelangi untuk data ordinal atau kuantitatif, sehingga urutan dan arah besaran tidak terbaca.\n- Memakai terlalu banyak kelas pada peta choropleth, misalnya sepuluh kelas pada satu rona, sehingga mata tidak lagi mampu membedakan.\n- Simbol tumpang tindih tanpa pengaturan, misalnya label dan simbol saling menutupi.\n- Legenda tidak sinkron dengan simbol di peta, misalnya warna berubah saat data diperbarui tetapi legenda lupa diubah.\n- Ukuran simbol tidak proporsional terhadap nilai, misalnya luas lingkaran bukan berbanding lurus dengan angka.\n\nSemua kesalahan itu bermuara pada satu akar: hubungan antara struktur data dan struktur simbol tidak dirancang. Peta yang simbologinya salah dapat menghasilkan keputusan salah, misalnya lokasi pengungsian yang dipilih berdasarkan peta kerawanan yang gradasinya tertukar. Karena itu pengecekan simbologi harus menjadi bagian tetap dari kontrol mutu peta, sejajar dengan pemeriksaan data."
        },
        {
            "id": "s6",
            "heading": "Simbologi dalam Praktik Indonesia",
            "level": 5,
            "contentMd": "Produk pemetaan Indonesia memberi banyak contoh nyata penerapan simbologi. Publikasi statistik Badan Pusat Statistik (BPS) menyajikan peta choropleth indikator seperti kemiskinan dan kepadatan penduduk pada tingkat kabupaten dan kecamatan, dengan gradasi warna sekuensial dan legenda berkelas. Peta zona kerawanan bencana (KRB) gunung api yang diterbitkan untuk Merapi, Kelud, dan gunung api lain memakai zonasi berwarna dari merah untuk zona bahaya hingga zona aman, dengan konvensi yang sudah dikenal luas masyarakat.\n\nPeta pola ruang Rencana Tata Ruang Wilayah (RTRW) di kabupaten dan kota memakai warna baku untuk kawasan lindung dan kawasan budidaya, kesepakatan yang penting agar dokumen tata ruang dibaca secara konsisten lintas instansi. Sementara itu peta Rupabumi Indonesia (RBI) terbitan Badan Informasi Geospasial (BIG) menyimpan khazanah simbologi topografi nasional, mulai dari simbol bangunan, jaringan jalan, hingga hidrografi, yang dapat diakses melalui portal tanahair.indonesia.go.id.\n\nDari contoh-contoh itu mahasiswa dapat menarik pelajaran dua arah. Pertama, kesepakatan simbologi nasional ada dan perlu dipatuhi agar produk saling menyambung. Kedua, kesepakatan itu selalu bisa ditinjau: apakah gradasi warna KRB mudah dipahami warga desa, apakah warna pola ruang RTRW cukup berbeda satu sama lain ketika dicetak hitam putih. Kartografi Indonesia berkembang lewat kritik yang santun dan terdokumentasi."
        }
    ],
    "exercise": {
        "title": "Latihan: Menautkan Data dengan Variabel Visual yang Tepat",
        "prompt": "Anda mendapat empat himpunan data untuk satu kabupaten: (1) jenis penggunaan lahan per poligon (nominal), (2) tingkat kerawanan longsor per desa (ordinal: rendah, sedang, tinggi), (3) jumlah penduduk per kecamatan (rasio), (4) lokasi stasiun BMKG (titik, kategorik menurut jenis stasiun). Tentukan untuk setiap data: jenis simbol yang dipakai, variabel visual utama, dan alasan pemilihannya. Kemudian tunjukkan satu kombinasi variabel visual yang tidak sah dan jelaskan mengapa.",
        "hints": [
            "Mulai dari level pengukuran: nominal membedakan kategori, ordinal menyusun urutan, rasio memiliki nilai nol mutlak yang membuat perbandingan proporsi bermakna.",
            "Ukuran simbol hanya sah untuk data yang nilainya dapat dibandingkan; rona paling aman untuk kategori, kecerahan bertahap paling aman untuk urutan."
        ],
        "solution": "Data (1) jenis penggunaan lahan bersifat nominal: gunakan simbol area dengan rona berbeda per kelas dan kecerahan yang seimbang, tanpa urutan yang tersirat. Data (2) kerawanan longsor bersifat ordinal: gunakan choropleth dengan satu rona yang kecerahannya bertahap dari terang (rendah) ke gelap (tinggi), atau arsiran yang makin rapat; deret warna berbeda rona tidak disarankan karena mengaburkan urutan. Data (3) jumlah penduduk bersifat rasio: sah menggunakan simbol titik proporsional, misalnya lingkaran yang luasnya sebanding dengan jumlah penduduk, atau choropleth sekuensial bila data dinormalisasi per luas; perlu diingat normalisasi karena kepadatan berbeda dari jumlah absolut. Data (4) stasiun BMKG bersifat titik kategorik: gunakan simbol titik dengan bentuk berbeda atau rona berbeda untuk jenis stasiun, disertai legenda. Kombinasi yang tidak sah: memakai ukuran simbol untuk data nominal, misalnya lingkaran besar untuk sawah dan kecil untuk permukiman, karena ukuran menyiratkan besaran kuantitatif yang tidak dimiliki data nominal. Kesalahan sejenis juga terjadi bila deret pelangi dipakai untuk data ordinal sehingga urutan rendah ke tinggi tidak terbaca."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Badan Pusat Statistik. Publikasi dan peta statistik Indonesia: bps.go.id.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id."
    ]
}

L2 = {
    "id": "carto-m1-l2",
    "title": "Warna, Skema Warna, dan Simbologi Titik-Garis-Area",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menguraikan tiga dimensi warna (rona, kecerahan, saturasi) dan perannya pada peta.",
        "Memilih skema warna sekuensial, divergen, dan kategorikal sesuai struktur data.",
        "Menjelaskan konvensi warna kartografi dan alasan keberadaannya.",
        "Merancang simbologi yang tetap terbaca bagi penderita buta warna dan saat direproduksi hitam putih.",
        "Menyusun legenda yang konsisten dengan simbologi pada jendela peta."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran carto-m1-l1 tentang variabel visual dan level pengukuran data",
        "Memahami perbedaan data kategorik dan data kuantitatif"
    ],
    "keyConcepts": [
        { "term": "Dimensi warna", "definition": "Tiga sifat warna yang dikelola secara terpisah di peta: rona (jenis warna), kecerahan (terang gelap), dan saturasi (kepekatan)." },
        { "term": "Skema sekuensial", "definition": "Susunan warna yang berubah bertahap dari terang ke gelap untuk data berurutan dari rendah ke tinggi." },
        { "term": "Skema divergen", "definition": "Susunan warna dua rona yang bertemu pada warna netral, dipakai ketika data memiliki titik tengah yang bermakna." },
        { "term": "Skema kategorikal", "definition": "Susunan rona berbeda dengan kecerahan dan saturasi yang seimbang untuk data nominal." },
        { "term": "Konvensi warna", "definition": "Kesepakatan lintas pengguna peta tentang warna tertentu untuk fitur tertentu, misalnya biru untuk air dan hijau untuk vegetasi." },
        { "term": "Simbolisme proporsional", "definition": "Simbol yang ukurannya berbanding lurus dengan nilai data, umum pada simbol titik dan garis aliran." },
        { "term": "Aksesibilitas warna", "definition": "Keterbacaan skema warna bagi pembaca dengan gangguan penglihatan warna dan saat peta direproduksi hitam putih." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Tiga Dimensi Warna",
            "level": 1,
            "contentMd": "Warna di peta bukan satu hal tunggal yang dipilih sekali jalan, melainkan gabungan tiga dimensi yang masing-masing dapat dikelola. Rona (hue) adalah jenis warna, yaitu posisi warna pada lingkar warna seperti merah, kuning, dan biru. Kecerahan (value atau lightness) menyatakan seberapa terang atau gelap warna, dari putih menuju hitam. Saturasi (chroma atau kepekatan) menyatakan kemurnian warna, dari abu-abu pucat menuju warna jenuh.\n\nKetiga dimensi mempunyai afinitas informasi yang berbeda. Kecerahan paling efektif menyampaikan besaran karena mata manusia peka terhadap urutan terang gelap. Rona paling efektif membedakan kategori karena dua rona sekalipun tetap mudah dibedakan. Saturasi paling aman dipakai untuk penekanan, misalnya membuat figur menonjol dari latar, dan sebaiknya tidak menjadi pembawa urutan data karena mudah terpengaruh lingkungan warna di sekitarnya.\n\nPemisahan dimensi ini menjelaskan mengapa dua peta dengan rona sama dapat memberi kesan berbeda: satu memakai kecerahan bertahap, lainnya memakai saturasi bertahap. Perancang yang sadar dimensi akan menyebutkan perubahannya secara eksplisit ketika mendokumentasikan gaya peta, misalnya satu rona biru dengan kecerahan lima tingkat, bukan sekadar menyebut biru."
        },
        {
            "id": "s2",
            "heading": "Skema Warna untuk Data Berurutan dan Divergen",
            "level": 1,
            "contentMd": "Skema sekuensial menyusun warna bertahap dari terang ke gelap dalam satu rona atau pergeseran rona yang halus. Ia dipakai ketika data bergerak dari rendah ke tinggi tanpa titik tengah yang bermakna, misalnya kepadatan penduduk, curah hujan, atau luas sawah. Prinsip utamanya: makin gelap, makin tinggi nilainya, dan kesan itu harus konsisten di seluruh peta.\n\nSkema divergen dipakai ketika data memiliki nilai tengah yang penting, misalnya nol untuk perubahan tutupan hutan atau rata-rata nasional sebagai pembanding. Warna dikeluarkan dari dua rona yang berlawanan sifatnya, misalnya biru dan cokelat, dan bertemu pada warna netral seperti putih atau abu terang di titik tengah. Pembaca menangkap arah perubahan dari rona, dan magnitudonya dari kecerahan.\n\nSalah pakai skema ini berbahaya bagi interpretasi. Memakai skema divergen untuk curah hujan menyiratkan adanya nilai tengah yang istimewa padahal tidak ada. Sebaliknya memakai skema sekuensial untuk anomali menyembunyikan arah deviasi di atas dan di bawah rata-rata. Kebiasaan yang baik: sebelum memilih skema, tulis satu kalimat pesan utama peta, lalu tanyakan apakah data memiliki titik tengah yang perlu disorot."
        },
        {
            "id": "s3",
            "heading": "Skema Kategorikal dan Batas Jumlah Kelas",
            "level": 2,
            "contentMd": "Untuk data nominal, setiap kategori memperoleh satu rona yang berbeda, dengan kecerahan dan saturasi yang dibuat seimbang agar tidak ada kategori yang tampak lebih penting tanpa alasan. Skema ini disebut kategorikal atau kualitatif. Prinsip pentingnya adalah jarak persepsi: dua rona yang dipakai berdampingan harus cukup berbeda agar mudah dibedakan, termasuk oleh pembaca dengan gangguan penglihatan warna.\n\nJumlah kategori harus dijaga. Peta choropleth dengan lima hingga tujuh kelas sudah berada di batas kenyamanan mata; di atas itu pembaca mulai bolak-balik ke legenda dan peta kehilangan efektivitasnya. Bila kategori memang banyak, opsi yang lebih jujur adalah memecah peta menjadi beberapa lembar, mengelompokkan kategori yang sejenis, atau memakai peta interaktif yang kategori bisa diaktifkan satu per satu.\n\nPengelompokan kategori juga bisa dilakukan lewat hierarki. Tutupan lahan dengan belasan kelas dapat dikelompokkan menjadi kelompok vegetasi alami, vegetasi tanaman, lahan terbuka, dan air; kelompok dijadikan lapisan pertama, kelas rinci dijadikan lapisan kedua pada peta yang sama atau pada peta berikutnya. Pendekatan berlapis ini menjaga keterbacaan tanpa menghilangkan detail, dan menjadi praktik umum pada atlas tutupan lahan nasional."
        },
        {
            "id": "s4",
            "heading": "Simbol Titik, Garis, dan Area",
            "level": 3,
            "contentMd": "Simbologi bergerak dalam tiga keluarga simbol. Simbol titik mewakili objek diskret seperti sumur, sekolah, dan stasiun; di dalamnya hidup simbolisme proporsional, yaitu lingkaran atau persegi yang luasnya berbanding lurus dengan nilai. Perlu diingat bahwa ukuran simbol harus dikaitkan dengan luas, bukan diameter, karena mata menilai besaran melalui area.\n\nSimbol garis mewakili jaringan dan gerakan, seperti jalan, sungai, aliran komoditas, atau arus penduduk. Ketebalan garis dapat membawa urutan atau magnitudo, rona membedakan kategori jaringan, dan pola serangkai (dash) lazim untuk fitur yang direncanakan atau belum pasti. Simbol area mewakili fenomena yang menutup ruang, dan disajikan lewat warna berbatas tegas untuk data diskret atau arsiran dan gradasi lembut untuk data yang menyebar.\n\nPemilihan keluarga simbol juga merupakan keputusan konseptual. Menyajikan kasus demam berdarah sebagai titik menonjolkan kejadian individual; menyajikannya sebagai kerapatan kernel menonjolkan konsentrasi kawasan. Keduanya sah, tetapi pesannya berbeda. Kartografer bertanggung jawab menyelaraskan keluarga simbol dengan pertanyaan analisis, bukan sekadar mengikuti bentuk data mentah yang tersedia."
        },
        {
            "id": "s5",
            "heading": "Konvensi Warna dan Aksesibilitas",
            "level": 4,
            "contentMd": "Warna di peta tunduk pada konvensi yang terbentuk puluhan tahun: biru untuk air, hijau untuk vegetasi, kuning hingga cokelat untuk lahan terbangun atau gersang, putih untuk salju dan es, merah untuk hal yang menuntut perhatian. Konvensi menurunkan beban belajar pembaca, karena itu menyimpang darinya memerlukan alasan kuat dan penjelasan legenda yang tegas. Peta yang memakai merah untuk hutan, misalnya, hampir pasti menyesatkan pada pembaca pertama kali.\n\nKonvensi harus dibedakan dari kekakuan. Ketika tujuan khusus menuntut deviasi, misalnya palet khusus atlas bertema sejarah, deviasi boleh dilakukan asalkan konsisten di seluruh karya dan dijelaskan. Yang tidak boleh dilakukan adalah deviasi yang membuat makna berubah, seperti membalik urutan terang gelap pada peta risiko.\n\nAksesibilitas menuntut perhatian tersendiri. Sebagian pembaca mengalami gangguan penglihatan warna, sehingga pasangan merah hijau tanpa perbedaan kecerahan sulit dibedakan. Praktik aman antara lain mengandalkan variasi kecerahan di samping rona, menguji skema dalam mode simulasi buta warna, memastikan peta tetap bermakna saat dicetak hitam putih, dan menambahkan pola atau label untuk kelas krusial. Peta kebijakan publik dibaca banyak orang, karena itu keterbacaan lintas kondisi penglihatan bukan pilihan, melainkan kewajiban perancang."
        },
        {
            "id": "s6",
            "heading": "Legenda, Konsistensi, dan Praktik Indonesia",
            "level": 5,
            "contentMd": "Legenda adalah kontrak antara peta dan pembaca. Ia harus memuat setiap simbol yang muncul di jendela peta, disusun dengan urutan yang logis, biasanya mengikuti urutan kelas data atau hierarki fitur. Konsistensi yang dituntut bukan hanya antara legenda dan peta pada satu lembar, tetapi juga antar lembar dalam satu atlas dan antar edisi. Ketika warna kelas berubah antar edisi tanpa penjelasan, pembaca yang membandingkan dua edisi akan menarik kesimpulan salah.\n\nDi Indonesia, konsistensi lintas produk menjadi kebutuhan institusional. Peta pola ruang RTRW memakai warna baku kawasan lindung dan budidaya agar dokumen tata ruang dibaca seragam di seluruh daerah. Peta RBI menyimpan simbologi topografi nasional yang diwariskan antar edisi. Peta statistik BPS menjaga skema sekuensial yang serupa antar publikasi tahunan supaya keadaan dari tahun ke tahun dapat dibandingkan. Portal tanahair.indonesia.go.id menyediakan produk pemetaan BIG yang menjadi rujukan simbologi banyak instansi.\n\nUntuk mahasiswa, pelajaran praktisnya adalah mendokumentasikan skema warna sejak awal proyek: tuliskan kode warna per kelas, simpan berkas gaya (style), dan versikan berkas itu bersama data. Kebiasaan kecil ini menyelamatkan banyak jam kerja saat peta diperbarui, dan membuat kritik atau reproduksi atas peta Anda dapat dilakukan oleh orang lain secara adil."
        }
    ],
    "exercise": {
        "title": "Latihan: Memilih Skema Warna dan Menyusun Aturan Konsistensi",
        "prompt": "Rancang skema warna untuk tiga peta pada satu atlas kabupaten: (1) curah hujan bulanan rata-rata per kecamatan, (2) perubahan luas hutan antara dua masa pengamatan dengan nilai positif dan negatif, (3) jenis fasilitas pendidikan menurut jenjang di ibu kota kecamatan. Untuk setiap peta sebutkan skema yang dipilih, dimensi warna yang menjadi pembawa informasi, jumlah kelas, dan satu langkah pengaman bagi pembaca buta warna. Kemudian tuliskan tiga aturan konsistensi yang berlaku antar ketiga peta dalam atlas.",
        "hints": [
            "Tanyakan dahulu apakah data memiliki titik tengah yang bermakna; keberadaan titik tengah adalah penentu utama skema divergen.",
            "Kecerahan membawa besaran, rona membawa kategori, saturasi hanya untuk penekanan; pastikan jawaban Anda menyebut dimensi yang benar."
        ],
        "solution": "Peta (1) curah hujan adalah data berurutan tanpa titik tengah istimewa: gunakan skema sekuensial, misalnya dari terang ke gelap dalam satu rona, dengan empat hingga lima kelas; pembawa informasi adalah kecerahan; pengaman buta warna: pastikan langkah kecerahan cukup besar sehingga peta tetap terbaca hitam putih. Peta (2) perubahan luas hutan memiliki titik tengah nol yang bermakna: gunakan skema divergen, misalnya cokelat untuk penurunan dan hijau untuk kenaikan yang bertemu pada abu terang di nilai nol; pembawa arah adalah rona dan pembawa magnitudo adalah kecerahan; pengaman: tambahkan pola atau label pada kelas krusial dan uji simulasi buta warna. Peta (3) jenis fasilitas pendidikan adalah data nominal: gunakan skema kategorikal dengan rona berbeda dan kecerahan seimbang per jenjang; pembawa informasi adalah rona; pengaman: bentuk simbol berbeda per jenjang agar identitas kelas tidak bergantung pada warna saja. Aturan konsistensi antar peta: (a) warna air selalu biru dan tidak dipakai untuk kelas lain di seluruh atlas, (b) urutan terang ke gelap selalu berarti rendah ke tinggi pada peta sekuensial dan divergen, (c) satu simbol dan satu kode warna tetap untuk kelas yang sama antar lembar, dengan berkas gaya yang didokumentasikan sebagai rujukan seluruh lembar."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "QGIS Association. Dokumentasi QGIS tentang simbologi dan gaya peta: docs.qgis.org."
    ]
}

MOD = {"moduleId": "carto-m1", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/carto-m1.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
