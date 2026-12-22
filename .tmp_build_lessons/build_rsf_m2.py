# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "rsf-m2-l1",
    "title": "Citra Multispektral Landsat dan Sentinel",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan anatomi citra satelit multispektral: scene, band, angka digital, dan metadata.",
        "Menguraikan karakteristik program Landsat dan nilai arsip jangka panjangnya untuk Indonesia.",
        "Menguraikan karakteristik Sentinel-2 optik dan Sentinel-1 radar.",
        "Menjelaskan tahapan praproses citra: kalibrasi radiometrik, koreksi atmosferik, dan masking awan.",
        "Menyusun kombinasi band yang tepat untuk interpretasi visual dan analisis lanjutan."
    ],
    "prerequisites": [
        "Menyelesaikan modul rsf-m1 tentang resolusi, platform, dan sensor",
        "Memahami parameter raster seperti band, ukuran piksel, dan tipe data"
    ],
    "keyConcepts": [
        { "term": "Scene", "definition": "Satu cuplikan citra satelit pada satu tanggal akuisisi dengan cakupan tetap menurut skema pengambilan sensor." },
        { "term": "Angka digital (DN)", "definition": "Nilai piksel mentah yang direkam sensor; perlu dikalibrasi menjadi besaran fisik sebelum dibandingkan antar citra." },
        { "term": "Kalibrasi radiometrik", "definition": "Proses mengubah angka digital menjadi besaran fisik seperti pantulan di atas permukaan atau radiansi." },
        { "term": "Koreksi atmosferik", "definition": "Penghapusan pengaruh atmosfer dari nilai citra agar nilai antar tanggal dapat dibandingkan dengan adil." },
        { "term": "Masking awan", "definition": "Penandaan dan pengeluaran piksel awan dan bayangannya dari analisis, langkah wajib pada wilayah tropis." },
        { "term": "Kombinasi band", "definition": "Susunan band yang diberi warna merah, hijau, dan biru untuk menampilkan citra, misalnya warna sejati dan warna palsu." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Anatomi Citra Satelit Multispektral",
            "level": 1,
            "contentMd": "Satu produk citra satelit disebut scene: cuplikan permukaan bumi pada satu tanggal, dengan cakupan tetap yang ditentukan pola pengambilan sensor. Scene terdiri atas banyak band yang disimpan sebagai raster dengan grid yang sama. Setiap band menyimpan angka digital (DN), yaitu nilai piksel mentah hasil perekaman sensor, bukan langsung besaran fisik.\n\nBersama data piksel, setiap scene menyertakan metadata: tanggal dan jam akuisisi, sudut pandang sensor, kondisi kalibrasi, cakupan awan, dan penanda kualitas. Metadata itulah yang membedakan pengguna yang terampil dari yang asal memakai: perbedaan jam akuisisi, sudut matahari, dan tutupan awan menjelaskan banyak perbedaan nilai antar scene.\n\nMembaca anatomi ini memberi peta jalan kerja. Nilai DN belum bermakna fisik, sehingga dibandingkan antar tanggal hanya setelah kalibrasi. Band yang berbeda membawa sifat permukaan yang berbeda, sehingga pilihan band menentukan apa yang bisa dianalisis. Dan kehadiran awan dalam scene tropis menuntut langkah masking sebelum penghitungan apa pun. Tiga langkah itu, kalibrasi, koreksi, dan masking, menjadi alur praproses yang akan dibahas di bagian berikutnya."
        },
        {
            "id": "s2",
            "heading": "Program Landsat dan Arsip Jangka Panjang",
            "level": 1,
            "contentMd": "Program Landsat milik Amerika Serikat adalah satelit observasi bumi paling lama beroperasi, dimulai sejak 1972. Generasi terkininya membawa sensor multispektral dengan band tampak dan inframerah berukuran 30 meter, band pankromatik lebih halus, dan band termal. Lebar sapuannya sekitar 185 kilometer dan revisitanya 16 hari per satelit.\n\nNilai terbesar Landsat bagi Indonesia adalah arsipnya. Sejak pertengahan 2000an, seluruh arsip dibuka gratis bagi publik melalui layanan seperti EarthExplorer dari U.S. Geological Survey, sehingga analisis perubahan lahan jangka panjang, dari deforestasi Sumatra hingga perluasan wilayah terbangun, dapat dilakukan tanpa biaya citra. Banyak studi perubahan tutupan lahan nasional bertumpu pada arsip ini.\n\nKeterbatasannya juga harus diakui. Resolusi 30 meter tidak menangkap perubahan halus seperti kebun kecil dan pola permukiman padat. Revisita 16 hari, ditambah awan tropis, membuat keberadaan citra bersih pada tanggal tertentu tidak terjamin; analisis sering memilih citra terdekat dalam jendela waktu yang disebutkan dalam metodologi. Kombinasi kekuatan arsip dan keterbatasan resolusi menjelaskan posisi Landsat: tulang punggung tren jangka panjang, bukan sumber detail objek."
        },
        {
            "id": "s3",
            "heading": "Sentinel-2 Optik dan Sentinel-1 Radar",
            "level": 2,
            "contentMd": "Program Copernicus milik Uni Eropa menyediakan keluarga satelit Sentinel yang datanya bebas diakses. Sentinel-2 membawa sensor optik multispektral dengan 13 band: band tampak dan NIR pada 10 meter, band tepi merah dan SWIR pada 20 meter, dan band pendukung atmosfer pada 60 meter. Dengan dua satelit beroperasi bersama, revisitanya sekitar lima hari di garis khatulistiwa, jauh lebih sering daripada Landsat.\n\nSentinel-1 membawa sensor radar berbasis gelombang mikro band C. Karena sensor aktif, ia merekam siang malam dan menembus awan, menjadikannya tulang punggung pemantauan yang tidak boleh berhenti saat musim hujan, seperti pemetaan luapan banjir dan pemantauan perubahan permukaan yang cepat. Citranya tidak mirip foto dan memerlukan pengolahan khusus sebelum diinterpretasi.\n\nKombinasi keduanya memberi pola kerja yang sehat untuk Indonesia. Pemetaan bekas kebakaran lahan di Kalimantan dan Sumatra, misalnya, memanfaatkan band SWIR Sentinel-2 saat langit bersih dan Sentinel-1 saat asap serta awan menutupi. Data Sentinel diakses melalui layanan Copernicus, dan ketersediaan gratisnya memungkinkan mahasiswa mengerjakan kasus nyata tanpa anggaran citra. Bila digabungkan dengan arsip Landsat, pengguna memperoleh konteks sejarah dan detail waktu sekaligus."
        },
        {
            "id": "s4",
            "heading": "Praproses: dari DN ke Pantulan",
            "level": 3,
            "contentMd": "Praproses mengubah citra mentah menjadi data yang siap dianalisis. Tahap pertama adalah kalibrasi radiometrik: angka digital diubah menjadi radiansi atau pantulan di atas atmosfer menggunakan koefisien yang menyertai produk. Tahap kedua adalah koreksi atmosferik: pengaruh hamburan dan penyerapan atmosfer dihilangkan sehingga tersisa perkiraan pantulan di permukaan (surface reflectance). Banyak produk kini menyediakan tingkat koreksi ini, namun pengguna tetap harus memahami tingkat apa yang dipakainya.\n\nTahap ketiga adalah masking awan dan bayangan. Wilayah tropis membuat langkah ini wajib: piksel awan dan bayangan awan memberi nilai palsu yang merusak statistik. Produk Sentinel-2 dan Landsat menyertakan lapisan kualitas yang menandai piksel awan, sehingga masking dapat dilakukan otomatis; hasilnya adalah peta ketersediaan piksel yang sah per tanggal, yang juga menjadi dasar penentuan komposit waktu.\n\nTahap keempat yang sering diperlukan adalah penyelarasan geometrik dan resampling bila band berukuran piksel berbeda, seperti menggabungkan band 10 dan 20 meter pada Sentinel-2. Prinsip umum praproses: catat setiap langkah pada laporan, karena perbedaan hasil analisis antar peneliti sering berasal dari perbedaan praproses, bukan dari data. Analisis tanpa catatan praproses sulit diulang dan sulit dipertahankan."
        },
        {
            "id": "s5",
            "heading": "Kombinasi Band dan Interpretasi Awal",
            "level": 4,
            "contentMd": "Menampilkan citra multispektral memerlukan keputusan: band mana yang diberi warna merah, hijau, dan biru di layar. Kombinasi warna sejati menempatkan band merah, hijau, dan biru pada posisinya sehingga citra terlihat seperti foto udara; ia nyaman dilihat tetapi membatasi informasi vegetasi.\n\nKombinasi warna palsu yang paling populer menempatkan NIR pada merah, band merah pada hijau, dan band hijau pada biru. Dengan susunan itu, vegetasi sehat yang memantulkan NIR tinggi tampak merah menyala, air tampak gelap atau biru tua, dan area terbangun tampak keunguan. Kombinasi ini menjadi alat interpretasi pertama untuk pemanfaatan lahan karena memanfaatkan perbedaan fisika vegetasi, air, dan tanah.\n\nUntuk kasus tertentu, kombinasi yang menyertakan SWIR lebih efektif: area terbakar tampak kontras kuat terhadap vegetasi, dan kelembapan lahan terbaca. Mahasiswa disarankan berlatih menampilkan satu scene yang sama dalam beberapa kombinasi sebelum menyimpulkan apa pun; perbedaan pola antar kombinasi sering langsung menjelaskan sifat permukaan. Latihan lanjutannya adalah mencocokkan pola warna dengan pengetahuan fisika band dari modul rsf-m1, sehingga interpretasi visual menjadi beralasan, bukan berdasarkan kebiasaan."
        },
        {
            "id": "s6",
            "heading": "Aliran Kerja dan Kasus Indonesia",
            "level": 5,
            "contentMd": "Aliran kerja penggunaan citra di Indonesia dapat dirangkum menjadi lima langkah. Pertama, tetapkan pertanyaan, wilayah, dan rentang waktu. Kedua, cari dan unduh citra dari layanan resmi: EarthExplorer untuk Landsat dan layanan Copernicus untuk Sentinel. Ketiga, jalankan praproses: kalibrasi, koreksi, masking awan, dan penyelarasan. Keempat, lakukan analisis: kombinasi band untuk interpretasi, indeks spektral untuk pengukuran, atau klasifikasi untuk pemetaan. Kelima, verifikasi hasil dengan data lapangan atau citra yang sangat halus, lalu dokumentasikan seluruh langkah.\n\nKasus Indonesia menunjukkan aliran ini bekerja dalam skala besar. Pemetaan bekas kebakaran lahan dan gambut memanfaatkan kombinasi SWIR pada Sentinel-2 serta radar Sentinel-1 saat asap menghalangi; analisis deforestasi memanfaatkan arsip Landsat dua dekade; pemantauan mangrove memanfaatkan kontras NIR dan SWIR di pesisir. Semua kasus itu menghadapi musuh yang sama, awan tropis, dan menjawabnya dengan strategi waktu: komposit citra beberapa tanggal atau penggantian sumber ke radar.\n\nBagi mahasiswa, titik masuk paling baik adalah satu scene Sentinel-2 di wilayah yang dikenalnya: unduh, praproses sederhana, bandingkan kombinasi band, dan cocokkan pola dengan wilayah asli. Pengalaman langsung pada wilayah yang dikenal membuat konsep anatomi citra, praproses, dan kombinasi band menyatu menjadi keterampilan, bukan hafalan."
        }
    ],
    "exercise": {
        "title": "Latihan: Merancang Alur Kerja Pemetaan Area Terbakar",
        "prompt": "Anda diminta menyusun rencana pemetaan luas area terbakar di satu kabupaten gambut Kalimantan pada satu episode kebakaran bulan hujan pendek. Susun rencana alur kerja yang menjawab: (1) sumber citra utama dan cadangan beserta alasannya; (2) langkah praproses minimal yang wajib; (3) kombinasi band atau indeks yang dipakai untuk mengenali area terbakar; (4) cara menghadapi tanggal tanpa citra bersih; (5) cara memverifikasi hasil. Nyatakan juga satu keterbatasan metodologi yang harus diakui dalam laporan.",
        "hints": [
            "Pertimbangkan dua sumber: optik dengan band SWIR saat langit bersih, dan radar saat asap serta awan menghalangi.",
            "Rencana yang baik menyebut bagaimana menggabungkan informasi beberapa tanggal, bukan menunggu satu citra sempurna."
        ],
        "solution": "Rencana yang layak: (1) sumber utama citra optik Sentinel-2 karena band SWIR memberi kontras kuat antara area terbakar kering dan vegetasi lembap, dengan cadangan Sentinel-1 radar yang menembus awan dan asap saat optik gagal; (2) praproses minimal: kalibrasi ke tingkat pantulan, masking awan dan bayangan memakai lapisan kualitas, penyelarasan geometrik, dan konsistensi grid antar band; (3) pengenalan area terbakar memakai kombinasi band yang menyertakan SWIR atau indeks yang menonjolkan kehilangan kelembapan dan vegetasi, dengan konfirmasi visual kombinasi warna palsu; (4) tanggal tanpa citra bersih dihadapi dengan komposit atau pengambilan citra terdekat dalam jendela waktu yang dideklarasikan, dan pemakaian radar pada tanggal terhalang, dengan mencatat tanggal yang dipakai; (5) verifikasi dilakukan dengan titik pengecekan lapangan atau citra resolusi sangat tinggi pada sampel wilayah, dan hasilnya dinyatakan sebagai perkiraan luas dengan keterbatasan. Keterbatasan yang diakui: area terbakar di bawah kanopi atau pada lahan basah berintensitas rendah dapat luput terdeteksi, dan batas kebakaran yang dinormalisasi vegetasi cepat dapat mengecilkan luas bila citra terlambat; karenanya jendela waktu harus sesingkat mungkin dan metode dilaporkan jujur."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Jensen, J. R. (2016). Introductory Digital Image Processing: A Remote Sensing Perspective (4th ed.). Pearson.",
        "U.S. Geological Survey. EarthExplorer untuk arsip Landsat: earthexplorer.usgs.gov.",
        "European Space Agency. Copernicus Data Space Ecosystem untuk akses data Sentinel: dataspace.copernicus.eu.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press."
    ]
}

L2 = {
    "id": "rsf-m2-l2",
    "title": "Sensor Khusus: Radar, LiDAR, dan Satelit Indonesia",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan cara kerja radar bukaan sintetis (SAR) dan keunggulannya.",
        "Menjelaskan fenomena speckle pada citra radar dan cara penghalusannya secara konseptual.",
        "Menjelaskan prinsip LiDAR serta produk permukaan yang diturunkannya (DSM dan DTM).",
        "Menyebutkan perkembangan satelit observasi bumi Indonesia dan peran BMKG dalam pemantauan atmosfer.",
        "Menilai kapan penggunaan drone lebih tepat dibandingkan satelit untuk kebutuhan pemetaan."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran rsf-m2-l1 tentang citra Landsat dan Sentinel",
        "Memahami perbedaan sensor pasif dan aktif dari modul rsf-m1"
    ],
    "keyConcepts": [
        { "term": "Radar bukaan sintetis (SAR)", "definition": "Sensor aktif gelombang mikro yang mensimulasikan antena besar melalui pergerakan platform sehingga menghasilkan citra resolusi halus yang menembus awan." },
        { "term": "Speckle", "definition": "Berbintik granular pada citra radar yang lahir dari interferensi pantulan dalam satu sel, yang perlu dihaluskan sebelum interpretasi." },
        { "term": "LiDAR", "definition": "Sensor aktif laser yang mengukur waktu pulsa kembali untuk menghasilkan titik tiga dimensi permukaan dan objek." },
        { "term": "DSM dan DTM", "definition": "Model permukaan yang memuat puncak objek (DSM) dan model ketinggian tanah setelah objek dibuang (DTM); selisihnya menyatakan tinggi objek." },
        { "term": "Satelit geostasioner", "definition": "Satelit yang tetap di atas satu titik ekuator dan mengamati piringan bumi sama secara berkala tinggi, dipakai untuk cuaca dan atmosfer." },
        { "term": "Satelit mikro nasional", "definition": "Satelit kecil berkala yang dikembangkan dalam negeri untuk keperluan observasi bumi dan komunikasi sebagai bagian pembangunan kapasitas." },
        { "term": "Drone pemetaan", "definition": "Platform udara rendah yang membawa sensor untuk pengambilan citra detail dengan jadwal sepenuhnya dikendalikan pengguna." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Radar Bukaan Sintetis (SAR)",
            "level": 1,
            "contentMd": "Radar bukaan sintetis (SAR) adalah sensor aktif pada gelombang mikro. Sensor memancarkan pulsa ke sisi platform dan merekam pantulannya; dengan menggabungkan pantulan sepanjang pergerakan platform, sistem mensimulasikan antena yang jauh lebih besar, sehingga resolusi citra halus meski antena fisiknya kecil. Perekaman dari samping (side looking) memberi citra rasa geometri yang berbeda dari foto.\n\nKeunggulan SAR menjadikannya penting bagi Indonesia. Ia menembus awan, bekerja siang dan malam, dan peka terhadap kelembapan serta kekasaran permukaan. Akan tetapi, interpretasinya berbeda dari foto: pantulan kuat dan lemah muncul dari kombinasi sifat permukaan dan geometri, misalnya air tenang memantulkan sinyal menjauh dari sensor sehingga tampak gelap, sedangkan bangunan menimbulkan pantulan kuat.\n\nKeterbatasannya juga nyata. Citra SAR mengandung distorsi geometri pada lereng seperti penumpukan sinyal (layover) dan bayangan radar, sehingga pemetaan di daerah berbukit memerlukan kehati hatian. Data mentahnya memerlukan pengolahan sebelum dipakai. Meski begitu, untuk kebutuhan yang tidak bisa menunggu langit cerah, SAR sering menjadi satu satunya pilihan yang realistis."
        },
        {
            "id": "s2",
            "heading": "Speckle dan Pengolahan Citra Radar",
            "level": 1,
            "contentMd": "Citra radar mentah tampak berbintik halus yang disebut speckle. Ia bukan derau kamera biasa, melainkan akibat interferensi pantulan banyak penghambur kecil di dalam satu sel piksel. Speckle mengganggu interpretasi visual dan klasifikasi, sehingga penghalusan menjadi langkah standar sebelum analisis.\n\nPenghalusan (filtering) bekerja dengan meratakan nilai dalam lingkungan tetangga dengan bobot yang mempertahankan tepi, sehingga permukaan seragam menjadi halus sementara batas objek tetap jelas. Filter median dan keluarga filter adaptif adalah contoh yang lazim. Kekuatan penghalusan selalu merupakan tarikan menarik: terlalu lemah menyisakan bintik, terlalu kuat menghapus tepi dan detail kecil.\n\nSetelah penghalusan, citra radar lazim menjalani langkah lanjutan: koreksi geometri terhadap model permukaan untuk mengurangi distorsi lereng, dan kalibrasi radiometrik agar nilai antar tanggal dapat dibandingkan. Pada pemetaan luapan banjir, alur khasnya adalah membandingkan citra saat banjir dengan citra saat normal pada kondisi serupa, lalu mengidentifikasi area yang berubah menjadi permukaan gelap. Mahasiswa perlu memahami bahwa setiap langkah itu mengubah nilai, sehingga dokumentasi alur menjadi bagian dari mutu hasil."
        },
        {
            "id": "s3",
            "heading": "LiDAR dan Produk Elevasi",
            "level": 2,
            "contentMd": "LiDAR adalah sensor aktif laser. Platform melepaskan ribuan pulsa per detik, dan sensor mengukur waktu pulsa kembali sehingga menghasilkan titik tiga dimensi. Berbeda dari citra piksel, hasil LiDAR adalah awan titik: setiap titik memuat lokasi, tinggi, dan intensitas pantulan, bahkan beberapa pantulan dari satu pulsa saat berkas menembus celah kanopi.\n\nDari awan titik diturunkan dua model penting. Model permukaan digital (DSM) memuat ketinggian puncak semua objek, termasuk pohon dan bangunan. Model tanah digital (DTM) memuat ketinggian permukaan tanah setelah titik vegetasi dan bangunan dibuang. Selisih keduanya menyatakan tinggi objek di atas tanah, yang dipakai untuk menaksir tinggi tegakan dan struktur kanopi.\n\nNilai LiDAR terbesar di Indonesia adalah pada permukaan yang sulit dibaca citra optik. Hutan gambut dan kanopi rapat menyamarkan permukaan tanah pada citra pasif, sedangkan pulsa laser yang lolos celah kanopi menembus sampai tanah, menjadikan LiDAR alat utama penaksiran morfologi gambut dan struktur hutan. Biaya akuisisinya tinggi sehingga penggunaannya terbatas pada kawasan prioritas; di situ pendekatan campuran lazim: LiDAR pada sampel wilayah sebagai kalibrasi, citra satelit luas sebagai penyusun antar wilayah."
        },
        {
            "id": "s4",
            "heading": "Satelit Observasi Bumi Indonesia",
            "level": 3,
            "contentMd": "Indonesia mengembangkan kapasitas satelitnya sendiri secara bertahap. Satelit mikro LAPAN-A2 dan LAPAN-A3, yang pengembangannya kini dilanjutkan di bawah BRIN, membawa sensor optik untuk observasi bumi dan menjadi bagian pembangunan kapasitas nasional dalam merancang, membangun, dan mengoperasikan satelit. Kapabilitas itu memperluas pilihan data nasional meski cakupan dan kekerapannya belum setanding konstelasi internasional.\n\nPeran lain yang krusial dipegang oleh penggunaan satelit geostasioner untuk atmosfer. Badan Meteorologi, Klimatologi, dan Geofisika memanfaatkan citra satelit geostasioner untuk memantau perkembangan awan konvektif, asap kebakaran, dan kondisi cuaca maritim pada interval waktu yang pendek. Data itu menopang peringatan dini cuaca yang menjadi kewajiban layanan publik BMKG.\n\nBagi mahasiswa, ekosistem nasional ini mengajarkan dua hal. Pertama, pemetaan yang baik menggabungkan sumber: data internasional gratis untuk cakupan luas, data nasional untuk konteks kelembagaan, dan data lapangan untuk verifikasi. Kedua, pembangunan kapasitas teknologi tidak hanya soal alat, tetapi soal manusia yang mampu mengolahnya; itulah ruang kerja yang dibuka oleh keterampilan penginderaan jauh yang dipelajari di jalur ini."
        },
        {
            "id": "s5",
            "heading": "Drone untuk Pemetaan Skala Detail",
            "level": 4,
            "contentMd": "Drone menempati lapisan terbawah dari piramida ketinggian platform, dan keunggulannya adalah kendali penuh atas waktu serta resolusi yang sangat halus. Dengan kamera konvensional dan pola terbang yang tumpang tindih, citra drone diolah fotogrametri menjadi orthofoto dan model permukaan pada tingkat sentimeter hingga desimeter per piksel untuk kawasan hektaran.\n\nPenggunaannya paling tepat untuk kasus yang menuntut detail dan kecepatan pada kawasan kecil: pemetaan desa, dokumentasi kejadian bencana skala lokal, pemantauan progres pembangunan, dan verifikasi hasil interpretasi satelit. Drone juga praktis untuk mengisi kekosongan citra satelit pada lokasi yang terus berubah, misalnya galian dan reklamasi.\n\nKeterbatasannya menuntut perencanaan. Cakupan per penerbangan kecil sehingga kawasan luas membutuhkan banyak penerbangan dan perencanaan baterai; operasi tunduk pada ketentuan penerbangan dan izin wilayah; kualitas hasil bergantung pada kondisi angin dan pencahayaan; dan volume data hasilnya besar sehingga pengolahan membutuhkan sumber daya komputasi. Dalam struktur proyek yang sehat, drone menjadi alat verifikasi dan detail, bukan pengganti sistematis pemantauan luas yang lebih efisien dengan satelit."
        }
    ],
    "exercise": {
        "title": "Latihan: Memilih Sensor Khusus untuk Tiga Tugas",
        "prompt": "Pilih sensor yang paling tepat untuk tiga tugas berikut dan jelaskan alasannya beserta satu keterbatasan: (1) memetakan luasan banjir di pesisir saat hujan deras dan langit tertutup; (2) menaksir morfologi permukaan gambut di bawah kanopi hutan gambut yang rapat; (3) memetakan batas dan tinggi kanopi mangrove di satu kawasan konservasi seluas lima ratus hektar dengan kebutuhan detail tinggi. Untuk tugas ketiga, bandingkan pilihan LiDAR dan drone secara singkat.",
        "hints": [
            "Tugas pertama menuntut sensor yang bekerja tanpa cahaya dan tanpa langit cerah; tugas kedua menuntut sensor yang menembus kanopi.",
            "Untuk tugas ketiga, pertimbangkan apa yang diukur: tinggi dan struktur (LiDAR kuat) versus tekstur visual dan biaya (drone kuat)."
        ],
        "solution": "(1) Banjir pesisir saat hujan deras: sensor radar SAR seperti Sentinel-1; alasan: gelombang mikro menembus awan dan bekerja siang malam, air tenang memantulkan sinyal menjauh sehingga mudah dibedakan; keterbatasan: perlu penghalusan speckle, koreksi geometri, pembandingan dengan citra kondisi normal, dan kesulitan pada daerah berbukit akibat distorsi lereng. (2) Morfologi permukaan gambut di bawah kanopi rapat: LiDAR; alasan: pulsa laser yang lolos celah kanopi mencapai tanah sehingga menghasilkan model tanah yang tidak mungkin diperoleh citra pasif; keterbatasan: biaya akuisisi tinggi sehingga biasanya terbatas pada kawasan prioritas atau sampel kalibrasi. (3) Kanopi mangrove lima ratus hektar: LiDAR memberi tinggi dan struktur kanopi yang paling andal untuk penaksiran biomassa, namun mahal; drone memberi orthofoto dan model permukaan pada tingkat sentimeter dengan biaya lebih rendah dan jadwal fleksibel, tetapi DSM-nya adalah permukaan puncak sehingga tinggi sejati per titik lebih sulit diperoleh tanpa titik tanah. Rekomendasi: drone untuk batas dan tekstur permukaan pada seluruh kawasan, dan LiDAR pada sub sampel untuk kalibrasi tinggi bila anggaran memungkinkan. Pelajaran umum: pilihan sensor mengikuti besaran yang diukur, bukan kebiasaan alat yang tersedia."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press.",
        "European Space Agency. Copernicus Data Space Ecosystem untuk data Sentinel-1 radar: dataspace.copernicus.eu.",
        "Badan Meteorologi, Klimatologi, dan Geofisika. Portal data dan informasi atmosfer Indonesia: bmkg.go.id."
    ]
}

MOD = {"moduleId": "rsf-m2", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/rsf-m2.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
