# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "carto-m2-l1",
    "title": "Tipografi Peta dan Hierarki Huruf",
    "minutes": 20,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan fungsi teks pada peta sebagai tanda kartografis, bukan sekadar keterangan.",
        "Mendeskripsikan karakteristik typeface serif dan sans-serif beserta konteks penggunaannya pada peta.",
        "Menerapkan atribut tipografi (ketebalan, ukuran, gaya, perengkangan) untuk membangun hierarki label.",
        "Menautkan kategori fitur dengan konvensi tipografi yang lazim, misalnya hidrografi miring.",
        "Menilai keterbacaan huruf pada ukuran, kontras, dan media tertentu serta mengenali kesalahan tipografi umum."
    ],
    "prerequisites": [
        "Menyelesaikan modul carto-m1 tentang sistem simbologi kartografis",
        "Memahami hierarki visual pada peta"
    ],
    "keyConcepts": [
        { "term": "Tipografi peta", "definition": "Kajian pemilihan dan pengaturan huruf pada peta agar teks mendukung keterbacaan dan hierarki informasi." },
        { "term": "Typeface", "definition": "Keluarga desain huruf yang seragam gayanya, misalnya jenis serif, sans-serif, atau dekoratif." },
        { "term": "Ketebalan (weight)", "definition": "Tingkat tebal tipisnya goresan huruf, dari light hingga bold, yang dipakai untuk memberi penekanan." },
        { "term": "Perengkangan (letter-spacing)", "definition": "Jarak antar huruf dalam sebuah label yang dapat dibesarkan untuk menyusuri luasan atau memperjelas nama panjang." },
        { "term": "Hierarki tipografi", "definition": "Peringkat pentingnya kategori label yang dinyatakan melalui perbedaan ukuran, gaya, ketebalan, dan warna huruf." },
        { "term": "Keterbacaan huruf", "definition": "Mudahnya huruf dikenali dan dibaca, dipengaruhi ukuran minimum, kontras terhadap latar, dan kerapian penempatan." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Fungsi Teks pada Peta",
            "level": 1,
            "contentMd": "Teks adalah simbol juga. Nama laut di peta sama halnya dengan lingkaran biru: keduanya tanda yang memuat makna. Perbedaannya, teks membawa muatan semantik yang jauh lebih kaya sehingga sering dianggap sekadar keterangan yang ditambahkan belakangan. Pandangan itu keliru, karena keputusan tipografi ikut menentukan apakah pembaca memahami peta atau tersesat.\n\nTeks pada peta menjalankan tiga fungsi utama. Fungsi identifikasi memberi nama pada fitur, misalnya nama desa dan nama sungai. Fungsi klasifikasi menyatakan jenis atau kelas fitur, misalnya tulisan Jalan Provinsi pada jaringan jalan. Fungsi penjelasan menambahkan informasi proses atau keadaan, misalnya keterangan musim tanam pada peta agroekosistem.\n\nKarena menjalankan fungsi simbolis, teks peta tunduk pada kaidah yang sama dengan simbol lain: harus terbaca, tidak ambigu, dan mendukung hierarki. Nama laut yang dihiasi huruf dekoratif pada peta topografi sederhana akan mengalihkan perhatian dari data tematik; nama desa yang ditulis kecil dan pucat akan membuat pengguna salah membaca batas. Tipografi yang baik bekerja secara diam: pembaca memperoleh informasi tanpa menyadari ada perancangan yang berlangsung."
        },
        {
            "id": "s2",
            "heading": "Anatomi dan Jenis Typeface",
            "level": 1,
            "contentMd": "Typeface dibedakan dahulu oleh keberadaan serip, yaitu ujung kecil pada goresan huruf. Huruf serif memiliki ujung tersebut, dan secara tradisional dipakai untuk nama fitur alam serta judul karena kesannya tenang dan berwibawa. Huruf sans-serif tidak memiliki serip, tampak lebih bersih dan modern, dan lazim untuk label infrastruktur buatan seperti jalan, gedung, dan batas administrasi.\n\nTypeface dekoratif dan tulisan tangan (script) sesekali muncul pada peta wisata atau peta informal. Pada peta teknis dan kebijakan, penggunaannya harus sangat dibatasi karena keterbacaannya rendah pada ukuran kecil. Prinsip umum yang diajarkan kartografi: satu peta sebaiknya memakai satu hingga dua keluarga typeface, dengan variasi yang dihasilkan dari ketebalan, ukuran, dan gaya, bukan dari banyaknya jenis huruf.\n\nUntuk keperluan peta Indonesia, kepraktisan menjadi pertimbangan. Huruf yang dipakai harus menaungi aksara Latin dengan diakritik yang mungkin muncul pada nama lokal, serta menampilkan angka dengan jelas untuk label numerik. Typeface yang bebas lisensi dan luas dukungan perangkat biasanya lebih aman untuk proyek yang beroperasi di banyak instansi. Dokumentasi perangkat lunak seperti QGIS maupun MapLibre memberi panduan memuat typeface kustom ketika peta diproduksi lintas platform."
        },
        {
            "id": "s3",
            "heading": "Atribut Tipografi yang Dikelola",
            "level": 2,
            "contentMd": "Perancang peta mengelola huruf melalui sejumlah atribut. Ukuran (size) menentukan dominasi label dan biasanya diukur dalam titik (point) untuk peta cetak atau piksel untuk peta web. Ketebalan (weight) memberi penekanan tanpa mengubah ukuran. Gaya (style) mencakup tegak, miring (italic), dan kapital; gaya miring menjadi penanda khusus hidrografi di banyak konvensi. Perengkangan (letter-spacing atau tracking) memperlebar jarak antar huruf, sangat berguna untuk label fitur luasan seperti nama provinsi dan nama laut. Kapitalisasi, yaitu huruf besar seluruhnya atau huruf besar awal kata, ikut membedakan kategori.\n\nAtribut-atribut itu dipadukan menjadi identitas kategori. Contoh susunan yang lazim: nama laut memakai serif miring dengan perengkangan lebar dan warna biru; nama provinsi memakai sans-serif tebal dengan kapital dan perengkangan lebar; nama desa memakai sans-serif tegak ukuran kecil. Tiga kategori berbeda hanya dari atribut, padahal typeface dasarnya sama.\n\nKebiasaan yang disarankan adalah menyusun tabel gaya tipografi sejak awal proyek: kolom kategori fitur, typeface, ukuran, ketebalan, gaya, warna, dan perengkangan. Tabel itu menjadi rujukan seluruh lembar peta dan berkas gaya, sehingga peta yang dikerjakan ber orang tetap seragam. Tanpa tabel, setiap penganalisis cenderung memilih selera sendiri dan peta akhir menjadi tak berhierarki."
        },
        {
            "id": "s4",
            "heading": "Hierarki Tipografi per Kategori Fitur",
            "level": 3,
            "contentMd": "Hierarki tipografi mengikuti hierarki informasi peta. Label harus dibaca dalam urutan yang sama dengan kepentingan informasinya: judul peta paling dominan, kemudian nama wilayah besar, kategori fitur utama, nama fitur rinci, dan terakhir keterangan teknis.\n\nKonvensi yang berkembang di kartografi memberi pola awal yang bermanfaat. Hidrografi ditulis miring dengan warna biru, dari samudra dengan perengkangan lebar hingga sungai kecil yang mengikuti alur garis. Relief dan fitur fisiografi seperti pegunungan sering ditulis serif dengan perengkangan lebar dan warna bumi yang lembut. Infrastruktur buatan ditulis sans-serif tegak, semakin rinci semakin kecil. Batas administrasi diberi label sesuai tingkatnya, provinsi lebih dominan daripada kabupaten, dan kabupaten lebih dominan daripada kecamatan.\n\nPeta tematik menambah lapisan keputusan. Label tematik yang menyatakan nilai, misalnya angka kasus per kecamatan, harus mudah dikaitkan dengan simbol tanpa berlomba dengan label referensi. Salah satu tekniknya adalah menempatkan angka tematik dalam kotak kecil atau menonjolkan warna sementara label referensi dibiarkan netral. Peta statistik BPS pada publikasi resmi memberikan contoh bagaimana label kategori dan angka disusun berdampingan tanpa mengganggu pola warna choropleth. Ketika hierarki berantakan, peta terlihat penuh tetapi tidak informatif; ketika hierarki benar, peta yang padat sekalipun tetap enak dibaca."
        },
        {
            "id": "s5",
            "heading": "Keterbacaan Huruf dan Kesalahan Umum",
            "level": 4,
            "contentMd": "Keterbacaan huruf ditentukan oleh ukuran minimum, kontras, dan kualitas penempatan. Untuk peta cetak biasa, huruf di bawah sekitar enam titik mulai sulit dibaca pembaca umum; peta yang dibaca dalam kondisi lapangan atau oleh lansia perlu ukuran lebih besar. Pada peta web, ukuran label berinteraksi dengan zoom, sehingga perancang perlu mengatur ukuran yang menyesuaikan tingkat zoom agar label tidak melebar tak terkendali.\n\nKesalahan tipografi yang sering dijumpai antara lain. Pertama, terlalu banyak jenis huruf dalam satu lembar sehingga hierarki kabur. Kedua, warna huruf mendekati warna latar, misalnya teks abu terang di atas peta dasar terang. Ketiga, label panjang tanpa perengkangan yang tepat sehingga terpotong atau menutupi fitur. Keempat, penggunaan kapital seluruhnya untuk label panjang, yang memperlambat pembacaan. Kelima, huruf dekoratif pada peta teknis yang keterbacaannya rendah.\n\nUji keterbacaan sebaiknya dilakukan pada media tujuan akhir: peta yang tampak jelas di monitor besar bisa gagal saat dicetak ukuran A4 atau dilihat di ponsel. Minta pembaca uji menemukan tiga nama fitur tertentu dalam waktu terbatas; kegagalan mereka adalah data yang jujur tentang hierarki. Perbaikan tipografi hampir selalu berbiaya rendah namun menaikkan mutu peta secara besar, sehingga layak diperbaiki sebelum mutu data atau simbologi yang lebih mahal disentuh."
        },
        {
            "id": "s6",
            "heading": "Tipografi dalam Praktik Indonesia",
            "level": 5,
            "contentMd": "Peta di Indonesia menghadapi kekayaan nama tempat yang menuntut kepekaan. Nama wilayah diambil dari banyak bahasa daerah, dari Aceh hingga Papua, dengan ejaan yang ditetapkan lewat keputusan resmi penamaan geografis. Tipografi peta nasional harus sanggup menampilkan ejaan itu dengan setia; mengubah ejaan demi kemudahan desain bukan pilihan yang sah. Peta Rupabumi Indonesia (RBI) terbitan Badan Informasi Geospasial menjadi rujukan ejaan dan hierarki nama untuk banyak instansi, dan dapat ditelusuri melalui portal tanahair.indonesia.go.id.\n\nTantangan khas kepulauan adalah jumlah fitur area yang kecil namun bernama. Ratusan pulau kecil memerlukan strategi: label diperbesar sedikit di atas ukuran yang lazim untuk pulau sangat kecil, disertai penunjuk bila perlu, atau dipilihkan subset yang tampil pada skala nasional dan sisanya muncul pada skala lebih besar. Peta atlas nasional dan atlas kabupaten yang diterbitkan pemerintah daerah memberikan contoh bagaimana nama pulau, teluk, dan selat disusun agar tidak bertabrakan.\n\nPeta publikasi statistik BPS menambahkan contoh integrasi teks dan data: nama wilayah dicetak netral, sedangkan keterangan tematik diberi penekanan. Pola semacam ini layak diadopsi ketika mahasiswa menyusun peta karya sendiri, misalnya atlas desa atau peta kerawanan tingkat kecamatan. Tipografi yang disiplin membuat peta Indonesia yang padat nama tetap tenang dibaca."
        }
    ],
    "exercise": {
        "title": "Latihan: Menyusun Tabel Gaya Tipografi Peta Desa",
        "prompt": "Anda merancang peta kerawanan bencana tingkat desa untuk dicetak ukuran A3 dan dibagikan kepada warga. Fitur yang perlu diberi label: (1) judul peta, (2) nama desa dan desa tetangga, (3) nama sungai, (4) zona kerawanan merah dan oranye, (5) nama jalur evakuasi, (6) keterangan sumber data dan tahun. Susun tabel gaya tipografi untuk keenam kategori tersebut: typeface, ukuran relatif, ketebalan, gaya (tegak, miring, kapital), warna, dan perengkangan. Berikan alasan singkat per baris tabel.",
        "hints": [
            "Mulai dari hierarki: apa yang harus dibaca pertama oleh warga saat peta dipakai darurat, dan apa yang boleh muncul lebih redup.",
            "Ingat konvensi hidrografi miring biru, dan ingat bahwa label zona kerawanan harus menonjol tanpa mengalahkan simbol warna zona."
        ],
        "solution": "Tabel gaya yang layak: (1) judul peta memakai sans-serif atau serif tebal, ukuran paling besar, tegak atau kapital, warna hitam, tanpa perengkangan; alasan: titik masuk pertama pembaca. (2) nama desa memakai sans-serif tegak ukuran sedang, ketebalan regular, warna hitam gelap; alasan: konteks administratif yang mudah dibaca. (3) nama sungai memakai serif miring biru, ukuran kecil, mengikuti alur sungai, perengkangan sedikit; alasan: konvensi hidrografi agar pembaca segera mengenali air. (4) label zona kerawanan memakai sans-serif tebal ukuran sedang, kapital, warna sama gelap dengan zona atau putih di atas zona gelap; alasan: menonjol bersama simbol zona tanpa berlomba dengan warna zona. (5) nama jalur evakuasi memakai sans-serif tebal ukuran sedang, tegak, warna hijau tua yang kontras; alasan: informasi aksi darurat yang harus cepat ditemukan. (6) keterangan sumber data memakai sans-serif regular ukuran terkecil, warna abu; alasan: penting secara etis tetapi tidak berkompetisi dengan isi peta. Alasan umum: satu keluarga typeface dengan variasi atribut menjaga kesatuan peta, dan hierarki disusun dari kebutuhan penggunaan darurat oleh warga, bukan dari selera perancang."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id.",
        "Badan Pusat Statistik. Publikasi statistik daerah dengan peta tematik: bps.go.id."
    ]
}

L2 = {
    "id": "carto-m2-l2",
    "title": "Aturan Penempatan Label pada Peta",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan tiga prinsip dasar penempatan label: kedekatan, kejelasan, dan kelestarian fitur.",
        "Menerapkan aturan penempatan label untuk fitur titik, garis, dan area.",
        "Mengelola konflik antar label menggunakan pemeringkatan, pengaturan jarak, dan garis penunjuk.",
        "Memakai pengaturan pelabelan otomatis pada perangkat lunak GIS dan peta web secara bijak.",
        "Menyusun daftar periksa pemeriksaan pelabelan untuk produk peta."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran carto-m2-l1 tentang tipografi dan hierarki huruf",
        "Terbiasa membuka peta digital atau peta cetak dan mengamati letak nama tempat"
    ],
    "keyConcepts": [
        { "term": "Penempatan label (label placement)", "definition": "Proses menentukan posisi teks label agar melekat pada fiturnya, tidak ambigu, dan tidak menghalangi elemen penting peta." },
        { "term": "Posisi preferensi", "definition": "Urutan posisi yang dianggap paling nyaman dibaca untuk label titik, dengan posisi kanan atas simbol sebagai pilihan pertama." },
        { "term": "Label mengikuti garis", "definition": "Teknik menempatkan label di sepanjang alur fitur garis seperti sungai dan jalan agar hubungan label dan fitur jelas." },
        { "term": "Konflik label", "definition": "Keadaan ketika dua label atau lebih saling menutupi atau menutupi simbol penting sehingga perlu dipecahkan." },
        { "term": "Pemeringkatan (rank)", "definition": "Penetapan prioritas label menurut kepentingan fitur yang menjadi dasar algoritma dan keputusan manual ketika ruang terbatas." },
        { "term": "Garis penunjuk (leader line)", "definition": "Garis tipis yang menghubungkan label dengan fiturnya ketika label harus ditempatkan agak jauh dari fitur." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Prinsip Dasar Penempatan Label",
            "level": 1,
            "contentMd": "Tiga prinsip menjadi fondasi penempatan label. Prinsip kedekatan: label harus berdekatan dengan fitur yang dinamainya sehingga tidak ada keraguan tentang fitur mana yang dimaksud. Prinsip kejelasan: label harus mudah dibaca, tidak terpotong, tidak terbalik, dan tidak menimpa elemen yang justru penting. Prinsip kelestarian fitur: label tidak boleh mengaburkan simbol, garis, atau area yang membawa informasi.\n\nKetiga prinsip itu saling menarik dalam tarikan. Label yang sangat dekat dengan fitur kadang harus menimpa elemen lain; label yang menjauh demi menghindari tabrakan bisa kehilangan kejelasan rujukan. Kartografi menyelesaikan tarikan itu lewat aturan preferensi yang teruji, dan ketika aturan tidak cukup, lewat keputusan manual yang mendokumentasikan alasannya.\n\nKesalahan penempatan label termasuk kesalahan yang paling cepat menurunkan kepercayaan pembaca. Nama desa yang terletak di antara dua poligon membuat pembaca menugaskan nama itu pada poligon yang salah, dan kesalahan baca sekecil apa pun pada peta kerawanan dapat berubah menjadi kesalahan tindakan. Karena itu pemeriksaan label wajib dilakukan pada media akhir, bukan hanya pada layar kerja."
        },
        {
            "id": "s2",
            "heading": "Aturan Label untuk Fitur Titik",
            "level": 1,
            "contentMd": "Untuk fitur titik, kartografi mengenal delapan posisi di sekitar simbol: empat diagonal dan empat sisi. Posisi preferensi pertama adalah kanan atas simbol, diikuti posisi kanan tengah dan kanan bawah, kemudian sisi kiri, dan terakhir atas atau bawah simbol. Alasannya ergonomi: mata membaca dari kiri ke kanan, sehingga teks yang dimulai di kanan simbol terasa melekat pada simbol tersebut tanpa menyentuhnya.\n\nAturan pendamping yang sama pentingnya. Label tidak boleh menyentuh simbol sehingga terasa menempel pada fitur lain. Label tidak boleh menimpa fitur titik lain. Label harus berada sepenuhnya di dalam jendela peta; bila tidak mungkin, label dipindahkan dengan garis penunjuk. Untuk deretan titik yang rapat, misalnya kelompok sumur, label bisa diatur berselang posisi atau sebagian label ditampilkan pada skala yang lebih besar.\n\nPada praktiknya, perancang mengatur posisi preferensi dan jarak minimum antar label pada perangkat lunak, lalu meninjau hasilnya manual. Algoritma penempatan akan menaungi sebagian besar kasus, tetapi titik-titik kritis, misalnya pusat pemerintahan desa pada peta tata ruang, layak dipastikan manual karena salah satu karakteristik algoritma adalah mengorbankan kasus yang jarang demi mayoritas."
        },
        {
            "id": "s3",
            "heading": "Aturan Label untuk Fitur Garis dan Area",
            "level": 2,
            "contentMd": "Label fitur garis mengikuti alur garis. Nama sungai ditulis miring di atas atau di dalam garis alurnya, sepanjang bagian yang cukup panjang agar bisa dibaca tanpa terpotong. Nama jalan ditulis tegak mengikuti arah jalan, dan pada jalan berkelok cukup sekali di segmen yang paling lega. Aturan penting: teks tidak boleh terbalik, artinya sudut kemiringannya tidak melewati posisi yang membuat pembaca harus memutar kepala lebih dari separuh putaran.\n\nLabel fitur area menempati bagian dalam luasan bila ukurannya cukup. Untuk luasan memanjang seperti teluk, teks diperlebar perengkangannya mengikuti bentuk. Untuk luasan kecil seperti pulau kecil, label dapat diletakkan di luar dengan garis penunjuk, atau hurufnya diperkecil di bawah ukuran lazim karena kepentingan nama itu tinggi.\n\nKasus luasan yang terbelah atau sangat tidak beraturan menuntut keputusan tambahan: label dapat diulang pada bagian yang paling terlihat, atau ditempatkan pada titik terbesar luasan. Peta kepulauan Indonesia memperlihatkan seluruh ragam kasus ini sekaligus, dari nama provinsi lintas banyak pulau yang ditulis dengan perengkangan lebar hingga nama pulau kecil yang memerlukan penunjuk, dan karenanya menjadi laboratorium belajar pelabelan yang kaya."
        },
        {
            "id": "s4",
            "heading": "Konflik, Prioritas, dan Garis Penunjuk",
            "level": 3,
            "contentMd": "Konflik label tidak terhindarkan pada peta yang padat. Dua pendekatan menanganinya. Pendekatan pertama adalah pemeringkatan: setiap kategori label diberi peringkat kepentingan, dan ketika ruang tidak cukup, label peringkat bawah yang digugurkan atau ditunda ke skala lebih besar. Peta topografi memeringkat nama wilayah administratif di atas nama fitur minor; peta kerawanan memeringkat nama zona bahaya di atas nama jalan.\n\nPendekatan kedua adalah pengaturan ruang: menaikkan jarak minimum antar label, memutar label mengikuti fitur, atau memindahkan label ke area kosong dengan garis penunjuk. Garis penunjuk harus tipis, pendek, dan tidak menyilang fitur lain; ia alat penyelamat, bukan dekorasi. Bila banyak label memerlukan penunjuk sekaligus, itu sinyal bahwa peta terlalu padat untuk skalanya dan lebih baik beberapa label digugurkan.\n\nKeputusan menggugurkan label harus tetap adil terhadap tujuan peta. Peta untuk navigasi darurat tidak boleh kehilangan nama jalur evakuasi; peta untuk analisis statistik tidak boleh kehilangan label kelas. Dokumentasikan label yang sengaja dihilangkan beserta alasannya, sehingga reviewer dapat menilai keputusan itu. Kualitas pelabelan yang baik sering terlihat justru dari label yang tidak ditampilkan."
        },
        {
            "id": "s5",
            "heading": "Pelabelan Otomatis di GIS dan Peta Web",
            "level": 4,
            "contentMd": "Perangkat lunak GIS modern menyediakan mesin penempatan label otomatis. Pada QGIS, pengaturan pelabelan memuat posisi preferensi, jarak minimum, prioritas peringkat, mode mengikuti garis, dan opsi menampilkan sebagian label ketika ruang terbatas. Mesin tersebut menghemat waktu besar untuk peta dengan ribuan fitur, misalnya peta administrasi kabupaten dengan ratusan desa.\n\nPada peta web, pelabelan menjadi bagian dari layer simbol. Pada MapLibre GL JS, layer bertipe symbol memiliki properti text-field yang mengambil nilai atribut, text-size yang dapat berubah menurut zoom melalui ekspresi, serta text-letter-spacing dan text-max-width untuk mengatur perengkangan dan panjang baris. Mesin perender menempatkan label saat peta digambar, sehingga label bergerak mengikuti fitur ketika peta digeser. Pemetaan di browser memerlukan kesadaran tambahan: label yang terlalu banyak pada zoom rendah mengganggu kinerja dan keterbacaan.\n\nOtomasi bukan pengganti tanggung jawab. Mesin tidak tahu bahwa satu nama desa memiliki makna politik bagi pembaca, dan tidak tahu bahwa satu label yang tumpang dengan zona merah berbahaya secara operasional. Alur yang sehat adalah mengatur parameter otomatis secara disiplin, kemudian mengaudit hasil pada tingkat zoom dan ukuran cetak yang dituju, dan menetapkan pengecualian manual untuk kasus kritis."
        },
        {
            "id": "s6",
            "heading": "Tantangan Pelabelan di Indonesia",
            "level": 5,
            "contentMd": "Kepulauan Indonesia menghadirkan tantangan pelabelan yang tidak dijumpai di wilayah daratan luas. Lebih dari 17.000 pulau berarti ribuan fitur area kecil yang bernama dan saling berdekatan. Peta skala nasional tidak mungkin menampilkan seluruh nama pulau, sehingga pemeringkatan menurut luas, status administratif, dan kepentingan navigasi menjadi keputusan editorial yang nyata. Peta RBI memberikan contoh pemeringkatan itu pada berbagai tingkat skala.\n\nTantangan kedua adalah fitur yang panjang dan melintasi banyak wilayah, seperti nama samudra, nama selat, dan nama provinsi maritim. Perengkangan lebar dan kemiringan halus dipakai agar nama mengikuti bentuk ruang air tanpa menimpa nama pulau. Tantangan ketiga adalah nama yang berulang di banyak tempat, misalnya nama desa yang sama di berbagai kabupaten; label pada peta nasional kerap memerlukan keterangan tambahan untuk membedakan lokasi.\n\nDari tantangan itu lahir daftar periksa yang berguna bagi proyek pemetaan mahasiswa dan instansi. Periksa apakah setiap label menempel pada fitur yang benar, apakah ada label terbalik atau terpotong di tepi lembar, apakah label zona kritis selalu tampil, apakah ejaan mengikuti rujukan resmi, dan apakah peta tetap terbaca saat dicetak. Pelabelan yang rapi adalah bukti disiplin produksi, dan pada peta kebijakan ia sama pentingnya dengan mutu data di baliknya."
        }
    ],
    "exercise": {
        "title": "Latihan: Audit dan Perbaikan Penempatan Label",
        "prompt": "Seorang analis menyelesaikan draf peta kerawanan longsor tingkat kecamatan dengan enam masalah pelabelan berikut: (1) label dua kecamatan bertabrakan di tepi peta dan salah satunya terpotong, (2) nama sungai ditulis tegak di bawah garis sungai dengan warna hitam, (3) label zona kerawanan tinggi tertutup oleh label jalan, (4) tiga label desa bertumpuk di daerah permukiman padat, (5) label provinsi ditulis kecil tanpa perengkangan di tengah wilayah, (6) satu label pulau kecil dijauhkan tanpa garis penunjuk. Identifikasi prinsip yang dilanggar setiap masalah dan usulkan perbaikannya.",
        "hints": [
            "Uji setiap masalah terhadap tiga prinsip: kedekatan pada fitur yang benar, keterbacaan label, dan kelestarian fitur penting.",
            "Untuk konflik, pikirkan pemeringkatan: mana yang harus menang ketika ruang tidak cukup, dan kapan garis penunjuk atau pengguguran label menjadi jawabannya."
        ],
        "solution": "Masalah (1) melanggar prinsip kejelasan dan kelestarian: pindahkan label ke dalam jendela dengan garis penunjuk pendek, atau gugurkan label peringkat bawah pada skala ini dan tampilkan di lembar skala lebih besar. Masalah (2) melanggar konvensi hidrografi dan keterbacaan: tulis nama sungai miring mengikuti alur, di atas garis, dengan warna biru; pilih segmen yang cukup panjang. Masalah (3) melanggar hierarki dan kelestarian fitur kritis: beri peringkat label zona kerawanan di atas label jalan, naikkan jarak minimum label jalan, dan pastikan label zona selalu tampil karena membawa informasi risiko. Masalah (4) adalah konflik ruang: atur posisi preferensi berselang, perbesar jarak minimum, gugurkan label desa minor pada skala ini, atau pindahkan satu label dengan penunjuk. Masalah (5) melanggar hierarki tipografi: perbesar ukuran, tambah ketebalan dan perengkangan lebar untuk nama provinsi agar terasa sebagai fitur luasan. Masalah (6) melanggar prinsip kedekatan tanpa jembatan visual: tambahkan garis penunjuk tipis dari label ke pulau, atau dekatkan label seminimal mungkin. Pelajaran umum: setiap perbaikan harus diuji ulang pada media akhir karena perbaikan satu label dapat memicu konflik baru."
    },
    "references": [
        "Kraak, M. J., & Ormeling, F. (2020). Cartography: Visualization of Geospatial Data (4th ed.). CRC Press.",
        "QGIS Association. Dokumentasi QGIS tentang pelabelan dan mesin penempatan label: docs.qgis.org.",
        "MapLibre. Dokumentasi MapLibre GL JS tentang layer simbol dan penempatan teks: maplibre.org.",
        "Badan Informasi Geospasial. Portal Tanah Air Indonesia: tanahair.indonesia.go.id."
    ]
}

MOD = {"moduleId": "carto-m2", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/carto-m2.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
