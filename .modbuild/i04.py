# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Tata Guna Lahan mempelajari cara masyarakat mengklasifikasikan, menyurvei, mengevaluasi, mengalokasikan, "
    "dan mengendalikan lahan. Mahasiswa mempelajari sistem klasifikasi guna lahan dan tutupan lahan, metode "
    "survei dari interpretasi foto hingga citra drone, serta analisis kesesuaian dan kemampuan lahan dalam "
    "kerangka evaluasi lahan FAO. Materi mencakup model alokasi lahan, instrumen zonasi, dan kontrol konversi "
    "dengan perhatian khusus pada praktik Indonesia: kaskade RTRW-RDTR, kebijakan lahan sawah lindung LP2B "
    "berdasarkan UU 41/2009, land banking, serta sistem insentif dan disinsentif. Antarmuka ketenagaan, konflik "
    "lahan, klaim adat, pemantauan berbasis GIS, dan evaluasi rencana melengkapi mata kuliah yang dirancang "
    "untuk calon perencana dan analis sumber daya lahan."
)
d['deepIntroduction'] = (
    "Lahan adalah sumber daya yang tetap, sementara permintaan atasnya terus bertambah: perumahan, pabrik, "
    "sawah, jalan, dan ruang hijau berebut ruang yang sama. Tata guna lahan adalah disiplin yang mengatur "
    "perebutan itu secara terencana, dimulai dari memahami apa yang ada di lahan, seberapa layak lahan itu "
    "untuk berbagai kegunaan, sampai menetapkan aturan yang mengikat setiap petak. Kesalahan alokasi lahan "
    "adalah kesalahan yang mahal dan lama: sawah yang hilang tidak kembali dalam satu generasi, dan permukiman "
    "yang tumbuh di zona rawan banjir menjadi beban publik puluhan tahun.\n\n"
    "Modul ini menyusun keterampilan tata guna lahan dalam urutan kerja nyata. Pertama mahasiswa belajar "
    "membaca dan memetakan guna lahan dan tutupan lahan dengan interpretasi citra serta survei lapangan. "
    "Kemudian dievaluasi kesesuaian dan kemampuan lahan menggunakan kerangka FAO yang menjadi standar "
    "internasional, disusul pemodelan alokasi lahan dengan analisis tumpang susun dan CA-Markov. Bagian terbesar "
    "dialokasikan untuk praktik Indonesia: bagaimana UU 41/2009 melindungi lahan sawah melalui LP2B, bagaimana "
    "kaskade RTRW-RDTR mengikat keputusan lahan, dan bagaimana konflik ketenagaan serta klaim adat menguji "
    "rencana yang dianggap rapi di atas peta. Mahasiswa ditutup dengan kemampuan memantau perubahan lahan "
    "menggunakan deret waktu citra satelit."
)
d['objectivesId'] = [
    "Mengklasifikasikan guna lahan dan tutupan lahan dengan sistem baku",
    "Melakukan survei guna lahan dari citra hingga transek lapangan",
    "Menerapkan kerangka FAO untuk analisis kemampuan dan kesesuaian lahan",
    "Memodelkan alokasi lahan dengan kendala daya dukung",
    "Menafsirkan kebijakan LP2B dan instrumen kontrol konversi lahan",
    "Memantau perubahan lahan dan konflik dengan GIS"
]
d['prerequisitesId'] = ["Geografi Fisik", "Dasar Kartografi dan GIS", "Penginderaan Jauh"]
d['conceptsId'] = [
    {"term": "Guna lahan dan tutupan lahan", "en": "Land use and land cover", "def": "Tutupan lahan adalah penampang fisik permukaan seperti hutan atau sawah, sedangkan guna lahan adalah fungsi yang dilakukan manusia atas lahan tersebut, misalnya produksi pangan atau permukiman."},
    {"term": "Kelas kemampuan lahan", "en": "Land capability class", "def": "Penggolongan lahan menurut kemampuannya menanggung penggunaan intensif tanpa kerusakan, umumnya dari kelas paling bebas untuk usaha pertanian hingga kelas yang hanya layak untuk hutan atau konservasi."},
    {"term": "Kesesuaian lahan", "en": "Land suitability", "def": "Penilaian seberapa cocok lahan untuk suatu guna tertentu dengan membandingkan syarat guna tersebut terhadap karakteristik lahan, menghasilkan tingkat sesuai, bersyarat, dan tidak sesuai."},
    {"term": "Kerangka evaluasi lahan FAO", "en": "FAO land evaluation framework", "def": "Kerangka baku FAO yang mengorganisasi evaluasi lahan melalui penggunaan lahan, syarat penggunaan, jenis lahan, dan pencocokan keduanya hingga peta kesesuaian."},
    {"term": "Lahan sawah lindung LP2B", "en": "LP2B protected rice fields", "def": "Lahan pertanian pangan berkelanjutan yang ditetapkan secara resmi untuk dilindungi dari konversi berdasarkan UU 41/2009, dengan kewajiban pengelolaan dan insentif bagi pemiliknya."},
    {"term": "Daya dukung dan daya tampung DDPL", "en": "DDPL carrying capacity", "def": "Kemampuan lingkungan menanggung aktivitas dan pemanfaatan lahan tanpa mengalami kerusakan, dihitung dari keseimbangan pasokan lahan dan kebutuhan lahan penduduk."},
    {"term": "Peraturan zonasi", "en": "Zoning ordinance", "def": "Aturan yang mengikat penggunaan lahan per zona dalam dokumen ruang terinci, menentukan fungsi yang diizinkan, dibatasi, dan dilarang pada tiap petak."},
    {"term": "Land banking", "en": "Land banking", "def": "Instrumen pengumpulan dan penyiapan stok lahan oleh pemerintah untuk menjamin ketersediaan lahan bagi kebutuhan strategis seperti permukiman rakyat atau infrastruktur."},
    {"term": "Analisis tumpang susun berbobot", "en": "Weighted overlay analysis", "def": "Teknik GIS yang menggabungkan sejumlah lapisan kriteria lahan dengan bobot tertentu untuk menghasilkan peta kesesuaian atau prioritas alokasi."}
]
d['theoriesId'] = [
    "Kerangka evaluasi lahan FAO",
    "Metode perencanaan ekologis McHarg",
    "Teori sewa lahan bidang Alonso",
    "Teori lokasi Von Thunen",
    "Teori perencanaan guna lahan Chapin-Kaiser"
]
d['applicationsId'] = [
    "Usulan penetapan LP2B tingkat kabupaten",
    "Analisis batas pertumbuhan kota",
    "Penetapan zonasi kesesuaian kawasan agropolitan",
    "Pemantauan konversi lahan dengan deret waktu Landsat"
]
d['indonesiaExamples'] = [
    {"title": "Kebijakan lahan sawah lindung LP2B", "location": "Kabupaten/kota di Jawa, antara lain provinsi Jawa Barat dan Jawa Tengah", "detail": "UU 41/2009 mewajibkan daerah menetapkan lahan pertanian pangan berkelanjutan agar sawah tidak terus berkurang oleh konversi permukiman dan industri. Penerapan di kabupaten-kabupaten Jawa memperlihatkan tantangan klasik tata guna lahan: tekanaan kota yang kuat, penilaian insentif bagi pemilik, dan penegakan yang tidak selalu berjalan."},
    {"title": "Konversi sawah di pinggiran kota Jawa", "location": "Pinggiran Jakarta, Bandung, dan Surabaya", "detail": "Kawasan pinggiran kota besar di Jawa memperlihatkan laju konversi sawah menjadi permukiman dan kawasan industri yang pesat seiring pertumbuhan kota. Kasus ini menjadi laboratorium untuk memantau perubahan lahan dengan deret waktu citra dan menguji efektivitas kontrol konversi yang ada."},
    {"title": "Sengketa lahan kasus Rempang", "location": "Rempang, Batam, Kepulauan Riau", "detail": "Rencana pembangunan kawasan industri ekopark di Pulau Rempang tahun 2023 memicu konflik dengan warga setempat yang menolak relokasi. Kasus ini memperlihatkan pentingnya antarmuka ketenagaan dan proses partisipatif dalam keputusan alokasi lahan, karena rencana yang sah secara formal tetap bisa kandas bila legitimasi sosial tidak dibangun."},
    {"title": "Klaim tanah ulayat masyarakat adat di Kalimantan", "location": "Kawasan hutan dan lahan adat Kalimantan", "detail": "Banyak masyarakat adat di Kalimantan memiliki klaim ulayat yang tidak selalu tercatat dalam peta resmi penggunaan lahan. Kasus ini mengajarkan bahwa data tutupan lahan saja tidak cukup untuk alokasi, karena hak dan pengetahuan lokal harus dipetakan juga agar rencana tidak melahirkan konflik."}
]
d['internationalExample'] = (
    "Belanda menerapkan program konsolidasi lahan yang mengatur ulang kepingan lahan pertanian menjadi petak "
    "lebih efisien dengan penukaran terstruktur dan partisipasi petani. Praktik ini menjadi rujukan klasik "
    "tata guna lahan internasional yang memadukan kepastian hukum, rekayasa ruang, dan negosiasi hak, dan "
    "kerap dipelajari negara lain yang menghadapi lahan pertanian terpecah-pecah."
)
d['topics'] = [
    {
        "topic_id": "I-04-t1",
        "titleId": "Konsep dan Klasifikasi Guna Lahan",
        "introId": "Analisis guna lahan dimulai dari bahasa baku: apa beda guna lahan dan tutupan lahan, dan sistem klasifikasi apa yang dipakai agar peta dari berbagai sumber dapat dibandingkan.",
        "subtopics": [
            {"id": "I-04-t1-s1", "titleId": "Guna lahan versus tutupan lahan", "explanationId": "Tutupan lahan menggambarkan penampang fisik permukaan yang dapat diamati dari citra, sedangkan guna lahan menggambarkan fungsi ekonomi dan sosial yang diberikan manusia. Sawah kosong dan sawah terawat punya tutupan mirip tetapi guna yang berbeda, dan perbedaan ini penting bagi kebijakan.", "misconception": "Menganggap guna lahan dan tutupan lahan sinonim; keduanya menjawab pertanyaan berbeda sehingga metode pemetaannya juga berbeda."},
            {"id": "I-04-t1-s2", "titleId": "Sistem klasifikasi Anderson USGS", "explanationId": "Sistem klasifikasi Anderson USGS menyusun kategori tutupan dan guna lahan dalam hierarki dari tingkat satu yang kasar hingga tingkat dua dan tiga yang rinci, disesuaikan dengan resolusi citra. Sistem ini menjadi standar historis yang banyak dipakai studi pemetaan guna lahan dari satelit.", "misconception": "Menganggap klasifikasi Anderson tak tergantung citra; tingkat kategori yang mungkin diturunkan bergantung resolusi dan kemampuan interpretasi data."},
            {"id": "I-04-t1-s3", "titleId": "Kategori lahan dalam rencana ruang Indonesia", "explanationId": "Dokumen ruang Indonesia mengelompokkan lahan ke dalam kawasan lindung dan kawasan budidaya beserta fungsinya seperti kawasan pertanian, perkotaan, dan pariwisata. Kategori ini mengikat karena menjadi dasar konfirmasi kesesuaian ruang untuk setiap usulan kegiatan.", "misconception": "Menganggap kategori rencana sama dengan kondisi nyata; peta pola ruang adalah ketetapan rencana yang bisa saja belum terwujud di lapangan."},
            {"id": "I-04-t1-s4", "titleId": "Pola guna lahan perdesaan dan perkotaan", "explanationId": "Pola guna lahan desa cenderung mengikuti kesesuaian tanah dan struktur kepemilikan, sedangkan pola kota mengikuti sewa bidang lahan dan aksesibilitas. Memahami pola ini membantu menebak arah perubahan lahan pada kawasan transisi pinggiran kota.", "misconception": "Menganggap pola kota ditentukan rencana semata; sebaran harga lahan dan akses sering menjadi penentu yang lebih kuat dari aturan rencana."},
            {"id": "I-04-t1-s5", "titleId": "Perubahan guna lahan multiwaktu", "explanationId": "Membandingkan peta guna lahan beberapa waktu menyingkap arah, laju, dan lokasi perubahan, misalnya aliran konversi sawah ke permukiman. Analisis multiwaktu adalah dasar pemantauan dan penilaian keberhasilan kebijakan kontrol konversi.", "misconception": "Membandingkan peta dari klasifikasi berbeda langsung; perubahan yang tampak bisa sekadar perbedaan definisi kategori antar peta."}
        ]
    },
    {
        "topic_id": "I-04-t2",
        "titleId": "Metode Survei Guna Lahan",
        "introId": "Peta guna lahan hanya sebaik data yang menyusunnya. Topik ini melatih metode survei dari udara, citra satelit, drone, hingga verifikasi lapangan.",
        "subtopics": [
            {"id": "I-04-t2-s1", "titleId": "Interpretasi foto udara dan satelit", "explanationId": "Interpretasi foto udara dan citra satelit memakai unsur warna, tekstur, pola, ukuran, dan bayangan untuk mengenali guna lahan. Kemampuan interpretasi diperkuat pengetahuan wilayah dan pemeriksaan lapangan pada titik-titik yang meragukan.", "misconception": "Menganggap citra resolusi tinggi otomatis memberi klasifikasi benar; interpretasi tetap subjektif dan wajib diverifikasi lapangan."},
            {"id": "I-04-t2-s2", "titleId": "Transek lapangan dan ground truthing", "explanationId": "Ground truthing memverifikasi hasil interpretasi citra dengan kunjungan lapangan pada titik sampel, biasanya dijalankan lewat jalur transek yang menembus berbagai jenis guna lahan. Praktik ini menghasilkan data benar-benar yang dipakai untuk kalibrasi dan uji akurasi peta.", "misconception": "Menganggap verifikasi cukup dilakukan dari mobil di jalan; banyak guna lahan hanya bisa dibaca masuk ke dalam petak dan berbicara dengan pemiliknya."},
            {"id": "I-04-t2-s3", "titleId": "Penggunaan peta kadaster dan peta desa", "explanationId": "Peta kadaster menyimpan batas bidang milik yang berguna untuk menautkan guna lahan dengan pemilik dan hak, sedangkan peta desa menyimpan pengetahuan lokal tentang lahan komunitas. Kedua sumber membantu analisis keluar dari sekadar penampang fisik permukaan.", "misconception": "Menganggap data spasial resmi selalu lengkap dan mutakhir; banyak batas bidang belum terpetakan akurat sehingga perlu pengecekan lapangan."},
            {"id": "I-04-t2-s4", "titleId": "Akuisisi citra drone", "explanationId": "Drone menghasilkan citra resolusi sangat tinggi dan terkini untuk kawasan kecil seperti kawasan permukiman atau plot pertanian, dengan biaya yang relatif terjangkau. Pengolahan citra drone memerlukan aturan penerbangan, kalibrasi geometri, dan pemahaman tentang kebutuhan akurasi proyek.", "misconception": "Menganggap drone menggantikan semua metode; untuk kawasan luas, satelit tetap lebih efisien dan drone lebih tepat untuk detail kecil."},
            {"id": "I-04-t2-s5", "titleId": "Kuesioner dan wawancara pendukung", "explanationId": "Kuesioner dan wawancara melengkapi data spasial dengan alasan konversi, biaya pemeliharaan, dan rencana pemilik lahan. Informasi ini menjelaskan kekuatan penggerak perubahan guna lahan yang tidak terbaca dari citra.", "misconception": "Menganggap analisis guna lahan selesai tanpa data sosial; tanpa motif pemilik, peta perubahan tidak bisa diartikan sebagai proses yang bisa dikebaki."}
        ]
    },
    {
        "topic_id": "I-04-t3",
        "titleId": "Kemampuan dan Kesesuaian Lahan",
        "introId": "Kerangka evaluasi lahan FAO menjadi tulang punggung penilaian lahan: kemampuan lahan mengukur keamanan penggunaan, kesesuaian lahan mencocokkan syarat guna dengan sifat lahan.",
        "subtopics": [
            {"id": "I-04-t3-s1", "titleId": "Kerangka evaluasi lahan FAO", "explanationId": "Kerangka FAO menyusun evaluasi lahan secara sistematis: mendefinisikan guna lahan yang dinilai, syaratnya, jenis lahan, lalu mencocokkan keduanya menjadi tingkat kesesuaian. Kerangka ini transparan sehingga hasilnya dapat dipertahankan dan diperbarui saat data berubah.", "misconception": "Menganggap evaluasi lahan hanya masalah pemetaan tanah; kerangka FAO selalu menyertakan guna dan pengelolaan sebagai bagian penilaian."},
            {"id": "I-04-t3-s2", "titleId": "Mutu lahan dan karakteristik lahan", "explanationId": "Karakteristik lahan adalah sifat terukur seperti kedalaman tanah dan kemiringan, sedangkan mutu lahan adalah kemampuan agregat seperti ketahanan erosi atau ketersediaan air. Mutu lahan biasanya diturunkan dari kombinasi karakteristik sehingga penilaian lebih stabil.", "misconception": "Mencocokkan syarat guna langsung dengan satu karakteristik; syarat guna hampir selalu bergantung beberapa mutu lahan yang saling berinteraksi."},
            {"id": "I-04-t3-s3", "titleId": "Sistem kelas kemampuan lahan", "explanationId": "Sistem kelas kemampuan memilah lahan dari kelas yang bebas untuk usaha pertanian intensif hingga kelas yang hanya layak untuk hutan atau konservasi. Klasifikasi ini melindungi lahan dari penggunaan yang menimbulkan kerusakan permanen.", "misconception": "Menganggap lahan kelas rendah tidak berharga; kelas rendah justru menunjukkan nilai konservasi atau kecocokan untuk kegunaan tertentu."},
            {"id": "I-04-t3-s4", "titleId": "Pencocokan syarat guna dengan lahan", "explanationId": "Pencocokan membandingkan setiap syarat guna dengan mutu lahan menghasilkan pembagian cocok, cocok bersyarat, dan tidak cocok. Hasilnya menunjukkan pengelolaan apa yang diperlukan untuk menutup kesenjangan antara lahan dan kebutuhan guna.", "misconception": "Menganggap lahan bersyarat sama dengan tidak cocok; kelas bersyarat justru menginformasikan investasi pengelolaan yang bisa mengubah kesesuaian."},
            {"id": "I-04-t3-s5", "titleId": "Pemetaan kesesuaian tanaman dan permukiman", "explanationId": "Kesesuaian dipetakan untuk berbagai guna secara sejajar, misalnya kesesuaian padi sawah, hortikultura, dan permukiman, sehingga konflik antar kegunaan terlihat jelas. Peta multi guna ini menjadi dasar perundingan alokasi dalam perencanaan ruang.", "misconception": "Menilai kesesuaian untuk satu guna saja lalu menyimpulkan lahan terbaik; lahan yang cocok untuk banyak guna justru paling berkonflik dan paling perlu didiskusikan."}
        ]
    },
    {
        "topic_id": "I-04-t4",
        "titleId": "Evaluasi Lahan dan Model Alokasi",
        "introId": "Setelah kesesuaian dipetakan, perencana menimbang alokasi: teknik tumpang susun berbobot, model perubahan CA-Markov, dan kendala daya dukung mengubah peta kesesuaian menjadi keputusan.",
        "subtopics": [
            {"id": "I-04-t4-s1", "titleId": "Analisis tumpang susun dan kesesuaian berbobot", "explanationId": "Analisis tumpang susun berbobot menggabungkan lapisan kriteria dengan skor dan bobot yang ditetapkan lewat pertimbangan pakar atau pembagian kepentingan. Metode ini fleksibel, tetapi hasilnya sangat sensitif terhadap pilihan bobot sehingga harus dibuat transparan.", "misconception": "Menganggap bobot adalah angka teknis objektif; bobot menyimpan pilihan nilai yang harus didiskusikan, bukan disembunyikan dalam perangkat lunak."},
            {"id": "I-04-t4-s2", "titleId": "Alokasi multi tujuan dan CA-Markov", "explanationId": "Model alokasi multi tujuan membagi lahan ke beberapa guna sekaligus dengan optimasi, sedangkan CA-Markov menggabungkan matriks peralihan Markov dengan aturan tetangga sel otomata untuk mensimulasikan pertumbuhan lahan. Keduanya membantu menguji konsekuensi kebijakan sebelum dijalankan.", "misconception": "Menganggap simulasi CA-Markov adalah prediksi pasti; model mengandalkan kecenderungan masa lalu dan aturan tetangga yang bisa berubah saat kebijakan baru."},
            {"id": "I-04-t4-s3", "titleId": "Penilaian daya dukung DDPL", "explanationId": "Penilaian daya dukung dan daya tampung lingkungan membandingkan pasokan lahan fisis dengan kebutuhan lahan penduduk untuk hidup dan aktivitas. Hasilnya menunjukkan apakah kawasan masih berimbang atau sudah terlampaui sehingga butuh kebijakan koreksi.", "misconception": "Menghitung daya dukung tanpa memperhitungkan perbaikan produktivitas dan arus komoditas antarwilayah yang mengubah kebutuhan lahan efektif."},
            {"id": "I-04-t4-s4", "titleId": "Kendala kawasan lindung dan LP2B", "explanationId": "Model alokasi wajib menyertakan kendala berupa kawasan lindung dan lahan sawah lindung yang tidak boleh dialokasikan untuk guna lain. Penanganan kendala ini menerjemahkan aturan hukum ke dalam perhitungan sehingga hasil model langsung terpakai dalam dokumen ruang.", "misconception": "Memperlakukan kendala lindung sebagai skornya saja; kendala hukum bersifat keras sehingga area yang dilarang wajib dikeluarkan dari opsi alokasi."},
            {"id": "I-04-t4-s5", "titleId": "Evaluasi skenario alokasi", "explanationId": "Setiap skenario alokasi dievaluasi menurut luas terlayani, dampak lingkungan, biaya implementasi, dan kepatuhan terhadap rencana induk. Evaluasi yang baik membandingkan skenario dengan kriteria sama agar pilihan bisa dibela secara terbuka.", "misconception": "Memilih skenario berdasarkan luas tertentu saja; skenario perlu dinilai menyeluruh karena kombinasi kebijakan yang berbeda bisa mencapai luas sama dengan konsekuensi berbeda."}
        ]
    },
    {
        "topic_id": "I-04-t5",
        "titleId": "Kontrol Konversi dan Instrumen Kebijakan",
        "introId": "Rencana hanya bekerja bila konversi lahan dikendalikan. Topik ini membedah instrumen yang dipakai Indonesia, dari LP2B sampai land banking dan pajak progresif.",
        "subtopics": [
            {"id": "I-04-t5-s1", "titleId": "Lahan sawah lindung LP2B UU 41/2009", "explanationId": "UU 41/2009 menetapkan lahan pertanian pangan berkelanjutan yang wajib dipertahankan oleh daerah beserta kewajiban pengelolaan dan perlindungan pemiliknya. Penetapan LP2B dilakukan lewat proses teknis dan penetapan resmi, disertai insentif dan larangan konversi kecuali keadaan tertentu.", "misconception": "Menganggap LP2B otomatis berlaku untuk semua sawah; LP2B hanya lahan yang telah ditetapkan resmi, sehingga proses penetapan itu sendiri menjadi persoalan kebijakan."},
            {"id": "I-04-t5-s2", "titleId": "Perizinan konversi dan sanksi", "explanationId": "Konversi lahan lindung hanya diizinkan dalam kondisi tertentu melalui persetujuan resmi, dengan kewajiban ganti karbon atau lahan pengganti serta sanksi bagi pelanggaran. Instrumen ini menegaskan bahwa kontrol konversi tidak berhenti pada peta, melainkan pada keputusan perizinan dan penegakan.", "misconception": "Menganggap sanksi administratif cukup; pelanggaran konversi sering ekonomis menguntungkan sehingga penegakan harus disertai insentif dan pemberdayaan."},
            {"id": "I-04-t5-s3", "titleId": "Instrumen land banking", "explanationId": "Land banking memungkinkan pemerintah mengumpulkan dan menyiapkan stok lahan untuk kebutuhan strategis seperti permukiman rakyat dan infrastruktur publik. Instrumen ini menjaga ketersediaan lahan di kawasan yang cepat tumbuh sebelum harga melonjak dan akses publik tertutup.", "misconception": "Menganggap land banking hanya urusan developer; land banking publik justru digunakan untuk menjamin ketersediaan lahan bagi kepentingan umum."},
            {"id": "I-04-t5-s4", "titleId": "Insentif, disinsentif, dan pajak lahan progresif", "explanationId": "Selain larangan, kebijakan guna lahan memakai insentif seperti kemudahan perizinan bagi pengembangan sesuai rencana, dan disinsentif seperti pajak progresif bagi lahan terlantar atau konversi yang tidak sesuai. Gabungan keduanya membuat kepatuhan lebih murah daripada pelanggaran.", "misconception": "Menganggap kontrol lahan hanya berupa larangan; kombinasi insentif sering lebih cepat mengubah perilaku pemilik lahan daripada penegakan semata."},
            {"id": "I-04-t5-s5", "titleId": "Kaskade RTRW-RDTR dalam praktik", "explanationId": "Dalam praktik, setiap keputusan lahan di tingkat petak diuji terhadap RDTR dan pola ruang RTRW di atasnya, sehingga kaskade dokumen menjadi tulang punggung kontrol konversi. Kelemahan pada satu tingkat dokumen langsung dirasakan di tingkat perizinan petak.", "misconception": "Menganggap RTRW cukup untuk mengendalikan petak; tanpa RDTR dan peraturan zonasi terinci, RTRW sulit diuji langsung pada tingkat lahan."}
        ]
    },
    {
        "topic_id": "I-04-t6",
        "titleId": "Ketenagaan, Konflik, dan Pemantauan",
        "introId": "Lahan tidak hanya soal peta dan angka, melainkan hak dan manusia. Topik ini menutup mata kuliah dengan antarmuka ketenagaan, penanganan konflik, dan disiplin pemantauan perubahan lahan.",
        "subtopics": [
            {"id": "I-04-t6-s1", "titleId": "Antarmuka ketenagaan dengan rencana guna lahan", "explanationId": "Rencana guna lahan menyentuh hak milik, hak ulayat, dan penggunaan yang sudah berjalan, sehingga antarmuka ketenagaan menjadi sumber konflik paling sering. Penggabungan data hak dengan peta rencana sejak awal mencegah keputusan yang menabrak hak yang sah.", "misconception": "Menganggap rencana atas ruang otomatis mengubah hak atas tanah; penetapan rencana tidak memperoleh lahan, pembebasan atau penyerahan hak harus diatur terpisah."},
            {"id": "I-04-t6-s2", "titleId": "Jenis konflik lahan dan penyelesaian", "explanationId": "Konflik lahan mencakup tumpang tindih sertifikat, klaim ulayat, dan gesekan antara rencana resmi dengan penggunaan yang sudah ada. Penyelesaian mencakup mediasi, verifikasi sejarah lahan, dan penyelarasan dokumen ruang dengan data hak secara bertahap.", "misconception": "Menganggap semua konflik lahan diselesaikan di pengadilan; banyak konflik lebih cepat beres lewat mediasi dan rekonsiliasi data antara instansi."},
            {"id": "I-04-t6-s3", "titleId": "Klaim tanah adat dan lahan komunitas", "explanationId": "Tanah ulayat dikelola masyarakat adat dengan aturan sendiri dan sering tidak muncul dalam peta resmi, meskipun diakui oleh regulasi pengakuan masyarakat hukum adat. Pengakuan ulayat dalam peta adalah prasyarat tata guna lahan yang adil dan konflik rendah.", "misconception": "Menganggap lahan tidak bersertifikat otomatis menjadi lahan kosong; lahan ulayat punya aturan kelola sendiri yang kuat dan sah menurut regulasi pengakuan masyarakat hukum adat."},
            {"id": "I-04-t6-s4", "titleId": "Pemantauan deret waktu GIS", "explanationId": "Deret waktu citra satelit diproses dalam GIS untuk memantau perubahan guna lahan secara rutin, dari konversi sawah sampai pembukaan hutan. Pemantauan rutin memungkinkan pemerintah bertindak dini sebelum perubahan menjadi sulit dipulihkan.", "misconception": "Menganggap pemantauan cukup sekali per periode rencana; perubahan lahan bisa berlangsung cepat sehingga siklus pantau harus lebih sering."},
            {"id": "I-04-t6-s5", "titleId": "Siklus revisi rencana guna lahan", "explanationId": "Rencana guna lahan tidak pernah final; ia direvisi pada siklus tetap maupun ketika data baru, konflik, atau kebijakan nasional menuntut penyesuaian. Disiplin revisi yang terdokumentasi menjaga rencana tetap hidup dan kredibel.", "misconception": "Menganggap revisi rencana adalah kegagalan; revisi berkala justru menandai rencana yang dikelola sungguh-sungguh, bukan dibiarkan usang."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Penggolongan kelas kemampuan lahan", "task": "Dari data survei tanah yang diberikan, tentukan kelas kemampuan lahan tiap satuan, lalu jelaskan keterbatasan penggunaan yang menyertai setiap kelas."},
    {"title": "Pemetaan kesesuaian tumpang susun berbobot", "task": "Bangun peta kesesuaian di QGIS dengan analisis tumpang susun berbobot untuk satu guna tertentu, dokumentasikan pilihan bobot, dan lakukan analisis sensitivitas terhadap perubahan bobot."},
    {"title": "Latihan alokasi CA-Markov di TerrSet", "task": "Jalankan simulasi perubahan guna lahan dengan CA-Markov dari dua peta masa lalu, nilai akurasi simulasi terhadap peta uji, dan simulasikan satu skenario kebijakan kontrol konversi."},
    {"title": "Transek lahan dan wawancara petani", "task": "Lakukan transek guna lahan di sebuah kecamatan dengan pencatatan lapangan, lalu wawancarai petani tentang tekanan konversi, persepsi LP2B, dan motif penggunaan lahan mereka."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan guna lahan dan tutupan lahan beserta contoh kasus di Indonesia yang memperlihatkan perbedaan itu.", "type": "konsep"},
    {"q": "Diberikan data karakteristik tanah dan kemiringan, tentukan kelas kemampuan lahan tiap satuan menggunakan tabel kriteria yang disediakan.", "type": "numerik"},
    {"q": "Apa perbedaan kelas lahan bersyarat dan lahan tidak sesuai dalam kerangka FAO, dan apa implikasinya bagi investasi pengelolaan?", "type": "konsep"},
    {"q": "Diskusikan efektivitas kebijakan LP2B dalam menahan konversi sawah di pinggiran kota, dengan menyebut instrumen pendukung yang diperlukan.", "type": "esai"},
    {"q": "Diberikan peta kesesuaian beserta lapisan kendala kawasan lindung, susun skenario alokasi lahan yang memenuhi kendala dan hitung luas tersedia untuk setiap guna.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menyamakan guna lahan dengan tutupan lahan sehingga analisis kebijakan salah sasaran.",
    "Menganggap hasil interpretasi citra sudah final tanpa verifikasi lapangan dan uji akurasi.",
    "Menetapkan bobot analisis tumpang susun tanpa dokumentasi dan uji sensitivitas.",
    "Menganggap penetapan LP2B berlaku untuk semua sawah padahal lahan harus ditetapkan resmi dahulu.",
    "Mengabaikan data hak dan klaim ulayat saat menyusun rencana alokasi lahan sehingga memicu konflik."
]
d['conceptualSummary'] = (
    "Tata guna lahan menghubungkan pengetahuan fisik lahan dengan keputusan ekonomi, hukum, dan sosial tentang pemakaiannya. "
    "Sistem klasifikasi dan metode survei menyediakan gambaran kondisi, kerangka FAO menyediakan cara menilai kemampuan dan "
    "kesesuaian, dan model alokasi mengubah penilaian itu menjadi pilihan kebijakan yang dapat diuji. Konteks Indonesia "
    "memperlihatkan bahwa instrumen seperti LP2B, land banking, dan kaskade RTRW-RDTR hanya bekerja bila didukung penegakan, "
    "insentif, dan legitimasi sosial. Antarmuka ketenagaan dan klaim ulayat mengingatkan bahwa lahan tidak pernah kosong dari "
    "manusia dan hak. Disiplin pemantauan deret waktu menjadikan kebijakan guna lahan bisa dinilai dan dikoreksi secara terus-menerus."
)
d['competenciesId'] = [
    "Mengklasifikasikan dan menyurvei guna lahan dengan metode penginderaan dan lapangan",
    "Melakukan evaluasi kemampuan dan kesesuaian lahan berbasis kerangka FAO",
    "Memodelkan alokasi lahan dengan alat tumpang susun dan CA-Markov",
    "Menafsirkan kebijakan LP2B, land banking, dan kontrol konversi",
    "Memantau perubahan lahan dan konflik dengan deret waktu GIS"
]
d['finalCompetency'] = "Mahasiswa mampu menyusun analisis dan rekomendasi tata guna lahan yang valid secara teknik, patuh secara hukum, dan adil secara sosial."

build('I-04', d)
