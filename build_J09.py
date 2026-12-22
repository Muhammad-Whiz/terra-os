# -*- coding: utf-8 -*-
from builder_6g import build

build(
    code='J-09',
    nameId='Sampling Geografis',
    descriptionId=(
        'Sampling Geografis membekali mahasiswa kemampuan memilih sampel yang dapat dipertanggungjawabkan untuk riset spasial dan sosial-ekonomi. '
        'Mata kuliah meletakkan teori sampling: populasi, kerangka, estimasi, bias, dan varians, sebelum masuk ke desain probabilitas dari acak sederhana hingga multistage. '
        'Desain spasial menggunakan grid, transek, titik acak, dan stratifikasi tutupan lahan dibahas sebagai kekhasan geografi. '
        'Pendekatan non-probabilitas seperti convenience, purposif, kuota, dan snowball dibahas bersama kegunaan serta batasnya. '
        'Mahasiswa menghitung ukuran sampel dengan rumus Cochran, menyusun kerangka sampling seperti blok sensus BPS, dan menimbang galat sampling maupun non-sampling termasuk masalah cakupan. '
        'Materi ditutup dengan sampling penilaian akurasi penginderaan jauh dan logistik lapangan sampling spasial.'
    ),
    deepIntroduction=(
        'Setiap pernyataan tentang sebuah wilayah pada dasarnya adalah pernyataan tentang sampel: tidak ada peneliti yang mampu mengukur setiap rumah, setiap petak lahan, atau setiap piksel citra. '
        'Mutu kesimpulan riset geografi karenanya bergantung pada dua pertanyaan yang dipikirkan sejak awal: unit apa yang diamati dan bagaimana unit itu dipilih. '
        'Desain sampling yang salah tidak dapat diperbaiki oleh analisis statistik secanggih apa pun, karena bias seleksi masuk ke data sebelum angka pertama dihitung. '
        'Karena itu sampling adalah keputusan metodologis utama, bukan formalitas administratif di bab metode.'
        '\n\n'
        'Kekhasan sampling geografis terletak pada ruang: unit-unit yang berdekatan cenderung serupa, dan pilihan kerangka seperti blok sensus BPS, grid koordinat, atau stratifikasi tutupan lahan menentukan proses yang benar-benar terwakili. '
        'Mata kuliah ini melatih kedua dunia tersebut secara berdampingan: desain probabilitas untuk inferensi ke populasi, desain spasial untuk proses permukaan bumi, dan pendekatan non-probabilitas yang diakui tempatnya pada riset eksploratif dengan kewajiban pelaporan yang jujur. '
        'Konteks Indonesia menjadi panggung latihan utama: kerangka blok sensus BPS, desain dua tingkat survei nasional, serta penilaian akurasi peta tutupan lahan menyediakan contoh nyata yang dapat ditelusuri mahasiswa.'
    ),
    objectivesId=[
        'Menjelaskan teori sampling, jenis galat, dan design effects',
        'Merancang skema sampling probabilitas dan sampling spasial',
        'Menilai pendekatan non-probabilitas yang tepat beserta batasannya',
        'Menghitung ukuran sampel yang dapat dipertanggungjawabkan',
        'Menyusun kerangka dari blok sensus BPS dan membobot hasil estimasi',
    ],
    prerequisitesId=['Statistik Geografi', 'Metodologi Penelitian Geografi'],
    conceptsId=[
        {'term': 'Kerangka sampling', 'en': 'Sampling frame', 'def': 'Daftar atau petakan unit populasi tempat sampel ditarik; mutu kerangka menentukan mutu sampel.'},
        {'term': 'Sampling acak berstrata', 'en': 'Stratified random sampling', 'def': 'Desain yang membagi populasi ke dalam strata homogen lalu menarik sampel acak di setiap strata.'},
        {'term': 'Sampling klaster', 'en': 'Cluster sampling', 'def': 'Desain yang memilih kelompok unit utuh lebih dulu, lalu mengamati unit di dalam kelompok terpilih.'},
        {'term': 'Design effect', 'en': 'Design effect', 'def': 'Rasio varians estimasi desain tertentu terhadap varians sampling acak sederhana pada ukuran sampel sama.'},
        {'term': 'Rumus Cochran', 'en': 'Cochran formula', 'def': 'Rumus penentuan ukuran sampel berbasis varians populasi untuk estimasi rata-rata atau proporsi dengan tingkat kepercayaan dan presisi tertentu.'},
        {'term': 'Galat non-sampling', 'en': 'Non-sampling error', 'def': 'Galat yang lahir dari luar proses sampling seperti jawaban keliru, cakupan kerangka tidak lengkap, dan non-respons.'},
        {'term': 'Pembobotan', 'en': 'Weighting', 'def': 'Pemberian bobot pada unit sampel agar estimasi mencerminkan struktur populasi yang sebenarnya.'},
        {'term': 'Blok sensus BPS', 'en': 'BPS census block', 'def': 'Unit kerangka sampling berupa wilayah kecil hasil pembagian sensus yang dipakai luas dalam survei di Indonesia.'},
        {'term': 'Penilaian akurasi', 'en': 'Accuracy assessment', 'def': 'Prosedur menilai mutu peta hasil klasifikasi dengan membandingkan sampel titik lapangan terhadap kelas peta.'},
    ],
    theoriesId=[
        'Teorema limit terpusat: menjadi dasar mengapa rata-rata sampel cukup besar mendekati distribusi normal sehingga inferensi dapat dibangun.',
        'Teori design effect Kish: menjelaskan bagaimana desain berstrata dapat mengurangi varians, sedangkan desain klaster menambahnya, relatif terhadap sampling acak sederhana.',
        'Inferensi berbasis desain versus berbasis model: membedakan landasan keabsahan estimasi dari randomisasi desain sampling atau dari asumsi model statistik.',
        'Alokasi optimal Neyman: memberikan rumus pembagian sampel antarstrata yang menekan varians estimasi total dengan mempertimbangkan varians dan ukuran tiap strata.',
    ],
    applicationsId=[
        'Merancang sampel rumah tangga desa berbasis blok sensus BPS',
        'Kampanye penilaian akurasi peta tutupan lahan',
        'Sampling transek untuk vegetasi pesisir',
        'Pembobotan hasil survei agar estimasi sesuai total populasi',
    ],
    indonesiaExamples=[
        {
            'title': 'Desain dua tingkat Survei Sosial Ekonomi Nasional (Susenas)',
            'location': 'Nasional, dilaksanakan BPS',
            'detail': 'Susenas memakai desain berstrata dua tingkat yang memilih blok sensus terlebih dahulu lalu rumah tangga di dalam blok terpilih. '
                      'Stratifikasi wilayah dan klasifikasi desa menjaga sampel mewakili keragaman Indonesia. '
                      'Contoh ini memperlihatkan penerapan nyata desain multistage, pembobotan, dan pengendalian galat pada skala nasional.',
        },
        {
            'title': 'Penilaian akurasi peta penutup lahan nasional',
            'location': 'Seluruh wilayah Indonesia, data Kementerian Lingkungan Hidup dan Kehutanan',
            'detail': 'Peta penutup lahan nasional dinilai akurasinya dengan sampel titik yang ditarik acak berstrata berdasarkan kelas penutup lahan, sehingga kelas kecil tetap mendapat jatah sampel. '
                      'Titik sampel diperiksa dengan citra resolusi tinggi dan hasilnya dilaporkan sebagai matriks kekeliruan. '
                      'Kasus ini mencontohkan hubungan langsung desain sampling dengan kepercayaan terhadap produk peta.',
        },
        {
            'title': 'Pemantauan rehabilitasi mangrove dengan transek',
            'location': 'Pesisir utara Jawa dan Kalimantan, program restorasi gambut dan mangrove',
            'detail': 'Kegiatan pemantauan vegetasi mangrove lazim memakai petak dan transek yang diletakkan merentang dari garis pantai ke arah darat untuk menangkap gradien keberhasilan pertumbuhan. '
                      'Penempatan petak yang disistematis memungkinkan perbandingan antarlokasi kegiatan rehabilitasi. '
                      'Contoh ini menunjukkan sampling spasial transek pada pengelolaan sumber daya pesisir Indonesia.',
        },
        {
            'title': 'Enumerasi sampel Sensus Pertanian',
            'location': 'Nasional, dilaksanakan BPS',
            'detail': 'Sensus Pertanian Indonesia memadukan pendataan lengkap dengan enumerasi sampel pada blok sensus pertanian yang terstratifikasi menurut intensitas kegiatan pertanian. '
                      'Sampel memungkinkan estimasi terperinci tanpa mendata seluruh rumah tangga pertanian secara penuh untuk semua variabel. '
                      'Praktik ini menunjukkan peran stratifikasi dan desain bertingkat pada statistik pertanian nasional.',
        },
    ],
    internationalExample=(
        'Program Demographic and Health Surveys (DHS) di berbagai negara memakai desain berstrata dua tingkat dengan blok pembayaran sensus dan daftar rumah tangga terbaru sebagai kerangka. '
        'Standar dokumentasi desain sampel DHS menjadi contoh dunia tentang transparansi pembobotan, design effect, dan pelaporan galat sampling.'
    ),
    topicsContent=[
        ('Teori Sampling',
         'Sebelum memilih desain, mahasiswa perlu paham logika dasar: populasi, kerangka, sampel, estimasi, bias, varians, dan landasan inferensi.',
         [
            ('Populasi, kerangka, dan sampel',
             'Populasi adalah keseluruhan unit yang menjadi objek kesimpulan, kerangka sampling adalah daftar atau petakan yang menampung unit tersebut, dan sampel adalah bagian yang benar-benar diamati. '
             'Kesenjangan antara populasi target dan kerangka yang tersedia adalah sumber bias cakupan yang paling umum. '
             'Mahasiswa dilatih mendefinisikan populasi secara operasional sebelum menarik sampel.',
             'Menganggap kerangka yang tersedia otomatis identik dengan populasi target, padahal daftar rumah tangga atau blok sensus bisa tertinggal jauh dari kondisi terkini.'),
            ('Estimasi parameter',
             'Estimasi parameter memakai statistik sampel seperti rata-rata atau proporsi untuk menaksir nilai populasi, disertai ukuran ketidakpastiannya. '
             'Mahasiswa membedakan estimasi titik dan estimasi interval serta memahami peran varians sampel. '
             'Estimasi yang dilaporkan tanpa ukuran ketidakpastian tidak dapat dievaluasi mutunya.',
             'Melaporkan estimasi tanpa galat baku atau interval kepercayaan, sehingga pembaca tidak dapat menilai seberapa jauh angka itu mungkin bergeser.'),
            ('Bias dan varians',
             'Bias adalah penyimpangan sistematis estimasi dari nilai sebenarnya, sedangkan varians mengukur fluktuasi estimasi antarsampel. '
             'Desain yang baik menekan keduanya, dan trade-off antara bias dan varians perlu ditimbang saat memilih metode. '
             'Memahami keduanya menjelaskan mengapa sampel besar tidak menyembuhkan bias seleksi.',
             'Menganggap menambah jumlah sampel selalu memperbaiki estimasi, padahal bias dari desain atau kerangka yang salah tidak berkurang dengan n yang lebih besar.'),
            ('Logika distribusi sampling',
             'Distribusi sampling menggambarkan penyebaran statistik bila proses penarikan sampel diulang banyak kali, dan menjadi fondasi interval kepercayaan serta uji hipotesis. '
             'Mahasiswa memahami hubungan antara variasi antarsampel, ukuran sampel, dan lebar interval. '
             'Logika ini menjelaskan mengapa kesimpulan riset selalu melekat pada peluang, bukan kepastian.',
             'Menyamakan distribusi sampling dengan distribusi data sampel yang sekali terkumpul, sehingga interpretasi sebaran menjadi keliru.'),
            ('Inferensi berbasis desain',
             'Inferensi berbasis desain menuntut keabsahan estimasi dari randomisasi proses penarikan sampel, bukan dari asumsi model statistik. '
             'Konsekuensinya, setiap pelanggaran prosedur penarikan sampel langsung melemahkan dasar inferensi. '
             'Kerangka ini menjadi patokan menilai apakah sampel layak dipakai menaksir populasi.',
             'Menganggap inferensi berlaku selama n besar, padahal tanpa prosedur penarikan yang terdefinisi sampel besar pun tidak memberi dasar estimasi populasi.'),
         ]),
        ('Desain Probabilitas',
         'Desain probabilitas memberi setiap unit peluang terpilih yang diketahui, prasyarat inferensi yang sah ke populasi.',
         [
            ('Sampling acak sederhana',
             'Sampling acak sederhana memberi setiap kombinasi unit peluang terpilih yang sama, biasanya dengan nomor acak atau generator titik acak. '
             'Desain ini paling mudah dianalisis namun memerlukan kerangka lengkap dan bisa jarang menyentuh wilayah kecil. '
             'Ia menjadi pembanding dasar bagi semua desain lain lewat konsep design effect.',
             'Menarik sampel acak dari kerangka yang tidak lengkap tanpa membahasnya, sehingga klaim acak sederhana tidak lagi benar.'),
            ('Sampling sistematis',
             'Sampling sistematis memilih unit setiap interval tetap setelah titik awal acak, praktis untuk unit yang tersusun berurutan atau peta grid. '
             'Desain ini mudah di lapangan dan menyebar sampel secara merata, tetapi sensitif terhadap pola periodik dalam daftar atau ruang. '
             'Risiko pola periodik harus diperiksa sebelum desain dipakai.',
             'Memakai sampling sistematis pada data berpola periodik seperti deret baris pasar mingguan, sehingga sampel selalu mengenai fase yang sama.'),
            ('Sampling berstrata dan alokasi',
             'Sampling berstrata membagi populasi ke lapisan yang lebih homogen lalu menarik sampel di tiap lapisan, dengan alokasi proporsional atau optimal. '
             'Stratifikasi yang tepat menurunkan varians estimasi dan menjamin unit langka tetap terwakili. '
             'Mahasiswa berlatih memilih variabel stratifikasi yang benar-benar berkaitan dengan variabel hasil riset.',
             'Membuat strata berdasarkan variabel yang tak berkaitan dengan variabel penelitian, sehingga kompleksitas desain bertambah tanpa penurunan varians.'),
            ('Desain klaster dan multistage',
             'Desain klaster memilih kelompok seperti blok sensus lebih dulu lalu mengamati unit di dalamnya, dan desain multistage mengulang proses itu bertingkat. '
             'Desain ini menekan biaya perjalanan lapangan pada wilayah luas, tetapi unit dalam kelompok cenderung serupa sehingga varians naik. '
             'Kendali varians dilakukan dengan jumlah klaster lebih banyak dan unit per klaster lebih sedikit.',
             'Memilih sedikit klaster dengan banyak unit per klaster demi kenyamanan lapangan, sehingga design effect membengkak dan estimasi melebar.'),
            ('Design effects dan pembobotan',
             'Design effect mengukur berapa kali varians desain lebih besar dari sampling acak sederhana, dan pembobotan mengoreksi peluang terpilih yang tidak sama. '
             'Keduanya wajib dilaporkan pada survei kompleks agar pembaca dapat menilai ketidakpastian yang sebenarnya. '
             'Perangkat lunak survei modern menghitung keduanya dari variabel bobot dan unit klaster.',
             'Menganalisis data survei berbobot sebagai data acak sederhana, sehingga galat baku dihitung jauh lebih kecil dari seharusnya.'),
         ]),
        ('Desain Sampling Spasial',
         'Sampling spasial menempatkan sampel di permukaan bumi: grid, transek, titik acak, dan stratifikasi tutupan lahan adalah alat dasarnya.',
         [
            ('Desain titik grid dan sistematis',
             'Desain grid menempatkan titik pengamatan pada jarak tetap di atas peta, praktis untuk mengoleksi data lingkungan merata di seluruh wilayah. '
             'Keunggulannya adalah penutupan ruang yang setara dan kemudahan pelaksanaan, sementara risikonya adalah selaras dengan pola periodik lahan seperti orde petak sawah. '
             'Variasi rotasi grid digunakan untuk meredam risiko tersebut.',
             'Menempatkan grid tanpa memeriksa keselarasan dengan pola lahan, misalnya barisan petak sawah, sehingga seluruh titik jatuh pada kondisi yang serupa.'),
            ('Sampling transek',
             'Sampling transek menempatkan unit pengamatan sepanjang garis lintasan yang menyentuh gradien utama wilayah, efisien untuk vegetasi, pesisir, dan gradien urban-rural. '
             'Mahasiswa belajar menentukan arah transek berdasarkan pemetaan awal gradien dan menetapkan interval pengamatan. '
             'Data transek kuat untuk analisis perubahan sepanjang ruang namun terbatas untuk estimasi total wilayah.',
             'Menggunakan data transek untuk menaksir total wilayah seolah sampel area, padahal inferensinya hanya sah untuk koridor sepanjang transek.'),
            ('Sampling titik acak',
             'Sampling titik acak menarik koordinat secara acak di dalam batas wilayah studi dengan bantuan GIS, menghindari pilihan lokasi yang condong ke jalan mudah diakses. '
             'Desain ini mudah direplikasi dan menjadi dasar penilaian akurasi peta. '
             'Penanganan titik yang jatuh di wilayah tak terjangkau perlu diatur sejak awal protokol.',
             'Mengganti titik acak yang sulit dijangkau dengan titik dekat jalan tanpa mencatat penggantian, sehingga sampel condong ke wilayah tepi jalan.'),
            ('Stratifikasi berdasar tutupan lahan',
             'Stratifikasi tutupan lahan membagi wilayah ke kelas seperti hutan, sawah, permukiman, dan perairan lalu mengalokasikan sampel di tiap kelas. '
             'Strata ini biasanya berkaitan kuat dengan variabel lingkungan sehingga menurunkan varians estimasi. '
             'Peta yang dipakai sebagai dasar stratifikasi harus lebih baik mutunya daripada variabel yang ditaksir.',
             'Mengstratifikasi dengan peta tutupan lahan yang kelasnya keliru, sehingga sampel yang disebut hutan ternyata lahan terbangun dan stratifikasi gagal.'),
            ('Autokorelasi spasial dan ukuran sampel efektif',
             'Unit yang berdekatan cenderung serupa sehingga informasi di dalam sampel tumpang tindih dan ukuran sampel efektif lebih kecil dari jumlah titik. '
             'Mahasiswa belajar mengaitkan derajat autokorelasi dengan penurunan efektivitas sampel dan jarak minimum antartitik. '
             'Konsep ini menjelaskan mengapa menambah titik berdekatan memberi tambahan informasi yang semakin kecil.',
             'Menghitung ukuran sampel seolah tiap titik bebas sepenuhnya, padahal autokorelasi membuat jumlah titik efektif jauh lebih kecil dari yang dihitung.'),
         ]),
        ('Pendekatan Non-Probabilitas',
         'Pendekatan non-probabilitas punya tempat sah pada riset eksploratif dan populasi tersembunyi, tetapi klaimnya harus dibatasi.',
         [
            ('Sampling kenyamanan',
             'Sampling kenyamanan mengambil unit yang paling mudah dijangkau, seperti responden di kampus atau pasar terdekat. '
             'Cara ini cepat dan murah untuk uji coba instrumen atau riset pendahuluan, tetapi tidak memberi dasar estimasi populasi. '
             'Kegunaan terbesarnya adalah pilot studi dan pembelajaran lapangan awal.',
             'Melaporkan hasil sampling kenyamanan dengan angka persentase seolah mewakili populasi, tanpa keterangan bahwa basisnya adalah unit yang paling mudah dijangkau.'),
            ('Sampling purposif',
             'Sampling purposif memilih unit berdasarkan kriteria yang relevan dengan pertanyaan riset, misalnya petani pengguna irigasi atau pemangku kebijakan tertentu. '
             'Pendekatan ini tepat untuk studi kasus, informan kunci, dan riset kualitatif yang mengejar kedalaman. '
             'Kriteria pemilihan harus dijelaskan transparan agar pembaca menilai posisi sampel terhadap populasi.',
             'Menganggap responden purposif mewakili populasi umum, padahal mereka dipilih justru karena khas atau memiliki pengalaman tertentu.'),
            ('Sampling kuota',
             'Sampling kuota mengisi jumlah responden per kategori tertentu hingga target tercapai, mengimitasi struktur populasi tanpa prosedur acak. '
             'Desain ini praktis untuk survei cepat namun rentan bias karena pemilihan unit di dalam kuota diserahkan ke enumerator. '
             'Mutunya sangat bergantung pada disiplin pemilihan di lapangan.',
             'Mengisi kuota dengan responden yang paling mudah ditemui di tiap kategori, sehingga struktur tercapai di permukaan tetapi bias seleksi tetap kuat.'),
            ('Sampling snowball',
             'Sampling snowball menggali responden berikutnya dari rujukan responden sebelumnya, cocok untuk populasi tersembunyi seperti komunitas yang sulit didaftarkan. '
             'Rantai rujukan harus didokumentasikan karena posisi awal rantai memengaruhi komposisi sampel. '
             'Pendekatan ini menghasilkan jaringan responden yang memerlukan penjelasan batas inferensi.',
             'Memulai seluruh rantai snowball dari satu kelompok kenalan, sehingga sampel terkunci dalam satu jaringan sosial dan tidak menyentuh segmen lain.'),
            ('Batasan dan kewajiban pelaporan',
             'Setiap pendekatan non-probabilitas menuntut pelaporan eksplisit tentang cara pemilihan, jumlah kontak gagal, dan batas inferensi yang diizinkan. '
             'Mahasiswa dilatih menulis pernyataan batasan yang jujur di bab metode. '
             'Pelaporan yang transparan menjaga riset tetap berguna tanpa menjual klaim berlebihan.',
             'Menyembunyikan prosedur non-probabilitas di belakang istilah teknik, sehingga pembaca mengira sampel berbasis peluang dan mengutip angkanya tanpa ragu.'),
         ]),
        ('Ukuran Sampel dan Kerangka',
         'Ukuran sampel dan kerangka menentukan layak tidaknya riset lapangan dijalankan: keduanya harus dihitung dan disusun sebelum turun lapangan.',
         [
            ('Rumus Cochran untuk rata-rata dan proporsi',
             'Rumus Cochran menentukan ukuran sampel minimal dari tingkat kepercayaan, presisi yang diinginkan, dan varians populasi atau proporsi paling buruk. '
             'Mahasiswa berlatih menghitung n untuk estimasi proporsi dengan asumsi p terburuk dan untuk estimasi rata-rata dengan estimasi varians awal. '
             'Hasil hitungan kemudian disesuaikan dengan desain sampling yang dipakai.',
             'Memakai rumus Cochran lalu memakai angkanya langsung pada desain klaster, padahal n hasil rumus berlaku untuk sampling acak sederhana.'),
            ('Koreksi populasi terbatas',
             'Koreksi populasi terbatas mengecilkan ukuran sampel yang diperlukan bila populasi relatif kecil dibandingkan sampel yang dihitung. '
             'Mahasiswa memahami kapan faktor koreksi berarti dan kapan bisa diabaikan. '
             'Koreksi ini sering relevan pada populasi terbatas seperti sekolah atau perusahaan di satu wilayah.',
             'Menerapkan koreksi populasi terbatas pada populasi besar tanpa dasar, sehingga ukuran sampel menyusut tanpa alasan statistik.'),
            ('Rumus Slovin dalam praktik Indonesia',
             'Rumus Slovin yang populer di skripsi Indonesia memberi n dari total populasi dan galat yang ditoleransi, praktis namun menyederhanakan asumsi. '
             'Mahasiswa belajar mengkaji kapan rumus ini cukup dan kapan rumus Cochran yang memperhitungkan varians lebih tepat. '
             'Kesadaran ini melindungi skripsi dari kritik metodologis yang berulang.',
             'Memakai rumus Slovin untuk semua jenis data tanpa pertimbangan varians dan desain, padahal rumus itu hanya aproksimasi kasus proporsi.'),
            ('Blok sensus BPS sebagai kerangka',
             'Blok sensus BPS menyediakan kerangka bertingkat yang luas, stabil, dan didampingi data pendukung sehingga ideal untuk sampel rumah tangga dan wilayah. '
             'Mahasiswa belajar menyusun desain dua tingkat: memilih blok sensus lalu unit di dalamnya, serta menghitung bobot dari peluang terpilih. '
             'Kerangka ini menjadi standar praktik survei akademik dan pemerintahan di Indonesia.',
             'Menganggap blok sensus ukurannya seragam di semua wilayah, padahal jumlah rumah tangga per blok berbeda dan memengaruhi peluang terpilih serta bobot.'),
            ('Perencanaan non-respons',
             'Perencanaan non-respons menetapkan target kunjungan ulang, penggantian unit sesuai aturan, dan cadangan ukuran sampel sebelum lapangan dimulai. '
             'Mahasiswa belajar membedakan penggantian yang menjaga desain dari penggantian sembarangan yang menciptakan bias. '
             'Angka non-respons yang terdokumentasi menjadi bahan koreksi pembobotan.',
             'Mengganti responden yang menolak dengan tetangga terdekat tanpa aturan, sehingga unit yang mudah dijangkau menumpuk di dalam sampel.'),
         ]),
        ('Galat, Pembobotan, dan Penilaian Akurasi',
         'Bagian akhir menghubungkan desain dengan realitas: galat non-sampling, pembobotan, penilaian akurasi peta, dan logistik lapangan.',
         [
            ('Galat sampling versus galat non-sampling',
             'Galat sampling lahir karena hanya sebagian populasi diamati dan bisa diturunkan dengan desain lebih baik atau n lebih besar. '
             'Galat non-sampling lahir dari jawaban keliru, kerangka tidak lengkap, dan non-respons, dan tidak hilang dengan memperbesar sampel. '
             'Perbedaan ini menentukan di mana upaya perbaikan mutu data paling efektif.',
             'Menganggap memperbesar ukuran sampel menyelesaikan semua galat, padahal galat pengukuran dan cakupan justru bisa ikut membesar dengan perluasan lapangan.'),
            ('Galat cakupan dan pengukuran',
             'Galat cakupan muncul ketika kerangka melewatkan unit, menggandakan unit, atau memuat unit yang bukan milik populasi. '
             'Galat pengukuran lahir dari instrumen, enumerator, dan responden, serta terukur lewat uji ulang dan kalibrasi. '
             'Keduanya paling sering terabaikan padahal dampaknya pada estimasi bisa lebih besar daripada galat sampling.',
             'Mengabaikan unit yang tidak tercantum di kerangka dan melanjutkan analisis, padahal unit yang hilang sering berasosiasi dengan karakteristik khusus.'),
            ('Pembobotan dan post-stratification',
             'Pembobotan mengoreksi peluang terpilih yang tidak sama, sedangkan post-stratification menyelaraskan komposisi sampel dengan struktur populasi yang diketahui. '
             'Mahasiswa belajar menghitung bobot dasar dan mengevaluasi efeknya terhadap estimasi. '
             'Bobot yang digunakan wajib dilaporkan bersama sumber data struktur populasinya.',
             'Memakai bobot tanpa menyebut sumber data struktur populasi, sehingga koreksi tidak dapat diperiksa kebenarannya oleh pembaca.'),
            ('Penilaian akurasi: stratified random, alokasi proporsional',
             'Penilaian akurasi peta menarik sampel titik acak berstrata menurut kelas peta dan menyusun matriks kekeliruan untuk menghitung akurasi keseluruhan dan per kelas. '
             'Alokasi proporsional dan alokasi yang memperhatikan kelas kecil memengaruhi kestabilan estimasi per kelas. '
             'Mahasiswa berlatih merancang jumlah sampel per kelas dan protokol pemeriksaan titik di lapangan atau citra.',
             'Mengalokasikan sampel akurasi sama banyak di semua kelas lalu menghitung akurasi keseluruhan tanpa bobot, sehingga angka akurasi terdistorsi oleh kelas kecil.'),
            ('Logistik lapangan untuk sampling spasial',
             'Logistik sampling spasial mencakup peta titik, urutan rute, perizinan kawasan, cadangan penggantian titik, dan dokumentasi setiap keputusan lapangan. '
             'Mahasiswa menyusun rencana harian yang realistis berdasar jarak dan aksesibilitas titik. '
             'Catatan lapangan yang disiplin menjaga integritas desain sampel tetap terdokumentasi.',
             'Menyusun rute lapangan tanpa memeriksa aksesibilitas titik, sehingga banyak titik terpaksa diganti di lokasi dan desain sampel berubah tanpa rencana.'),
         ]),
    ],
    practicalExercises=[
        {
            'title': 'Workshop perhitungan ukuran sampel',
            'task': 'Menghitung ukuran sampel untuk tiga kasus: estimasi proporsi penggunaan irigasi di satu kecamatan, estimasi rata-rata luas lahan, dan estimasi akurasi kelas hutan pada peta tutupan lahan, lengkap dengan koreksi populasi terbatas dan design effect.',
        },
        {
            'title': 'Pembuatan titik acak di QGIS',
            'task': 'Menarik 200 titik acak di dalam batas kecamatan dari peta tutupan lahan, membagi titik menurut strata tutupan lahan, menyusun tabel atribut titik, dan membuat peta rencana rute pemeriksaan lapangan.',
        },
        {
            'title': 'Estimasi berbobot di R',
            'task': 'Memproses data survei simulasi yang mengandung bobot dan variabel strata-klaster di R, menghitung estimasi rata-rata dan proporsi dengan galat baku desain, lalu membandingkannya dengan analisis tanpa bobot.',
        },
        {
            'title': 'Pelaksanaan sampel lapangan berstrata',
            'task': 'Melaksanakan pemeriksaan 30-40 titik sampel berstrata di lingkungan sekitar kampus atau desa, mendokumentasikan non-respons dan penggantian titik, lalu menyusun matriks kekeliruan sederhana beserta laporan batasannya.',
        },
    ],
    evaluationQuestions=[
        {'q': 'Jelaskan perbedaan galat sampling dan galat non-sampling beserta contohnya dalam survei rumah tangga di Indonesia.', 'type': 'konsep'},
        {'q': 'Dengan tingkat kepercayaan 95 persen dan galat maksimal 5 persen, hitung ukuran sampel untuk estimasi proporsi pada populasi 2000 rumah tangga, lalu terapkan koreksi populasi terbatas.', 'type': 'numerik'},
        {'q': 'Mengapa sampling berstrata dapat menurunkan varians estimasi? Jelaskan syarat yang harus dipenuhi variabel stratifikasinya.', 'type': 'konsep'},
        {'q': 'Rancang desain sampling dua tingkat untuk menaksir kondisi ekonomi rumah tangga desa di satu kabupaten menggunakan blok sensus BPS, termasuk cara menghitung bobot unit.', 'type': 'esai'},
        {'q': 'Sebuah kelas hutan hanya menutup 3 persen wilayah namun menjadi fokus kebijakan. Jelaskan mengapa alokasi proporsional mungkin tidak memadai untuk menilai akurasi kelas tersebut dan usulkan alternatifnya.', 'type': 'esai'},
    ],
    commonMistakes=[
        'Memakai rumus Slovin atau Cochran tanpa menyesuaikan hasilnya dengan desain sampling yang benar-benar dipakai di lapangan.',
        'Menganggap ukuran sampel besar otomatis menetralisir bias kerangka dan bias seleksi yang lahir dari desain yang salah.',
        'Menganalisis data survei berstrata dan berklaster seolah sampel acak sederhana sehingga galat baku dihitung jauh terlalu kecil.',
        'Mengganti titik atau responden sampel di lapangan tanpa aturan dan dokumentasi sehingga desain berubah tanpa jejak.',
        'Melaporkan sampling non-probabilitas dengan klaim estimasi populasi tanpa menyatakan batas inferensinya.',
    ],
    conceptualSummary=(
        'Sampling adalah jembatan antara populasi yang tak terjamah dan data yang benar-benar dikumpulkan, dan mutu jembatan itu ditentukan oleh kerangka, prosedur penarikan, serta perawatan galat. '
        'Desain probabilitas memberikan dasar inferensi yang sah, desain spasial menyesuaikannya dengan gejala ruang yang berkorelasi, dan pendekatan non-probabilitas dipakai dengan batasan yang dinyatakan terang. '
        'Ukuran sampel dihitung dari tujuan estimasi, varians, dan desain, bukan dari kebiasaan menyalin rumus. '
        'Pembobotan, penilaian akurasi, dan dokumentasi lapangan melengkapi siklus agar estimasi dapat diperiksa ulang. '
        'Dengan disiplin ini, hasil survei geografi berhak dipakai sebagai bukti untuk kebijakan dan sains.'
    ),
    competenciesId=[
        'Memilih desain sampling probabilitas atau spasial yang sesuai dengan pertanyaan riset',
        'Menghitung ukuran sampel untuk estimasi rata-rata dan proporsi beserta koreksinya',
        'Menyusun kerangka sampling bertingkat dari blok sensus BPS',
        'Membedakan dan mengendalikan galat sampling maupun galat non-sampling',
        'Merancang sampel penilaian akurasi penginderaan jauh dengan alokasi yang tepat',
    ],
    finalCompetency=(
        'Mahasiswa mampu merancang, menghitung, dan melaksanakan desain sampling geografis yang dapat dipertanggungjawabkan beserta dokumentasi galat dan batasan inferensinya.'
    ),
)
