# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "carto-m3-l1",
    "title": "Elemen Komposisi dan Perancangan Layout Peta",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menyebutkan elemen esensial peta dan menjelaskan fungsi masing-masing elemen.",
        "Menerapkan prinsip komposisi halaman: keseimbangan, hierarki organisasi, dan fokus visual.",
        "Merancang jendela peta beserta inset locator yang tepat untuk konteks kepulauan Indonesia.",
        "Memilih ukuran, orientasi, margin, dan referensi grid sesuai tujuan dan media peta.",
        "Mengevaluasi layout peta dengan daftar periksa secara sistematis."
    ],
    "prerequisites": [
        "Menyelesaikan modul carto-m1 dan carto-m2 tentang simbologi serta tipografi peta",
        "Memahami skala dan proyeksi peta pada tingkat pengantar"
    ],
    "keyConcepts": [
        { "term": "Elemen esensial peta", "definition": "Kelompok elemen yang wajib hadir agar peta dapat digunakan: judul, legenda, skala, penanda arah utara, sumber data, dan keterangan teknis." },
        { "term": "Layout", "definition": "Susunan jendela peta dan elemen pendukung pada halaman atau layar agar informasi tersampaikan dengan efisien." },
        { "term": "Keseimbangan visual", "definition": "Distribusi bobot elemen di halaman sehingga tidak ada bagian yang tampak terlalu berat atau terlalu kosong." },
        { "term": "Inset locator", "definition": "Peta kecil pendamping yang menunjukkan letak wilayah utama dalam konteks wilayah yang lebih luas." },
        { "term": "Skala grafis", "definition": "Penggaris bergambar pada peta yang tetap akurat saat peta diperbesar atau diperkecil, berbeda dari skala angka." },
        { "term": "Kolofon", "definition": "Keterangan teknis peta yang memuat sumber data, proyeksi, tahun pembuatan, pembuat, dan catatan pengolahan." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Elemen Esensial Peta",
            "level": 1,
            "contentMd": "Peta yang baik menyediakan semua informasi yang diperlukan pembaca untuk memakainya tanpa bantuan pembuatnya. Kelompok elemen esensial itu meliputi judul yang menyatakan apa dan di mana; legenda yang menerjemahkan simbol; skala yang menghubungkan jarak peta dengan jarak bumi; penanda arah utara; serta sumber dan tahun data.\n\nSetiap elemen punya peran yang tidak bisa digantikan. Judul yang baik menyebut fenomena, lokasi, dan masa data, misalnya Sebaran Lahan Kritis Kabupaten X Tahun 2024, bukan sekadar Peta Kabupaten X. Legenda mengurutkan kelas sesuai logika data. Skala grafis lebih tangguh daripada skala angka pada dokumen yang akan direproduksi, karena tetap benar walau halaman diperkecil. Penanda arah utara harus sesuai proyeksi; pada proyeksi yang penyimpangan arahnya besar, digunakan diagram bintang utara dengan garis utara grid dan utara magnetik.\n\nKolofon melengkapi semuanya: proyeksi dan datum, sumber data beserta tahun, satuan, catatan pengolahan, dan identitas pembuat. Peta publikasi formal di Indonesia, termasuk lembar peta Rupabumi Indonesia dan peta statistik BPS, mencontohkan kelengkapan itu. Peta tanpa kolofon sulit diaudit, dan peta yang tidak bisa diaudit sulit dipercaya."
        },
        {
            "id": "s2",
            "heading": "Prinsip Komposisi Halaman",
            "level": 1,
            "contentMd": "Komposisi adalah tata letak yang membuat mata bekerja secara efisien. Tiga prinsip utamanya adalah keseimbangan, hierarki organisasi, dan fokus.\n\nKeseimbangan visual berarti bobot elemen tersebar wajar. Jendela peta biasanya menjadi elemen terberat; legenda, judul, dan kolofon harus ditata agar tidak menggantung di satu sudut sementara sisi lain kosong. Teknik yang umum: meletakkan legenda di sisi sepanjang sisi pendek halaman, judul di atas, dan kolofon di bawah, lalu menyesuaikan lebar kolom agar tak ada lapisan yang menggantung.\n\nHierarki organisasi mengelompokkan elemen berdasarkan kegunaan: kelompok baca peta (jendela, legenda), kelompok arah (utara, skala), dan kelompok identitas (judul, sumber, pembuat). Elemen yang berhubungan diletakkan berdekatan; jarak menjadi sinyal kelompok. Legenda yang jauh dari jendela peta dan tidak jelas milik peta mana akan menurunkan kegunaan.\n\nFokus memastikan ada satu titik yang pertama di lihat. Pada peta tematik, fokus adalah pola tematik di jendela utama; karena itu elemen dekoratif, bingkai tebal, dan warna latar kencang biasanya dikurangi. Uji sederhana: minta rekan melihat halaman selama dua detik lalu menyebut apa yang diingatnya. Jawaban pertama mereka seharusnya judul dan pola utama peta, bukan ornamen."
        },
        {
            "id": "s3",
            "heading": "Jendela Peta dan Inset untuk Indonesia",
            "level": 2,
            "contentMd": "Jendela peta adalah area utama tempat data digambar, dan ukurannya menentukan seberapa banyak detail dapat ditampilkan. Keputusan menyusun jendela meliputi cakupan geografis yang dimasukkan, margin sekeliling fitur ekstrem, dan rasio sisi yang sepadan dengan isi.\n\nUntuk wilayah Indonesia, inset locator hampir selalu diperlukan. Wilayah provinsi atau kabupaten yang bentuknya memanjang, misalnya provinsi di pesisir timur Sumatra, sulit dibaca dalam konteks nasional tanpa petunjuk. Inset kecil yang menampilkan seluruh kepulauan Indonesia dengan kotak atau warna pada wilayah utama menjawab pertanyaan pertama setiap pembaca: ini di mana.\n\nInset juga dipakai untuk solusi keterbatasan ruang pada negara maritim. Peta nasional Indonesia lazim menyertakan inset untuk wilayah yang letaknya jauh dari rangkaian utama, sehingga jendela utama tidak harus menyisakan ruang luas untuk wilayah timur. Kaidah penting inset: harus jelas mana inset dan mana jendela utama, biasanya lewat bingkai, label keterangan skala inset, dan orientasi yang konsisten. Inset tanpa label skala sering disalahpahami sebagai bagian utama peta. Untuk peta sederhana desa, inset locator selevel provinsi tetap bermanfaat bagi pembaca luar daerah yang tidak mengenal bentuk wilayah."
        },
        {
            "id": "s4",
            "heading": "Ukuran, Orientasi, Margin, dan Grid",
            "level": 3,
            "contentMd": "Ukuran dan orientasi halaman mengikuti media dan bentuk data. Wilayah memanjang utara selatan cocok dengan halaman tegak; wilayah memanjang timur barat cocok dengan halaman mendatar. Peta untuk publikasi cetak tunduk pada ukuran kertas standar seperti A4, A3, atau format atlas; peta untuk layar mengikuti rasio perangkat. Keputusan ini sebaiknya diambil awal, karena menentukan besaran huruf, ketebalan garis, dan padatnya legend.\n\nMargin menyediakan ruang bernapas di sekeliling isi dan tempat bagi elemen pendukung. Margin yang terlalu tipis membuat peta sesak dan menyulitkan penjilidan pada atlas. Sebaliknya margin berlebihan menyusutkan jendela peta. Grid atau graticule menambahkan kerangka referensi koordinat pada jendela peta: grid UTM untuk peta teknis skala besar, garis lintang bujur untuk peta nasional. Pemilihan jenis grid harus mengikuti kegunaan peta dan diberi label di tepi secara jelas.\n\nUntuk produksi cetak, dua hal teknis perlu dicatat. Warna disiapkan dengan memperhitungkan profil cetak, dan resolusi ekspor harus cukup agar garis tipis dan huruf kecil tetap rapi. Perangkat lunak seperti QGIS menyediakan komposer cetak dengan pengaturan ekspor bermutu tinggi, dan dokumentasinya memberi panduan mengelola resolusi serta format berkas."
        },
        {
            "id": "s5",
            "heading": "Menilai Layout dengan Daftar Periksa",
            "level": 4,
            "contentMd": "Review layout sebaiknya dilakukan dengan daftar periksa agar tidak bergantung pada kesan. Daftar berikut mencakup pokok penilaian yang lazim dipakai pada peta publikasi.\n\n- Kelengkapan: apakah judul, legenda, skala, arah utara, sumber data, dan kolofon semuanya ada dan benar.\n- Kesesuaian: apakah semua simbol di jendela peta terdapat di legenda dan tidak ada entri legenda yang tidak dipakai.\n- Keterbacaan: apakah huruf terkecil masih terbaca pada ukuran cetak tujuan; apakah garis tipis tetap terlihat.\n- Keseimbangan: apakah ada bagian halaman yang tampak menggantung; apakah inset dan legenda tidak berkompetisi dengan jendela utama.\n- Akurasi teknis: apakah proyeksi disebut, apakah grid terlabeli, apakah satuan skala konsisten.\n- Kejujuran: apakah periode data, catatan pengolahan, dan keterbatasan disebut; apakah tidak ada visualisasi yang menyesatkan.\n\nDaftar periksa bekerja paling baik ketika dijalankan oleh orang lain selain perancang, karena perancang cenderung buta terhadap cacat sendiri. Pada instansi, review semacam ini menjadi bagian dari kontrol mutu sebelum terbit, dan catatan review biasanya disimpan sebagai bukti proses. Pada proyek mahasiswa, meminta satu teman menjalankan daftar periksa sering menyelamatkan nilai karena menangkap cacat yang tampak jelas bagi pembaca baru."
        },
        {
            "id": "s6",
            "heading": "Belajar dari Peta Publikasi Indonesia",
            "level": 5,
            "contentMd": "Peta yang diterbitkan instansi Indonesia adalah bahan belajar layout yang kaya. Lembar peta Rupabumi Indonesia terbitan Badan Informasi Geospasial menyusun jendela utama, legend yang mengikuti skema simbologi topografi, skala grafis, diagram penanda arah utara, dan kolofon teknis yang lengkap; banyak lembar menyertakan inset untuk wilayah yang tidak masuk rangkaian utama. Portal tanahair.indonesia.go.id menyediakan produk tersebut untuk diteliti langsung.\n\nPeta statistik dalam publikasi BPS mencontohkan layout yang hemat ruang: jendela peta menempati sebagian besar halaman, legenda kelas ditata di sisi, dan keterangan sumber tercantum ringkas. Atlas kabupaten yang diterbitkan pemerintah daerah sering memakai halaman berpola sama untuk tiap tema, sehingga pembaca cepat terbiasa; itu bukti nilai konsistensi template pada karya berseri.\n\nDari contoh tersebut mahasiswa dapat mengambil dua kebiasaan. Pertama, membongkar struktur halaman: ukur proporsi jendela peta terhadap halaman, catat posisi elemen, dan tanyakan mengapa susunan itu dipilih. Kedua, menyalin struktur bukan menyalin isi: template dapat dipakai untuk data Anda sendiri dengan simbologi yang diturunkan dari prinsip, bukan dari kebetulan warna. Latihan membongkar layout yang disiplin akan mempercepat kemampuan menyusun halaman pertama Anda, karena kebanyakan keputusan komposisi yang sulit sudah dijawab oleh praktik yang terbukti."
        }
    ],
    "exercise": {
        "title": "Latihan: Menganalisis dan Memperbaiki Layout Peta",
        "prompt": "Sebuah peta statistik kecamatan di A4 mendatar memuat: jendela peta menempati separuh halaman kiri, legenda berisi 14 entri ditulis menurun di kanan bawah dengan huruf 6 titik, judul di tengah atas, skala angka 1:250.000 tanpa skala grafis, tanpa penanda arah utara, dan kolofon hanya berisi nama pembuat. Nama satu kecamatan tidak muncul di legenda, dan wilayah provinsi tidak ada petunjuk letak nasionalnya. Analisis enam kelemahan layout tersebut dan usulkan perbaikan yang konkret untuk setiap kelemahan.",
        "hints": [
            "Kelompokkan kelemahan menurut kategori daftar periksa: kelengkapan, keterbacaan, keseimbangan, dan akurasi teknis.",
            "Ingat bahwa skala angka rusak saat halaman direproduksi, dan peta wilayah Indonesia biasanya memerlukan inset locator."
        ],
        "solution": "Kelemahan dan perbaikan: (1) jendela peta hanya separuh halaman sementara kebutuhannya utama, sehingga halaman timpang: perbesar jendela ke sekitar dua per tiga halaman dan tata legenda di sisi yang lebih ramping. (2) legenda 14 entri dengan huruf 6 titik tidak terbaca: urutkan entri per kelompok, kecilkan jumlah kelas bila memungkinkan, naikkan ukuran huruf, dan bagi menjadi dua kolom bila perlu. (3) skala angka tanpa skala grafis rapuh terhadap reproduksi: tambahkan skala grafis, pertahankan skala angka sebagai keterangan. (4) tanpa penanda arah utara: tambahkan penanda utara yang sesuai proyeksi, sederhana untuk proyeksi yang penyimpangan arahnya kecil. (5) kolofon tidak lengkap: tambahkan sumber data dan tahun, proyeksi dan datum, satuan, serta catatan pengolahan; tanpa itu peta sulit diaudit. (6) entri legenda tidak cocok dengan isi: sinkronkan dengan simbol di jendela, dan jadikan sinkronisasi bagian dari kontrol mutu. Tambahan: sertakan inset locator nasional dengan kotak pada wilayah provinsi karena pembaca luar daerah perlu konteks. Pelajaran: perbaikan layout beruntun berpola, mulai dari kelengkapan elemen, keterbacaan, lalu keseimbangan halaman."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "Badan Pusat Statistik. Publikasi statistik dengan peta tematik: bps.go.id.",
        "QGIS Association. Dokumentasi QGIS tentang komposer cetak (print layout): docs.qgis.org."
    ]
}

L2 = {
    "id": "carto-m3-l2",
    "title": "Generalisasi dan Alur Produksi Peta",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menguraikan alur produksi peta dari perencanaan hingga distribusi.",
        "Menjelaskan operator generalisasi kartografis dan memilihnya sesuai skala serta tujuan peta.",
        "Menilai batas generalisasi otomatis dan menetapkan kapan intervensi manual diperlukan.",
        "Menyusun prosedur kontrol mutu dan pengelolaan edisi peta.",
        "Membedakan kebutuhan produksi peta cetak dan peta digital beserta kewajiban regulasi di Indonesia."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran carto-m3-l1 tentang elemen komposisi peta",
        "Memahami konsep skala dan resolusi data spasial"
    ],
    "keyConcepts": [
        { "term": "Generalisasi kartografis", "definition": "Proses menyesuaikan detail data dengan skala, tujuan, dan media peta agar tetap informatif tanpa kelebihan muatan." },
        { "term": "Seleksi", "definition": "Operator generalisasi yang memilih fitur penting dan menghilangkan fitur yang tak lagi relevan pada skala target." },
        { "term": "Penyederhanaan (simplification)", "definition": "Operator yang mengurangi jumlah titik pada garis dan batas sambil mempertahankan bentuk yang khas." },
        { "term": "Penggabungan (aggregation)", "definition": "Operator yang menyatukan fitur kecil yang berdekatan menjadi satu fitur bermakna pada skala target." },
        { "term": "Eksagerasi dan perpindahan", "definition": "Operator yang memperbesar atau menggeser fitur agar tetap terlihat dan tidak bertabrakan pada skala kecil." },
        { "term": "Kontrol mutu", "definition": "Pemeriksaan terstruktur atas data, simbologi, layout, dan cetakan uji sebelum peta diterbitkan." },
        { "term": "Edisi peta", "definition": "Penerbitan peta pada masa tertentu dengan catatan perubahan, yang memungkinkan pembandingan antar masa." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Alur Produksi Peta dari Awal ke Akhir",
            "level": 1,
            "contentMd": "Produksi peta adalah proyek dengan tahapan yang berurutan dan saling menopang. Tahap perencanaan menetapkan tujuan, pengguna, wilayah, skala, dan spesifikasi simbologi. Tahap kompilasi data mengumpulkan data dasar dari sumber resmi maupun hasil survei, mengevaluasi kesesuaiannya, dan menyatukannya dalam satu kerangka referensi. Tahap pengolahan mengubah data mentah menjadi lapisan yang siap digambar, termasuk klasifikasi, generalisasi, dan perakitan layout.\n\nTahap berikutnya adalah kontrol mutu, di mana draf diuji terhadap daftar periksa data, simbologi, dan layout, serta dicetak uji bila tujuan akhirnya cetak. Tahap produksi menghasilkan berkas akhir atau lempeng cetak, dan tahap distribusi menyampaikan produk kepada pengguna beserta metadata. Satu hal yang sering terlupakan adalah dokumentasi: setiap keputusan penting, misalnya pemilihan ambang klasifikasi, sebaiknya dicatat agar edisi berikutnya tidak mengulangi perdebatan.\n\nAlur ini bukan garis lurus yang kaku. Dalam praktiknya kontrol mutu menyebar di semua tahap, dan temuan pada tahap akhir sering mengembalikan tim ke tahap kompilasi. Tetapi urutan tetap menjadi peta jalan yang mencegah kerja sia sia, misalnya merancang layout yang indah sebelum mutu data dipastikan."
        },
        {
            "id": "s2",
            "heading": "Operator Generalisasi Kartografis",
            "level": 1,
            "contentMd": "Ketika data yang dihasilkan pada skala besar disajikan pada skala kecil, muatan detail melampaui kapasitas ruang. Generalisasi menyeimbangkannya melalui sejumlah operator yang masing-masing menjawab masalah berbeda.\n\n- Seleksi: memilih fitur yang tetap tampil. Jaringan sungai pada skala kecil memuat sungai berorde utama; kampung kecil digugurkan demi keterbacaan.\n- Penyederhanaan: mengurangi titik pada garis dan batas agar jumlah verteks sepadan dengan resolusi peta, sambil mempertahankan lekukan yang khas.\n- Penghalusan: menghapus getar kecil yang dihasilkan pengukuran, bukan bentuk asli fitur.\n- Penggabungan: menyatukan poligon kecil yang berdekatan, misalnya sekelompok lahan terbuka menjadi satu kelas pada skala kecil.\n- Eksagerasi: memperbesar fitur penting yang sempit, misalnya jalan sempit yang dilebarkan agar tetap tampak.\n- Perpindahan: menggeser fitur agar tidak bertabrakan, misalnya menempatkan simbol sekolah dan masjid yang saling menutup pada skala kecil.\n- Pengubahan geometri: mengubah area menjadi titik atau garis pada skala kecil, misalnya kota menjadi lingkaran pada peta nasional.\n\nOperator-operator itu digabungkan menurut kasus. Peta RBI mencontohkan perbedaan konten antar tingkat skala: wilayah pada skala besar memuat fitur rinci, sedangkan versi skala kecil memilihkan fitur utama."
        },
        {
            "id": "s3",
            "heading": "Generalisasi Otomatis dan Batasnya",
            "level": 2,
            "contentMd": "Perangkat GIS menyediakan algoritma untuk sebagian operator: penyederhanaan garis berbasis toleransi jarak, penghalusan berbasis penyesuaian kurva, pembuatan bufer dan perpindahan sederhana, serta penyederhanaan poligon. Algoritma itu menghemat waktu besar untuk data ratusan ribu fitur, misalnya jaringan jalan satu provinsi.\n\nNamun algoritma bekerja tanpa memahami makna. Penyederhanaan otomatis bisa menghapus lekukan teluk yang justru menjadi identitas wilayah pesisir. Seleksi otomatis yang menilai kepentingan menurut luas dapat menggugurkan situs kecil yang penting secara budaya. Perpindahan otomatis kadang memindahkan simbol ke sisi yang salah secara semantik. Karena itu alur yang sehat menetapkan ambang toleransi bersama pemilik data, menjalankan generalisasi otomatis pada kasus massal, lalu mengaudit kasus kritis secara manual.\n\nBatas lain adalah ketertelusuran. Generalisasi mengubah geometri, sehingga peta hasil generalisasi bukan lagi sumber pengukuran presisi; itu harus disebut pada kolofon. Untuk peta yang berfungsi ganda sebagai data analisis, lebih aman menyimpan dua salinan: data asli untuk analisis, dan salinan tergeneralisasi untuk visualisasi pada skala target. Kebiasaan itu melindungi pengguna dari salah kaprah memakai peta skala kecil untuk mengukur jarak presisi."
        },
        {
            "id": "s4",
            "heading": "Kontrol Mutu dan Pengelolaan Edisi",
            "level": 3,
            "contentMd": "Kontrol mutu peta berlapis. Lapisan data memeriksa kelengkapan fitur, mutu geometri, dan kesesuaian atribut dengan sumber. Lapisan simbologi memeriksa konsistensi gaya antar lembar dan kesesuaian legenda. Lapisan layout menjalankan daftar periksa komposisi. Lapisan akhir memeriksa cetakan uji atau tangkapan layar resolusi penuh pada perangkat target, karena cacat yang tak terlihat di layar kerja bisa muncul di hasil akhir.\n\nProsedur yang baik mencatat siapa memeriksa apa, kapan, dan temuan apa yang diperbaiki. Catatan itu menjadi bukti proses yang disyaratkan pada banyak instansi, dan menjadi bahan belajar untuk edisi berikutnya. Pada produk yang diterbitkan berulang, pengelolaan edisi menambahkan kebutuhan lain: setiap edisi mencantumkan tanggal berlaku dan ringkasan perubahan dari edisi sebelumnya.\n\nPengelolaan edisi memberi nilai analitis tambahan. Perbandingan antar edisi memperlihatkan perubahan wilayah, misalnya pertumbuhan area terbangun antar dua edisi peta tata ruang. Syaratnya konsistensi antar edisi: kelas yang sama memakai definisi dan warna yang sama, atau perbedaan dijelaskan secara eksplisit. Tanpa konsistensi itu, perbandingan antar edisi menghasilkan kesimpulan yang menyesatkan."
        },
        {
            "id": "s5",
            "heading": "Produksi Cetak dan Produksi Digital",
            "level": 4,
            "contentMd": "Peta cetak dan peta digital menuntut keputusan produksi yang berbeda. Peta cetak bekerja dengan warna pigmentasi dan ukuran tetap: perancang menyiapkan warna dengan memperhitungkan reproduksi cetak, memilih resolusi ekspor yang tinggi, dan menguji warna pada cetakan uji karena warna layar berbeda dari warna kertas. Halaman yang sudah tercetak tidak bisa diperbarui, sehingga ketelitian sebelum terbit menjadi kunci.\n\nPeta digital bekerja sebaliknya: ia tampil pada perangkat dengan ukuran layar beragam, warna bercahaya sendiri, dan interaksi zoom. Konsekuensinya, simbologi harus diuji pada beberapa perangkat, ukuran huruf diatur menurut zoom, dan peta biasanya terdiri atas lapisan yang bisa dimatikan dan dihidupkan. Peta web juga memerlukan keputusan teknis tentang format data dan performa, yang dibahas lebih dalam pada jalur webgis.\n\nDi antara keduanya ada produk hibrida seperti peta siap cetak untuk situasi darurat yang diekspor dari sistem digital. Latihan produksi yang disarankan bagi mahasiswa adalah menyusun satu lembar peta yang sama untuk dua media: versi cetak A3 dan versi layar ponsel. Perbedaan keputusan yang muncul antara keduanya, dari besaran huruf sampai jumlah kelas legenda, mengajarkan bahwa layout bukan properti data, melainkan properti media."
        },
        {
            "id": "s6",
            "heading": "Regulasi, Diseminasi, dan Etika di Indonesia",
            "level": 5,
            "contentMd": "Produksi peta di Indonesia berjalan dalam kerangka regulasi. Undang-Undang Nomor 4 Tahun 2011 tentang Informasi Geospasial menetapkan pengelolaan informasi geospasial nasional dan menempatkan Badan Informasi Geospasial sebagai pengelola kebijakan. Peta dasar nasional seperti Rupabumi Indonesia menjadi acuan, dan produk pemetaan dapat diseminasi melalui portal tanahair.indonesia.go.id. Untuk peta tata ruang, dokumen RTRW daerah memakai format peta yang baku agar lintas instansi dapat dibaca konsisten.\n\nBagi produsen peta, arti praktisnya ada tiga. Pertama, gunakan data dasar resmi sesuai ketentuan penggunaan, dan sebutkan sumber serta tahun data pada kolofon. Kedua, hormati hak cipta dan lisensi data serta simbol dari pihak lain; atribusi bukan formalitas, tetapi pengakuan kerja. Ketiga, sertakan keterbatasan peta secara jujur, karena pembaca berhak tahu periode data dan asal metodologi.\n\nDimensi etika melengkapi regulasi. Peta punya kekuatan meyakinkan yang besar, dan kesalahan desain yang menyesatkan, misalnya skala warna yang memperbesar kesan risiko, dapat menggerakkan keputusan publik secara keliru. Kartografer kritis menjadikan kemampuan peta menyesatkan sebagai alasan untuk merancang dengan jujur: memilih skema yang menyampaikan data apa adanya, menyebut keterbatasan, dan menolak memperindah data sampai maknanya berubah. Itu standar profesi yang berlaku di instansi maupun di kampus."
        }
    ],
    "exercise": {
        "title": "Latihan: Merencanakan Produksi Satu Lembar Peta",
        "prompt": "Anda ditugasi memproduksi satu lembar peta kerawanan banjir kabupaten untuk dicetak A3 dan diseminasi sebagai berkas digital. Susun rencana produksi yang memuat: (1) lima tahapan alur produksi beserta keluaran setiap tahap, (2) tiga operator generalisasi yang akan dipakai beserta contoh fitur sasaran, (3) empat butir kontrol mutu lintas lapisan, (4) dua keputusan yang berbeda antara versi cetak dan versi digital, (5) satu kewajiban regulasi yang harus dipenuhi dalam kolofon.",
        "hints": [
            "Mulai dari tujuan dan pengguna peta: peta kerawanan dibaca bukan hanya analis, tetapi juga petugas tanggap darurat dan masyarakat.",
            "Pikirkan fitur mana yang bertahan dan mana yang diubah geometrinya ketika kabupaten digambar pada A3, misalnya jaringan sungai dan permukiman kecil."
        ],
        "solution": "Rencana yang layak: (1) tahapan: perencanaan yang menetapkan tujuan, skala, dan pengguna dengan keluaran spesifikasi singkat; kompilasi data dengan keluaran data batas administrasi resmi, DEM atau peta kerawanan, dan jaringan sungai yang telah diperiksa; pengolahan dengan keluaran klasifikasi kerawanan, generalisasi, dan draf layout; kontrol mutu dengan keluaran daftar temuan dan draf revisi; produksi dan distribusi dengan keluaran berkas cetak resolusi tinggi, berkas digital, dan metadata. (2) operator: seleksi pada jaringan sungai dengan menampilkan sungai orde utama; penyederhanaan pada garis sungai dan batas kecamatan sesuai toleransi A3; penggabungan atau pengubahan geometri pada permukiman kecil menjadi simbol titik. (3) kontrol mutu: pemeriksaan mutu geometri dan atribut data; pemeriksaan konsistensi legenda antar kelas kerawanan; review layout dengan daftar periksa; uji cetak A3 sebelum distribusi. (4) perbedaan media: versi cetak memakai kelas legenda tetap dan skala grafis dengan resolusi ekspor tinggi; versi digital memakai huruf yang terbaca di ponsel, lapisan yang bisa dimatikan, dan keterangan interaktif. (5) kewajiban regulasi: kolofon menyebut sumber data resmi dan tahun data, proyeksi, serta acuan pengelolaan informasi geospasial nasional; keterbatasan peta dinyatakan jujur. Pelajaran: peta darurat menuntut keputusan yang bisa dipertanggungjawabkan sejak perencanaan, bukan di akhir."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Republik Indonesia. (2011). Undang-Undang Nomor 4 Tahun 2011 tentang Informasi Geospasial.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "QGIS Association. Dokumentasi QGIS tentang komposer cetak dan generalisasi: docs.qgis.org."
    ]
}

MOD = {"moduleId": "carto-m3", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/carto-m3.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
