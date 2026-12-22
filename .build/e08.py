# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-08',
    nameId='Kartografi Digital',
    descriptionId=(
        'Kartografi profesional saat ini adalah disiplin produksi digital, dan mata kuliah ini membedah seluruh alurnya. '
        'Mahasiswa mempelajari struktur data peta digital, alur produksi vektor dan raster, serta metode digitasi dari pemindaian hingga digitasi di layar dengan pemeriksaan topologi. '
        'Materi meliputi konfigurasi penempatan label otomatis, manajemen pustaka simbol dan lembar gaya, serta perbedaan produksi cetak (prepress CMYK, resolusi) dan layar. '
        'Topik pipa produksi dan pemetaan nasional membahas kontrol mutu, alur produksi seri RBI di BIG, pemeliharaan basis data topografi digital, dan distribusi melalui IGN serta geoportal. '
        'Praktikum menghasilkan produk siap cetak dan lapisan siap web dengan audit mutu yang terdokumentasi.'
    ),
    deepIntroduction=(
        'Peta yang kita lihat di lembar cetak maupun layar adalah keluaran dari pabrik digital: data di struktur, digambar lewat gaya, diberi label oleh mesin, dicek mutu, lalu diekspor ke format target. '
        'Mata kuliah ini membuka pabrik itu bagi mahasiswa: dari digitasi fitur di atas citra terpindai, pembangunan dan perbaikan topologi, hingga penyusunan layout dengan templat yang dapat diulang. '
        'Fokusnya bukan sekadar membuat satu peta bagus, melainkan membangun sistem produksi yang membuat sepuluh, seratus, atau seribu lembar tetap konsisten.\n\n'
        'Konteks nasional menjadikan materi ini nyata: BIG menjalankan alur produksi seri Rupabumi Indonesia dari akuisisi citra, pemutakhiran data, generalisasi, hingga rilis lembar melalui Jejaring Informasi Geospasial Nasional. '
        'Mahasiswa berlatih digitasi lingkungan dari raster RBI, membangun lembar gaya dan templat layout QGIS, menyelesaikan konflik label, mengekspor PDF siap cetak dengan pengaturan CMYK, dan menjalankan audit mutu terhadap lapisan yang disuplai vendor. '
        'Dengan keterampilan ini mahasiswa siap bekerja pada unit pemetaan pemerintah, konsultan, maupun vendor data geospasial.'
    ),
    objectivesId=[
        'Mendigitasi dan memvalidasi fitur sesuai standar produksi',
        'Mengotomatiskan penempatan label dan gaya untuk konsistensi seri',
        'Mengekspor produk siap cetak dan siap web sesuai media tujuan',
        'Menjalankan kontrol mutu atas hasil peta yang dihasilkan',
        'Mendokumentasikan alur kerja produksi untuk tim',
        'Menghubungkan alur produksi digital dengan pemetaan nasional RBI',
    ],
    prerequisitesId=['Desain Peta dan Semiotika Kartografis', 'Pengantar Sistem Informasi Geografis'],
    conceptsId=[
        {'term': 'Digitasi di layar', 'en': 'heads-up digitizing', 'def': 'Metode menggambar fitur langsung di atas citra atau peta terpindai pada layar komputer menggunakan perangkat penunjuk.'},
        {'term': 'Vektorisasi', 'en': 'vectorization', 'def': 'Pengubahan garis pada raster menjadi geometri vektor secara manual, setengah otomatis, atau otomatis disertai penyuntingan.'},
        {'term': 'Lembar gaya SLD', 'en': 'SLD style sheet', 'def': 'Dokumen standar OGC yang menyimpan definisi simbol dan aturan penyajian lapisan sehingga gaya dapat dipindahkan antar sistem.'},
        {'term': 'Penempatan label otomatis', 'en': 'automated label placement', 'def': 'Penentuan posisi label oleh mesin melalui kandidat posisi, prioritas, dan penyelesaian tabrakan menurut aturan kartografis.'},
        {'term': 'Prepress', 'en': 'prepress', 'def': 'Tahap persiapan berkas sebelum cetak yang mencakup konversi warna CMYK, resolusi, profil, dan pemeriksaan preflight.'},
        {'term': 'Daftar periksa kontrol mutu', 'en': 'quality control checklist', 'def': 'Daftar pemeriksaan standar atas geometri, atribut, dan kelengkapan konten yang dijalankan sebelum produk peta dirilis.'},
        {'term': 'Basis data topografi digital', 'en': 'digital topographic database', 'def': 'Basis data fitur topografi yang menjadi sumber tunggal keluaran peta dan layanan, diperbarui berkelanjutan dengan kebijakan versi.'},
        {'term': 'Edisi peta', 'en': 'map edition', 'def': 'Versi terhitung dari suatu lembar peta yang memungkinkan penelusuran perubahan antar edisi dan audit pemutakhiran.'},
    ],
    theoriesId=[
        'Model jalur produksi kartografi',
        'Model mutu data spasial: kelengkapan dan akurasi',
        'Otomatisasi generalisasi',
        'Manajemen konsistensi seri peta',
    ],
    applicationsId=[
        'Atlas tematik untuk pemerintah daerah',
        'Peta tanggap bencana siap cetak',
        'Kontrol mutu geodata yang disuplai vendor',
        'Seri peta bergaya untuk laporan kementerian',
    ],
    indonesiaExamples=[
        {'title': 'Alur produksi seri RBI di BIG', 'location': 'Badan Informasi Geospasial, nasional', 'detail': 'BIG menjalankan alur produksi Rupabumi Indonesia yang mencakup akuisisi citra, pemutakhiran data dasar, generalisasi, kontrol mutu, dan rilis lembar. Alur ini adalah contoh nyata pipa produksi kartografi digital nasional yang dipelajari di mata kuliah ini.'},
        {'title': 'Atlas tematik pemerintah kabupaten/kota', 'location': 'Bappeda dan dinas teknis kabupaten/kota', 'detail': 'Banyak pemerintah daerah menerbitkan atlas tematik yang menggabungkan peta dasar resmi dengan peta tema kesehatan, pendidikan, dan infrastruktur. Produksinya menuntut templat layout, lembar gaya, dan kontrol mutu yang konsisten antar halaman.'},
        {'title': 'Peta tanggap bencana siap cetak', 'location': 'Kantor BNPB, BPBD provinsi dan kabupaten', 'detail': 'Saat bencana, peta situasi siap cetak harus keluar cepat dengan simbol baku dan layout teruji. Kasus ini memperlihatkan pentingnya templat pra-siap dan daftar periksa mutu dalam kondisi tekanan waktu.'},
        {'title': 'Audit mutu geodata hasil vendor', 'location': 'Proyek pemetaan kontrak antara instansi dan vendor', 'detail': 'Instansi pemerintah menerima lapisan data dari vendor lalu menjalankan pemeriksaan geometri, atribut, dan kelengkapan sesuai kontrak. Audit semacam ini adalah praktik kerja nyata kontrol mutu kartografi digital.'},
    ],
    internationalExample='Ordnance Survey di Inggris menjalankan produksi digital pemetaan nasional dengan basis data topografi tunggal yang menjadi sumber seluruh produk cetak dan layanan digitalnya, menjadi contoh internasional arsitektur produksi kartografi modern.',
    topicsContent=[
        {
            'titleId': 'Data dan Struktur Peta Digital',
            'introId': 'Fondasi produksi: struktur vektor-raster, lapisan dan topologi, penyimpanan, serta versi edisi.',
            'subtopics': [
                {'titleId': 'Data produksi vektor versus raster', 'explanationId': 'Produksi digital memilih struktur vektor untuk fitur presisi dan raster untuk latar kontinu seperti citra. Pilihan struktur menentukan alur penyuntingan dan kualitas keluaran akhir.', 'misconception': None},
                {'titleId': 'Lapisan, kelas fitur, dan topologi', 'explanationId': 'Produksi disusun lapis per kelas fitur dengan topologi yang menjaga hubungan geometri seperti kesambungan jalan. Struktur ini memudahkan kontrol mutu dan pemutakhiran berkelanjutan.', 'misconception': None},
                {'titleId': 'Penyimpanan berkas, basis data, dan layanan', 'explanationId': 'Data produksi dapat berada pada berkas, basis data, atau layanan daring sesuai skala tim dan proyek. Basis data menjadi pilihan utama untuk kerja bersama karena memiliki kendali akses dan integritas.', 'misconception': None},
                {'titleId': 'Perversionan edisi peta', 'explanationId': 'Edisi peta dihitung versi sehingga perubahan antar edisi dapat ditelusuri dan diaudit. Praktik ini penting untuk pemutakhiran berkelanjutan dan tanggung jawab mutu.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Alur Kerja Digitasi',
            'introId': 'Dari sumber analog ke data vektor bersih: pemindaian, digitasi layar, vektorisasi, topologi, dan atribut.',
            'subtopics': [
                {'titleId': 'Pemindaian dan georeferensi sumber', 'explanationId': 'Sumber analog dipindai dengan resolusi tinggi lalu di-georeferensi agar koordinat piksel cocok dengan dunia nyata. Mutu pemindaian dan titik kontrol menentukan akurasi hasil digitasi.', 'misconception': None},
                {'titleId': 'Digitasi di layar (heads-up)', 'explanationId': 'Digitasi di layar menggambar fitur pada latar citra atau peta terpindai menggunakan perangkat penunjuk. Metode ini menjadi standar kerja produksi digital modern.', 'misconception': None},
                {'titleId': 'Vektorisasi raster setengah otomatis', 'explanationId': 'Vektorisasi setengah otomatis menelusuri garis raster secara algoritmik lalu disunting manusia. Kombinasi ini menghemat waktu tanpa mengorbankan mutu geometri.', 'misconception': None},
                {'titleId': 'Pembangunan topologi dan perbaikan kesalahan', 'explanationId': 'Topologi dibangun untuk mendeteksi dan memperbaiki kesalahan seperti gap, dangle, dan overlap. Pemeriksaan topologi menjadi gerbang mutu sebelum data dipublikasikan.', 'misconception': None},
                {'titleId': 'Standar pengambilan atribut', 'explanationId': 'Standar atribut menetapkan nama kolom, kode, dan kamus nilai agar data antar operator seragam. Kepatuhan standar memudahkan integrasi ke basis data nasional.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Penempatan Label Otomatis',
            'introId': 'Mengatur mesin label: aturan per jenis fitur, optimisasi konflik, dan penilaian mutu hasil.',
            'subtopics': [
                {'titleId': 'Aturan penempatan menurut jenis fitur', 'explanationId': 'Aturan penempatan berbeda menurut jenis fitur: titik, garis, dan area memiliki konvensi masing-masing. Mesin otomatis menerapkan aturan ini melalui kandidat posisi dan penilaian.', 'misconception': None},
                {'titleId': 'Optimisasi dan penyelesaian konflik', 'explanationId': 'Algoritme menyelesaikan tabrakan label dengan prioritas dan penilaian konflik. Hasil optimum lokal perlu ditinjau karena tidak selalu paling baik secara estetika.', 'misconception': None},
                {'titleId': 'Garis penghubung dan lapisan penghalang', 'explanationId': 'Garis penghubung membawa label yang diletakkan berjarak dari fitur, sedangkan lapisan penghalang (barrier) melindungi area sensitif dari label. Dua alat ini menuntun mesin tanpa kehilangan kesetiaan fitur.', 'misconception': None},
                {'titleId': 'Mesin label QGIS dan ArcGIS', 'explanationId': 'Mesin label QGIS dan ArcGIS menyediakan parameter serupa: prioritas, penghalang, orientasi, dan kontrol skala. Pemahaman konsep membuat perpindahan antar mesin mudah dilakukan.', 'misconception': None},
                {'titleId': 'Evaluasi mutu penempatan', 'explanationId': 'Mutu penempatan dievaluasi dari persentase label terletak dan konflik yang tersisa. Audit ini menjadi bagian dari kontrol mutu produksi sebelum rilis.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Sistem Simbolisasi',
            'introId': 'Membakukan tampilan: pustaka simbol, format gaya, simbol multi-skala, dan konsistensi seri.',
            'subtopics': [
                {'titleId': 'Pustaka simbol dan lembar gaya', 'explanationId': 'Pustaka simbol dan lembar gaya membakukan tampilan sehingga produksi tidak menggambar ulang dari nol. Pustaka ini menjadi aset organisasi pemetaan yang dirawat.', 'misconception': None},
                {'titleId': 'Berkas gaya SLD dan QGIS (QML)', 'explanationId': 'Format gaya standar SLD dan format QGIS (QML) menyimpan definisi simbol yang dapat dipindahkan antar sistem. Kompatibilitas ini mendukung kerja lintas tim dan lintas perangkat.', 'misconception': None},
                {'titleId': 'Simbol multi-skala yang skalabel', 'explanationId': 'Simbol multi-skala menyesuaikan tampilan per tingkat skala melalui aturan gaya bergilir. Teknik ini penting untuk peta digital yang dipakai pada skala fleksibel.', 'misconception': None},
                {'titleId': 'Konsistensi simbol antar lembar seri', 'explanationId': 'Konsistensi seri dijaga dengan lembar gaya tunggal yang direferensikan oleh seluruh lembar. Perubahan cukup dilakukan di satu tempat untuk diterapkan semua lembar.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Kartografi Cetak versus Layar',
            'introId': 'Perbedaan teknis media cetak dan layar: warna, resolusi, format keluaran, dan pemeriksaan pra-cetak.',
            'subtopics': [
                {'titleId': 'Prepress CMYK versus layar RGB', 'explanationId': 'Cetak memakai model warna CMYK sedangkan layar bekerja di RGB sehingga konversi memerlukan profil manajemen warna. Tanpa profil yang benar, warna peta berubah antara layar dan kertas.', 'misconception': None},
                {'titleId': 'Resolusi, DPI, dan format keluaran', 'explanationId': 'Resolusi keluaran dinyatakan dalam DPI sesuai kebutuhan cetak dan ukuran lembar. Mencetak peta dari raster beresolusi rendah menghasilkan tepi bergerigi yang tidak profesional.', 'misconception': None},
                {'titleId': 'Ekspor PDF, GeoTIFF, dan SVG', 'explanationId': 'Format keluaran menyesuaikan tujuan: PDF untuk cetak, GeoTIFF untuk sistem SIG, dan SVG untuk ilustrasi vektor. Memilih format sejak awal mencegah pekerjaan ulang.', 'misconception': None},
                {'titleId': 'Batas desain interaktif dan statis', 'explanationId': 'Peta interaktif menuntut desain berlapis skala dan label dinamis, sedangkan peta statis menuntut komposisi tetap. Keduanya memiliki batas desain yang berbeda dan harus dihormati.', 'misconception': None},
                {'titleId': 'Preflight dan proofing', 'explanationId': 'Preflight memeriksa berkas sebelum cetak meliputi font, warna, dan resolusi, sedangkan proofing menyasar koreksi warna cetak. Kedua langkah mengurangi kegagalan cetak yang mahal.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Pipa Produksi dan Pemetaan Nasional',
            'introId': 'Dari perakitan layout hingga distribusi nasional: otomatisasi, kontrol mutu, alur BIG, dan pemeliharaan basis data.',
            'subtopics': [
                {'titleId': 'Pipa perakitan layout hingga ekspor', 'explanationId': 'Pipa produksi mengalir dari perakitan layout hingga ekspor otomatis menggunakan templat. Otomatisasi mengurangi kesalahan manual pada produksi seri besar.', 'misconception': None},
                {'titleId': 'Kontrol mutu: geometri, atribut, kelengkapan', 'explanationId': 'Kontrol mutu memeriksa geometri, atribut, dan kelengkapan konten sebelum rilis. Daftar periksa standar menjadikan mutu dapat diukur dan dilaporkan.', 'misconception': None},
                {'titleId': 'Alur produksi BIG untuk seri RBI', 'explanationId': 'BIG menjalankan alur produksi Rupabumi Indonesia meliputi akuisisi citra, pemutakhiran data, generalisasi, dan rilis lembar. Alur ini adalah contoh nyata pipa produksi nasional.', 'misconception': None},
                {'titleId': 'Pemeliharaan basis data topografi digital', 'explanationId': 'Basis data topografi digital diperbarui berkelanjutan dengan kebijakan versi dan mutu. Pemeliharaan memastikan peta keluaran selalu mengacu pada data terkini.', 'misconception': None},
                {'titleId': 'Distribusi melalui IGN dan geoportal', 'explanationId': 'Distribusi lembar dilayani melalui Jejaring Informasi Geospasial Nasional dan geoportal resmi sesuai ketentuan. Kanal ini menjamin versi sahih dan penggunaan yang legal.', 'misconception': None},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Digitasi lingkungan dari raster RBI', 'task': 'Digitasi jalan dan bangunan satu lingkungan dari raster RBI tergeoreferensi, bangun topologi, perbaiki kesalahan, dan isi atribut sesuai standar yang ditetapkan.'},
        {'title': 'Lembar gaya dan templat layout QGIS', 'task': 'Bangun lembar gaya QML dan templat layout untuk satu seri peta, terapkan ke tiga lembar, lalu buktikan konsistensi hasilnya.'},
        {'title': 'Penyelesaian konflik label', 'task': 'Jalankan penempatan label otomatis pada peta padat, identifikasi konflik yang tersisa, perbaiki dengan prioritas dan garis penghubung, lalu audit hasilnya.'},
        {'title': 'Ekspor PDF siap cetak dengan CMYK', 'task': 'Ekspor satu lembar ke PDF siap cetak dengan pengaturan CMYK dan resolusi yang benar, jalankan preflight, dan audit mutu satu lapisan yang disuplai.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan urutan alur digitasi dari pemindaian sumber analog hingga data siap produksi.', 'type': 'esai'},
        {'q': 'Sebutkan jenis kesalahan topologi utama dan cara memperbaikinya.', 'type': 'konsep'},
        {'q': 'Apa perbedaan prinsip produksi cetak dan produksi layar pada kartografi digital?', 'type': 'konsep'},
        {'q': 'Rancang daftar periksa kontrol mutu untuk keluaran satu lembar peta kabupaten, dan jelaskan tujuan tiap butir.', 'type': 'esai'},
        {'q': 'Bagaimana lembar gaya SLD atau QML menjaga konsistensi seri peta, dan apa risikonya bila tidak dipakai?', 'type': 'konsep'},
    ],
    commonMistakes=[
        'Mendigitasi tanpa memverifikasi georeferensi sumber sehingga seluruh fitur bergeser.',
        'Membiarkan kesalahan topologi seperti gap dan overlap pada data produksi.',
        'Menerima hasil label otomatis tanpa audit konflik dan keterbacaan.',
        'Mengekspor untuk cetak tanpa profil CMYK dan pemeriksaan preflight.',
        'Mengelola seri peta tanpa pustaka gaya sehingga lembar saling berbeda.',
    ],
    conceptualSummary=(
        'Kartografi digital memandang peta sebagai produk pabrik data yang berjalan dari struktur, digitasi, topologi, gaya, label, hingga ekspor dan kontrol mutu. '
        'Disiplin produksi ditopang pustaka simbol, lembar gaya, dan templat yang menjaga konsistensi antar lembar dan antar edisi. '
        'Perbedaan media cetak dan layar menuntut pengelolaan warna, resolusi, serta format keluaran yang benar sejak awal desain. '
        'Alur produksi seri RBI di BIG memperlihatkan penerapan semua disiplin ini pada skala nasional dengan distribusi melalui IGN dan geoportal. '
        'Mahasiswa yang menguasai pipa ini siap bekerja pada unit pemetaan resmi maupun industri penyedia data geospasial.'
    ),
    competenciesId=[
        'Mendigitasi dan memvalidasi fitur sesuai standar produksi',
        'Mengotomatiskan label dan gaya untuk konsistensi seri',
        'Mengekspor produk siap cetak dan siap web',
        'Menjalankan kontrol mutu atas hasil peta',
        'Mendokumentasikan alur produksi untuk tim',
    ],
    finalCompetency='Mahasiswa mampu menjalankan alur produksi kartografi digital yang konsisten, terkontrol mutu, dan terdokumentasi pada produk seri peta.',
)
