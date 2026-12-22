# -*- coding: utf-8 -*-
from builder_6g import build

build(
    code='J-08',
    nameId='Survei dan Pemetaan Lapangan',
    descriptionId=(
        'Survei dan Pemetaan Lapangan membangun keterampilan praktis kerja lapangan kegeografian dari perencanaan hingga pemrosesan data. '
        'Mahasiswa belajar menyusun perizinan penelitian, penilaian risiko keselamatan, dan logistik sebelum turun lapangan. '
        'Teknik pengamatan seperti jalan transek, kisi-kisi observasi, dan sketsa lapangan dilatih sebagai fondasi pengenalan wilayah. '
        'Kemampuan pengukuran tradisional dikembangkan melalui traverse kompas, pengukuran rantai dan meteran, serta levelling diferensial dengan libella otomatik. '
        'Materi berlanjut ke instrumen modern: tacheometri, total station dengan EDM, hingga metode lapangan GNSS dari GPS genggam sampai RTK. '
        'Mata kuliah juga mencakup survei rumah tangga dan pertanian serta alat pendekatan partisipatif (PRA), lalu menutupnya dengan pencatatan, transfer, dan digitasi data lapangan ke dalam GIS.'
    ),
    deepIntroduction=(
        'Kerja lapangan adalah identitas kegeografian yang membedakannya dari banyak disiplin lain: tidak ada peta, model, atau analisis yang dapat menggantikan pemahaman yang lahir dari pengamatan langsung di wilayah yang dikaji. '
        'Namun kerja lapangan yang baik bukan sekadar pergi ke lokasi; ia adalah operasi yang direncanakan, mulai dari izin penelitian yang sah, penilaian risiko keselamatan, daftar peralatan yang lengkap, hingga protokol menghormati komunitas setempat. '
        'Keterampilan mengamati juga perlu dibingkai secara metodologis, karena apa yang dilihat dan dicatat oleh peneliti ditentukan oleh kerangka observasi yang ia bawa: jalan transek mengungkap gradien permukaan, sementara kisi-kisi observasi mengungkap pola kegiatan yang berulang.'
        '\n\n'
        'Pengukuran lapangan berdiri di atas tradisi geodesi yang panjang. Traverse kompas dan pengukuran meteran masih relevan karena melatih pemahaman fundamental tentang sudut, jarak, dan galat, sebelum mahasiswa berpindah ke libella, tacheometri, total station, dan GNSS. '
        'Pada tahap ini mahasiswa memahami bahwa setiap pengukuran membawa galat yang dapat dianalisis dan disesuaikan, misalnya melalui koreksi galat penutupan traverse atau levelling. '
        'Dengan memadukan instrumen modern dan alat partisipatif seperti PRA, mata kuliah ini menempatkan pemetaan bukan hanya sebagai teknologi, melainkan sebagai praktik sosial yang melibatkan masyarakat, sebagaimana tradisi observasi lapangan dan studi kasus wilayah dalam kegeografian Indonesia.'
    ),
    objectivesId=[
        'Merencanakan kerja lapangan yang diizinkan, aman, dan didukung logistik memadai',
        'Melaksanakan teknik observasi, jalan transek, dan sketsa pemetaan lapangan',
        'Melakukan survei kompas, rantai, meteran, dan levelling dengan benar',
        'Mengoperasikan total station dan peralatan GNSS untuk pemetaan lapangan',
        'Menerapkan alat PRA dan mengelola alur data lapangan sampai digitasi ke GIS',
    ],
    prerequisitesId=['Kartografi', 'Dasar-Dasar GIS', 'Metodologi Penelitian Geografi'],
    conceptsId=[
        {'term': 'Traverse', 'en': 'Traverse', 'def': 'Rangkaian garis ukur antartitik dengan pengukuran sudut dan jarak yang membentuk poligon sebagai kerangka pemetaan.'},
        {'term': 'Levelling diferensial', 'en': 'Differential levelling', 'def': 'Pengukuran beda tinggi antartitik secara beruntun menggunakan libella dan batang ukur untuk menetapkan elevasi.'},
        {'term': 'Benchmark', 'en': 'Benchmark', 'def': 'Titik acuan tinggi yang koordinat elevasinya diketahui dan stabil, dipakai sebagai pangkal pengukuran levelling.'},
        {'term': 'Tacheometri', 'en': 'Tacheometry', 'def': 'Teknik penentuan jarak dan beda tinggi secara cepat dari pembacaan pada batang ukur tanpa pengukuran langsung bertahap.'},
        {'term': 'Total station dan EDM', 'en': 'Total station and EDM', 'def': 'Instrumen gabungan teodolit elektronik dan pengukur jarak elektronik yang merekam sudut dan jarak secara digital.'},
        {'term': 'RTK', 'en': 'Real-Time Kinematic', 'def': 'Teknik GNSS kinematik waktu-nyata yang memakai koreksi stasiun acuan untuk mencapai akurasi posisi sentimeter.'},
        {'term': 'PRA', 'en': 'Participatory Rural Appraisal', 'def': 'Kumpulan alat pembelajaran partisipatif seperti transek, kalender musiman, dan peta sumber daya untuk menggali pengetahuan masyarakat desa.'},
        {'term': 'Jalan transek', 'en': 'Transect walk', 'def': 'Penelusuran jalur lintas wilayah bersama informan untuk mengamati perubahan tata guna, fisik, dan penggunaan lahan secara berurutan.'},
        {'term': 'Sketsa lapangan', 'en': 'Field sketch', 'def': 'Gambar tangan yang merekam susunan objek, arah, dan detail penting lokasi sebagai pelengkap data pengukuran.'},
    ],
    theoriesId=[
        'Teori perambatan galat (error propagation): menjelaskan bagaimana galat pengukuran sudut dan jarak merambat dan menumpuk sepanjang rangkaian traverse atau levelling.',
        'Penyesuaian kuadrat terkecil (least squares adjustment): menyediakan kerangka matematis untuk mendistribusikan galat penutupan secara adil ke seluruh pengukuran.',
        'Dasar datum dan elipsoid geodetik: menjelaskan mengapa koordinat dan tinggi lapangan harus dirujuk pada sistem acuan tertentu seperti datum nasional.',
        'Prinsip triangulasi pengukuran: menjelaskan bagaimana sudut terukur pada segitiga dapat menggantikan pengukuran jarak langsung untuk membangun jaringan titik.',
    ],
    applicationsId=[
        'Peta dasar desa dari data traverse untuk kebutuhan perencanaan desa',
        'Rencana kontur cekungan kecil untuk pengelolaan air dan drainase',
        'Survei rumah tangga dengan petak lahan terhubung posisi GPS',
        'Atlas sumber daya desa hasil sesi PRA bersama masyarakat',
    ],
    indonesiaExamples=[
        {
            'title': 'Levelling presisi pemantauan penurunan muka tanah',
            'location': 'Pesisir utara Jakarta dan Semarang',
            'detail': 'Badan Informasi Geospasial dan instansi terkait menjalankan kampanye levelling presisi tinggi pada benchmark di pesisir utara Jawa untuk memantau penurunan muka tanah. '
                      'Jaringan benchmark yang diukur beruntun tahun demi tahun menjadi dasar memahami laju amblesan dan merancang penanganannya. '
                      'Kasus ini menunjukkan relevan langsung teknik levelling diferensial terhadap masalah lingkungan perkotaan Indonesia.',
        },
        {
            'title': 'Pengukuran bidang tanah program PTSL',
            'location': 'Kantor pertanahan di berbagai kabupaten/kota',
            'detail': 'Program Pendaftaran Tanah Sistematis Lengkap (PTSL) yang dijalankan Kementerian ATR/BPN menuntut pengukuran bidang tanah di lapangan oleh petugas juru ukur. '
                      'Pengukuran memadukan pengambilan titik bidang dengan alat GPS jenerasi baru serta pemeriksaan fisik batas di lapangan. '
                      'Praktik ini memperlihatkan peran teknik survei lapangan bagi kepastian hukum pertanahan di Indonesia.',
        },
        {
            'title': 'Pemetaan partisipatif wilayah masyarakat adat',
            'location': 'Desa-desa adat di Sumatera, Kalimantan, dan Maluku',
            'detail': 'Organisasi pendamping seperti jaringan registrasi wilayah adat memfasilitasi masyarakat menggambar peta sumber daya, perbatasan wilayah, dan zona adat melalui sketsa partisipatif dan jalan transek. '
                      'Hasil sketsa kemudian didigitasi menjadi peta digital yang dipakai dalam proses pengakuan hutan adat. '
                      'Contoh ini menegaskan bahwa teknik pemetaan lapangan berpadu langsung dengan alat PRA dan protokol komunitas.',
        },
        {
            'title': 'Pendataan rumah tangga pertanian Sensus Pertanian BPS',
            'location': 'Desa sampel di seluruh Indonesia',
            'detail': 'Dalam Sensus Pertanian, enumerator BPS mendatangi rumah tangga pertanian di blok sensus yang terpilih dengan perangkat data elektronik. '
                      'Pendataan mencakup wawancara kuesioner dan pencatatan letak serta kondisi petak lahan usaha tani. '
                      'Kegiatan ini menjadi gambaran nyata survei rumah tangga yang terhubung data lokasi pada skala nasional.',
        },
    ],
    internationalExample=(
        'Di Belanda, institusi kadaster nasional dan badan pengelola air menjaga jaringan tinggi NAP melalui levelling presisi yang dilakukan berulang di seluruh negeri. '
        'Contoh ini memperlihatkan bagaimana disiplin levelling diferensial dan penyesuaian galat menjadi tulang punggung sistem data spasial nasional yang matang.'
    ),
    topicsContent=[
        ('Perencanaan Kerja Lapangan',
         'Keberhasilan kerja lapangan ditentukan jauh sebelum peneliti berangkat: izin, keselamatan, logistik, anggaran, dan cara masuk ke komunitas harus disiapkan.',
         [
            ('Izin penelitian (izin penelitian)',
             'Izin penelitian adalah dokumen resmi yang mengesahkan peneliti melakukan kegiatan di suatu wilayah, lazim diterbitkan lembaga pendidikan, pemerintah daerah, atau instansi pengelola kawasan. '
             'Prosesnya meliputi permohonan berbasis proposal, surat pengantar, dan permaklum kepada pihak setempat sebelum kegiatan dimulai. '
             'Izin yang rapi melindungi peneliti sekaligus menjaga kepercayaan masyarakat terhadap lembaga akademik.',
             'Menganggap surat pengantar kampus cukup untuk semua lokasi, padahal banyak instansi dan desa menuntut izin tambahan sesuai status kawasan.'),
            ('Keselamatan dan penilaian risiko',
             'Penilaian risiko mengidentifikasi potensi bahaya lapangan seperti medan berbahaya, cuaca, hewan, atau konflik sosial, lalu menetapkan langkah pencegahan dan rencana tanggap darurat. '
             'Mahasiswa belajar menyusun daftar periksa keselamatan, meneruskan rencana perjalanan kepada pihak luar, dan menentukan batas kapan kegiatan harus dihentikan. '
             'Keselamatan adalah tanggung jawab profesional, bukan tambahan opsional.',
             'Menganggap kecelakaan lapangan jarang terjadi sehingga penilaian risiko hanya formalitas, padahal keputusan sederhana seperti jam berangkat dapat menentukan keselamatan.'),
            ('Logistik dan daftar peralatan',
             'Daftar peralatan disusun dari kebutuhan metode: alat ukur, alat pencatat, daya cadangan, perlengkapan medis, dan perlengkapan bertahan di lapangan. '
             'Logistik mencakup transportasi, akomodasi, aliran informasi, dan rencana cadangan ketika alat rusak atau cuaca buruk. '
             'Daftar yang disiplin mengurangi pemborosan waktu dan menjaga kelangsungan pengukuran.',
             'Menyusun daftar peralatan dari ingatan tanpa uji coba di lapangan, sehingga alat penting seperti baterai cadangan atau papan tulis lapangan tertinggal.'),
            ('Penganggaran kampanye lapangan',
             'Anggaran lapangan memuat biaya transportasi, konsumsi, upah bantuan lapangan, sewa alat, dan cadangan untuk keadaan tak terduga. '
             'Mahasiswa belajar menaksir biaya per hari lapangan dan menyelaraskan jumlah lokasi dengan dana yang tersedia. '
             'Kampanye yang dianggarkan realistis lebih mampu diselesaikan daripada rencana besar tanpa dukungan biaya.',
             'Menganggarkan hanya biaya transportasi dan mengabaikan biaya jeda cuaca, perbaikan alat, atau perpanjangan masa tunggu data.'),
            ('Protokol memasuki komunitas',
             'Protokol memasuki komunitas menuntut perkenalan melalui tokoh setempat, permaklum tujuan riset, dan kesepakatan tentang waktu serta cara pengambilan data. '
             'Peneliti belajar menghormati norma lokal, menyediakan balik informasi, dan menetapkan batas interaksi yang sopan. '
             'Pintu masuk komunitas yang baik menentukan keterbukaan informan sepanjang kerja lapangan.',
             'Menganggap izin resmi dari kantor pemerintah menggantikan izin sosial, padahal kesepakatan dengan tokoh komunitas yang menentukan kenyamanan lapangan.'),
         ]),
        ('Teknik Observasi',
         'Observasi yang terstruktur mengubah penglihatan menjadi data: jalur, kisi-kisi, sketsa, foto, dan catatan membentuk satu sistem dokumentasi.',
         [
            ('Jalan transek',
             'Jalan transek adalah penelusuran jalur tetap melintasi wilayah untuk mengamati perubahan tata guna, kondisi fisik, dan kegiatan manusia secara berurutan. '
             'Mahasiswa memilih arah transek yang menyentuh variasi utama wilayah, mencatat titik perubahan beserta posisinya, dan melengkapi catatan dengan foto serta sketsa. '
             'Teknik ini efektif untuk pengenalan cepat dan pemilihan lokasi pengukuran lanjutan.',
             'Menganggap transek boleh berbelok sesuai selera di tengah jalan, padahal jalur perlu ditetapkan sebelumnya agar hasil antartransek dapat dibandingkan.'),
            ('Kisi-kisi dan jadwal observasi',
             'Kisi-kisi observasi menetapkan kategori perilaku atau kondisi yang dicatat, sedangkan jadwal menentukan kapan dan berapa lama pengamatan dilakukan. '
             'Struktur ini mengurangi bias pemilihan dan membuat frekuensi kegiatan dapat dihitung. '
             'Jadwal yang mempertimbangkan variasi waktu, misalnya hari kerja dan akhir pekan, menghasilkan potret yang lebih jujur.',
             'Mencatat hanya kejadian yang menarik perhatian, sehingga data observasi condong pada insiden langka dan kehilangan pola rutin yang sebenarnya dominan.'),
            ('Sketsa lapangan dan anotasi',
             'Sketsa lapangan merekam susunan objek, arah pandang, dan hubungan spasial yang sulit ditangkap kata-kata. '
             'Mahasiswa berlatih menggambar dengan garis sederhana, simbol, panah utara, dan anotasi bertanggal. '
             'Sketsa yang disiplin menjadi pemandu ketika foto atau koordinat perlu dilengkapi konteks.',
             'Menggambar sketsa tanpa panah utara dan tanggal, sehingga orientasi dan waktu pengamatan hilang saat data diolah kembali.'),
            ('Standar dokumentasi foto',
             'Dokumentasi foto standar memakai penomoran, pencatatan posisi dan arah bidikan, serta pengaturan yang konsisten antarpotret. '
             'Foto disertai keterangan siapa, apa, di mana, dan kapan sehingga dapat dirujuk dalam laporan. '
             'Standar menjaga foto tetap bermakna ketika jumlahnya bertambah ratusan berkas.',
             'Menumpuk foto tanpa nama berkas dan keterangan, sehingga saat penyusunan laporan tidak ada yang yakin lokasi dan arah bidikan setiap foto.'),
            ('Sistem pencatatan',
             'Sistem pencatatan menetapkan format buku lapangan, penomoran halaman, pemisahan fakta dan tafsiran, serta cadangan salinan harian. '
             'Catatan yang rapi menjadi bukti primer yang dapat diperiksa ulang dan melindungi data bila perangkat elektronik gagal. '
             'Konsistensi format memudahkan pemindahan catatan ke basis data digital.',
             'Mencampur catatan faktual dengan opini tanpa pembedaan, sehingga saat analisis sulit memisahkan pengamatan dari penilaian pribadi.'),
         ]),
        ('Survei Kompas, Rantai, dan Meteran',
         'Survei klasik melatih fondasi pengukuran: sudut kompas, jarak tape, dan pembentukan traverse tertutup sebagai kerangka peta dasar.',
         [
            ('Azimut kompas dan deklinasi',
             'Azimut adalah sudut arah dari utara yang terukur dengan kompas, sedangkan deklinasi magnetik adalah koreksi antara utara magnet dan utara sejati pada lokasi tertentu. '
             'Mahasiswa belajar membaca bearing maju dan mundur serta menerapkan koreksi deklinasi sebelum plotting. '
             'Ketelitian kompas memadai untuk peta dasar skala kecil namun perlu dipahami batasannya.',
             'Membaca bearing kompas tanpa mengoreksi deklinasi magnetik, sehingga seluruh arah pada lembar plotting bergeser dari posisi sejati.'),
            ('Prosedur traverse tertutup',
             'Traverse tertutup adalah rangkaian titik ukur yang kembali ke titik awal, memungkinkan penilaian galat penutupan sudut dan jarak. '
             'Prosedurnya meliputi penetapan titik stasiun, pengukuran bearing dan jarak beruntun, lalu perhitungan galat sebelum plotting. '
             'Traverse tertutup menjadi kerangka kerja pemetaan detail di wilayah tanpa titik pengendalian mapan.',
             'Menganggap traverse terbuka lebih praktis dan cukup, padahal tanpa penutupan poligon galat pengukuran tidak dapat dikenali dan dikoreksi.'),
            ('Pengukuran rantai dan meteran',
             'Pengukuran jarak dengan meteran atau pita menuntut ketegekan tali, penandaan arah dengan ranging pole, dan pencatatan panjang parsial pada medan beratap atau berbukit. '
             'Mahasiswa berlatih pasangan tukang ukur: satu memegang nol, satu menggerakkan ujung pita, dengan komunikasi yang disiplin. '
             'Teknik sederhana ini tetap dipakai untuk detail halaman, petak sawah, dan ruang sempit.',
             'Menarik pita ukur kendur atau melintasi permukaan miring tanpa koreksi, sehingga jarak yang tercatat lebih panjang atau lebih pendek dari kenyataan.'),
            ('Survei offset dan detail',
             'Survei offset menetapkan jarak dan arah tegak lurus dari garis traverse ke objek detail seperti bangunan, jalan, dan pohon. '
             'Mahasiswa belajar memilih panjang offset yang efisien dan mencatatan titik detail dalam tabel sistematis. '
             'Cara ini menghubungkan kerangka traverse dengan isi peta yang sebenarnya.',
             'Mencatat detail tanpa titik acuan offset yang jelas, sehingga objek di lembar plotting melayang tanpa kaitan dengan garis traverse.'),
            ('Plotting lembar traverse',
             'Plotting memindahkan bearing dan jarak hasil ukur ke lembar peta dengan skala tetap menggunakan busur, penggaris, atau perangkat digital. '
             'Galat penutupan yang tersisa disesuaikan dengan metode grafik sederhana sebelum detail digambar. '
             'Lembar traverse yang bersih menjadi peta dasar untuk tata guna lahan dan analisis lanjutan.',
             'Mulai plotting sebelum galat penutupan dihitung, sehingga poligon terakhir tidak bertemu titik awal dan lembar harus digambar ulang.'),
         ]),
        ('Levelling',
         'Levelling menetapkan beda tinggi antartitik secara presisi, dasar pembuatan kontur, perencanaan drainase, dan pemantauan penurunan tanah.',
         [
            ('Libella dumpy dan otomatik',
             'Libella dumpy menuntut pemasantian manual pada tiga sekrup, sedangkan libella otomatik mengandalkan kompensator internal untuk garis pandang mendatar. '
             'Mahasiswa mempelajari bagian instrumen, pemasangan di tripod, dan pemeriksaan awal sebelum pengukuran. '
             'Pemilihan jenis libella memengaruhi kecepatan kerja di lapangan.',
             'Menganggap libella otomatik tidak perlu diperiksa sama sekali, padahal kompensator tetap perlu diuji berkala agar garis pandang benar-benar mendatar.'),
            ('Prosedur levelling diferensial',
             'Levelling diferensial mengukur beda tinggi beruntun antara benchmark dan titik tujuan melalui stasiun bertahap dengan batang ukur mundur dan maju. '
             'Jarak pandang depan dan belakang dijaga seimbang untuk menekan galat kurva dan refraksi. '
             'Prosedur yang disiplin menghasilkan beda tinggi yang dapat diaudit ulang.',
             'Mengatur jarak pandang depan jauh lebih besar daripada jarak pandang belakang, sehingga galat sistematis masuk ke beda tinggi yang tercatat.'),
            ('Metode rise-and-fall dan height of instrument',
             'Metode rise-and-fall menghitung naik atau turun antarbatang ukur secara langsung, sedangkan metode height of instrument mencatat tinggi garis pandang lalu menurunkan tinggi setiap titik. '
             'Keduanya membawa pemeriksaan aritmetika internal pada lembar catatan lapangan. '
             'Mahasiswa memahami kapan masing-masing lebih praktis dipakai.',
             'Menghitung ulang lembar levelling hanya saat pembahasan akhir, padahal pemeriksaan penjumlahan harus dilakukan di lapangan sebelum tim meninggalkan lokasi.'),
            ('Penetapan benchmark',
             'Benchmark adalah titik acuan tinggi yang ditandai permanen dan dirujuk ke datum elevasi nasional bila memungkinkan. '
             'Mahasiswa belajar memilih lokasi stabil, menandai titik, mendokumentasikan letaknya, dan menetapkan elevasi sementara dari acuan terdekat. '
             'Benchmark yang terdokumentasi baik memudahkan kampanye ukur berikutnya.',
             'Menandai benchmark pada objek yang bergerak seperti akar pohon atau pagar tanpa pondasi, sehingga acuan tinggi bergeser tanpa disadari.'),
            ('Penyesuaian galat penutupan',
             'Galat penutupan adalah selisih antara beda tinggi terukur dan beda tinggi yang diketahui atau nilai nol pada jalur melingkar. '
             'Nilai galat dibandingkan dengan batas toleransi, lalu disebarkan proporsional ke seluruh pengukuran bila masih dapat diterima. '
             'Koreksi ini menjaga konsistensi elevasi antar titik pada rencana kontur.',
             'Langsung memakai beda tinggi mentah tanpa memeriksa galat penutupan, sehingga kontur hasil kerja bergeser dan saling bertentangan antarjalur.'),
         ]),
        ('Instrumen Modern',
         'Instrumen elektronik mempercepat pengukuran dan menghubungkan lapangan langsung ke GIS, namun tetap menuntut disiplin pemasangan dan pemeriksaan.',
         [
            ('Prinsip tacheometri',
             'Tacheometri menentukan jarak dan beda tinggi dari pembacaan tiga garis pada batang ukur melalui hubungan geometris konstanta instrumen. '
             'Teknik ini mempercepat pemotretan titik banyak pada survei lahan berbukit. '
             'Mahasiswa memahami bahwa tacheometri menuju presisi tinggi dengan kecepatan kerja yang menopang pemetaan detail.',
             'Menganggap pembacaan tacheometri tidak memerlukan pengaturan tinggi instrumen dan titik acuan, padahal kesalahan acuan merambat ke semua titik yang dibaca.'),
            ('Pemasantian total station dan EDM',
             'Total station memadukan pengukuran sudut elektronik dan pengukur jarak EDM, dengan pemasantian pada titik known dan orientasi azimut sebelum pemotretan titik. '
             'Mahasiswa belajar memasang stasiun, memasukkan koordinat acuan, mengukur titik balik, dan menutup pembuktian sebelum lanjut. '
             'Hasil ukur tersimpan digital dan siap diunduh.',
             'Memasantian total station hanya pada satu titik tanpa orientasi ke titik kedua, sehingga seluruh koordinat hasil ukur salah orientasi secara sistematis.'),
            ('Praktik GPS genggam',
             'GPS genggam memberi posisi koordinat cepat untuk titik-titik survei umum dengan akurasi beberapa meter. '
             'Mahasiswa mempelajari pengaturan datum dan format koordinat, pemerataan waktu penyambungan satelit, serta praktik penandaan titik di lapangan. '
             'Alat ini efektif untuk inventarisasi, bukan untuk pengukuran bidang yang menuntut presisi tinggi.',
             'Menganggap akurasi GPS genggam sama dengan alat presisi, padahal titik bidang tanah yang diambil dengan GPS genggam tidak layak untuk pengukuran bidang pertanahan.'),
            ('Konsep RTK dan DGPS',
             'RTK memperbaiki posisi waktu-nyata dengan koreksi dari stasiun acuan berjarak terkendali, sedangkan DGPS memakai koreksi yang lebih umum untuk akurasi meter sampai submeter. '
             'Mahasiswa mempelajari prinsip koreksi fase pembawa, jarak efektif ke acuan, dan tanda-tanda kehilangan fix di lapangan. '
             'Teknik ini membawa akurasi sentimeter ke pengukuran bidang tanah dan pemetaan detail.',
             'Menganggap RTK bekerja sempurna di semua tempat, padahal kanopi pepohonan, bangunan, dan jarak acuan yang jauh dapat membuat fix hilang tanpa terlihat pada layar.'),
            ('Unduh data dan impor ke GIS',
             'Data hasil instrumen diunduh, diberi nama dan metadata sederhana, lalu diimpor ke GIS untuk diperiksa, disunting, dan diolah menjadi peta. '
             'Mahasiswa menelusuri alur berkas dari lapangan ke basis data, termasuk penyeragaman datum dan proyeksi dengan data lain. '
             'Alur yang tertata menjaga data lapangan tetap dapat dilacak sampai produk akhir.',
             'Mengunduh data tanpa mencatat tanggal, nama proyek, dan proyeksi, sehingga berkas hasil ukur tidak dapat dipadukan dengan data GIS lain.'),
         ]),
        ('Survei Rumah Tangga dan PRA',
         'Survei sosial dan alat partisipatif memadukan data lokasi dengan pengetahuan masyarakat, lalu semua hasil didigitasi untuk analisis.',
         [
            ('Ronde kuesioner rumah tangga',
             'Ronde kuesioner mengunjungi rumah tangga sampel untuk menggali informasi demografi, mata pencaharian, dan kondisi aset dengan tetap menjaga kesopanan dan privasi. '
             'Mahasiswa berlatih memperkenalkan diri, memandu jawaban tanpa mengarahkan, dan menutup kunjungan dengan rapi. '
             'Kualitas data survei sangat bergantung pada sikap dan konsistensi enumerator.',
             'Membaca pertanyaan dengan intonasi mengarahkan, sehingga jawaban informan condong memenuhi harapan enumerator alih-alih keadaan sebenarnya.'),
            ('Pengukuran petak pertanian',
             'Pengukuran petak menetapkan letak dan luas lahan usaha dengan langkah jejak, meteran, atau penerima GNSS sesuai kebutuhan akurasi. '
             'Mahasiswa mencatat bentuk petak, tata guna, dan tanda batas fisik yang berlaku di lapangan. '
             'Data petak yang terhubung lokasi memungkinkan analisis spasial usaha tani.',
             'Mengukur petak tidak beraturan seolah persegi, padahal luas petak tidak beraturan harus dihitung dengan metode yang sesuai bentuknya.'),
            ('Alat PRA: transek, kalender musiman, peta sumber daya',
             'Alat PRA seperti jalan transek bersama warga, kalender musiman, dan peta sumber daya menggali pengetahuan lokal secara terstruktur dan visual. '
             'Mahasiswa menjadi fasilitator yang memandu warga menggambar, menyusun urutan waktu, dan mengelompokkan sumber daya. '
             'Hasilnya memotret sistem penghidupan desa dari sudut pandang penduduknya sendiri.',
             'Menjadikan sesi PRA sebagai wawancara satu arah kepada kepala desa saja, padahal kekuatan PRA justru pada partisipasi warga lintas kelompok.'),
            ('Sketsa peta partisipatif',
             'Sketsa peta partisipatif memadukan pengetahuan warga tentang batas wilayah, lahan penting, dan tempat konflik ke dalam gambar bersama di atas kertas atau tanah. '
             'Mahasiswa mendokumentasikan prosesnya, menandai persetujuan, dan menyalin sketsa sebelum kelapangan terpisah. '
             'Peta mental warga sering memuat informasi yang tidak tampak pada citra resmi mana pun.',
             'Mengubah sketsa warga ke peta digital tanpa memverifikasi di lapangan, sehingga galat persepsi ikut tercetak ke dalam peta resmi.'),
            ('Digitasi data lapangan',
             'Digitasi memindahkan catatan, sketsa, dan titik ukur ke dalam GIS dengan lapisan yang terpisah dan atribut yang lengkap. '
             'Mahasiswa belajar menyunting geometri, melengkapi tabel atribut, dan menjaga jejak berkas agar revisi dapat dilacak. '
             'Hasil digitasi siap dipakai untuk analisis dan laporan.',
             'Menggabungkan semua catatan lapangan ke satu lapisan tunggal tanpa atribut, sehingga data tidak dapat difilter dan sulit dipakai analisis.'),
         ]),
    ],
    practicalExercises=[
        {
            'title': 'Lab traverse kampus dan plotting',
            'task': 'Kelompok 4-5 mahasiswa mengukur traverse tertutup 5-7 titik di lingkungan kampus menggunakan kompas dan meteran, menghitung galat penutupan, menyebarkan koreksi, lalu memplot peta dasar skala 1:1000 dengan detail bangunan dan jalan utama.',
        },
        {
            'title': 'Sirkuit levelling diferensial',
            'task': 'Menjalankan jalur levelling melingkar dari benchmark acuan melalui 6-8 stasiun dengan libella otomatik, menghitung beda tinggi dengan dua metode, memeriksa galat penutupan terhadap toleransi, dan menyesuaikan elevasi tiap titik.',
        },
        {
            'title': 'Praktik total station dan RTK',
            'task': 'Memasang total station pada dua titik acuan, memotret 15-20 titik detail di area kampus, lalu mengulang pengambilan titik yang sama dengan GNSS RTK, dan membandingkan selisih koordinat kedua metode dalam tabel.',
        },
        {
            'title': 'Sesi PRA dan digitasi peta desa',
            'task': 'Bersama masyarakat satu RT atau kompleks kampung, memfasilitasi jalan transek dan sketsa peta sumber daya, lalu mendigitasi hasilnya menjadi peta digital berlapis di QGIS lengkap dengan atribut sumber data.',
        },
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan perbedaan traverse tertutup dan traverse terbuka serta alasan traverse tertutup lebih disukai untuk peta dasar desa.', 'type': 'konsep'},
        {'q': 'Sebuah traverse tertutup menghasilkan galat penutupan jarak 0,8 m pada panjang poligon 640 m. Hitung akurasi relatif traverse tersebut dalam bentuk 1 : n dan jelaskan maknanya.', 'type': 'numerik'},
        {'q': 'Mengapa jarak pandang depan dan belakang pada levelling diferensial perlu dijaga seimbang? Jelaskan jenis galat yang ditekan oleh keseimbangan tersebut.', 'type': 'konsep'},
        {'q': 'Bandingkan akurasi, kecepatan kerja, dan biaya pengukuran bidang tanah menggunakan GPS genggam, RTK, dan total station. Kapan masing-masing layak dipilih?', 'type': 'esai'},
        {'q': 'Rancang ringkas rencana kerja lapangan tiga hari untuk pemetaan dasar desa: sebutkan izin yang diperlukan, daftar peralatan utama, penilaian risiko, dan protokol masuk komunitas.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Berangkat ke lapangan tanpa memeriksa izin dan protokol komunitas sehingga kegiatan dihentikan warga atau aparat setempat.',
        'Membaca kompas tanpa koreksi deklinasi magnetik sehingga seluruh bearing lembar plotting bergeser dari arah sejati.',
        'Membiarkan pita ukur kendur atau tidak tegak pada tanah miring sehingga jarak tercatat tidak mencerminkan jarak horizontal sejati.',
        'Tidak memeriksa galat penutupan traverse dan levelling sebelum menyebarkan data, sehingga galat tersembunyi masuk ke produk peta.',
        'Mengunduh data instrumen tanpa metadata tanggal, proyeksi, dan nama proyek sehingga hasil ukur tidak dapat dipadukan dengan data lain.',
    ],
    conceptualSummary=(
        'Mata kuliah ini menyusun kerja lapangan kegeografian sebagai rangkaian disiplin yang saling mengunci: perencanaan menjamin legalitas dan keselamatan, observasi mengubah pengamatan menjadi data, dan pengukuran tradisional maupun modern menyediakan kerangka spasial yang terukur. '
        'Galat diakui sebagai bagian pengukuran yang harus dihitung, diperiksa, dan disesuaikan, bukan disembunyikan. '
        'Instrumen modern mempercepat kerja namun tidak menggantikan pemahaman dasar sudut, jarak, dan datum. '
        'Survei rumah tangga dan alat PRA menempatkan masyarakat sebagai sumber data sekaligus mitra pemetaan. '
        'Akhirnya, digitasi menjembatani catatan lapangan ke analisis GIS sehingga kerja lapangan menghasilkan produk yang dapat diuji, digunakan, dan diwariskan.'
    ),
    competenciesId=[
        'Merencanakan kerja lapangan yang aman, diizinkan, dan terlogistik dengan baik',
        'Melaksanakan survei kompas, rantai, dan levelling secara akurat dan terdokumentasi',
        'Mengoperasikan total station dan peralatan GNSS untuk pemetaan lapangan',
        'Menerapkan alat PRA dalam suasana komunitas secara etis dan efektif',
        'Merekam, mentransfer, dan mendigitasi data lapangan ke dalam GIS',
    ],
    finalCompetency=(
        'Mahasiswa mampu merencanakan dan melaksanakan kampanye survei lapangan yang sah dan aman, mengukur wilayah dengan instrumen tradisional maupun modern secara akurat, serta mengubah hasilnya menjadi peta digital yang siap dianalisis.'
    ),
)
