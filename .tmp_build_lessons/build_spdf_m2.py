# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "spdf-m2-l1",
    "title": "Grid, Piksel, dan Parameter Raster",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan raster sebagai model medan yang menyimpan nilai pada grid beraturan.",
        "Menguraikan parameter georeferensi raster: titik asal, ukuran piksel, transform affine, dan sistem koordinat.",
        "Membedakan tipe data raster dan menjelaskan peran nilai NoData dalam analisis.",
        "Menjelaskan konsep band serta penggunaan raster multiband pada citra satelit.",
        "Membaca metadata raster untuk menilai kesesuaian data terhadap tujuan analisis."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran spdf-m1-l1 sebagai pembanding model data objek",
        "Memahami sistem koordinat geografis pada tingkat pengantar"
    ],
    "keyConcepts": [
        { "term": "Model medan (field)", "definition": "Cara memandang dunia sebagai nilai yang terukur pada setiap titik ruang, yang disajikan raster melalui grid beraturan." },
        { "term": "Piksel atau sel", "definition": "Sel grid terkecil raster yang menyimpan satu nilai dan mewakili satu luasan di permukaan bumi." },
        { "term": "Ukuran piksel (resolusi)", "definition": "Luasan dunia yang diwakili satu piksel pada arah X dan Y, yang menjadi batas presisi spatial raster." },
        { "term": "Transform affine", "definition": "Rumus penempatan grid pada koordinat bumi melalui titik asal, ukuran piksel, dan kemiringan, sehingga piksel dapat dipetakan ke lokasi nyata." },
        { "term": "Tipe data", "definition": "Jenis penyimpanan nilai piksel seperti bilangan bulat atau pecahan beserta lebarnya, yang menentukan rentang nilai dan ukuran berkas." },
        { "term": "NoData", "definition": "Penanda khusus untuk piksel tanpa data yang sah, misalnya di luar cakupan atau tertutup awan, yang harus dikelola agar tidak dihitung sebagai nol." },
        { "term": "Band", "definition": "Satu lapisan grid nilai pada raster; raster multiband menyimpan beberapa band pada grid yang sama, seperti band-bands citra satelit." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Raster sebagai Model Medan",
            "level": 1,
            "contentMd": "Raster menyimpan dunia sebagai grid beraturan. Setiap sel atau piksel menyimpan satu nilai, misalnya ketinggian dalam meter, kelas tutupan lahan dalam kode, atau pantulan cahaya dalam bilangan digital. Struktur yang sederhana itu adalah kekuatan terbesar raster: perhitungan dapat dilakukan per sel dengan cepat, dan operasi antar dua raster langsung dilakukan sel dengan sel.\n\nStruktur yang sederhana itu juga adalah keterbatasannya. Raster tidak menyimpan lokasi setiap fenomena secara eksplisit; lokasi diturunkan dari posisi sel dalam grid. Perubahan nilai dalam satu piksel tidak terwakili, dan garis batas administratif yang digambar di raster akan berbentuk tangga kecuali resolusinya sangat halus. Karena itu raster dipilih ketika fenomena benar benar menyebar di ruang, seperti elevasi, suhu, dan kerapatan, atau ketika sumber datanya memang citra.\n\nCara paling mudah menangkap perbedaan dengan vektor adalah membayangkan peta elevasi. Vektor dapat menyimpannya sebagai garis kontur, yaitu pemilihan tertentu dari permukaan; raster menyimpan seluruh permukaan sebagai nilai per sel. Bila pertanyaan analisis adalah berapa luas di atas ketinggian tertentu, raster menjawab langsung dengan menghitung sel; bila pertanyaannya adalah di mana tepatnya sisi lereng, kontur yang akurat lebih informatif."
        },
        {
            "id": "s2",
            "heading": "Georeferensi Grid: Asal, Ukuran, Transform",
            "level": 1,
            "contentMd": "Grid raster diletakkan di permukaan bumi melalui sekelompok parameter yang disebut georeferensi. Parameter pertama adalah titik asal (origin), biasanya koordinat sudut kiri atas raster. Parameter kedua adalah ukuran piksel pada arah X dan Y, misalnya 30 meter. Parameter ketiga adalah rotasi atau kemiringan, yang pada kebanyakan raster bernilai nol sehingga grid menghadap utara. Ketiganya dirangkum dalam transform affine: satu baris rumus yang mengubah indeks kolom dan baris menjadi koordinat bumi.\n\nSistem koordinat (CRS) menentukan makna angka tersebut. Raster dalam koordinat geografis menyimpan derajat lintang bujur, sedangkan raster dalam proyeksi meter menyimpan koordinat proyeksi. Kesalahan yang paling sering adalah menafsirkan ukuran piksel tanpa menanyakan CRS: piksel 0,0003 derajat bukan piksel 0,0003 meter. Karena itu parameter georeferensi selalu dibaca bersama CRS.\n\nPengguna praktis dapat menguji georeferensi dengan satu pertanyaan: saat raster diletakkan di atas vektor dalam peta, apakah fitur dikenal seperti jalan dan pesisir jatuh pada tempat yang benar. Jika tidak, georeferensi salah meski nilai pikselnya benar. Memperbaiki georeferensi berbeda dari memperbaiki nilai; yang pertama memindahkan grid, yang kedua mengubah isi sel."
        },
        {
            "id": "s3",
            "heading": "Tipe Data dan Nilai NoData",
            "level": 2,
            "contentMd": "Setiap piksel menyimpan nilai bertipe tertentu. Tipe bilangan bulat 8 bit menyimpan nilai 0 sampai 255 dan lazim untuk kelas tutupan lahan; bilangan bulat 16 bit melebar sampai puluhan ribu; bilangan pecahan 32 bit menyimpan nilai kontinu seperti elevasi meter atau pantulan fraksi. Pilihan tipe adalah keputusan teknis: tipe yang terlalu kecil memotong rentang nilai atau memaksa pembulatan, tipe yang terlalu besar memboroskan penyimpanan.\n\nNoData adalah nilai khusus yang menandai piksel tanpa data sah. Ia berbeda dari nol: nol bisa menjadi nilai nyata, misalnya nol meter beda elevasi, sedangkan NoData berarti tidak ada pengukuran, misalnya area di luar batas citra atau piksel tertutup awan yang ditandai. Mengelola NoData dengan benar menentukan kebenaran statistik: menghitung rata-rata tanpa mengeluarkan NoData akan menggelapkan hasil.\n\nKesalahan klasik yang berkaitan tipe data adalah menyimpan hasil pembagian atau rasio pada raster integer sehingga semua nilai menjadi bulat, misalnya rasio pantulan 0,4 menjadi 0. Kesalahan lain adalah membiarkan nilai nol sebagai pengganti NoData saat memotong raster, sehingga pinggir hasil tampak sebagai wilayah dengan nilai rendah padahal tidak ada data. Kebiasaan aman: periksa tipe data dan nilai NoData dari metadata sebelum analisis, dan pastikan operasi perhitungan dilakukan pada tipe pecahan bila hasilnya kontinu."
        },
        {
            "id": "s4",
            "heading": "Band dan Raster Multiband",
            "level": 3,
            "contentMd": "Band adalah satu lapisan grid nilai. Raster elevasi memiliki satu band; citra satelit multispektral memiliki banyak band yang merekam pantulan pada rentang gelombang berbeda. Pada raster multiband, semua band berbagi grid dan georeferensi yang sama sehingga nilai per sel dapat dibandingkan antar band, misalnya membandingkan pantulan merah dan pantulan inframerah dekat pada satu piksel sawah.\n\nContoh yang sering dijumpai mahasiswa Indonesia adalah citra Landsat yang band multispektralnya berukuran 30 meter dan citra Sentinel-2 yang menyediakan band pada 10, 20, dan 60 meter tergantung rentang gelombangnya. DEM Nasional (DEMNAS) terbitan Badan Informasi Geospasial menyediakan ketinggian dalam satu band dengan grid sekitar 8 meter. Product WorldCover dari ESA menyajikan kelas tutupan lahan pada grid 10 meter dalam satu band berkode.\n\nKehadiran banyak band mengubah cara berpikir analisis: dari satu nilai menjadi profil nilai per lokasi. Indeks spektral seperti NDVI memanfaatkan dua band dalam satu rumus per piksel. Saat menggabungkan raster dari sumber berbeda, keselarasan grid, ukuran piksel, dan CRS harus dipastikan terlebih dahulu, biasanya melalui resampling, karena sel yang tidak sejajar akan menghasilkan gabungan yang salah."
        },
        {
            "id": "s5",
            "heading": "Membaca Metadata dan Menilai Kesesuaian",
            "level": 4,
            "contentMd": "Metadata raster adalah etiketnya. Bagian penting yang wajib dibaca sebelum analisis meliputi ukuran piksel dan CRS; dimensi grid yaitu jumlah kolom dan baris; tipe data dan nilai NoData; asal data dan tanggal akuisisi; serta catatan pengolahan yang telah dilakukan pada data.\n\nDari parameter itu dapat disimpulkan kesesuaian. Resolusi menentukan detail: analisis tingkat desa dengan raster 500 meter tidak akan adil, sementara analisis nasional dengan raster sangat halus akan memboroskan sumber daya. Tanggal menentukan relevansi: peta tutupan lahan masa lalu tidak dapat menjawab keadaan tahun ini tanpa peringatan. Catatan pengolahan menentukan penafsiran: raster yang telah dikoreksi atmosfer berbeda maknanya dari citra mentah dengan angka digital mentah.\n\nKebiasaan yang baik adalah menuliskan ringkasan metadata dalam laporan analisis: resolusi, CRS, sumber, tanggal, dan keterbatasan. Ringkasan itu melindungi pembaca dari salah penafsiran dan melindungi penulis dari tuduhan memakai data di luar kemampuannya. Perangkat GIS menampilkan metadata raster secara otomatis pada properti lapisan, sehingga langkah ini murah; yang mahal justru kesimpulan yang salah karena metadata tidak dibaca."
        },
        {
            "id": "s6",
            "heading": "Data Raster yang Sering Dipakai di Indonesia",
            "level": 5,
            "contentMd": "Mahasiswa di Indonesia paling sering berhadapan dengan tiga keluarga raster. Keluarga pertama adalah citra satelit: Landsat dengan band multispektral 30 meter dan arsip panjang yang gratis diakses, serta Sentinel-2 dengan band hingga 10 meter. Keduanya menjadi tulang punggung analisis tutupan lahan, pertanian, dan kebencanaan.\n\nKeluarga kedua adalah model elevasi. DEM Nasional (DEMNAS) terbitan Badan Informasi Geospasial menyediakan grid sekitar 8 meter untuk seluruh wilayah dan dapat diperoleh melalui portal tanahair.indonesia.go.id. Dari DEM dapat diturunkan kelereng, aspek, dan peta lereng yang menjadi masukan analisis kerawanan. Keluarga ketiga adalah produk turunan global: kelas tutupan lahan WorldCover 10 meter dari ESA di esa-worldcover.org, serta produk cuaca satelit geostasioner yang dikelola Badan Meteorologi, Klimatologi, dan Geofisika untuk pemantauan wilayah tropis.\n\nDari tiga keluarga itu, keputusan pemilihan mengikuti pertanyaan analisis. Untuk identifikasi pola sawit atau sawah pada tingkat desa, citra 10 meter lebih tepat daripada 30 meter. Untuk analisis tren dua puluh tahun, arsip panjang Landsat lebih relevan daripada citra yang baru tersedia. Untuk analisis lereng, DEMNAS lebih tepat daripada produk global yang kasar. Kebiasaan yang sehat adalah memeriksa metadata lebih dahulu, kemudian baru mengunduh."
        }
    ],
    "exercise": {
        "title": "Latihan: Membaca Metadata dan Menilai Kesesuaian",
        "prompt": "Anda membuka properti sebuah raster dan menemukan ringkasan berikut: grid 4000 kolom kali 3000 baris; ukuran piksel 30 meter; sistem koordinat proyeksi UTM; tipe data bilangan bulat 8 bit; nilai NoData 255; asal data citra satelit multispektral hasil koreksi atmosfer; tanggal akuisisi bulan Oktober. Jawab: (1) berapa cakupan raster dalam kilometer pada kedua arah; (2) mengapa tipe 8 bit cocok atau tidak cocok untuk nilai pantulan fraksi 0 sampai 1; (3) mengapa nilai 255 bisa ambigu sebagai NoData pada tipe ini; (4) apakah raster ini cocok untuk menghitung luas sawah tingkat desa dan untuk analisis tren sepuluh tahun; (5) satu risiko penafsiran bila tanggal akuisisi diabaikan.",
        "hints": [
            "Cakupan dihitung dari dimensi grid dikali ukuran piksel; konversi meter ke kilometer dengan membagi seribu.",
            "Pertimbangkan apakah nilai kontinu bisa disimpan pada bilangan bulat, dan pikirkan makna tanggal akuisisi bagi fenomena musiman seperti sawah."
        ],
        "solution": "(1) Cakupan X adalah 4000 kali 30 meter yaitu 120.000 meter atau 120 km; cakupan Y adalah 3000 kali 30 meter yaitu 90 km. (2) Tipe 8 bit menyimpan bilangan bulat 0 sampai 255 sehingga tidak sanggup menyimpan nilai pantulan fraksi kontinu seperti 0,43 tanpa pembulatan yang merusak analisis; untuk fraksi lebih tepat tipe pecahan 32 bit, sedangkan 8 bit cocok untuk kode kelas. (3) Pada tipe 8 bit nilai 255 adalah nilai sah tertinggi; bila digunakan sekaligus sebagai NoData, piksel yang benar benar bernilai 255 tak bisa dibedakan dari piksel tanpa data, sehingga penandanya ambigu dan statistik bisa salah. (4) Untuk luas sawah tingkat desa, 30 meter cukup kasar untuk fitur sawah kecil dan hasilnya perlu diperlakukan hati hati; untuk analisis tren sepuluh tahun satu citra tunggal tidak cukup karena tren membutuhkan rangkaian citra lintas tahun dengan musim yang konsisten. (5) Risiko penafsiran: sawah pada Oktober bisa berada pada kondisi pascapanen atau tergenang sesuai musim; mengabaikan tanggal membuat luas yang dihitung menjadi luas kondisi sesaat, bukan luas areal, dan dapat salah ditafsirkan sebagai perubahan lahan."
    },
    "references": [
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "European Space Agency. ESA WorldCover: esa-worldcover.org.",
        "Rasterio Developers. Dokumentasi Rasterio tentang dataset dan profil raster: rasterio.readthedocs.io."
    ]
}

L2 = {
    "id": "spdf-m2-l2",
    "title": "Format, Kompresi, dan Penyimpanan Raster",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan anatomi GeoTIFF dan alasan kepopulerannya.",
        "Membedakan kompresi tanpa kehilangan (lossless) dan kompresi dengan kehilangan (lossy) beserta dampaknya pada analisis.",
        "Menjelaskan overviews (piramida) dan internal tiling serta dampaknya pada kecepatan tampilan.",
        "Menguraikan prinsip Cloud Optimized GeoTIFF (COG) dan alasan efisiensinya saat akses daring.",
        "Memilih strategi penyimpanan untuk mosaic dan rangkaian waktu raster."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran spdf-m2-l1 tentang parameter raster dan tipe data",
        "Memahami konsep ukuran berkas dan penyimpanan data secara umum"
    ],
    "keyConcepts": [
        { "term": "GeoTIFF", "definition": "Format raster berbasis TIFF yang menyimpan georeferensi dan metadata di dalam berkas, menjadi format pertukaran raster yang paling umum." },
        { "term": "Kompresi lossless", "definition": "Kompresi yang mengembalikan nilai piksel persis sama saat dibuka, cocok untuk data analisis." },
        { "term": "Kompresi lossy", "definition": "Kompresi yang mengorbankan sebagian detail untuk mengecilkan ukuran, layak untuk tampilan namun berbahaya untuk pengukuran." },
        { "term": "Overviews (piramida)", "definition": "Salinan raster beresolusi lebih kasar yang dibuat bertingkat agar tampilan pada zoom rendah tetap cepat." },
        { "term": "Internal tiling", "definition": "Pembagian raster menjadi blok kecil di dalam berkas agar pembacaan hanya mengambil blok yang dibutuhkan." },
        { "term": "Cloud Optimized GeoTIFF (COG)", "definition": "GeoTIFF yang disusun berlapis indeks dan blok sehingga peramban dan perangkat lunak dapat membaca bagian kecil lewat jaringan tanpa mengunduh seluruh berkas." },
        { "term": "Mosaic dan VRT", "definition": "Penyambungan banyak raster menjadi satu cakupan; virtual raster (VRT) menyambung tanpa menyalin data." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Anatomi GeoTIFF",
            "level": 1,
            "contentMd": "GeoTIFF memperpanjang format TIFF dengan menyimpan georeferensi di dalam berkas: sistem koordinat, titik asal, dan ukuran piksel tertulis sebagai penanda (tag) di kepala berkas. Dengan demikian satu berkas cukup berjalan sendiri tanpa berkas definisi terpisah, dan hampir semua perangkat GIS membacanya.\n\nDi dalam berkas, nilai piksel tersimpan sebagai satu atau lebih band, dan berkas dapat menyimpan profil tambahan seperti tanggal akuisisi dalam metadata. Fleksibilitas itu membuat GeoTIFF menjadi format kerja paling umum: hasil pengolahan citra, DEM, dan peta klasifikasi biasanya diekspor ke GeoTIFF.\n\nKeterbatasan GeoTIFF muncul ketika berkas membesar. Raster cakupan provinsi beresolusi halus mudah mencapai ukuran gigabita, dan pembacaan berkas besar melalui jaringan menjadi lambat bila perangkat harus mengunduh seluruhnya hanya untuk melihat sekeping. Masalah itulah yang dijawab oleh internal tiling, overviews, dan format COG yang dibahas pada bagian berikut."
        },
        {
            "id": "s2",
            "heading": "Kompresi: Lossless versus Lossy",
            "level": 1,
            "contentMd": "Kompresi mengecilkan ukuran berkas dengan menyusun ulang informasi. Kompresi tanpa kehilangan (lossless) menyimpan data sedemikian rupa sehingga saat dibuka nilai piksel kembali persis sama. Metode umum pada GeoTIFF antara lain LZW, Deflate, dan ZSTD. Kompresi jenis ini aman untuk semua data analisis: rata-rata, luas kelas, dan klasifikasi tetap benar.\n\nKompresi dengan kehilangan (lossy) menghilangkan informasi yang dianggap tak terlihat mata untuk mencapai ukuran jauh lebih kecil. Metode seperti JPEG layak untuk gambar peta yang hanya dilihat, tetapi berbahaya untuk data pengukuran: nilai piksel berubah, tepi kelas bergerak, dan perhitungan luas meleset. Untuk pekerjaan geospasial, aturan yang aman: gunakan lossy hanya pada produk visual akhir yang disadari bukan sumber pengukuran.\n\nEfektivitas kompresi bergantung pada isi data. Raster kelas dengan wilayah luas bernilai sama mengompresi sangat baik; raster kontinu penuh variasi seperti citra terkoreksi atmosfer mengompresi lebih sedikit. Praktik yang disarankan: pilih kompresi lossless pada tahap penyimpanan data kerja, dokumentasikan metode kompresi yang dipakai, dan uji ukuran berkas sebelum memutuskan, karena keputusan kompresi yang tepat bisa menghemat ratusan megabita per berkas."
        },
        {
            "id": "s3",
            "heading": "Overviews dan Internal Tiling",
            "level": 2,
            "contentMd": "Saat peta digital menampilkan raster pada zoom rendah, perangkat tidak benar benar membutuhkan semua piksel asli; ia membutuhkan kesan bentuk. Overviews atau piramida menjawab kebutuhan itu: salinan raster dibuat bertingkat pada resolusi 2 kali, 4 kali, 8 kali lebih kasar, dan disimpan bersama berkas asli. Saat zoom rendah perangkat membaca tingkat kasar; saat zoom tinggi ia membaca asli. Tampilan menjadi cepat dan beban disk turun.\n\nInternal tiling membagi raster menjadi blok kecil, misalnya blok 256 kali 256 piksel, yang tersimpan sebagai unit pembacaan. Perangkat yang hanya menampilkan sekeping wilayah kini hanya membaca blok yang terlibat, bukan seluruh baris berkas. Tiling juga menjadi tempat kompresi bekerja per blok sehingga pembacaan blok satu pun tidak memerlurai blok lain.\n\nKedua mekanisme tidak mengubah nilai piksel; keduanya hanya mengatur cara penyimpanan dan pembacaan. Karena itu menambah overviews dan tiling adalah perbaikan mutlak bagi raster yang akan dilihat atau diakses jaringan. Perangkat GIS menyediakan alat pembuatnya, dan dokumentasi QGIS maupun pustaka pemrograman memberikan panduan pengaturan tingkat overview yang proporsional terhadap dimensi grid."
        },
        {
            "id": "s4",
            "heading": "COG dan Akses Berbasis Cloud",
            "level": 3,
            "contentMd": "Cloud Optimized GeoTIFF (COG) adalah GeoTIFF yang disusun untuk diakses sebagian melalui jaringan. Berkasnya menyimpan indeks di awal sehingga pembaca dapat menanyakan blok mana yang memuat wilayah tertentu, lalu mengambil hanya rentang byte yang diperlukan. Hasilnya, perangkat yang membuka COG daring dapat menampilkan sekilas wilayah tanpa mengunduh gigabita.\n\nArsitektur ini mengubah alur kerja. Alih alih mengunduh citra penuh ke komputer lalu mengolah, pengguna dapat membaca band tertentu pada wilayah tertentu, melakukan penghitungan lokal, dan hanya menyimpan hasil. Rangkaian citra besar seperti arsip Sentinel yang disediakan lewat layanan Copernicus dapat dipakai langsung untuk analisis terpilih. Keuntungan terbesar dirasakan pada rangkaian waktu dan wilayah luas, di mana alur unduh penuh menjadi tidak terjangkau.\n\nCOG bukan pengganti semua kebutuhan. Analisis yang menyentuh seluruh raster berulang kali tetap lebih cepat pada salinan lokal. Karena itu pola yang sehat: data penyimpanan publik disusun sebagai COG untuk akses daring dan subset, sementara data kerja intensif disalin lokal dalam format yang kompresinya sudah dioptimalkan. Menulis COG kini didukung banyak perangkat, dan dokumentasi pustaka seperti Rasterio memuat contoh konfigurasinya."
        },
        {
            "id": "s5",
            "heading": "Mosaic, VRT, dan Rangkaian Waktu",
            "level": 4,
            "contentMd": "Analisis wilayah sering melampaui satu berkas: citra musiman berurutan, DEM yang dipecah per lembar, atau hasil klasifikasi per provinsi. Mosaic menyambung raster raster tersebut menjadi satu cakupan dengan georeferensi yang selaras. Syarat mosaik yang benar adalah CRS dan ukuran piksel yang seragam serta aturan menimpa yang jelas pada area tumpang tindih.\n\nVirtual raster (VRT) menawarkan penyambungan tanpa penyalinan: satu berkas kecil menyimpan daftar berkas penyusun dan aturannya, sehingga perangkat membaca mosaic seolah satu berkas padahal data tetap terpisah. VRT ideal untuk penyusunan sementara dan pemeriksaan; bila hasil perlu dibagikan atau diakses cepat, mosaic fisik dalam COG lebih tepat.\n\nRangkaian waktu menambah dimensi: banyak raster serupa pada tanggal berurutan. Penyimpanan yang rapi memakai pola penamaan yang konsisten berisi tanggal, CRS yang sama, grid yang sama, dan metadata per berkas. Dengan disiplin itu, penghitungan tren per piksel atau tabulasi per wilayah dapat diotomasi. Tanpa disiplin, setiap berkas membawa kejutan kecil berupa ukuran piksel berbeda atau NoData berbeda yang membuat skrip gagal di tengah jalan."
        },
        {
            "id": "s6",
            "heading": "Strategi Penyimpanan dalam Praktik Indonesia",
            "level": 5,
            "contentMd": "Praktik penyimpanan raster dapat dipelajari dari arsip nasional dan produk global yang dipakai mahasiswa Indonesia. Arsip citra Landsat dan Sentinel yang dapat diperoleh melalui layanan resmi seperti EarthExplorer dan Copernicus disimpan penyedia dalam bentuk yang mendukung akses bertahap, sehingga pengguna dapat mengunduh satu scene atau membaca subset. DEM Nasional (DEMNAS) dari portal tanahair.indonesia.go.id tersedia per cakupan wilayah, dan pengguna yang menganalisis provinsi biasanya menggabungkan beberapa berkas menjadi mosaic lokal.\n\nUntuk proyek mahasiswa dan instansi kecil, strategi yang terbukti layak cukup sederhana. Simpan data sumber asli apa adanya sebagai arsip yang tidak diubah. Siapkan data kerja dalam GeoTIFF terkompresi lossless dengan overviews. Susun mosaic wilayah kerja melalui VRT dahulu, lalu ekspor ke COG bila hasil akan dibagikan. Catat setiap transformasi pada berkas catatan atau metadata sehingga asal data tetap tertelusur.\n\nDua kesalahan yang mahal harganya patut dihindari. Pertama, mengubah data sumber asli demi hemat ruang, misalnya mengompresi lossy atau memotong langsung, karena data itu sulit diunduh ulang dan menjadi sumber kebenaran. Kedua, menyimpan rangkaian waktu tanpa penamaan dan grid yang seragam, sehingga automasi yang direncanakan gagal. Diskiplin kecil pada penyimpanan menentukan kelancaran seluruh analisis berikutnya."
        }
    ],
    "exercise": {
        "title": "Latihan: Merancang Strategi Penyimpanan Raster",
        "prompt": "Anda diminta menyiapkan penyimpanan raster untuk proyek pemantauan NDVI sawah di satu provinsi selama tiga tahun menggunakan citra 10 meter. Wilayah kerja membutuhkan sekitar 60 berkas citra sumber per tahun, dan hasilnya akan dibagikan ke tim lapangan yang mengakses melalui internet. Susun rencana penyimpanan yang menjawab: (1) format dan kompresi untuk data sumber dan data kerja; (2) perlunya overviews dan tiling; (3) cara menyusun mosaic wilayah kerja; (4) bentuk penyediaan hasil untuk tim lapangan; (5) dua aturan disiplin yang menjaga rangkaian waktu tetap dapat diotomasi.",
        "hints": [
            "Pisahkan tiga kelompok penyimpanan: arsip sumber yang tidak diubah, data kerja yang dioptimalkan, dan produk yang dibagikan.",
            "Tim lapangan mengakses lewat internet, sehingga pertimbangkan format yang memungkinkan membaca sebagian berkas tanpa mengunduh seluruhnya."
        ],
        "solution": "Rencana yang layak: (1) data sumber disimpan apa adanya sebagai arsip read only tanpa kompresi ulang; data kerja disimpan GeoTIFF dengan kompresi lossless seperti Deflate dan tipe data pecahan sesuai kebutuhan NDVI; (2) overviews dan internal tiling dibuat pada seluruh raster kerja agar tampilan cepat dan pembacaan blok efisien; tingkat overview diturunkan dari dimensi grid; (3) mosaic wilayah kerja disusun lewat virtual raster (VRT) yang menggabungkan berkas per tanggal dengan aturan menimpa yang jelas, kemudian diekspor menjadi mosaic fisik bila diperlukan analisis terintegrasi; (4) hasil untuk tim lapangan disediakan sebagai Cloud Optimized GeoTIFF yang memungkinkan pembacaan sebagian melalui internet, disertai ringkasan metadata resolusi, CRS, tanggal, dan keterbatasan; (5) aturan disiplin: penamaan berkas seragam yang memuat tanggal dan wilayah dengan grid, CRS, ukuran piksel, dan nilai NoData yang identik antar berkas, serta pencatatan setiap transformasi pada metadata atau catatan proyek. Risiko yang dihindari: mengompresi lossy pada data pengukuran yang mengubah nilai NDVI; menyimpan rangkaian tanpa keseragaman yang membuat skrip tren gagal; membagikan berkas raksasa yang tak dapat dibuka tim lapangan."
    },
    "references": [
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Rasterio Developers. Dokumentasi Rasterio tentang format dan penulisan raster: rasterio.readthedocs.io.",
        "QGIS Association. Dokumentasi QGIS tentang pengelolaan raster dan overviews: docs.qgis.org.",
        "U.S. Geological Survey. EarthExplorer untuk arsip Landsat: earthexplorer.usgs.gov.",
        "European Space Agency. Copernicus Data Space Ecosystem untuk akses data Sentinel: dataspace.copernicus.eu."
    ]
}

MOD = {"moduleId": "spdf-m2", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/spdf-m2.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
