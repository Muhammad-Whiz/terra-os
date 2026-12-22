# -*- coding: utf-8 -*-
from builder_6g import build

build(
    code='J-11',
    nameId='Etika Penelitian',
    descriptionId=(
        'Etika Penelitian membekali mahasiswa kemampuan melakukan riset yang dapat dipercaya, menghormati pihak lain, dan bertanggung jawab. '
        'Mata kuliah mengkaji prinsip inti seperti informed consent, kerahasiaan, dan beneficence, serta perlindungan yang berhak diterima kelompok rentan dan komunitas Indonesia. '
        'Mahasiswa belajar prosedur izin penelitian, izin komunitas lokal, dan penghormatan terhadap pengetahuan masyarakat adat. '
        'Materi mencakup pengenalan fabrikasi, falsifikasi, dan plagiarisme; etika kepengarangan; serta pengelolaan dan penyimpanan data. '
        'Proses penelaahan etika institusional, standar publikasi COPE, penghindaran jurnal predator, dan penggunaan alat kecerdasan buatan yang bertanggung jawab menjadi bagian penutup. '
        'Muara mata kuliah adalah integritas yang konsisten sepanjang siklus riset, dari perencanaan hingga publikasi.'
    ),
    deepIntroduction=(
        'Kepercayaan adalah mata uang sains: hasil riset hanya berarti bila data jujur, responden dilindungi, dan proses dapat diperiksa. '
        'Sejarah riset menyimpan pelajaran mahal bahwa peneliti yang mengabaikan etika dapat membahayakan manusia, merusak komunitas, dan meruntuhkan kepercayaan publik terhadap ilmu. '
        'Karena itu etika penelitian bukan mata kuliah pelengkap, melainkan kompetensi profesional yang menentukan boleh tidaknya suatu riset dilakukan dan layak tidaknya hasilnya dipercaya. '
        'Prinsip informed consent, kerahasiaan, dan beneficence harus hidup dalam keputusan harian di lapangan, bukan hanya dalam dokumen proposal.'
        '\n\n'
        'Konteks Indonesia menghadirkan lapisan etika yang khas: riset geografi hampir selalu menyentuh komunitas, lahan, dan pengetahuan lokal, sehingga izin penelitian formal harus berjalan seiring izin sosial dan protokol adat. '
        'Mahasiswa dilatih menghormati masyarakat adat dan pengetahuan tradisionalnya, mengembalikan hasil riset kepada komunitas, serta menjaga data responden dengan benar. '
        'Sisi integritas akademik dibahas tuntas: fabrikasi, falsifikasi, plagiarisme, masalah kepengarangan, hingga penggunaan alat AI yang transparan. '
        'Dengan mempelajari standar COPE dan proses clearansi etika, mahasiswa siap bergerak di seluruh siklus riset dengan integritas yang utuh.'
    ),
    objectivesId=[
        'Menerapkan prinsip informed consent, kerahasiaan, dan beneficence',
        'Melindungi kelompok rentan dan menghormati protokol komunitas',
        'Menghindari fabrikasi, falsifikasi, dan plagiarisme',
        'Mengelola kepengarangan, data, dan penyimpanan secara etis',
        'Mengikuti standar COPE dan menggunakan alat AI secara bertanggung jawab',
    ],
    prerequisitesId=['Metodologi Penelitian Geografi'],
    conceptsId=[
        {'term': 'Informed consent', 'en': 'Informed consent', 'def': 'Persetujuan responden yang diberikan setelah memahami tujuan, prosedur, risiko, dan haknya dalam riset.'},
        {'term': 'Fabrikasi', 'en': 'Fabrication', 'def': 'Penciptaan data atau hasil yang tidak benar-benar ada sebagai bila pengumpulan telah dilakukan.'},
        {'term': 'Falsifikasi', 'en': 'Falsification', 'def': 'Mengubah atau menyeleksi data dan hasil agar menunjukkan sesuatu yang tidak sesuai kenyataan.'},
        {'term': 'Plagiarisme', 'en': 'Plagiarism', 'def': 'Mengambil gagasan, teks, atau karya orang lain tanpa atribusi yang layak sebagai milik sendiri.'},
        {'term': 'Masyarakat adat', 'en': 'Indigenous community', 'def': 'Komunitas asli dengan struktur sosial, wilayah, dan pengetahuan tradisional yang menuntut protokol riset khusus.'},
        {'term': 'Izin penelitian', 'en': 'Research permit', 'def': 'Dokumen keabsahan resmi untuk melakukan riset di suatu wilayah atau institusi sesuai prosedur yang berlaku.'},
        {'term': 'COPE', 'en': 'Committee on Publication Ethics', 'def': 'Lembaga yang menetapkan standar etika publikasi untuk editor, penulis, dan reviewer.'},
        {'term': 'Clearansi etika', 'en': 'Ethics clearance', 'def': 'Persetujuan resmi dari komite etik atas desain riset sebelum pengumpulan data dimulai.'},
        {'term': 'Anonimisasi data', 'en': 'Data anonymization', 'def': 'Penghapusan pengenal pribadi dari data agar responden tidak dapat diidentifikasi.'},
    ],
    theoriesId=[
        'Prinsip Belmont Report: menetapkan penghormatan terhadap orang, kebaikan, dan keadilan sebagai dasar penelaahan etika riset pada manusia.',
        'Penalaran deontologis dan konsekuensialis: menyediakan dua kerangka moral yang sering menghasilkan kesimpulan berbeda dalam dilema riset.',
        'Etika kebajikan (virtue ethics) dalam keilmuan: memandang integritas sebagai karakter peneliti yang terbentuk dari kebiasaan jujur dan hati-hati.',
        'Kerangka integritas riset: menghubungkan kejujuran, akuntabilitas, kecakapan profesional, dan penghormatan menjadi standar perilaku akademik.',
    ],
    applicationsId=[
        'Penyusunan formulir persetujuan dalam Bahasa Indonesia',
        'Simulasi pengajuan protokol etika',
        'Analisis kasus plagiarisme',
        'Penyusunan pernyataan pengungkapan penggunaan AI',
    ],
    indonesiaExamples=[
        {
            'title': 'Izin riset dan permaklum adat di komunitas adat',
            'location': 'Komunitas adat di Jawa Barat dan Jawa Timur',
            'detail': 'Riset di wilayah komunitas adat seperti di pegunungan Baduy atau Tengger menuntut izin penelitian resmi sekaligus permaklum kepada pemuka adat sesuai tata cara setempat. '
                      'Aturan adat dapat membatasi waktu kunjungan, lokasi yang boleh dimasuki, dan perlakuan terhadap data. '
                      'Kasus ini menunjukkan bahwa izin sosial sama pentingnya dengan izin administratif bagi keberhasilan riset.',
        },
        {
            'title': 'Komite etik penelitian di perguruan tinggi',
            'location': 'Universitas di Indonesia yang memiliki komite etik',
            'detail': 'Sejumlah perguruan tinggi di Indonesia memiliki komite etik penelitian yang menelaah protokol riset yang melibatkan manusia sebelum kegiatan dilakukan. '
                      'Penelaahan mencakup prosedur persetujuan, perlindungan data, dan pengendalian risiko responden. '
                      'Praktik ini memperlihatkan bagaimana clearansi etika bekerja dalam sistem akademik nasional.',
        },
        {
            'title': 'Sidang pelanggaran akademik plagiarisme',
            'location': 'Kasus-kasus yang dilaporkan di dunia akademik Indonesia',
            'detail': 'Kasus plagiarisme pada tesis dan disertasi beberapa pejabat akademik Indonesia pernah ditelaah komisi etik dan menimbulkan pencabutan gelar serta rapor moral bagi institusi terkait. '
                      'Kasus-kasus itu mendorong penguatan pemeriksaan kemiripan dan disiplin sitasi di seluruh jenjang. '
                      'Peristiwa semacam ini menjadi peringatan nyata bahwa plagiarisme bukan pelanggaran kecil yang berhenti di catatan kaki.',
        },
        {
            'title': 'Pemeriksaan kemiripan skripsi sebelum sidang',
            'location': 'Fakultas dan perpustakaan universitas di Indonesia',
            'detail': 'Kebijakan pemeriksaan kemiripan naskah skripsi menggunakan perangkat deteksi telah menjadi syarat layak sidang di banyak universitas. '
                      'Prosedur ini menangkap plagiarisme sejak awal dan mendidik mahasiswa mengelola sitasi serta parafrase dengan benar. '
                      'Kebiasaan ini membangun budaya integritas yang dimulai dari karya pertama mahasiswa.',
        },
    ],
    internationalExample=(
        'Di Amerika Serikat, sistem penelaahan etika institusional dibangun di atas Belmont Report: setiap riset yang melibatkan manusia diuji oleh Institutional Review Board sebelum data diambil. '
        'Kerangka ini menjadi rujukan dunia tentang cara institusi menegakkan informed consent, penilaian risiko, dan perlindungan kelompok rentan.'
    ),
    topicsContent=[
        ('Prinsip Inti',
         'Empat prinsip inti melindungi manusia yang menjadi sumber data: persetujuan yang paham, kerahasiaan, manfaat yang lebih besar dari risiko, dan keterlibatan yang sukarela.',
         [
            ('Informed consent',
             'Informed consent menuntut responden diberi penjelasan lengkap tentang tujuan, prosedur, manfaat, risiko, dan hak menolak atau berhenti sebelum menandatangani persetujuan. '
             'Formulir ditulis dalam bahasa yang dipahami responden dan prosesnya dilakukan tanpa paksaan. '
             'Persetujuan adalah proses berkelanjutan, bukan tanda tangan sekali jalan.',
             'Menganggap persetujuan selesai ketika formulir bertanda tangan, padahal responden tetap berhak menghentikan partisipasi kapan pun tanpa konsekuensi.'),
            ('Kerahasiaan dan anonimitas',
             'Kerahasiaan berarti data responden hanya diakses pihak yang berkepentingan, sedangkan anonimitas berarti identitas tidak dapat dihubungkan dengan data. '
             'Mahasiswa belajar membedakan keduanya dan memilih jaminan yang benar-benar bisa dipenuhi. '
             'Detail konteks seperti nama desa atau pekerjaan khas bisa mengidentifikasi responden meski namanya disembunyikan.',
             'Mengklaim anonimitas padahal detail lokasi dan pekerjaan yang dicukit masih memungkinkan orang setempat menebak identitas informan.'),
            ('Beneficence dan non-maleficence',
             'Beneficence menuntut riset memberi manfaat yang dapat dipertanggungjawabkan, sedangkan non-maleficence menuntut risiko bagi responden ditekan serendah mungkin. '
             'Penilaian keduanya dilakukan sebelum riset dan ditinjau ulang selama berjalan. '
             'Risiko sosial seperti stigma dan masalah tenurial kerap lebih berbahaya daripada risiko fisik.',
             'Menilai risiko hanya dari sisi fisik, padahal kebocoran data lahan atau pendapatan dapat menimbulkan konflik sosial bagi responden.'),
            ('Partisipasi sukarela',
             'Partisipasi harus sukarela tanpa paksaan material maupun tekanan sosial, termasuk saat responden merasa wajib karena status peneliti di komunitas. '
             'Mahasiswa belajar mengenali bentuk tekanan halus seperti imbalan yang berlebihan atau harapan pimpinan setempat. '
             'Keterlibatan sukarela menjaga kualitas data sekaligus martabat responden.',
             'Memberi imbalan terlalu besar sehingga orang merasa wajib ikut, yang sebenarnya mengubah partisipasi sukarela menjadi keterlibatan yang terpaksa secara ekonomi.'),
            ('Do no harm dalam setting lapangan',
             'Prinsip tidak merugikan menuntut peneliti menghindari bahaya fisik, sosial, psikologis, dan ekonomi bagi responden maupun tim lapangan. '
             'Penilaian risiko dilakukan per kegiatan: wawancara topik sensitif, kunjungan malam, atau lokasi konflik lahan. '
             'Rencana tanggap masalah disiapkan sebelum turun lapangan.',
             'Melanjutkan wawancara topik sensitif meski informan terlihat gelisah, padahal kesejahteraan informan mengalahkan kebutuhan data.'),
         ]),
        ('Komunitas dan Kelompok Rentan',
         'Kelompok rentan dan komunitas adat menuntut perlindungan ekstra: izin berlapis, protokol komunitas, dan pengembalian hasil.',
         [
            ('Anak-anak dan responden dependen',
             'Responden anak dan orang yang bergantung pada peneliti atau institusi menuntut persetujuan orang tua atau wali disertai assent dari anak sendiri. '
             'Instrumen disesuaikan bahasa dan durasinya, dan kehadiran pendamping disediakan bila perlu. '
             'Ketimpangan kuasa membuat kemampuan menolak jauh lebih rendah sehingga perlindungan harus lebih ketat.',
             'Menganggap izin kepala sekolah otomatis menggantikan izin orang tua dan persetujuan anak itu sendiri, padahal ketiganya lapisan yang berbeda.'),
            ('Masyarakat adat dan pengetahuan indigenus',
             'Pengetahuan masyarakat adat tentang lahan, iklim, dan hutan bukan data bebas ambil: penggunaannya menuntut persetujuan komunitas dan pengakuan sumbernya. '
             'Mahasiswa belajar prinsip pengakuan kepemilikan pengetahuan tradisional dan berbagi manfaat bila data bernilai ekonomi. '
             'Penghormatan ini menjaga keberlanjutan hubungan riset dengan komunitas.',
             'Mencantumkan pengetahuan lokal sebagai data publik tanpa menyebut komunitas sumbernya, padahal atribusi adalah kewajiban etis dan kadang hukum.'),
            ('Protokol riset komunitas',
             'Protokol komunitas mengatur cara masuk, siapa yang ditemui lebih dulu, batas topik, dan bagaimana hasil dikembalikan sesuai kebiasaan setempat. '
             'Protokol berbeda antarkomunitas sehingga perlu digali melalui tokoh lokal sebelum kegiatan. '
             'Menghormati protokol membuka kerja sama jangka panjang bagi riset berikutnya.',
             'Memulai riset dengan mendatangi responden langsung sebelum bertemu tokoh komunitas, sehingga peneliti dianggap melanggar tata cara setempat.'),
            ('Izin penelitian dan izin lokal',
             'Izin penelitian resmi dari institusi dan pemerintah berjalan bersama izin lokal di tingkat desa, kawasan konservasi, atau institusi tempat riset. '
             'Mahasiswa belajar menyusun rangkaian izin yang lengkap dan menyimpan buktinya sepanjang riset. '
             'Izin juga menjadi sarana transparansi tentang tujuan riset kepada masyarakat.',
             'Memandang izin hanya urusan dokumen tanpa menyadari izin lokal adalah proses dialog yang menentukan kepercayaan komunitas terhadap riset.'),
            ('Resiprositas dan pengembalian hasil',
             'Resiprositas berarti riset memberi kembali: hasil disosialisasikan ke komunitas, salinan laporan diserahkan, atau keahlian dibagikan sesuai kebutuhan setempat. '
             'Mahasiswa merencanakan bentuk pengembalian sejak proposal, bukan sesudah riset selesai. '
             'Praktik ini mengubah hubungan riset dari ekstraktif menjadi kolaboratif.',
             'Menganggap sesi debriefing formalitas penutup, padahal pengembalian hasil yang bermakna harus dirancang sesuai kebutuhan komunitas.'),
         ]),
        ('Pelanggaran Integritas',
         'Integritas riset rusak lewat fabrikasi, falsifikasi, plagiarisme, dan manipulasi; semuanya dapat dikenali dan dicegah dengan disiplin proses.',
         [
            ('Fabrikasi dan falsifikasi',
             'Fabrikasi menciptakan data yang tidak pernah dikumpulkan, sedangkan falsifikasi mengubah data atau membuang titik yang tidak cocok dengan harapan. '
             'Keduanya merusak fondasi sains karena klaim kehilangan dasar bukti. '
             'Jejak data mentah yang disimpan rapi adalah pertahanan utama terhadap keduanya.',
             'Menganggap menghapus satu titik outlier agar hasil memenuhi harapan halus dan tidak berbahaya, padahal itu falsifikasi yang mengubah klaim ilmiah.'),
            ('Plagiarisme dan patchwriting',
             'Plagiarisme mengambil gagasan atau teks orang lain tanpa atribusi, sedangkan patchwriting menggabungkan potongan sumber dengan perubahan kata sedikit namun tanpa kutipan yang layak. '
             'Keduanya terdeteksi oleh pemeriksaan kemiripan dan merusak reputasi akademik. '
             'Solusinya adalah penguasaan parafrase dan sitasi yang disiplin.',
             'Mengira mengganti beberapa kata dari kalimat sumber sudah parafrase, padahal tanpa sitasi praktik ini tetap terhitung plagiarisme.'),
            ('Self-plagiarisme dan salami slicing',
             'Self-plagiarisme adalah memakai karya sendiri yang sudah terbit tanpa mengakui atau izin, sedangkan salami slicing memecah satu riset menjadi banyak artikel kecil untuk mengejar jumlah publikasi. '
             'Keduanya mengaburkan kontribusi riil dan membebani sistem publikasi. '
             'Etika penulis menuntut transparansi tentang status karya sebelumnya.',
             'Menganggap memakai ulang naskah skripsi sendiri untuk jurnal tanpa sepengetahuan editor bukan pelanggaran, padahal kewajiban pengungkapan tetap berlaku.'),
            ('Manipulasi citra dan data',
             'Manipulasi citra dan data mencakup penyuntingan gambar yang mengubah makna, penyesuaian sumbu grafik yang menyesatkan, dan seleksi data yang menipu pembaca. '
             'Standar penyajian menuntut gambar asli, penyesuaian yang diungkap, dan skala yang jujur. '
             'Dalam kartografi, pemilihan kelas dan simbologi juga dapat menyesatkan bila tidak jujur.',
             'Mengatur sumbu grafik atau kelas peta agar perbedaan terlihat lebih dramatis tanpa keterangan, sehingga pembaca menarik kesimpulan yang lebih besar dari data.'),
            ('Mendeteksi dan mencegah pelanggaran',
             'Deteksi memakai pemeriksaan kemiripan, audit data mentah, dan reproduksi analisis, sedangkan pencegahan dibangun lewat dokumentasi proses dan budaya jujur di tim. '
             'Mahasiswa belajar membaca tanda-tanda data yang terlalu rapi dan klaim yang tak berjejak. '
             'Pencegahan jauh lebih murah daripada konsekuensi setelah pelanggaran terbit.',
             'Menganggap pemeriksaan kemiripan cukup menangkap semua pelanggaran, padahal fabrikasi dan manipulasi data tidak terdeteksi oleh perangkat kemiripan.'),
         ]),
        ('Etika Kepengarangan dan Data',
         'Siapa penulis, siapa diakui, dan bagaimana data disimpan adalah pertanyaan etis yang menentukan keadilan antarpokerja dan keamanan responden.',
         [
            ('Kriteria dan urutan kepengarangan',
             'Kepengarangan dibenarkan bila ada kontribusi substantif pada desain, data, analisis, atau penulisan serta tanggung jawab atas isi karya. '
             'Urutan penulis mencerminkan besarnya kontribusi dan harus disepakati lebih awal. '
             'Mendaftarkan orang yang tidak berkontribusi atau menyingkirkan yang berkontribusi sama-sama pelanggaran.',
             'Menaruh nama dosen pembimbing sebagai pengarang utama tanpa kontribusi substantif, padahal penghormatan bukan dasar kepengarangan.'),
            ('Praktik pengakuan',
             'Pengakuan (acknowledgment) menyebut kontribusi yang tidak memenuhi ambang kepengarangan: asisten lapangan, pemberi izin, penyunting bahasa, dan sumber dana. '
             'Praktik ini menjaga keadilan apresiasi dan transparansi dana riset. '
             'Penyebutan harus disetujui orang yang diakui agar tidak membebani mereka tanggung jawab yang tidak diminta.',
             'Menulis ucapan terima kasih generik tanpa menyebut kontribusi spesifik, sehingga kontributor nyata tidak terkenal dan pemberi dana tidak transparan.'),
            ('Kepemilikan dan penyimpanan data',
             'Data riset dimiliki sesuai kesepakatan dengan komunitas dan institusi, dan penyimpanannya harus aman, terbackup, serta dapat diaudit. '
             'Mahasiswa belajar menyusun rencana manajemen data sederhana: penamaan, cadangan, dan batas akses. '
             'Data responden bukan milik pribadi yang bisa dipindah-pindahkan tanpa aturan.',
             'Menyimpan data wawancara di ponsel pribadi tanpa cadangan dan enkripsi, sehingga data hilang atau bocor saat perangkat berganti.'),
            ('Anonimisasi dan pembagian aman',
             'Anonimisasi menghapus pengenal langsung dan indirek sebelum data dibagikan, dan pembagian dilakukan dengan kesepakatan penggunaan yang jelas. '
             'Mahasiswa belajar menilai risiko reidentifikasi saat data gabungan dengan data lain. '
             'Praktik ini memungkinkan data tetap berguna bagi sains tanpa membahayakan responden.',
             'Membagikan data mentah berisi nama dan koordinat rumah untuk memudahkan peer review, padahal cukup versi anonim yang dilampirkan.'),
            ('Aturan retensi dan pembuangan',
             'Retensi mengatur berapa lama data disimpan sesuai kebijakan institusi dan janji kepada responden, sedangkan pembuangan dilakukan aman pada waktunya. '
             'Janji retensi dicantumkan dalam formulir persetujuan agar responden mengetahui nasib datanya. '
             'Kepatuhan pada aturan ini menunjukkan kesungguhan menjaga janji etis.',
             'Membuang seluruh data mentah setelah skripsi lulus padahal janji retensi dan kebijakan kampus menuntut penyimpanan lebih lama.'),
         ]),
        ('Etika Institusional dan Lingkungan',
         'Etika melampaui manusia: institusi, ekosistem, dan pengetahuan lokal juga menuntut tanggung jawab dalam riset geografi.',
         [
            ('Proses clearansi etika',
             'Clearansi etika adalah penelaahan protokol riset oleh komite etik sebelum pengumpulan data, mencakup risiko, persetujuan, dan perlindungan data. '
             'Mahasiswa belajar menyusun protokol lengkap dan mengikuti proses revisi yang diminta komite. '
             'Clearansi menjadi bukti formal bahwa riset dirancang bertanggung jawab.',
             'Mengajukan protokol etika setelah data terkumpul karena merasa risetnya tidak berisiko, padahal clearansi berfungsi justru sebelum lapangan.'),
            ('Institutional review boards',
             'Institutional Review Board (IRB) atau komite etik menilai proporsi risiko dan manfaat, mutu persetujuan, dan perlindungan kelompok rentan. '
             'Komposisi komite lintas disiplin memastikan penilaian tidak hanya teknis. '
             'Keputusan komite mengikat dan riset di luar protokol yang disetujui tidak sah.',
             'Mengubah prosedur lapangan secara besar tanpa mengajukan amandemen, sehingga riset berjalan di luar protokol yang telah disetujui komite.'),
            ('Etika riset lingkungan',
             'Riset lingkungan menuntut risiko kegiatan lapangan terhadap ekosistem dihitung: jejak kunjungan, pengambilan sampel, dan gangguan satwa. '
             'Mahasiswa belajar menyusun protokol sampel yang minimal dan sesuai perizinan kawasan. '
             'Tujuan riset konservasi tidak membenarkan kerusakan yang ditimbulkan proses risetnya.',
             'Menganggap pengambilan sampel bebas batas karena tujuan riset bagus, padahal di kawasan konservasi setiap pengambilan tunduk pada izin dan kuota.'),
            ('Pertimbangan ekosistem dan hewan',
             'Riset yang menyentuh hewan atau habitat kritis menuntut prinsip pengurangan, penggantian, dan penyempurnaan metode agar penderitaan dan gangguan minimum. '
             'Prosedur pengamatan menghindari musim sensitif seperti berbiak dan menjaga jarak aman. '
             'Pertimbangan ini melekat pada desain, bukan tambahan sesudahnya.',
             'Mendekati sarang atau kerumunan hewan demi foto dan data yang lebih baik, padahal gangguan pada musim berbiak dapat merusak populasi lokal.'),
            ('Menghormati sistem pengetahuan lokal',
             'Sistem pengetahuan lokal adalah hasil akumulasi pengalaman komunitas yang menuntut pengakuan, konsultasi, dan pembagian manfaat bila dipakai dalam riset. '
             'Mahasiswa dilatih memperlakukan informan ahli sebagai mitra berpengetahuan, bukan objek data. '
             'Penghormatan ini sekaligus meningkatkan mutu interpretasi fenomena wilayah.',
             'Menyebut pengetahuan lokal sebagai kepercayaan yang kalah dari sains, padahal pengetahuan itu sumber data penting yang perlu diintegrasikan dengan metodologi yang benar.'),
         ]),
        ('Etika Publikasi dan AI',
         'Etika penutup mengatur publikasi: standar COPE, venue yang sah, dan penggunaan AI yang transparan sepanjang siklus riset.',
         [
            ('Pedoman COPE',
             'COPE menyediakan alur tindak lanjut untuk masalah etika publikasi: plagiarisme, kepengarangan fiktif, dan penarikan artikel. '
             'Penulis yang memahami COPE tahu hak dan kewajibannya saat terjadi sengketa editorial. '
             'Standar ini menjadi bahasa bersama komunitas publikasi dunia.',
             'Menganggap masalah etika publikasi hanya urusan editor, padahal penulis wajib melaporkan dugaan masalah dan ikut menyelesaikannya.'),
            ('Jurnal predator dan venue',
             'Jurnal predator menerima naskah cepat tanpa review sungguhan demi biaya publikasi dan merusak reputasi penulis. '
             'Mahasiswa dilatih menilai venue: proses review, indeksasi, dewan editor yang nyata, dan kesesuaian topik. '
             'Biaya publikasi yang masuk akal tidak menggantikan mutu proses editorial.',
             'Menganggap semakin cepat dan murah diterima berarti jurnal bagus, padahal ciri utama jurnal predator adalah janji terbit kilat tanpa review.'),
            ('Penggunaan alat AI yang bertanggung jawab',
             'Alat AI dapat membantu penyuntingan, terjemahan, dan eksplorasi data, tetapi tidak boleh menggantikan penilaian ilmiah atau membuat data fiktif. '
             'Mahasiswa menetapkan batas penggunaan per tahap riset dan memverifikasi setiap keluaran AI terhadap sumber primer. '
             'Tanggung jawab akhir atas isi naskah tetap sepenuhnya milik penulis manusia.',
             'Meminta AI menulis data atau kutipan lalu menyalinnya tanpa verifikasi, padahal keluaran AI dapat berupa informasi yang tidak pernah ada.'),
            ('Pengungkapan bantuan AI',
             'Penggunaan AI yang berkontribusi pada naskah diungkapkan secara terbuka pada bagian yang ditentukan jurnal atau pedoman kampus. '
             'Pengungkapan mencakup jenis alat dan kegunaannya sehingga pembaca menilai proses penulisan dengan adil. '
             'Ketidakingkapan dianggap pelanggaran publikasi yang serius.',
             'Menyembunyikan penggunaan AI penulisan karena merasa malu, padahal pengungkapan yang jujur justru menjadi standar baru komunitas ilmiah.'),
            ('Etika sepanjang siklus riset',
             'Etika bukan tahapan tunggal di awal riset: prinsip yang sama mengikat perencanaan, pengumpulan data, analisis, publikasi, hingga pengarsipan data. '
             'Mahasiswa memetakan titik keputusan etis di setiap tahap dan menyiapkan jawabannya. '
             'Pandangan siklus ini mencegah etika dicatut hanya saat mengurus izin.',
             'Memisahkan etika dari metodologi seolah dua bab berbeda, padahal keputusan metode seperti desain sampel dan pelaporan hasil juga keputusan etis.'),
         ]),
    ],
    practicalExercises=[
        {
            'title': 'Workshop formulir persetujuan',
            'task': 'Menyusun lembar informasi riset dan formulir persetujuan berbahasa sederhana untuk satu topik riset desa, lalu saling menelaah: apakah risiko, hak berhenti, dan jaminan data dijelaskan jelas.',
        },
        {
            'title': 'Lab deteksi plagiarisme',
            'task': 'Membandingkan tiga versi teks (kutipan langsung, patchwriting, parafrase benar) melalui perangkat kemiripan, menganalisis laporannya, lalu menulis ulang versi bermasalah menjadi parafrase beratribusi yang layak.',
        },
        {
            'title': 'Latihan adjudikasi kasus etika',
            'task': 'Memperdebatkan tiga kasus etika berdasarkan kerangka Belmont dan COPE: kasus manipulasi data, sengketa kepengarangan, dan penggunaan AI tanpa pengungkapan, lalu menyusun putusan berargumentasi kelompok.',
        },
        {
            'title': 'Kunjungan izin komunitas',
            'task': 'Bersama kelompok, menyusun alur permaklum ke pemimpin setempat untuk riset simulasi, merancang kalimat penjelasan riset yang mudah dipahami, dan menyusun rencana pengembalian hasil kepada komunitas.',
        },
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan perbedaan kerahasiaan dan anonimitas serta jaminan mana yang realistis ditawarkan riset wawancara di desa kecil.', 'type': 'konsep'},
        {'q': 'Sebuah tim menemukan 12 dari 100 data tidak mendukung hipotesis dan memutuskan menghapusnya sebelum analisis. Klasifikasikan pelanggaran ini, jelaskan dampaknya, dan tawarkan langkah yang benar.', 'type': 'numerik'},
        {'q': 'Mengapa riset di komunitas masyarakat adat menuntut izin berlapis? Uraikan rangkaian izin administratif dan sosial beserta isinya.', 'type': 'esai'},
        {'q': 'Bagaimana standar penggunaan alat AI dalam penulisan akademik? Susun pernyataan pengungkapan yang layak untuk sebuah naskah yang memakai AI penyuntingan bahasa.', 'type': 'esai'},
        {'q': 'Seorang dosen ingin ditambahkan sebagai penulis pada artikel mahasiswa meski tidak berkontribusi. Analisis kasus ini dengan kriteria kepengarangan dan usulkan penyelesaiannya.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Mengumpulkan data sebelum clearansi etika dan izin komunitas diperoleh sehingga seluruh data berisiko dinyatakan tidak sah.',
        'Menghapus atau mengubah titik data agar hasil mendukung hipotesis, yang merupakan falsifikasi berat.',
        'Mengganti kata demi kata dari sumber tanpa sitasi dan mengira itu parafrase yang sah.',
        'Menaruh penulis kehormatan atau menyingkirkan kontributor nyata dari daftar kepengarangan.',
        'Memakai alat AI untuk menghasilkan kutipan, referensi, atau data tanpa verifikasi dan tanpa pengungkapan.',
    ],
    conceptualSummary=(
        'Etika penelitian menegaskan bahwa cara memperoleh pengetahuan sama pentingnya dengan isi pengetahuan itu sendiri. '
        'Prinsip persetujuan, kerahasiaan, dan menghindari kerugian melindungi responden, sementara izin berlapis dan protokol komunitas menghormati konteks sosial Indonesia. '
        'Integritas data dan publikasi dijaga dengan menolak fabrikasi, falsifikasi, plagiarisme, dan manipulasi penyajian. '
        'Kepengarangan yang adil, manajemen data yang aman, dan pengungkapan AI menjaga kepercayaan terhadap peneliti individual maupun institusi. '
        'Akhirnya, etika dipahami sebagai komitmen sepanjang siklus riset yang menjadikan karya ilmiah layak dipercaya dan bermanfaat bagi masyarakat.'
    ),
    competenciesId=[
        'Menerapkan informed consent dan kerahasiaan dalam kerja lapangan',
        'Mengikuti persyaratan izin dan protokol komunitas di Indonesia',
        'Mengenali dan menghindari fabrikasi, falsifikasi, serta plagiarisme',
        'Mengelola data, kepengarangan, dan publikasi secara etis',
        'Menggunakan alat AI secara bertanggung jawab dengan pengungkapan yang jelas',
    ],
    finalCompetency=(
        'Mahasiswa mampu merancang dan melaksanakan riset dengan integritas utuh: melindungi responden dan komunitas, menjaga kejujuran data, dan mengikuti standar etika publikasi serta penggunaan AI.'
    ),
)
