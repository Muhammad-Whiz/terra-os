# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.build')
from tb import build

build(
    code='E-04',
    nameId='Desain Peta dan Semiotika Kartografis',
    descriptionId=(
        'Peta berhasil atau gagal melalui desainnya, dan mata kuliah ini membangun daya desain kartografis melalui teori tanda serta psikologi persepsi. '
        'Mahasiswa berlatih hirarki visual dan prinsip desain klasik berupa kejelasan, keseimbangan, keterbacaan, dan kontras; menerapkan variabel visual Bertin (posisi, ukuran, bentuk, nilai, rona, orientasi, tekstur) sesuai tingkat data; serta memilih skema warna yang tepat. '
        'Topik tipografi, penempatan label otomatis, simbolisasi, tata letak (layout), dan operator generalisasi memperkaya keterampilan produksi. '
        'Materi ditopang semiotika peta dan teori persepsi gestalt sehingga setiap keputusan desain dapat dijelaskan secara rasional. '
        'Praktikum menonjolkan kritik serta desain ulang peta statistik resmi dan pengujian keterbacaan simbol dalam kondisi nyata.'
    ),
    deepIntroduction=(
        'Dua peta dengan data identik dapat membawa pesan yang sangat berbeda hanya karena perbedaan desain; inilah alasan desain bukan kosmetik melainkan bagian inti dari kejujuran kartografis. '
        'Mata kuliah ini menggunakan semiotika, ilmu tentang tanda, untuk menjelaskan bahwa simbol peta adalah bahasa: warna, ukuran, bentuk, dan huruf menyandikan makna yang harus dibaca pembaca dengan cara yang sama seperti maksud pembuatnya. '
        'Teori persepsi gestalt dan variabel visual Bertin memberi alat sistematis untuk merancang bahasa itu, sehingga keputusan seperti memilih warna atau ketebalan garis dapat dipertanggungjawabkan, bukan ditafsir selera.\n\n'
        'Konteks Indonesia memperkaya latihan: peta statistik BPS, peta risiko bencana, dan peta penataan ruang semuanya menuntut desain yang bisa dibaca cepat oleh pembuat kebijakan maupun warga. '
        'Mahasiswa akan mengkritik dan mendesain ulang peta statistik resmi, memilih palet dengan ColorBrewer yang aman bagi pengguna dengan penglihatan warna terbatas, menyusun label dengan mesin penempatan QGIS, dan menggeneralisasi data dari skala 1:25.000 ke 1:100.000. '
        'Dengan perangkat ini mahasiswa dapat mengubah data mentah menjadi peta yang jelas, jujur, dan dapat dipertanggungjawabkan.'
    ),
    objectivesId=[
        'Merancang peta dengan hirarki visual yang jelas',
        'Menerapkan variabel visual Bertin sesuai tingkat pengukuran data',
        'Memilih skema warna yang tepat dan aman bagi semua pengguna',
        'Menyusun tipografi dan penempatan label yang mudah dibaca',
        'Menggeneralisasi konten peta secara tepat antarskala',
        'Mengkritik dan memperbaiki desain peta yang sudah ada',
    ],
    prerequisitesId=['Pengantar Kartografi dan Ilmu Peta'],
    conceptsId=[
        {'term': 'Variabel visual', 'en': 'visual variable', 'def': 'Dimensi tanda visual yang dapat dimanipulasi, yaitu posisi, ukuran, bentuk, nilai, rona, orientasi, dan tekstur, sebagai bahasa dasar simbolisasi peta.'},
        {'term': 'Hirarki visual', 'en': 'visual hierarchy', 'def': 'Susunan tingkatan pentingnya informasi pada peta sehingga tema utama terbaca lebih dahulu daripada latar.'},
        {'term': 'Figur-latar', 'en': 'figure-ground', 'def': 'Prinsip persepsi yang memisahkan objek utama (figur) dari latar belakang, dipakai agar tema peta menonjol di atas peta dasar.'},
        {'term': 'Skema warna', 'en': 'color scheme', 'def': 'Kombinasi warna terencana untuk data sekuen, divergen, atau kualitatif, dipilih menurut struktur data dan media penyajian.'},
        {'term': 'Penempatan label', 'en': 'label placement', 'def': 'Penentuan posisi huruf pada peta agar dekat fiturnya, tidak bertabrakan, dan tetap terbaca, baik manual maupun otomatis.'},
        {'term': 'Operator generalisasi', 'en': 'generalization operator', 'def': 'Operasi penyederhanaan konten seperti seleksi, simplifikasi, perpindahan, eksagerasi, dan agregasi yang dijalankan saat skala mengecil.'},
        {'term': 'Semiotika peta', 'en': 'map semiotics', 'def': 'Kajian peta sebagai sistem tanda yang menjelaskan bagaimana simbol menyandikan makna dan dibaca oleh pengguna.'},
        {'term': 'Keterbacaan', 'en': 'legibility', 'def': 'Tingkat kemudahan tanda peta dilihat dan dipahami dalam kondisi penggunaan nyata, termasuk ukuran, kontras, dan kesederhanaan bentuk.'},
    ],
    theoriesId=[
        'Semiologi grafis Bertin',
        'Kerangka makna peta MacEachren',
        'Teori persepsi gestalt',
        'Model komunikasi kartografis Kolacny',
    ],
    applicationsId=[
        'Merancang ulang peta statistik untuk laporan pemerintah',
        'Menyusun panduan gaya (style guide) untuk unit pemetaan pemerintah daerah',
        'Desain halaman atlas dan poster konferensi',
        'Menetapkan standar skema warna untuk seri peta provinsi',
    ],
    indonesiaExamples=[
        {'title': 'Peta statistik publikasi BPS', 'location': 'Publikasi dan portal statistik BPS nasional dan provinsi', 'detail': 'Publikasi BPS memuat peta statistik daerah yang menjadi bahan kritik desain: hirarki, palet warna, legenda, dan labelnya dinilai lalu didesain ulang di praktikum. Kasus ini nyata dan dekat dengan kebutuhan kerja pengguna data resmi.'},
        {'title': 'Peta kawasan rawan bencana (KRB) gunung api', 'location': 'Lereng gunung Merapi, Kelud, dan gunung api aktif lain di Indonesia', 'detail': 'Peta KRB yang diterbitkan lembaga vulkanologi membagi zona bahaya dengan warna bertingkat untuk dipahami warga dalam kondisi darurat. Desainnya mencontohkan keputusan simbolisasi yang memprioritaskan keterbacaan cepat di atas detail.'},
        {'title': 'Peta mudah untuk desa rawan bencana', 'location': 'Desa-desa program peta mudah BAKOSURTANAL', 'detail': 'Peta mudah menerjemahkan informasi teknis ke simbol besar, warna sederhana, dan bahasa yang akrab bagi warga desa. Kasus ini menunjukkan penyesuaian variabel visual dan tipografi terhadap audiens non-teknis.'},
        {'title': 'Peta Rencana Tata Ruang Wilayah (RTRW) kabupaten/kota', 'location': 'Bappeda kabupaten dan kota di seluruh Indonesia', 'detail': 'Peta pola ruang RTRW memakai warna baku untuk kelas penggunaan ruang seperti sawah, permukiman, dan industri. Konsistensi warna antar lembar dan antar daerah menjadi contoh nyata manajemen simbol seri peta.'},
    ],
    internationalExample='Peta sistem angkutan bawah tanah London yang dirancang Harry Beck pada tahun 1933 mengorbankan geometri sebenarnya demi keterbacaan garis lurus dan sudut 45 derajat, menjadi contoh klasik internasional bahwa keterbacaan dan tujuan penggunaan mengalahkan akurasi geometrik pada peta jaringan.',
    topicsContent=[
        {
            'titleId': 'Hirarki Visual dan Prinsip Desain',
            'introId': 'Fondasi desain: menyusun kepentingan informasi dan prinsip klasik yang menjadikan peta mudah dipahami.',
            'subtopics': [
                {'titleId': 'Organisasi figur-latar pada peta', 'explanationId': 'Organisasi figur-latar memastikan tema utama tampak menonjol di atas latar, misalnya garis rute tegas di atas peta dasar yang dipudarkan. Tanpa pengaturan ini pembaca kelelahan mencari informasi inti.', 'misconception': None},
                {'titleId': 'Tingkat intelektual konten peta', 'explanationId': 'Konten peta disusun bertingkat dari latar, antara, hingga tema utama sesuai kepentingan bagi pengguna. Hirarki intelektual ini menjadi dasar keputusan simbol, ketebalan, dan warna.', 'misconception': None},
                {'titleId': 'Kejelasan, keseimbangan, keterbacaan, dan kontras', 'explanationId': 'Empat prinsip klasik desain bekerja bersama: kejelasan menyederhanakan pesan, keseimbangan menata bobot visual, keterbacaan menjaga simbol mudah dilihat, dan kontras memisahkan lapisan informasi. Semua harus tercapai sekaligus, bukan salah satu saja.', 'misconception': None},
                {'titleId': 'Prinsip gestalt dalam membaca peta', 'explanationId': 'Prinsip gestalt seperti kedekatan, kesamaan, dan keberlanjutan menjelaskan cara pembaca mengelompokkan tanda peta. Desainer memanfaatkan prinsip ini agar pola data terlihat hampir tanpa penjelasan.', 'misconception': None},
                {'titleId': 'Metode kritik desain', 'explanationId': 'Metode kritik desain menilai peta secara terstruktur melalui tujuan, audiens, hirarki, simbol, warna, huruf, dan layout. Kritik terstruktur mengubah selera pribadi menjadi pertimbangan profesional yang dapat diuji.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Variabel Visual',
            'introId': 'Tujuh variabel visual Bertin sebagai alfabet simbolisasi dan cara mencocokkannya dengan data.',
            'subtopics': [
                {'titleId': 'Tujuh variabel visual Bertin', 'explanationId': 'Bertin merumuskan tujuh variabel visual: posisi, ukuran, bentuk, nilai, rona, orientasi, dan tekstur sebagai bahasa dasar simbol peta. Pemahaman variabel ini membuat keputusan simbolisasi dapat dijelaskan, bukan sekadar ditafsir.', 'misconception': None},
                {'titleId': 'Posisi, ukuran, bentuk, nilai, rona, orientasi, tekstur', 'explanationId': 'Posisi menyatakan lokasi, ukuran dan nilai menyatakan urutan kuantitas, bentuk dan rona menyatakan kategori, sedangkan orientasi dan tekstur memperkuat pola. Setiap variabel memiliki kekuatan berbeda untuk data yang berbeda.', 'misconception': None},
                {'titleId': 'Mencocokkan variabel dengan tingkat pengukuran', 'explanationId': 'Data nominal cocok dengan rona dan bentuk, data ordinal dengan gradasi nilai, sedangkan data kuantitatif dengan ukuran dan nilai berjenjang. Kesalahan pencocokan ini adalah salah satu kesalahan desain yang paling umum di media.', 'misconception': 'Memakai rona pelangi untuk data ordinal membuat pembaca tidak dapat menentukan mana yang lebih tinggi; gunakan gradasi satu rona atau dua rona bertemu.'},
                {'titleId': 'Menggabungkan variabel untuk tanda multivariat', 'explanationId': 'Dua atau lebih variabel dapat digabungkan, misalnya ukuran lingkaran untuk kuantitas dan rona untuk kategori, membentuk tanda multivariat. Gabungan harus dibatasi agar pembaca tidak kelebihan beban informasi.', 'misconception': None},
                {'titleId': 'Batas persepsi tiap variabel', 'explanationId': 'Setiap variabel punya batas persepsi: ukuran sulit dibandingkan secara persis, rona dipengaruhi warna sekitar, dan tekstur hilang saat peta diperkecil. Mengenal batas ini mencegah simbol yang menipu pembaca.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Teori Warna untuk Peta',
            'introId': 'Model warna, jenis skema, alat bantu palet, aksesibilitas, dan manajemen warna cetak-layar.',
            'subtopics': [
                {'titleId': 'Model warna: RGB, CMYK, HSV', 'explanationId': 'Model warna RGB bekerja untuk layar, CMYK untuk cetak, dan HSV untuk mengelola rona, nilai, serta saturasi secara intuitif. Desainer harus memahami perbedaannya karena warna layar tidak otomatis sama dengan warna cetak.', 'misconception': None},
                {'titleId': 'Skema sekuen, divergen, dan kualitatif', 'explanationId': 'Skema sekuen untuk data berurutan satu arah, divergen untuk data yang berpusat pada nilai kritis, dan kualitatif untuk kategori tanpa urutan. Pemilihan jenis skema mengikuti struktur data, bukan selera.', 'misconception': None},
                {'titleId': 'Pemilihan palet ColorBrewer', 'explanationId': 'ColorBrewer menyediakan palet teruji menurut jumlah kelas dan konteks penggunaan, layar atau cetak, yang mudah diterapkan di QGIS. Menggunakan palet teruji menurunkan risiko peta yang tidak terbaca.', 'misconception': None},
                {'titleId': 'Pertimbangan penglihatan warna terbatas', 'explanationId': 'Sebagian pembaca mengalami penglihatan warna terbatas sehingga kombinasi merah dan hijau tidak dapat dibedakan. Skema yang aman mengandalkan perbedaan nilai terang-gelap dan pasangan rona kuning-biru, bukan merah-hijau saja.', 'misconception': None},
                {'titleId': 'Manajemen warna cetak versus layar', 'explanationId': 'Manajemen warna menyelaraskan profil perangkat agar warna yang terlihat di layar mendekati hasil cetak. Tanpa profil yang benar, warna biru pada legenda bisa tercetak ungu dan makna kelas melenceng.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Tipografi pada Peta',
            'introId': 'Huruf sebagai elemen desain: pemilihan kelas huruf, aturan penulisan, dan penempatan label.',
            'subtopics': [
                {'titleId': 'Kelas huruf dan kriteria pemilihan', 'explanationId': 'Kelas huruf serif, sans serif, dan huruf tampilan dipilih menurut fungsi, misalnya sans serif untuk label teknis dan serif untuk nama wilayah luas. Kriteria utamanya adalah keterbacaan pada ukuran kecil dan konsistensi seri.', 'misconception': None},
                {'titleId': 'Aturan penulisan menurut kelas fitur', 'explanationId': 'Fitur linier diberi label mengikuti arah garis, fitur areal dengan huruf tersebar di dalam area, dan fitur titik dengan label berjarak tetap. Konvensi ini memudahkan pembaca menghubungkan label dengan fiturnya.', 'misconception': None},
                {'titleId': 'Kelas persoalan penempatan label', 'explanationId': 'Penempatan label menghadapi tiga persoalan klasik: menghindari tumpang tindih, tetap dekat fitur, dan menjaga keterbacaan. Prioritas penyelesaian berbeda menurut jenis dan kepadatan peta.', 'misconception': None},
                {'titleId': 'Huruf sebagai simbol: kasus, jarak, warna', 'explanationId': 'Huruf adalah simbol: kapitalisasi, jarak antar huruf, ketebalan, dan warna huruf menyampaikan kelas fitur, misalnya nama laut ditulis miring berwarna biru. Memakai huruf sebagai simbol mengurangi beban legenda.', 'misconception': None},
                {'titleId': 'Evaluasi hasil penempatan otomatis', 'explanationId': 'Mesin penempatan otomatis menghasilkan solusi cepat namun tetap perlu dievaluasi karena label bisa terpotong, menabrak simbol, atau salah arah. Praktik profesional selalu menyisakan waktu tinjauan manual sebelum produksi.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Simbolisasi',
            'introId': 'Merancang simbol titik, garis, dan area sesuai tingkat data serta menjaga konsistensi seri peta.',
            'subtopics': [
                {'titleId': 'Simbol titik, garis, dan area', 'explanationId': 'Simbol titik digunakan untuk fitur diskret, garis untuk jaringan, dan area untuk ruang yang menempati permukaan. Pemilihan kelas simbol mengikuti geometri fitur yang dipetakan.', 'misconception': None},
                {'titleId': 'Desain simbol nominal, ordinal, dan kuantitatif', 'explanationId': 'Data nominal memakai bentuk dan rona berbeda, ordinal memakai gradasi, dan kuantitatif memakai ukuran atau nilai berjenjang. Ketiga jalur ini membentuk kerangka simbolisasi dasar.', 'misconception': None},
                {'titleId': 'Simbol bergambar dan simbol referensi', 'explanationId': 'Simbol bergambar (piktografik) mudah dipahami awam, sedangkan simbol referensi geometris lebih efisien pada peta padat. Pemilihan menyeimbangkan daya tarik dan keterbacaan.', 'misconception': None},
                {'titleId': 'Isi pola dan tekstur', 'explanationId': 'Pola dan tekstur isi memungkinkan peta cetak monokrom tetap membedakan kelas, misalnya garis miring untuk area hutan. Pemakaian berlebihan justru membuat peta berbintik dan sulit dibaca.', 'misconception': None},
                {'titleId': 'Konsistensi simbol antar lembar seri', 'explanationId': 'Seri peta menuntut simbol identik antar lembar agar pembaca tidak belajar ulang pada tiap lembar. Kamus simbol atau panduan gaya menjadi dokumen wajib dalam produksi seri.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Tata Letak dan Komposisi',
            'introId': 'Menyusun seluruh elemen lembar: bingkai, legenda, skala, peta lokator, hingga format keluaran.',
            'subtopics': [
                {'titleId': 'Margin, bingkai, dan blok judul', 'explanationId': 'Margin memberi ruang napas, bingkai mengikat lembar, dan blok judul menyatukan judul, skala, serta sumber. Struktur dasar ini membentuk kesan rapi sebelum simbol dihitung kualitasnya.', 'misconception': None},
                {'titleId': 'Desain legenda, skala grafis, dan inset', 'explanationId': 'Legenda disusun dalam urutan logis, skala grafis diletakkan mudah dijangkau mata, dan inset menampilkan area tambahan atau konteks wilayah. Ketiganya harus dapat dipahami tanpa penjelasan lisan.', 'misconception': None},
                {'titleId': 'Peta lokator dan catatan sumber', 'explanationId': 'Peta lokator menempatkan wilayah studi dalam konteks nasional atau provinsi, sementara catatan sumber dan tahun menjadi bagian akuntabilitas peta. Dua unsur ini kerap diwajibkan dalam dokumen resmi.', 'misconception': None},
                {'titleId': 'Keseimbangan, perataan, dan grid', 'explanationId': 'Grid layout menjaga perataan elemen sehingga lembar terasa tenang, bukan acak. Keseimbangan visual dibangun dari bobot warna, ukuran, dan posisi setiap elemen.', 'misconception': None},
                {'titleId': 'Format keluaran dan media', 'explanationId': 'Format keluaran mengikuti media tujuan: PDF cetak dengan profil CMYK, GeoTIFF untuk sistem SIG, dan PNG atau SVG untuk web. Merancang dari awal untuk media tujuan mencegah pekerjaan ulang.', 'misconception': None},
            ],
        },
        {
            'titleId': 'Generalisasi',
            'introId': 'Operator penyederhanaan konten yang menjaga keterbacaan saat skala mengecil tanpa mengaburkan pola.',
            'subtopics': [
                {'titleId': 'Seleksi dan eliminasi', 'explanationId': 'Seleksi memilih fitur yang tetap ditampilkan dan eliminasi membuang fitur kecil menurut kriteria kepentingan. Kriteria harus konsisten agar pola wilayah tidak berubah secara semu.', 'misconception': None},
                {'titleId': 'Simplifikasi dan penghalusan', 'explanationId': 'Simplifikasi mereduksi jumlah titik pada garis, sedangkan penghalusan meredakan kelokan tanpa mengubah karakter bentuk. Keduanya menjaga keterbacaan ketika skala mengecil.', 'misconception': None},
                {'titleId': 'Perpindahan dan eksagerasi', 'explanationId': 'Perpindahan memisahkan fitur yang menumpuk, dan eksagerasi memperbesar fitur penting yang terlalu kecil seperti lebar jalan pada skala kecil. Kedua operator mengorbankan posisi tepat demi keterbacaan sehingga harus dicatat.', 'misconception': None},
                {'titleId': 'Agregasi dan tipifikasi', 'explanationId': 'Agregasi menggabungkan fitur berdekatan menjadi satu unit, dan tipifikasi mengganti pola dengan contoh tipikal yang jumlahnya proporsional. Keduanya menjaga pola tetap terbaca tanpa menampilkan seluruh fitur.', 'misconception': None},
                {'titleId': 'Urutan generalisasi berbasis skala', 'explanationId': 'Generalisasi berjalan berurutan ketika skala turun: seleksi lebih dahulu, lalu simplifikasi, akhirnya eksagerasi atau agregasi. Urutan yang salah menghasilkan peta padat yang sulit dibaca.', 'misconception': 'Generalisasi bukan sekadar menghapus data; operator yang dipilih tanpa urutan benar justru merusak pola yang ingin ditampilkan.'},
            ],
        },
    ],
    practicalExercises=[
        {'title': 'Pencocokan variabel visual dengan tingkat data', 'task': 'Diberikan delapan dataset dengan tingkat pengukuran berbeda, tentukan variabel visual yang paling tepat untuk masing-masing dan jelaskan alasannya.'},
        {'title': 'Kritik dan desain ulang peta statistik BPS', 'task': 'Pilih satu peta statistik dari publikasi BPS, kritik desainnya menurut prinsip hirarki, warna, huruf, dan layout, kemudian desain ulang di QGIS dan tulis catatan perubahan.'},
        {'title': 'Latihan pemilihan palet ColorBrewer', 'task': 'Pilih palet sekuen, divergen, dan kualitatif dari ColorBrewer untuk tiga dataset berbeda, terapkan di QGIS, dan uji keterbacaannya pada cetak hitam putih.'},
        {'title': 'Penempatan label dan generalisasi di QGIS', 'task': 'Konfigurasikan mesin label QGIS untuk satu peta kecamatan lalu generalisasi konten dari skala 1:25.000 ke 1:100.000 dan bandingkan hasilnya.'},
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan mengapa hirarki visual penting dan bagaimana prinsip figur-latar diwujudkan pada peta tematik.', 'type': 'esai'},
        {'q': 'Sebutkan tujuh variabel visual Bertin beserta satu contoh penggunaan untuk masing-masing.', 'type': 'konsep'},
        {'q': 'Kapan digunakan skema warna sekuen, divergen, dan kualitatif? Berikan contoh data untuk masing-masing.', 'type': 'konsep'},
        {'q': 'Kritisi peta yang memakai rona pelangi untuk data ordinal, lalu usulkan perbaikan desainnya.', 'type': 'esai'},
        {'q': 'Sebutkan operator generalisasi utama dan tujuan masing-masing ketika skala peta mengecil.', 'type': 'konsep'},
    ],
    commonMistakes=[
        'Memakai rona pelangi untuk data ordinal sehingga urutan nilai tidak terbaca.',
        'Menumpuk terlalu banyak informasi tanpa hirarki sehingga tema utama tenggelam.',
        'Membiarkan label bertabrakan dan terpotong tanpa evaluasi manual.',
        'Memilih kombinasi warna yang gagal bagi pengguna dengan penglihatan warna terbatas.',
        'Menggeneralisasi tanpa urutan operator yang benar sehingga pola wilayah rusak.',
    ],
    conceptualSummary=(
        'Desain peta adalah penerjemahan data menjadi bahasa tanda yang harus dibaca benar dan cepat oleh pengguna. '
        'Hirarki visual, variabel visual Bertin, dan teori gestalt menyediakan kerangka rasional untuk setiap keputusan simbol, warna, huruf, dan layout. '
        'Warna dan tipografi menuntut disiplin tambahan karena batas persepsi manusia dan perbedaan media cetak-layar mudah menimbulkan salah baca. '
        'Generalisasi melengkapi kejujuran peta dengan menjaga keterbacaan saat skala mengecil tanpa mengaburkan pola nyata. '
        'Kritik dan desain ulang peta yang sudah ada menjadi cara paling efektif mengubah teori ini menjadi daya desain yang teruji.'
    ),
    competenciesId=[
        'Merancang peta dengan hirarki visual yang jelas',
        'Memilih simbol dan warna yang sesuai tingkat data',
        'Menghasilkan layout yang seimbang dan siap cetak',
        'Menggeneralisasi konten peta secara tepat antarskala',
        'Mengkritik dan memperbaiki desain peta yang sudah ada',
    ],
    finalCompetency='Mahasiswa mampu merancang peta yang jelas, jujur, dan teruji keterbacaannya dengan menerapkan semiotika kartografis dan prinsip desain profesional.',
)
