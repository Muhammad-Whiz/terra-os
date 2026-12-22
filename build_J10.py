# -*- coding: utf-8 -*-
from builder_6g import build

build(
    code='J-10',
    nameId='Penulisan Skripsi',
    descriptionId=(
        'Penulisan Skripsi memandu mahasiswa geografi menyelesaikan skripsi dengan format lima bab Indonesia: BAB I Pendahuluan, BAB II Kajian Pustaka, BAB III Metode, BAB IV Hasil dan Pembahasan, serta BAB V Kesimpulan dan Saran. '
        'Materi mencakup pemilihan topik yang layak, persiapan seminar proposal, dan pengelolaan hubungan dengan dosen pembimbing secara produktif. '
        'Mahasiswa dilatih menulis bab analisis data, menyajikan hasil dalam tabel, peta, dan gambar yang benar format, serta menghubungkan temuan dengan literatur pada bagian pembahasan. '
        'Penulisan abstrak dua bahasa, persiapan ujian sidang skripsi, pemeriksaan orisinalitas dan kemiripan, serta publikasi hasil skripsi melengkapi peta jalan mata kuliah. '
        'Dengan demikian skripsi diposisikan sebagai kebutuhan akademik sekaligus batu loncatan profesional bagi lulusan geografi.'
    ),
    deepIntroduction=(
        'Skripsi adalah karya ilmiah pertama yang menuntut mahasiswa geografi menanggung seluruh siklus riset secara mandiri: merumuskan masalah, merancang metode, mengumpulkan data di lapangan, menganalisis, dan mempertahankan hasilnya di depan penguji. '
        'Format lima bab Indonesia memberi kerangka yang jelas, tetapi kerangka hanya bekerja bila logika ilmiahnya benar: BAB I membangun urgensi masalah, BAB II menyediakan landasan konsep, BAB III menjelaskan cara menjawab masalah, BAB IV menghadirkan bukti, dan BAB V menutup argumen. '
        'Kegagalan skripsi paling sering bukan karena kurang pintar, melainkan karena tidak terkelola: topik terlalu luas, hubungan dengan pembimbing tidak terjadwal, atau revisi menumpuk di minggu-minggu akhir.'
        '\n\n'
        'Mata kuliah ini memperlakukan penulisan skripsi sebagai proses proyek yang dapat direncanakan sekaligus sebagai genre akademik yang dapat dipelajari. '
        'Mahasiswa berlatih menyusun linimasa yang realistis, menulis bab secara berurutan maupun paralel, memproduksi peta dan tabel yang layak untuk BAB IV, dan menjaga integritas lewat pemeriksaan kemiripan. '
        'Latihan simulasi seminar proposal dan sidang skripsi menyiapkan mahasiswa menghadapi pertanyaan penguji, sementara materi publikasi menunjukkan jalan mengubah skripsi menjadi artikel jurnal terakreditasi sehingga kerja panjang itu menghasilkan jejak ilmiah yang bertahan.'
    ),
    objectivesId=[
        'Menguasai format skripsi lima bab Indonesia',
        'Merencanakan topik yang layak dan melewati seminar proposal',
        'Menulis bab hasil, pembahasan, dan kesimpulan sesuai standar',
        'Memproduksi abstrak dwibahasa dan draf siap ujian',
        'Menyiapkan diri untuk sidang skripsi dan publikasi pascaskripsi',
    ],
    prerequisitesId=['Desain Penelitian', 'Survei dan Pemetaan Lapangan', 'Penulisan Akademik'],
    conceptsId=[
        {'term': 'Sidang skripsi', 'en': 'Thesis defense', 'def': 'Ujian lisan mempertahankan skripsi di depan penguji sebelum kelulusan ditetapkan.'},
        {'term': 'Seminar proposal', 'en': 'Proposal seminar', 'def': 'Forum akademik untuk mempertahankan rencana penelitian sebelum pengumpulan data dilakukan.'},
        {'term': 'Struktur bab', 'en': 'BAB structure', 'def': 'Pembagian skripsi Indonesia menjadi lima bab dari Pendahuluan hingga Kesimpulan dan Saran.'},
        {'term': 'Rumusan masalah', 'en': 'Research questions', 'def': 'Daftar pertanyaan riset yang menjadi pengikat seluruh isi skripsi dan acuan kesimpulan.'},
        {'term': 'Saran', 'en': 'Recommendations', 'def': 'Bagian penutup yang memberikan rekomendasi praktis dan riset lanjutan yang dapat ditindaklanjuti.'},
        {'term': 'Abstrak dwibahasa', 'en': 'Bilingual abstract', 'def': 'Ringkasan skripsi yang ditulis dalam dua bahasa, lazim Bahasa Indonesia dan Bahasa Inggris.'},
        {'term': 'Pemeriksaan kemiripan', 'en': 'Similarity check', 'def': 'Pengujian otomatis tingkat kemiripan naskah dengan sumber lain sebelum skripsi dinyatakan layak sidang.'},
        {'term': 'Standar pemetaan skripsi', 'en': 'Thesis mapping standards', 'def': 'Ketentuan penyajian peta skripsi: kapsul, legenda, sumber data, proyeksi, dan skala yang lengkap.'},
        {'term': 'Peran pembimbing', 'en': 'Supervisor role', 'def': 'Fungsi dosen pembimbing sebagai pemandu akademik yang mengarahkan mutu dan keberlangsungan skripsi.'},
    ],
    theoriesId=[
        'Model genre IMRAD: memberi kerangka logika penulisan ilmiah yang diadaptasi format lima bab menjadi alur masalah, metode, hasil, dan makna.',
        'Argumentasi Toulmin untuk bab pembahasan: membantu menghubungkan klaim, bukti, dan alasan sehingga pembahasan tidak berhenti pada deskripsi.',
        'Model corong pendahuluan (funnel introduction): menjelaskan pola narasi dari konteks luas yang menyempit menuju masalah dan tujuan riset.',
        'Penilaian berbasis rubrik untuk ujian: menyediakan kerangka memahami kriteria penguji sehingga persiapan sidang bisa tertarget.',
    ],
    applicationsId=[
        'Perencanaan linimasa skripsi dari proposal hingga sidang',
        'Produksi peta dan tabel untuk BAB IV',
        'Simulasi sidang skripsi (mock defense)',
        'Latihan penerjemahan abstrak ke Bahasa Inggris',
    ],
    indonesiaExamples=[
        {
            'title': 'Siklus seminar proposal dan sidang skripsi',
            'location': 'Program studi geografi di universitas negeri Indonesia',
            'detail': 'Program studi geografi di banyak universitas menetapkan alur baku: proposal diseminarkan di forum seminar, lalu setelah data terkumpul dan naskah selesai, mahasiswa mengikuti sidang skripsi di depan dewan penguji. '
                      'Setiap tahap menuntut persyaratan administratif seperti persetujuan pembimbing dan berkas kelengkapan. '
                      'Memahami alur ini membuat mahasiswa mampu menyusun linimasa yang realistis dari awal tahun akhir.',
        },
        {
            'title': 'Pemeriksaan kemiripan sebagai syarat sidang',
            'location': 'Perpustakaan dan unit pengelola jurnal di berbagai universitas',
            'detail': 'Sebagian besar universitas di Indonesia kini mensyaratkan pemeriksaan kemiripan naskah skripsi menggunakan perangkat lunak deteksi sebelum skripsi dilayakkan untuk sidang. '
                      'Hasil laporan kemiripan menjadi bahan pertimbangan penguji terhadap orisinalitas tulisan. '
                      'Praktik ini menuntut mahasiswa mengelola sitasi dan parafrase dengan disiplin sejak draf awal, bukan menata ulang di akhir.',
        },
        {
            'title': 'Abstrak dwibahasa pada selingkung dan jurnal SINTA',
            'location': 'Jurnal-jurnal geografi nasional terakreditasi SINTA',
            'detail': 'Pedoman jurnal nasional Indonesia umumnya menuntut abstrak dua bahasa yang setara isinya, sebagaimana berlaku juga pada naskah skripsi yang diserahkan ke perpustakaan. '
                      'Abstrak Inggris yang buruk sering menjadi alasan penyuntingan ulang atau tunda penerbitan. '
                      'Kebiasaan menulis abstrak dwibahasa yang baik sejak skripsi menyiapkan mahasiswa untuk publikasi berikutnya.',
        },
        {
            'title': 'Kartografi BAB IV pada skripsi geografi lapangan',
            'location': 'Skripsi berbasis studi wilayah dan tata guna lahan',
            'detail': 'Skripsi geografi berbasis lapangan hampir selalu menuntut peta tematik pada bab hasil: peta tata guna lahan, peta keruangan variabel, dan peta hasil analisis dengan kapsul dan legenda lengkap. '
                      'Mutu kartografi kerap menjadi penilaian pertama penguji terhadap seriusnya pengolahan data. '
                      'Karena itu produksi peta perlu masuk linimasa skripsi, bukan dikerjakan semalam sebelum diserahkan.',
        },
    ],
    internationalExample=(
        'Di universitas-universitas Britania Raya dan Nordik, disertasi mahasiswa memilih format monograf atau compilation thesis yang menyusun beberapa artikel terbitan menjadi satu naskah, lalu dipertahankan dalam ujian lisan viva voce. '
        'Pola ini menunjukkan bahwa kebiasaan mengubah hasil riset menjadi artikel sejak awal, sebagaimana dilatih mata kuliah ini, selaras dengan praktik akademik internasional.'
    ),
    topicsContent=[
        ('Arsitektur Skripsi',
         'Format lima bab bukan formalitas melainkan logika argumen: setiap bab punya tugas yang tidak boleh dilewatkan atau dipindahkan.',
         [
            ('BAB I Pendahuluan: latar belakang dan masalah',
             'BAB I membangun alasan riset dari konteks luas, memperkenalkan fenomena yang dikaji, menyempitkan ke masalah, lalu menutup dengan tujuan dan manfaat. '
             'Bagian ini harus menunjukkan mengapa masalah penting dan mengapa lokasi serta skala riset dipilih. '
             'Kualitas BAB I menentukan kesan awal penguji terhadap arah seluruh skripsi.',
             'Mengisi BAB I dengan uraian ensiklopedis wilayah tanpa menyambungnya ke masalah riset, sehingga pembaca tidak melihat urgensi penelitian.'),
            ('BAB II Kajian Pustaka',
             'BAB II menyusun konsep, teori, dan hasil riset terdahulu yang menjadi landasan analisis, bukan kumpulan ringkasan berurutan. '
             'Bab yang baik mengakhiri kebutuhan kajian dengan kerangka berpikir atau model hubungan antarvariabel. '
             'Semua konsep yang dipakai di BAB IV harus sudah diberi pijakan di sini.',
             'Menulis BAB II sebagai daftar anotasi studi satu per satu, sehingga tidak ada sintesis dan tidak ada celah riset yang tegas.'),
            ('BAB III Metode',
             'BAB III menjelaskan lokasi, waktu, desain, populasi atau data, teknik pengumpulan, instrumen, dan teknik analisis dengan cukup detail agar dapat diulang orang lain. '
             'Untuk skripsi geografi, bab ini juga memuat alur pengolahan data spasial dan sumber data peta. '
             'Metode harus diturunkan dari rumusan masalah, bukan dari kebiasaan salin-tempel skripsi lama.',
             'Menyalin bab metode skripsi sebelumnya tanpa menyesuaikan dengan data dan lokasi sendiri, sehingga muncul ketidaksesuaian yang mudah ditangkap penguji.'),
            ('BAB IV Hasil dan Pembahasan',
             'BAB IV menyajikan temuan dengan tabel, peta, dan gambar berstandar lalu menafsirkannya dengan literatur pada bagian pembahasan. '
             'Struktur yang lazim memisahkan paparan hasil dari penafsiran agar bukti dan makna tidak tercampur. '
             'Setiap tabel dan peta wajib dirujuk dan didiskusikan dalam teks.',
             'Menampilkan puluhan tabel mentah dari perangkat lunak tanpa rapikan dan tanpa pembahasan, sehingga bab menjadi arsip angka alih-alih argumen.'),
            ('BAB V Kesimpulan dan Saran',
             'BAB V menjawab rumusan masalah satu per satu dengan ringkas, mengulang temuan utama tanpa angka baru, dan menutup dengan saran yang dapat ditindaklanjuti. '
             'Kesimpulan harus selaras dengan data yang benar-benar disajikan, tidak menambah klaim baru. '
             'Saran yang baik jelas untuk siapa dan bisa dilakukan oleh siapa.',
             'Membuat kesimpulan umum yang tidak menjawab rumusan masalah satu per satu, sehingga penguji menganggap argumen skripsi tidak tertutup.'),
         ]),
        ('Topik dan Proposal',
         'Topik yang layak dan proposal yang kokoh adalah setengah perjalanan skripsi: keduanya menentukan kelancaran tahap berikutnya.',
         [
            ('Pemilihan topik dan kelayakan',
             'Topik yang layak menyambungkan minat mahasiswa, ketersediaan data, kemampuan waktu, dan kontribusi yang masuk akal dalam batas skripsi. '
             'Uji kelayakan mencakup akses ke lokasi, biaya, bahaya lapangan, dan teknik analisis yang dikuasai. '
             'Topik yang dipangkas agresif pada awal jauh lebih baik daripada topik besar yang gagal tuntas.',
             'Memilih topik megah yang membutuhkan data nasional, padahal waktu dan akses mahasiswa hanya memadai untuk satu kabupaten atau satu desa.'),
            ('Pernyataan masalah dan tujuan',
             'Pernyataan masalah menjelaskan kesenjangan antara keadaan ideal dan keadaan nyata, lalu tujuan riset menyatakan apa yang akan dicapai untuk menjawabnya. '
             'Rumusan yang tajam membuat pilihan metode dan analisis terasa otomatis. '
             'Tujuan yang kabur akan terasa di seluruh bab berikutnya.',
             'Menulis tujuan riset lebih dari yang mampu dijawab data, sehingga kesimpulan akhir tidak mampu menutup semua tujuan yang dijanjikan.'),
            ('Konvensi rumusan masalah',
             'Rumusan masalah Indonesia lazim ditulis sebagai pertanyaan bernomor yang dapat dijawab dengan data, urut dari deskriptif ke analitis. '
             'Tiap pertanyaan harus cukup spesifik untuk menunjukkan variabel, unit, dan tempat. '
             'Jumlah pertanyaan disesuaikan dengan kapasitas data dan waktu.',
             'Menulis rumusan masalah sebagai pernyataan normatif seperti pentingnya pelestarian, padahal pertanyaan riset harus dapat dijawab dengan data.'),
            ('Persiapan seminar proposal',
             'Seminar proposal menuntut naskah lengkap sampai bab metode, slide presentasi ringkas, dan antisipasi pertanyaan tentang data serta lokasi. '
             'Mahasiswa berlatih memaparkan masalah, tujuan, dan metode dalam waktu terbatas. '
             'Masukan seminar dicatat dan dijadikan daftar perbaikan yang tuntas sebelum data diambil.',
             'Menganggap seminar proposal pesta perayaan persetujuan, padahal forum ini menangkap masalah desain yang jauh lebih murah diperbaiki sebelum lapangan.'),
            ('Tahap persetujuan dan etika',
             'Setelah seminar, proposal direvisi, disetujui pembimbing, dan diikuti tahap administratif seperti izin penelitian dan penelaahan etika bila melibatkan manusia. '
             'Mahasiswa menyiapkan berkas izin ke lokasi dan menyimpan bukti persetujuan sepanjang riset. '
             'Tahap ini menandai titik mulai pengumpulan data yang sah.',
             'Mulai mengumpulkan data sebelum proposal disetujui dan izin terbit, sehingga seluruh data berisiko dinyatakan tidak sah oleh penguji.'),
         ]),
        ('Bekerja dengan Dosen Pembimbing',
         'Hubungan bimbingan adalah proyek dua arah yang perlu dijadwalkan, dicatat, dan dikelola agar skripsi bergerak terus.',
         [
            ('Ekspektasi dan gaya pembimbing',
             'Pembimbing memiliki gaya berbeda: ada yang menuntut draf bab demi bab, ada yang menunggu naskah utuh, dan tiap gaya menuntut cara kerja mahasiswa yang berbeda. '
             'Mahasiswa perlu mengklarifikasi ekspektasi di pertemuan awal: frekuensi, format, dan kecepatan balasan. '
             'Ketidakterjelasan ekspektasi adalah sumber friksi paling umum dalam bimbingan.',
             'Mengasumsikan gaya semua pembimbing sama, sehingga mahasiswa yang terbiasa menunggu akhirnya gagal menyesuaikan diri dengan pembimbing yang menuntut draf berkala.'),
            ('Rutinitas dan agenda pertemuan',
             'Pertemuan yang produktif punya agenda tertulis, progres yang dilaporkan, dan catatan keputusan yang dikirim ulang setelah pertemuan. '
             'Mahasiswa menyiapkan pertanyaan spesifik agar waktu bimbingan terpakai efisien. '
             'Rutinitas tetap, misalnya dua minggu sekali, menjaga momentum penulisan.',
             'Datang ke bimbingan tanpa agenda dan draf baru, sehingga pertemuan habis untuk membicarakan rencana alih-alih memperbaiki naskah.'),
            ('Mengelola revisi',
             'Revisi perlu dicatat per komentar, ditandai perubahan pada naskah, dan dikirim kembali bersama catatan perbaikan agar pembimbing dapat memeriksa cepat. '
             'Mahasiswa belajar memisahkan komentar yang wajib diikuti dari saran selera yang boleh didiskusikan. '
             'Siklus revisi yang tertata memangkas waktu penyelesaian drastis.',
             'Mengirim naskah revisi tanpa mencatat perubahan apa pun, sehingga pembimbing harus membaca seluruh draf ulang dan proses berulang lama.'),
            ('Linimasa pengumpulan data',
             'Linimasa data memperhitungkan izin, musim, hari efektif lapangan, cadangan cuaca, dan waktu penginputan data. '
             'Mahasiswa menyusun rencana mundur dari tenggat sidang ke tanggal mulai lapangan. '
             'Keterlambatan data adalah penyebab utama skripsi bergeser keluar tahun akademik.',
             'Menjadwalkan pengumpulan data di akhir semester tanpa cadangan waktu, sehingga satu gangguan cuaca atau izin langsung menggeser seluruh skripsi.'),
            ('Jebakan umum bimbingan',
             'Jebakan umum meliputi menumpuk komunikasi di minggu akhir, mengabaikan masukan, mengganti topik di tengah jalan, dan menyembunyikan kemunduran data. '
             'Mahasiswa belajar melaporkan kabar buruk lebih awal agar ada ruang penyesuaian. '
             'Hubungan bimbingan yang sehat dibangun dengan kejujuran progres, bukan kesempurnaan.',
             'Menyembunyikan data yang gagal atau metodologi yang buntu hingga akhir, sehingga pembimbing kehilangan waktu untuk mencarikan solusi.'),
         ]),
        ('Hasil dan Pembahasan',
         'BAB IV adalah inti bukti skripsi: penyajian yang benar dan penafsiran yang terhubung literatur menentukan mutu keseluruhan.',
         [
            ('Standar tabel, peta, dan gambar',
             'Setiap tabel, peta, dan gambar memerlukan nomor, judul, sumber, dan satuan yang lengkap, serta dirujuk dalam teks sebelum tampil. '
             'Peta skripsi memerlukan kapsul berisi legenda, proyeksi, skala, dan sumber data. '
             'Konsistensi format lintas bab menunjukkan kecermatan akademik.',
             'Menyisipkan tangkapan layar perangkat lunak sebagai gambar tanpa judul dan sumber, sehingga penguji menilai bab hasil kurang serius.'),
            ('Gaya pelaporan statistik',
             'Pelaporan statistik memuat ukuran efek, nilai uji, dan ketidakpastian dengan format konsisten, bukan sekadar kata signifikan. '
             'Mahasiswa dilatih menulis kalimat hasil yang lengkap: nilai, arah hubungan, dan makna praktisnya. '
             'Tabel uji dipilih seperlunya dan dirapikan dari keluaran mentah perangkat.',
             'Menulis hanya bahwa hasilnya signifikan tanpa menyebut arah hubungan dan besarnya efek, sehingga pembaca tidak tahu makna temuan.'),
            ('Menghubungkan temuan dengan literatur',
             'Pembahasan yang kuat membandingkan temuan dengan riset terdahulu: serupa, bertentangan, atau menjelaskan pola baru. '
             'Setiap perbandingan mengutip sumber dan menawarkan penjelasan untuk perbedaan, misalnya konteks lokasi atau metode. '
             'Inilah bagian yang menunjukkan pemikiran ilmiah mahasiswa, bukan sekadar pelaksanaan teknik.',
             'Membatasi pembahasan pada mengulang angka hasil tanpa membandingkan dengan studi terdahulu, sehingga bab kehilangan nilai analitisnya.'),
            ('Interpretasi versus deskripsi',
             'Deskripsi menyatakan apa yang tampak pada data, sedangkan interpretasi menjelaskan mengapa pola itu muncul dan apa maknanya dalam kerangka teori. '
             'Skripsi geografi memerlukan keduanya berurutan: pola keruangan dideskripsikan lalu dijelaskan prosesnya. '
             'Kemampuan membedakan keduanya menandai kematangan akademik.',
             'Menyebut bagian deskriptif sebagai pembahasan, padahal belum ada penjelasan proses yang menghubungkan pola dengan teori.'),
            ('Menghadapi hasil lemah atau tak terduga',
             'Hasil lemah, tidak signifikan, atau berlawanan dengan dugaan tetap bernilai jika dilaporkan jujur dan ditafsirkan dengan kemungkinan penyebabnya. '
             'Mahasiswa belajar menulis keterbatasan yang relevan tanpa menghapus makna temuan. '
             'Kejujuran terhadap data adalah fondasi integritas ilmiah dan justru dinilai positif penguji.',
             'Membuang hasil yang tidak sesuai harapan atau mengubah data agar mendukung hipotesis, yang merupakan pelanggaran integritas berat.'),
         ]),
        ('Kesimpulan, Abstrak, dan Ujian',
         'Tahap akhir skripsi menuntut penutupan argumen yang rapi dan kesiapan menghadapi ujian lisan.',
         [
            ('Kesimpulan menjawab rumusan masalah',
             'Kesimpulan disusun berurutan mengikuti nomor rumusan masalah dan menyatakan jawaban inti tanpa memperkenalkan data baru. '
             'Setiap jawaban harus didukung bukti yang sudah disajikan di BAB IV. '
             'Konsistensi ini yang diperiksa pertama oleh penguji saat membaca BAB V.',
             'Menulis kesimpulan lebih luas dari data, misalnya menyarankan kebijakan nasional dari studi satu desa, sehingga klaim melampaui bukti.'),
            ('Saran yang dapat ditindaklanjuti',
             'Saran harus spesifik untuk pihak tertentu: pemerintah desa, dinas, masyarakat, atau peneliti berikutnya, dengan tindakan yang realistis. '
             'Saran lahir langsung dari temuan, bukan dari khayalan umum. '
             'Saran riset lanjutan membuka agenda yang jelas bagi pembaca berikutnya.',
             'Menulis saran generik seperti perlu meningkatkan kesadaran masyarakat tanpa menyebut pihak pelaksana dan tindakan konkret yang diturunkan dari temuan.'),
            ('Penulisan abstrak dua bahasa',
             'Abstrak memuat masalah, metode, temuan utama, dan implikasi dalam satu paragraf padat, lalu ditulis ulang setara dalam Bahasa Inggris. '
             'Terjemahan harus setara makna, bukan terjemahan kata per kata, dan memakai register akademik Inggris yang benar. '
             'Abstrak sering menjadi satu-satunya bagian yang dibaca pembaca awal sehingga mutunya krusial.',
             'Mengandalkan penerjemahan mesin tanpa penyuntingan, sehingga abstrak Inggris memuat istilah keliru dan kalimat yang tidak masuk akal.'),
            ('Persiapan sidang skripsi',
             'Persiapan sidang meliputi menguasai isi naskah, menyusun slide ringkas, mengantisipasi pertanyaan penguji, dan berlatih presentasi dengan waktu terbatas. '
             'Simulasi bersama teman mengungkap bagian lemah sebelum ujian sesungguhnya. '
             'Sikap tenang dan jawaban yang terstruktur dinilai bersama mutu naskah.',
             'Menyiapkan hanya slide presentasi tanpa membaca ulang naskah sendiri, sehingga gagal menjawab pertanyaan tentang bagian yang ditulis sendiri.'),
            ('Revisi setelah ujian',
             'Catatan penguji pada sidang menjadi daftar revisi wajib yang dituntaskan sebelum naskah final diserahkan ke perpustakaan. '
             'Mahasiswa menyusun tabel tanggapan per masukan agar tidak ada yang terlewat. '
             'Penyerahan versi final yang lengkap menutup proses skripsi secara administratif dan akademik.',
             'Menganggap sidang lulus berarti selesai, sehingga revisi yang disyaratkan penguji ditunda dan naskah final terlambat diserahkan.'),
         ]),
        ('Publikasi dan Integritas',
         'Skripsi yang tuntas dapat berlanjut menjadi artikel dan profil publikasi, dengan integritas dijaga sepanjang proses.',
         [
            ('Pemeriksaan kemiripan dan orisinalitas',
             'Pemeriksaan kemiripan menilai seberapa banyak naskah menyamai sumber lain dan menjadi syarat administratif sebelum sidang di banyak kampus. '
             'Mahasiswa memahami cara kerja laporan kemiripan: kutipan yang tepat tetap terhitung, sehingga tujuannya menjaga kejujuran bukan angka nol. '
             'Perbaikan dilakukan dengan parafrase dan sitasi yang benar, bukan dengan menyembunyikan sumber.',
             'Menganggap laporan kemiripan tinggi berarti harus menghapus sitasi, padahal solusi yang benar adalah memperbaiki parafrase dan mencantumkan sumber.'),
            ('Mengubah skripsi menjadi artikel',
             'Skripsi perlu dipangkas dan distrukturkan ulang menjadi artikel: masalah dipertajam, metode diringkas, dan satu pesan utama dipilih sesuai ruang jurnal. '
             'Mahasiswa belajar memetakan bagian skripsi mana yang menjadi inti artikel dan mana yang menjadi data lampiran. '
             'Satu skripsi yang baik dapat menghasilkan satu atau dua artikel yang fokus.',
             'Mengirim naskah skripsi apa adanya ke jurnal, sehingga ditolak karena terlalu panjang, banyak bab, dan tidak mengikuti genre artikel.'),
            ('Dasar pengiriman ke jurnal SINTA',
             'Pengiriman ke jurnal nasional memerlukan pemilihan jurnal terakreditasi yang sesuai topik, mengikuti pedoman selingkung, dan menyiapkan surat pernyataan orisinalitas. '
             'Mahasiswa dilatih membaca jadwal dan proses editorial serta menyiapkan diri untuk revisi reviewer. '
             'Publikasi pertama dari skripsi menjadi fondasi karier akademik dan karier profesional.',
             'Memilih jurnal sembarangan tanpa memeriksa akreditasi dan cakupan topik, sehingga naskah berisiko jatuh ke venue yang tidak diakui kampus.'),
            ('Standar data dan lampiran',
             'Lampiran memuat instrumen, tabel lengkap, kuesioner, dan dokumentasi izin, sedangkan data utama disimpan dengan metadata agar dapat diperiksa ulang. '
             'Mahasiswa belajar memisahkan data yang masuk naskah dan data pendukung yang disimpan. '
             'Kerapian lampiran memudahkan audit dan pemanfaatan ulang oleh peneliti lain.',
             'Menyimpan data mentah di berkas pribadi tanpa cadangan, sehingga saat diminta penguji atau audit data tidak dapat ditunjukkan.'),
            ('Ucapan terima kasih kepada asisten dan perizinan',
             'Ucapan terima kasih mengakui kontribusi asisten lapangan, pihak yang memberi izin, dan informan secara etis tanpa membuka identitas responden sensitif. '
             'Pengakuan ini bagian dari integritas: kontribusi orang lain harus tampak. '
             'Dokumentasi izin yang disimpan menjadi bukti kelayakan proses riset.',
             'Lupa mengakui asisten lapangan dan pemberi izin, padahal kontribusi mereka besar terhadap keberhasilan pengumpulan data.'),
         ]),
    ],
    practicalExercises=[
        {
            'title': 'Workshop penyusunan linimasa skripsi',
            'task': 'Menyusun gantt chart pribadi dari seminar proposal hingga penyerahan final, memecah tugas mingguan, menandai jalur kritis pengumpulan data, dan mengisi cadangan waktu untuk cuaca serta revisi.',
        },
        {
            'title': 'Workshop penulisan bab',
            'task': 'Menulis draf satu bagian BAB I dan satu subbagian BAB IV dari data contoh, lalu saling memberi masukan berbasis rubrik: alur corong, sitasi, format tabel, dan pemisahan hasil dengan pembahasan.',
        },
        {
            'title': 'Lab pembersihan format dan sitasi',
            'task': 'Merapikan satu naskah contoh dengan manajer referensi: membenahi gaya sitasi, nomor gambar, kapsul peta, dan satuan angka, lalu menghasilkan laporan kemiripan simulasi dan memperbaiki parafrase yang bermasalah.',
        },
        {
            'title': 'Sesi sidang simulasi',
            'task': 'Mempresentasikan skripsi atau proposal dalam 15 menit, menjawab panel pertanyaan 20 menit, lalu menyusun tabel tanggapan revisi atas seluruh masukan panel.',
        },
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan fungsi logis masing-masing bab dalam format skripsi lima bab dan bagaimana rumusan masalah mengikat keseluruhannya.', 'type': 'konsep'},
        {'q': 'Sebuah skripsi memiliki 4 rumusan masalah. Susun kerangka BAB V yang benar untuk menjawabnya, lengkap dengan contoh kalimat kesimpulan yang tidak memperkenalkan data baru.', 'type': 'numerik'},
        {'q': 'Mengapa pembahasan yang baik harus membandingkan temuan dengan literatur? Berikan contoh kalimat pembahasan yang benar dan yang keliru.', 'type': 'konsep'},
        {'q': 'Rancang strategi pribadi Anda mengelola hubungan bimbingan: frekuensi pertemuan, format pengiriman draf, dan penanganan revisi. Jelaskan alasan setiap keputusan.', 'type': 'esai'},
        {'q': 'Uraikan langkah mengubah satu bab hasil skripsi menjadi artikel jurnal SINTA: pemilihan pesan, pemangkasan, penyesuaian format, dan antisipasi proses review.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Menunda penulisan hingga data lengkap semua, padahal kerangka bab dan BAB II dapat ditulis paralel dengan pengumpulan data.',
        'Menyalin bab metode dan kajian pustaka dari skripsi lain sehingga tidak sesuai dengan data dan lokasi riset sendiri.',
        'Mengisi BAB IV dengan keluaran perangkat lunak mentah tanpa penyuntingan, penomoran, dan pembahasan.',
        'Menulis kesimpulan yang melampaui bukti data, misalnya klaim kebijakan nasional dari studi satu desa.',
        'Menunda pemeriksaan kemiripan dan penataan sitasi sampai akhir sehingga perbaikan besar dipaksakan saat tenggat sidang.',
    ],
    conceptualSummary=(
        'Skripsi adalah proyek ilmiah utuh yang berdiri di atas tiga pilar: arsitektur lima bab yang logis, pengelolaan proses yang disiplin, dan integritas yang dijaga dari proposal hingga publikasi. '
        'Format lima bab memaksa argumen ditutup sempurna: masalah tegas, landasan kuat, metode dapat diulang, bukti disajikan rapi, dan kesimpulan menjawab pertanyaan awal. '
        'Hubungan bimbingan yang dijadwalkan dan linimasa yang realistis mencegah kegagalan yang paling umum: bukan kurang kemampuan, melainkan kurang pengelolaan. '
        'Mutu penyajian peta, tabel, dan abstrak dwibahasa menentukan citra profesionalisme karya. '
        'Dengan pemeriksaan kemiripan dan strategi publikasi, skripsi berubah dari kewajiban kelulusan menjadi aset ilmiah pertama mahasiswa.'
    ),
    competenciesId=[
        'Merencanakan skripsi yang layak dalam format lima bab Indonesia',
        'Mengelola bimbingan, revisi, dan linimasa secara produktif',
        'Menyajikan hasil dengan tabel, peta, dan gambar berstandar',
        'Menulis pembahasan yang menggugat literatur secara argumentatif',
        'Menyiapkan dan mempertahankan skripsi pada sidang dengan percaya diri',
    ],
    finalCompetency=(
        'Mahasiswa mampu menyelesaikan skripsi lima bab yang utuh, terkelola, dan berintegritas serta siap mempertahankannya pada sidang dan melanjutkannya menjadi publikasi.'
    ),
)
