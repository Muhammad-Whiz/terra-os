# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/home/z/my-project/.modbuild')
from builder import build

d = {}
d['descriptionId'] = (
    "Ketimpangan Wilayah mempelajari disparitas antar manusia dan antar tempat beserta kebijakan yang meresponsnya. "
    "Mahasiswa menguasai perangkat pengukuran berupa kurva Lorenz, rasio Gini, dekomposisi Theil, indeks Williamson, "
    "dan pengujian konvergensi, serta mengevaluasi hipotesis U-kobalik Kuznets dan dinamika divergensi. Determinan "
    "dikaji secara historis dan geografis, memuncak pada kesenjangan pembangunan timur-barat Indonesia serta peran "
    "aglomerasi, keterpencilan, dan kebijakan. Mata kuliah menilai respons kebijakan, termasuk otonomi khusus untuk "
    "Papua dan Aceh, transfer pemerataan melalui DAU dan DAK, serta program afirmasi, dan ditutup dengan kerangka "
    "pemantauan menggunakan indikator BPS dan strategi pembangunan inklusif yang tidak meninggalkan wilayah mana pun."
)
d['deepIntroduction'] = (
    "Ketimpangan adalah salah satu pertanyaan moral paling sulit dalam pembangunan: seberapa besar jarak yang bisa "
    "diterima antara provinsi dengan gedung pencakar langit dan provinsi dengan layanan kesehatan yang terbatas. "
    "Geografi ketimpangan memberi jawaban dalam dua bahasa. Bahasa pertama adalah pengukuran: kurva Lorenz, rasio "
    "Gini, indeks Theil, dan Williamson mengubah kesan timpang menjadi angka yang bisa dibandingkan antar waktu dan "
    "antar wilayah. Bahasa kedua adalah penjelasan: mengapa jarak itu terbentuk, apakah ia mempersempit sendiri "
    "sebagaimana janji teori konvergensi, atau justru melebar sebagaimana peringatan kausalitas kumulatif Myrdal.\n\n"
    "Indonesia menyediakan kasus yang kaya untuk kedua bahasa itu. Kesenjangan pembangunan timur-barat yang "
    "membelah peta PDRB dan IPM nasional berakar pada sejarah kolonial, geografi kepulauan, dan kekuatan "
    "aglomerasi yang menumpuk di Jawa. Kebijakan merespons dengan otonomi khusus Papua dan Aceh, transfer "
    "pemerataan DAU dan DAK, serta program afirmasi dan penargetan desa. Modul ini melatih mahasiswa menghitung "
    "dan mendekomposisi ketimpangan, menguji konvergensi antarprovinsi, menilai kebijakan pemerataan secara "
    "kritis, dan membangun dasbor pemantauan pembangunan inklusif yang berguna bagi perumus kebijakan."
)
d['objectivesId'] = [
    "Membedakan konsep ketimpangan antarpersona dan antarwilayah",
    "Menghitung ukuran Gini, Theil, Williamson, dan Hoover",
    "Menguji konvergensi sigma dan beta antar provinsi Indonesia",
    "Menjelaskan determinan historis, geografis, dan kebijakan ketimpangan",
    "Mengevaluasi kebijakan otsus dan transfer pemerataan",
    "Merancang kerangka pemantauan pembangunan inklusif"
]
d['prerequisitesId'] = ["Analisis Wilayah", "Statistika", "Pembangunan Ekonomi"]
d['conceptsId'] = [
    {"term": "Rasio Gini", "en": "Gini ratio", "def": "Ukuran ketimpangan distribusi yang berkisar dari nol hingga satu, diturunkan dari luas antara kurva Lorenz dengan garis keseimbangan sempurna."},
    {"term": "Indeks Theil", "en": "Theil index", "def": "Ukuran ketimpangan berbasis entropi yang keunggulannya dapat didekomposisi menjadi ketimpangan antar kelompok dan di dalam kelompok wilayah."},
    {"term": "Indeks Williamson", "en": "Williamson index", "def": "Koefisien variasi PDRB per kapita antarwilayah yang diboboti penduduk, menjadi ukuran baku ketimpangan antarwilayah."},
    {"term": "Kurva Kuznets", "en": "Kuznets curve", "def": "Hipotesis yang memperkirakan ketimpangan naik pada tahap awal pembangunan lalu menurun setelah ekonomi matang, membentuk huruf U kobalik terhadap waktu."},
    {"term": "Konvergensi beta", "en": "Beta convergence", "def": "Kecenderungan wilayah miskin bertumbuh lebih cepat daripada wilayah kaya sehingga jarak pendapatan menyempit, diuji dengan regresi pertumbuhan terhadap tingkat awal."},
    {"term": "Otsus", "en": "Otsus (special autonomy)", "def": "Otonomi khusus yang memberi tambahan dana dan kewenangan kepada provinsi tertentu sebagai kebijakan afirmasi bagi kesenjangan dan konflik."},
    {"term": "Transfer pemerataan", "en": "Equalization transfer", "def": "Dana dari pemerintah pusat kepada daerah yang bertujuan menutup celah kemampuan fiskal agar pelayanan dasar tidak timpang antar wilayah."},
    {"term": "IPM", "en": "IPM", "def": "Indeks Pembangunan Manusia yang menggabungkan umur harapan hidup, pendidikan, dan standar hidup layak, menjadi ukuran kesejahteraan di luar pendapatan."},
    {"term": "Kesenjangan pembangunan timur-barat", "en": "East-West development gap", "def": "Pola ketimpangan besar antara kawasan barat Indonesia yang menjadi pusat kegiatan dengan kawasan timur yang tertinggal dalam berbagai indikator."}
]
d['theoriesId'] = [
    "Hipotesis U-kobalik Kuznets",
    "Hipotesis ketimpangan regional Williamson",
    "Kausalitas kumulatif Myrdal",
    "Pendekatan kapabilitas Sen",
    "Hipotesis konvergensi neoklasik"
]
d['applicationsId'] = [
    "Dasbor ketimpangan antarprovinsi dari data BPS",
    "Desain penilaian dampak dana otsus",
    "Dekomposisi ketimpangan antar kabupaten/kota",
    "Analisis penargetan desa tertinggal"
]
d['indonesiaExamples'] = [
    {"title": "Kesenjangan pembangunan timur-barat", "location": "Antara kawasan barat (Jawa, Sumatera) dan kawasan timur (NTT, Papua, Maluku)", "detail": "Peta PDRB per kapita dan IPM nasional secara konsisten menunjukkan kawasan timur tertinggal dari kawasan barat dalam hampir semua indikator. Ketimpangan ini bersumber dari kombinasi sejarah pengembangan yang menumpuk di Jawa, geografi kepulauan yang menaikkan biaya layanan, dan kekuatan aglomerasi yang menarik investasi ke barat."},
    {"title": "Otonomi khusus Papua", "location": "Provinsi-provinsi di kawasan Papua", "detail": "Otonomi khusus Papua memberi tambahan dana besar dan kewenangan lebih untuk mempercepat pembangunan kawasan yang paling tertinggal nasional. Evaluasi kebijakan ini menjadi contoh nyata tantangan afirmasi: tambahan dana perlu diiringi kapasitas kelembagaan, pelayanan dasar, dan legitimasi masyarakat setempat agar menyentuh kesejahteraan riil."},
    {"title": "Otonomi khusus Aceh pasca konflik", "location": "Provinsi Aceh", "detail": "Otonomi khusus Aceh lahir dalam konteks perdamaian setelah konflik bersenjata, memberi tambahan dana dan kewenangan khusus termasuk keuangan. Kasus ini memperlihatkan peran ketimpangan dan keadilan wilayah dalam penyelesaian konflik, sekaligus pentingnya tata kelola dana yang transparan."},
    {"title": "Penargetan desa tertinggal dengan Indeks Desa Membangun", "location": "Desa-desa di seluruh Indonesia", "detail": "Indeks Desa Membangun dari Kemendesa mengklasifikasikan desa menjadi sangat tertinggal hingga maju mandiri berdasarkan indikator kesejahteraan sosial dan ketahanan lingkungan. Indeks ini menjadi dasar penargetan program afirmasi sehingga bantuan diarahkan ke desa yang benar-benar tertinggal, memperlihatkan praktik penggunaan ukuran ketimpangan dalam kebijakan nyata."}
]
d['internationalExample'] = (
    "Kebijakan Kohesi Uni Eropa menjadi contoh utama mekanisme pemerataan antarwilayah internasional: negara "
    "anggota yang lebih kaya mengalokasikan dana besar bagi wilayah yang tertinggal melalui dana struktural. "
    "Kerangka ini sering dibandingkan dengan transfer DAU dan DAK di Indonesia untuk membahas desain pemerataan "
    "fiskal yang berpijak pada ukuran ketimpangan yang jelas."
)
d['topics'] = [
    {
        "topic_id": "I-08-t1",
        "titleId": "Konsep Ketimpangan",
        "introId": "Sebelum menghitung, mahasiswa perlu memilah jenis ketimpangan yang dibicarakan, karena antarpersona dan antarwilayah menjawab pertanyaan kebijakan yang berbeda.",
        "subtopics": [
            {"id": "I-08-t1-s1", "titleId": "Ketimpangan antarpersona versus antarwilayah", "explanationId": "Ketimpangan antarpersona membahas distribusi pendapatan antar individu atau rumah tangga, sedangkan antarwilayah membahas jarak rata-rata kesejahteraan antar tempat. Keduanya bisa bergerak berlawanan: wilayah bisa menyempit jaraknya sementara jarak antar penduduk di dalam wilayah melebar.", "misconception": "Menganggap memperbaiki ketimpangan antarwilayah otomatis memperbaiki ketimpangan antarpersona; keduanya membutuhkan instrumen kebijakan yang berbeda."},
            {"id": "I-08-t1-s2", "titleId": "Kemiskinan absolut dan relatif", "explanationId": "Kemiskinan absolut mengukur kekurangan terhadap garis kebutuhan dasar, sedangkan kemiskinan relatif mengukur jarak terhadap standar hidup masyarakat. Wilayah yang menurunkan kemiskinan absolut bisa tetap terasa timpang karena standar referensinya ikut naik.", "misconception": "Menganggap penurunan kemiskinan absolut berarti ketimpangan turun; distribusi bisa tetap tidak merata meskipun garis kemiskinan terlewati."},
            {"id": "I-08-t1-s3", "titleId": "Keadilan vertikal dan horizontal", "explanationId": "Keadilan vertikal menghendaki perlakuan berbeda sesuai kemampuan, misalnya pajak progresif, sedangkan keadilan horizontal menghendaki perlakuan setara bagi yang setara keadaan, termasuk setara antar wilayah. Kebijakan pemerataan sering harus menyeimbangkan kedua prinsip ini.", "misconception": "Menganggap keadilan hanya soal kekayaan; keadilan horizontal menuntut pelayanan publik setara bagi warga yang setara keadaan di wilayah mana pun."},
            {"id": "I-08-t1-s4", "titleId": "Kerangka keadilan spasial", "explanationId": "Keadilan spasial membahas bagaimana manfaat dan beban pembangunan terdistribusi di ruang, termasuk akses layanan dan beban lingkungan. Kerangka ini menuntut pembacaan peta, bukan hanya angka, karena keadilan selalu memiliki wajah geografis.", "misconception": "Menganggap keadilan dapat diukur tanpa ruang; distribusi yang adil secara agregat bisa timpang secara geografis."},
            {"id": "I-08-t1-s5", "titleId": "Etika distribusi antarwilayah", "explanationId": "Etika distribusi antarwilayah menanyakan dasar moral kebijakan: apakah prioritas diberikan kepada yang paling miskin, yang paling berpotensi produktif, atau yang paling jauh dari pusat. Pilihan etika ini menentukan desain program pemerataan dan bobot dalam analisis proyek.", "misconception": "Menganggap pertimbangan efisiensi dan pemerataan bertentangan mutlak; dalam banyak kasus, investasi pada wilayah miskin justru menaikkan pertumbuhan agregat."}
        ]
    },
    {
        "topic_id": "I-08-t2",
        "titleId": "Perangkat Pengukuran",
        "introId": "Topik inti teknis mata kuliah: menghitung dan mendekomposisi ketimpangan dengan kurva Lorenz, Gini, Theil, Williamson, dan Hoover.",
        "subtopics": [
            {"id": "I-08-t2-s1", "titleId": "Kurva Lorenz dan rasio Gini", "explanationId": "Kurva Lorenz mengurutkan unit distribusi menurut pendapatan dan memplot pangsa kumulatifnya, sedangkan rasio Gini menormalkan luas antara kurva dengan garis diagonal menjadi angka nol hingga satu. Untuk antarwilayah, Gini menghitung distribusi pendapatan total di antara provinsi, bukan antar rumah tangga.", "misconception": "Menganggap Gini antarwilayah sama dengan Gini ketimpangan penduduk; keduanya mengukur objek distribusi yang berbeda dan tidak dapat dibandingkan langsung."},
            {"id": "I-08-t2-s2", "titleId": "Dekomposisi entropi Theil", "explanationId": "Indeks Theil dapat dibagi menjadi komponen antar kelompok dan di dalam kelompok, misalnya antar pulau dan di dalam tiap pulau. Dekomposisi ini sangat berguna untuk mencari di mana ketimpangan sebenarnya bersemayam sebelum merancang kebijakan.", "misconception": "Menganggap ketimpangan nasional tinggi berarti ketimpangan antar kelompok juga tinggi; dekomposisi sering menunjukkan porsi terbesar berada di dalam kelompok."},
            {"id": "I-08-t2-s3", "titleId": "Koefisien variasi Williamson", "explanationId": "Indeks Williamson adalah koefisien variasi PDRB per kapita antarwilayah yang diboboti penduduk, sehingga provinsi kecil tidak mendominasi ukuran. Indeks ini menjadi ukuran baku ketimpangan antarwilayah di banyak studi karena mudah dihitung dan dibandingkan.", "misconception": "Menghitung koefisien variasi tanpa bobot penduduk lalu menyebutnya Williamson; hasil tanpa bobot bisa sangat berbeda dan bias."},
            {"id": "I-08-t2-s4", "titleId": "Indeks Hoover dan konsentrasi", "explanationId": "Indeks Hoover mengukur proporsi total pendapatan yang harus dipindahkan antar wilayah agar distribusi mencapai setara, memberi gambaran yang mudah dibaca. Ukuran konsentrasi semacam ini sering dipakai bersama Lorenz untuk menggambarkan konsentrasi kegiatan ekonomi.", "misconception": "Menganggap Hoover sama dengan Gini; Hoover berorientasi pada jumlah yang harus dipindahkan, sedangkan Gini pada luas deviasi kurva Lorenz."},
            {"id": "I-08-t2-s5", "titleId": "Mendekomposisi ketimpangan dalam dan antar kelompok", "explanationId": "Dekomposisi memilah ketimpangan total ke dalam porsi antar kelompok wilayah dan porsi di dalam kelompok, misalnya antar provinsi Jawa dan di dalam provinsi Jawa. Hasilnya menentukan tingkat pemerintahan mana yang lebih tepat menjadi sasaran kebijakan.", "misconception": "Memilih pembagian kelompok secara acak; hasil dekomposisi sangat bergantung pilihan kelompok sehingga harus dibela dengan alasan substantif."}
        ]
    },
    {
        "topic_id": "I-08-t3",
        "titleId": "Konvergensi dan Divergensi",
        "introId": "Apakah ketimpangan menyempit sendiri? Topik ini menguji teori konvergensi dengan data antarwilayah, termasuk hipotesis Kuznets dan Williamson.",
        "subtopics": [
            {"id": "I-08-t3-s1", "titleId": "Konvergensi sigma dan beta", "explanationId": "Konvergensi beta menyatakan wilayah miskin bertumbuh lebih cepat, diuji dengan regresi pertumbuhan terhadap tingkat awal, sedangkan konvergensi sigma menyatakan sebaran pendapatan antarwilayah menurun seiring waktu. Keduanya bisa berbeda: beta konvergen belum tentu sigma konvergen karena guncangan yang menyebar.", "misconception": "Menganggap hasil beta konvergen otomatis berarti ketimpangan menyempit; dispersi sigma harus dicek terpisah."},
            {"id": "I-08-t3-s2", "titleId": "Hipotesis U-kobalik Kuznets", "explanationId": "Kuznets memperkirakan ketimpangan naik pada tahap awal industrialisasi lalu menurun saat ekonomi matang. Hipotesis ini menjadi dasar banyak perdebatan, dan bukti antarwilayah menunjukkan pola yang bergantung negara dan periode, tidak selalu mengikuti U kobalik.", "misconception": "Menganggap U kobalik berlaku otomatis; kebijakan distribusi dan kelembagaan dapat mengubah bentuk kurva sepenuhnya."},
            {"id": "I-08-t3-s3", "titleId": "Kurva empiris Williamson", "explanationId": "Williamson menemukan pola U kobalik pada data antarwilayah negara-negara berkembang, memperkirakan ketimpangan naik dulu lalu turun. Kurva ini menjadi rujukan klasik ketimpangan regional, meskipun banyak studi belakangan menemukan pola yang lebih bervariasi.", "misconception": "Menganggap kurva Williamson adalah hukum; ia adalah generalisasi historis yang harus diuji untuk setiap negara dan periode."},
            {"id": "I-08-t3-s4", "titleId": "Jebakan kemiskinan dan lingkungan", "explanationId": "Jebakan kemiskinan-lingkungan menjelaskan wilayah miskin yang bergantung sumber daya rapuh terjebak dalam lingkaran: kemiskinan mendorong eksploitasi, kerusakan menurunkan produktivitas, dan ketimpangan bertahan. Memutus jebakan memerlukan intervensi yang mengubah struktur insentif, bukan bantuan rutin semata.", "misconception": "Menganggap wilayah tertinggal hanya butuh dana; tanpa perubahan struktur insentif dan akses, dana tambahan tidak memutus jebakan."},
            {"id": "I-08-t3-s5", "titleId": "Konvergensi klaster dan spill-over spasial", "explanationId": "Konvergensi klaster menggambarkan kelompok wilayah yang konvergen ke tingkat berbeda, sementara spill-over spasial berarti pertumbuhan satu wilayah memengaruhi tetangganya. Pengujian modern memasukkan kedua hal ini dengan metode ekonometrik spasial.", "misconception": "Menganggap semua wilayah menuju satu keseimbangan; klaster konvergensi menunjukkan keseimbangan bisa berbeda antar kelompok wilayah."}
        ]
    },
    {
        "topic_id": "I-08-t4",
        "titleId": "Determinan Ketimpangan Regional",
        "introId": "Mengapa ketimpangan terbentuk dan bertahan? Topik ini menelusuri akar historis, geografis, dan kebijakan, memuncak pada kesenjangan timur-barat Indonesia.",
        "subtopics": [
            {"id": "I-08-t4-s1", "titleId": "Warisan kolonial dan historis", "explanationId": "Struktur ekonomi kolonial menempatkan produksi ekspor di wilayah tertentu dan pelayanan di pusat administrasi, meninggalkan jejak struktur kota, infrastruktur, dan pendidikan hingga kini. Warisan ini menjelaskan mengapa lokasi kegiatan ekonomi Indonesia hari ini bukan hasil pasar hari ini semata.", "misconception": "Menganggap sejarah hanya hiasan dalam analisis ketimpangan; struktur awal justru menentukan jalur pergerakan ekonomi berikutnya."},
            {"id": "I-08-t4-s2", "titleId": "Geografi fisik dan keterpencilan", "explanationId": "Jarak, kepulauan, medan, dan risiko bencana menaikkan biaya pelayanan dan investasi di wilayah tertentu secara permanen. Keterpencilan bukan penentuan takdir, tetapi batasan struktural yang harus dianggarkan dalam kebijakan pelayanan.", "misconception": "Menganggap keterpencilan hanya soal jarak; biaya administrasi, ketahanan infrastruktur, dan akses pendidikan turut dibentuk oleh kondisi fisik."},
            {"id": "I-08-t4-s3", "titleId": "Kekuatan aglomerasi", "explanationId": "Aglomerasi menarik kegiatan, tenaga kerja terampil, dan investasi ke wilayah yang sudah maju, memperlebar jarak dengan pinggiran. Kekuatan ini menjelaskan mengapa pertumbuhan nasional yang baik tidak selalu menyempitkan ketimpangan antarwilayah.", "misconception": "Menganggap pertumbuhan nasional tinggi otomatis pemerata; aglomerasi justru bisa memperbesar jarak ketika efek menyerap dominan."},
            {"id": "I-08-t4-s4", "titleId": "Efek kebijakan dan desentralisasi", "explanationId": "Kebijakan nasional dapat memperlebar atau menyempitkan ketimpangan, tergantung arah investasi, transfer fiskal, dan kewenangan daerah. Desentralisasi memberi ruang inisiatif lokal sekaligus risiko ketimpangan antardaerah yang mampu dan yang tidak mampu mengelola.", "misconception": "Menganggap desentralisasi otomatis pemerata; tanpa transfer pemerataan yang kuat, desentralisasi bisa memperlebar jarak antardaerah."},
            {"id": "I-08-t4-s5", "titleId": "Kesenjangan pembangunan timur-barat Indonesia", "explanationId": "Kesenjangan timur-barat adalah gabungan warisan sejarah, geografi kepulauan, dan kekuatan aglomerasi di kawasan barat, ditambah kapasitas kelembagaan yang berbeda. Memahami ketiga akar ini penting agar kebijakan tidak berhenti pada distribusi dana, tetapi menyentuh struktur penyebabnya.", "misconception": "Menganggap kesenjangan timur-barat dapat ditutup dengan tambahan dana semata; kapasitas kelembagaan dan konektivitas sama pentingnya."}
        ]
    },
    {
        "topic_id": "I-08-t5",
        "titleId": "Respons Kebijakan",
        "introId": "Bagaimana negara merespons ketimpangan? Topik ini menilai otonomi khusus, transfer pemerataan, program afirmasi, dan dinamika desentralisasi.",
        "subtopics": [
            {"id": "I-08-t5-s1", "titleId": "Otonomi khusus Papua dan Aceh", "explanationId": "Otonomi khusus memberi tambahan dana dan kewenangan bagi Papua dan Aceh sebagai respons atas kesenjangan struktural dan sejarah konflik. Penilaian kebijakan ini menuntut ukuran yang tepat: bukan sekadar arus dana, melainkan perbaikan pelayanan dasar dan kesejahteraan masyarakat.", "misconception": "Menganggap keberhasilan otsus diukur dari arus dana yang turun; ukuran yang benar adalah perbaikan hasil pelayanan dan kesejahteraan."},
            {"id": "I-08-t5-s2", "titleId": "Transfer pemerataan DAU dan DAK", "explanationId": "DAU menutup celah fiskal daerah, sedangkan DAK mengarahkan dana ke program nasional tertentu seperti pendidikan dan kesehatan. Keduanya menjadi tulang punggung pemerataan fiskal agar standar pelayanan dasar tidak tergantung kekayaan lokal.", "misconception": "Menganggap transfer pemerataan menghambat kemandirian daerah; transfer justru menyediakan dasar pelayanan minimal yang tidak bisa dipenuhi daerah miskin sendirian."},
            {"id": "I-08-t5-s3", "titleId": "Program afirmasi infrastruktur", "explanationId": "Program afirmasi infrastruktur mengarahkan pembangunan jalan, pelabuhan, listrik, dan internet ke wilayah tertinggal untuk menurunkan biaya akses secara permanen. Keberhasilannya diukur dari perbaikan aksesibilitas dan harga barang, bukan dari volume pembangunan.", "misconception": "Mengukur program afirmasi dari panjang jalan dibangun; ukuran yang benar adalah perubahan akses dan harga yang dirasakan penduduk."},
            {"id": "I-08-t5-s4", "titleId": "Warisan IDT dan Indeks Desa Membangun", "explanationId": "Program Inpres Desa Tertinggal menjadi awal penargetan wilayah tertinggal di Indonesia, kemudian berkembang menjadi klasifikasi desa dengan Indeks Desa Membangun. Evolusi ini menunjukkan perbaikan data dan penargetan dalam kebijakan pemerataan, sekaligus risiko stigmatisasi wilayah yang diberi label tertinggal.", "misconception": "Menganggap klasifikasi tertinggal hanya teknik statistik; label ini memengaruhi prioritas anggaran dan persepsi masyarakat sehingga perlu dikelola hati-hati."},
            {"id": "I-08-t5-s5", "titleId": "Desentralisasi dan dinamika ketimpangan", "explanationId": "Desentralisasi mengubah dinamika ketimpangan dengan memberi daerah ruang inisiatif, namun juga memperbesar jarak antardaerah yang mampu memanfaatkan kewenangan dan yang tidak. Kebijakan yang tepat memasangkan kewenangan dengan dukungan kapasitas bagi daerah yang tertinggal.", "misconception": "Menganggap lebih banyak kewenangan selalu lebih baik; tanpa kapasitas dan dukungan, kewenangan tambahan justru memperlebar jarak."}
        ]
    },
    {
        "topic_id": "I-08-t6",
        "titleId": "Pemantauan dan Pembangunan Inklusif",
        "introId": "Topik penutup melatih pembangunan sistem pemantauan yang berguna dan kerangka pembangunan inklusif yang menjangkau semua wilayah.",
        "subtopics": [
            {"id": "I-08-t6-s1", "titleId": "Pemantauan IPM", "explanationId": "IPM menjadi ukuran kesejahteraan non-pendapatan yang diterbitkan BPS untuk provinsi dan kabupaten/kota, memadukan umur, pendidikan, dan standar hidup. Dalam pemantauan ketimpangan, IPM melengkapi PDRB karena pendapatan tinggi tidak otomatis berarti pembangunan manusia tinggi.", "misconception": "Menganggap IPM tinggi otomatis berarti pendapatan tinggi; kedua ukuran bisa bergerak berlawanan dan perlu dibaca bersama."},
            {"id": "I-08-t6-s2", "titleId": "Statistik kemiskinan dan ketimpangan BPS", "explanationId": "BPS menerbitkan statistik kemiskinan dan rasio gini antarpersona beserta PDRB antarwilayah, menyediakan basis data pemantauan yang rutin. Pemantauan yang baik membaca ketimpangan antarpersona dan antarwilayah bersamaan karena keduanya menjawab persoalan berbeda.", "misconception": "Membaca satu ukuran dan menyimpulkan seluruh kondisi ketimpangan; setiap ukuran menyoroti aspek yang berbeda."},
            {"id": "I-08-t6-s3", "titleId": "Kerangka pertumbuhan inklusif", "explanationId": "Pertumbuhan inklusif menuntut manfaat pertumbuhan terjangkau semua kelompok dan wilayah, bukan hanya tercatat di agregat. Indikator inklusif mencakup distribusi akses layanan, pekerjaan berkualitas, dan peluang wilayah tertinggal untuk berpartisipasi.", "misconception": "Menganggap pertumbuhan tinggi otomatis inklusif; tanpa indikator distribusi, pertumbuhan bisa mengabaikan sebagian besar penduduk."},
            {"id": "I-08-t6-s4", "titleId": "Strategi ekspansi kapabilitas", "explanationId": "Pendekatan kapabilitas Sen menempatkan kemampuan manusia menjalani hidup yang bernilai sebagai tujuan pembangunan, melampaui pendapatan. Dalam konteks wilayah, strategi ekspansi kapabilitas menuntut investasi pendidikan, kesehatan, dan mobilitas yang memungkinkan penduduk wilayah tertinggal memilih kehidupan yang lebih baik.", "misconception": "Menganggap pendapatan adalah satu-satunya ukuran kesejahteraan; kapabilitas mencakup kebebasan dan kesempatan yang tidak tercermin dalam uang."},
            {"id": "I-08-t6-s5", "titleId": "Dasbor SDGs tidak meninggalkan siapa pun", "explanationId": "Prinsip SDGs tidak meninggalkan siapa pun menuntut dasbor pemantauan yang mampu memilah hasil antar kelompok dan wilayah. Dasbor yang baik menampilkan data terpilah hingga tingkat kabupaten/kota agar kelompok yang tertinggal terlihat dan tidak tersembunyi di balik rata-rata nasional.", "misconception": "Menganggap rata-rata nasional yang membaik berarti tidak ada yang tertinggal; rata-rata dapat menyembunyikan kelompok yang stagnan atau memburuk."}
        ]
    }
]
d['practicalExercises'] = [
    {"title": "Dekomposisi Theil antarprovinsi", "task": "Hitung indeks Theil dari data PDRB per kapita provinsi, dekomposisi menjadi porsi antar kelompok pulau dan di dalam kelompok, lalu interpretasikan di mana ketimpangan bersemayam."},
    {"title": "Estimasi konvergensi sigma dan beta", "task": "Jalankan estimasi konvergensi sigma dan beta antarprovinsi menggunakan deret PDRB per kapita, uji kepekaan hasil terhadap pilihan periode, dan tulis interpretasi."},
    {"title": "Deret waktu indeks Williamson", "task": "Bangun deret waktu indeks Williamson antarprovinsi sepanjang satu dekade, plot trennya, dan diskusikan apakah pola mendukung atau menolak kurva Williamson."},
    {"title": "Wawancara di wilayah penerima otsus", "task": "Lakukan wawancara terstruktur di wilayah penerima otonomi khusus tentang perubahan pelayanan dasar, lalu tulis analisis yang menghubungkan temuan lapangan dengan indikator BPS yang tersedia."}
]
d['evaluationQuestions'] = [
    {"q": "Jelaskan perbedaan ketimpangan antarpersona dan antarwilayah, beserta alasan mengapa keduanya harus dipantau terpisah.", "type": "konsep"},
    {"q": "Diberikan data PDRB per kapita dan penduduk provinsi, hitung indeks Williamson dan interpretasikan tingkat ketimpangan yang dihasilkan.", "type": "numerik"},
    {"q": "Apa perbedaan konvergensi beta dan konvergensi sigma, dan mengapa keduanya bisa memberi kesimpulan berbeda?", "type": "konsep"},
    {"q": "Diskusikan efektivitas otonomi khusus dan transfer pemerataan dalam menutup kesenjangan pembangunan timur-barat Indonesia.", "type": "esai"},
    {"q": "Dari data distribusi yang diberikan, hitung rasio Gini dan dekomposisi Theil menjadi porsi antar dan di dalam kelompok wilayah, lalu interpretasikan hasilnya.", "type": "numerik"}
]
d['commonMistakes'] = [
    "Menganggap perbaikan rata-rata nasional berarti semua wilayah membaik tanpa memeriksa distribusi antarwilayah.",
    "Menghitung indeks Williamson tanpa bobot penduduk sehingga provinsi kecil mendominasi ukuran.",
    "Menyamakan Gini antarpersona dengan ukuran Gini antarwilayah dan membandingkannya langsung.",
    "Menganggap konvergensi beta otomatis berarti ketimpangan menyempit tanpa memeriksa konvergensi sigma.",
    "Menilai program pemerataan dari arus dana yang tersalurkan, bukan dari perbaikan pelayanan dan kesejahteraan yang dirasakan."
]
d['conceptualSummary'] = (
    "Ketimpangan wilayah adalah persoalan pengukuran, penjelasan, dan nilai yang harus dijawab sekaligus. Perangkat Lorenz, Gini, "
    "Theil, Williamson, dan konvergensi menyediakan cara mengukur dan menguji apakah jarak antarwilayah menyempit atau melebar. "
    "Determinan historis, geografis, dan kekuatan aglomerasi menjelaskan mengapa kesenjangan timur-barat Indonesia bertahan, dan "
    "mengapa pertumbuhan nasional tidak selalu pemerata. Kebijakan merespons dengan otsus, transfer pemerataan, program afirmasi, "
    "dan penargetan desa yang menuntut evaluasi berbasis hasil, bukan arus dana. Pembangunan inklusif menuntut dasbor pemantauan "
    "yang mampu memilah data agar kelompok yang tertinggal tidak tersembunyi di balik rata-rata."
)
d['competenciesId'] = [
    "Mengukur ketimpangan antarwilayah dengan Gini, Theil, dan Williamson",
    "Menguji hipotesis konvergensi dan divergensi secara empiris",
    "Menjelaskan determinan kesenjangan timur-barat",
    "Menilai kebijakan otsus dan transfer terhadap tujuan ketimpangan",
    "Merancang dasbor pemantauan pembangunan inklusif"
]
d['finalCompetency'] = "Mahasiswa mampu mengukur, menjelaskan, dan mengevaluasi ketimpangan wilayah secara kritis untuk mendukung kebijakan pembangunan yang inklusif."

build('I-08', d)
