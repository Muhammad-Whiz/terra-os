# -*- coding: utf-8 -*-
import json

L1 = {
    "id": "rsf-m3-l1",
    "title": "Elemen Interpretasi Visual Citra",
    "minutes": 25,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menjelaskan posisi interpretasi visual di era pengolahan citra digital.",
        "Menyebutkan dan menerapkan tujuh elemen interpretasi citra pada kasus sederhana.",
        "Memakai bayangan dan tekstur untuk menilai tinggi serta kerapatan objek pada citra.",
        "Memakai lokasi dan asosiasi sebagai konteks untuk mengonfirmasi identifikasi.",
        "Menyusun prosedur interpretasi visual yang terdokumentasi dan dapat diperiksa."
    ],
    "prerequisites": [
        "Menyelesaikan modul rsf-m1 dan rsf-m2 tentang fisika citra dan sensor",
        "Terbiasa membaca citra warna sejati dan warna palsu"
    ],
    "keyConcepts": [
        { "term": "Interpretasi visual", "definition": "Proses mengenali dan mengidentifikasi objek serta fenomena pada citra dengan memanfaatkan elemen-elemen citra secara terstruktur." },
        { "term": "Rona dan warna", "definition": "Kepekatan abu-abu atau warna pada citra yang mencerminkan perbedaan pantulan objek; dasar paling mendasar identifikasi." },
        { "term": "Tekstur", "definition": "Kerapatan variasi rona dalam area pada citra yang mencerminkan struktur permukaan seperti kanopi hutan atau atap kampung." },
        { "term": "Pola", "definition": "Susunan berulang objek di ruang, misalnya pola petakan sawah atau pola jaringan jalan, yang membawa informasi kegiatan manusia." },
        { "term": "Bayangan", "definition": "Wilayah gelap akibat objek menghalangi radiasi; menyediakan informasi tinggi dan bentuk, tetapi menyembunyikan permukaan di bawahnya." },
        { "term": "Lokasi (site)", "definition": "Posisi objek relatif terhadap lingkungannya, misalnya permukiman di pesisir atau kebun di lereng, yang membantu mengonfirmasi identifikasi." },
        { "term": "Asosiasi", "definition": "Objek lain yang lazim muncul bersama objek yang dicari, misalnya pabrik sawit yang menyertai kebun kelapa sawit." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Mengapa Interpretasi Visual Tetap Penting",
            "level": 1,
            "contentMd": "Pengolahan citra digital mampu mengklasifikasikan ribuan piksel dalam sekejap, sehingga muncul kesan bahwa interpretasi visual sudah usang. Kenyataannya sebaliknya: interpretasi visual adalah alat kontrol mutu bagi pengolahan digital, alat eksplorasi awal, dan satu satunya cara cepat memahami situasi darurat dari citra.\n\nTiga alasan menjelaskan daya tahannya. Pertama, mesin klasifikasi bekerja pada nilai piksel tanpa memahami makna; kesalahan klasifikasi yang aneh secara logika sering justru mudah dikenali mata manusia. Kedua, banyak objek dikenali bukan dari warna, tetapi dari susunan ruang seperti pola jalan dan bentuk petakan, yang belum tuntas diwakili nilai piksel. Ketiga, verifikasi lapangan dan penilaian akurasi klasifikasi memerlukan penerjemah manusia yang membaca citra dengan elemen interpretasi.\n\nInterpretasi visual juga menjadi keterampilan darurat. Saat bencana, petugas sering membaca citra terbaru secara langsung untuk menilai keadaan sebelum klasifikasi sempat dijalankan. Karena itu jalur ini menempatkan interpretasi visual sebelum klasifikasi digital: mahasiswa harus mampu menamai objek dari citra dengan alasan yang bisa dijelaskan, sebelum menyuruh mesin menebak."
        },
        {
            "id": "s2",
            "heading": "Tujuh Elemen Interpretasi Citra",
            "level": 1,
            "contentMd": "Tradisi interpretasi citra menyusun elemen yang diurutkan dari yang paling dasar hingga yang paling kontekstual.\n\n- Rona dan warna: perbedaan kegelapan atau warna antar objek; elemen pertama yang diobservasi dan dasar seluruh elemen lain.\n- Ukuran: besaran objek dibandingkan dengan objek yang dikenal; ukuran yang tak wajar menolak hipotesis identifikasi.\n- Bentuk: siluet objek; bangunan persegi, jalan lurus atau berkelok menurut medan, dan sungai bercabang memiliki bentuk khas.\n- Tekstur: kerapatan variasi rona; kanopi hutan menampilkan tekstur kasar, rumput halus, atap seng rapi.\n- Pola: susunan berulang objek; petakan sawah berpola seragam, permukiman mengikuti pola jalan.\n- Bayangan dan tinggi: bayangan menyatakan tinggi dan bentuk tiga dimensi, menolong mengenali menara, pohon, dan relief.\n- Lokasi dan asosiasi: posisi objek terhadap lingkungan serta kehadiran objek pendamping yang logis.\n\nKekuatan interpretasi muncul ketika elemen digabungkan. Objek berwarna gelap berbentuk garis mengalir dari lereng ke dataran, dikelilingi sawah, hampir pasti adalah sungai, bukan jalan, karena lokasi dan asosiasinya mendukung. Satu elemen saja selalu ambigu; kombinasi elemen itulah yang menghasilkan identifikasi yang bisa dipertanggungjawabkan."
        },
        {
            "id": "s3",
            "heading": "Tekstur, Pola, dan Bayangan dalam Praktik",
            "level": 2,
            "contentMd": "Tekstur adalah elemen yang paling sering menyelamatkan interpretasi di wilayah tropis. Kanopi hutan alami menampilkan tekstur kasar dan tak beraturan; kebun kelapa sawit menampilkan tekstur berulang yang rapi akibat tanam dalam barisan; rumput dan lahan terbuka menampilkan tekstur halus. Pada citra beresolusi menengah, perbedaan tekstur sering lebih menentukan daripada warna, karena warna vegetasi berubah menurut musim.\n\nPola menyatakan kegiatan manusia. Pola petakan sawah berbentuk kotak atau membentang mengikuti kontur; pola permukiman menyusuri jalan atau menggerombol di persil; pola kebun sawit berbarisan teratur. Ketika pola tampil pada citra, mahasiswa dapat menafsirkan penggunaan lahan bahkan tanpa warna yang kuat, misalnya pada citra radar yang dihaluskan.\n\nBayangan menyediakan dimensi ketiga. Pada citra pagi, bayangan menara, pohon tinggi, dan lereng memperlihatkan tinggi serta bentuk; pada interpretasi relief, bayangan membantu membaca arah lereng. Bayangan juga menjadi sumber bias: objek di dalam bayangan sulit diidentifikasi, dan area tertutup awan atau asap mustahil dibaca. Praktik yang baik adalah mencatat arah cahaya akuisisi dari metadata, sehingga bayangan tidak salah tafsir sebagai fitur permukaan yang gelap."
        },
        {
            "id": "s4",
            "heading": "Lokasi dan Asosiasi sebagai Konteks",
            "level": 3,
            "contentMd": "Dua elemen terakhir mengikat interpretasi ke pengetahuan geografis. Lokasi menyatakan posisi objek terhadap lingkungan: permukiman di tepi muara, sawah di dataran aluvial, kebun di lereng vulkanik, dan garam atau tambak di pesisir. Ketika dua kandidat identifikasi sama kuat menurut warna dan bentuk, lokasi sering menjadi penentu.\n\nAsosiasi menyatakan hubungan kehadiran objek. Kebun kelapa sawit berskala komersial biasanya disertai pabrik pengolahan dan jaringan jalan angkut; pelabuhan disertai area penumpukan kontainer dan jalan utama; objek keagamaan di desa disertai permukiman. Asosiasi membantu memilih antara kandidat yang bentuknya mirip, misalnya membedakan kolam tambak dari kolam pembuangan industri melalui infrastruktur pendampingnya.\n\nElemen kontekstual ini juga mengajarkan keterbatasan interpretasi. Mengandalkan asosiasi tanpa data pendukung bisa menjadi stereotype: kebun di lereng tidak selalu sawah, dan permukiman tepi muara tidak selalu nelayan. Karena itu interpretasi profesional selalu menutup siklus dengan verifikasi: konfirmasi lapangan, citra resolusi tinggi, atau data atribut resmi. Menuliskan tingkat keyakinan per identifikasi, tinggi, sedang, atau rendah, membuat hasil interpretasi jujur dan dapat diuji."
        },
        {
            "id": "s5",
            "heading": "Prosedur Interpretasi yang Terdokumentasi",
            "level": 4,
            "contentMd": "Interpretasi yang disiplin berjalan sebagai prosedur, bukan melamun di atas citra. Langkah pertama menetapkan tujuan dan daftar kelas yang dicari, misalnya tujuh kelas tutupan lahan. Langkah kedua memilih citra dan kombinasi band yang sesuai, lalu mencatat tanggal akuisisi dan kondisi cuaca. Langkah ketiga menjelajahi citra pada beberapa skala zoom untuk membangun pemahaman wilayah sebelum identifikasi rinci.\n\nLangkah keempat melakukan identifikasi per poligon atau per titik dengan mencatat elemen yang dipakai: warna, tekstur, pola, lokasi, dan asosiasi. Langkah kelima menyusun daftar keraguan: poligon yang tidak pasti ditandai untuk pemeriksaan lanjutan, bukan dipaksa diberi nama. Langkah keenam memverifikasi sampel melalui lapangan atau citra sangat halus, lalu menghitung kesesuaian sampel sebagai dasar pernyataan akurasi.\n\nDokumentasi yang dihasilkan berupa tabel interpretasi dan catatan keputusan membuat pekerjaan dapat diperiksa orang lain dan dapat dilanjutkan tanpa mengulang dari nol. Untuk proyek mahasiswa, prosedur ringkas ini sering menjadi pembeda: laporan yang memuat elemen interpretasi per kelas terlihat matang, sedangkan laporan yang hanya menyertakan peta hasil terlihat seperti tebakan yang diwarnai."
        }
    ],
    "exercise": {
        "title": "Latihan: Menginterpretasi Empat Cuplikan Citra",
        "prompt": "Empat cuplikan citra dideskripsikan sebagai berikut. Cuplikan A: poligon berpola kotak berulang, tekstur halus, terletak di dataran dekat sungai besar, warna cerah pada band inframerah dekat saat musim tanam. Cuplikan B: area luas dengan tekstur kasar tak beraturan, bayangan tebal di tepian, terletak di pegunungan, gelap pada band SWIR. Cuplikan C: barisan objek berulang rapat dengan arah tetap, tekstur berulang, disertai bangunan besar dan jaringan jalan angkut di tepinya. Cuplikan D: permukaan sangat gelap hampir merata di band NIR dan SWIR, berbatasan dengan tanah terang, terletak di teluk tenang. Untuk setiap cuplikan, identifikasi objek yang paling mungkin, sebutkan minimal tiga elemen interpretasi yang menopangnya, dan tuliskan satu alternatif kandidat serta cara mengujinya.",
        "hints": [
            "Padukan elemen dasar (warna, tekstur, pola) dengan elemen kontekstual (lokasi, asosiasi) sebelum menyimpulkan.",
            "Alternatif kandidat harus diuji dengan elemen yang belum dipakai, misalnya pola tanam musiman atau infrastruktur pendamping."
        ],
        "solution": "Cuplikan A: sawah irigasi atau sawah dataran; elemen pendukung: pola petakan kotak berulang, lokasi di dataran dekat sungai (sumber air), warna cerah NIR saat musim tanam yang mencerminkan vegetasi tanaman padi; alternatif: lahan basih tanaman lain atau tambak tawar; uji: periksa perubahan warna antar musim, sawah berubah cerah gelap mengikuti tanam, dan periksa infrastruktur irigasi. Cuplikan B: hutan alami di pegunungan; elemen pendukung: tekstur kasar tak beraturan, bayangan tebal yang menandakan kanopi tinggi dan relief, gelap SWIR karena vegetasi lembap; alternatif: perkebunan tua di lereng; uji: periksa keberadaan pola barisan; kebun menampilkan susunan teratur yang hilang pada hutan alami. Cuplikan C: kebun kelapa sawit komersial dengan pabrik pengolahan; elemen pendukung: barisan berulang rapat dengan arah tetap (pola tanam), asosiasi bangunan besar dan jalan angkut (pabrik dan logistik), tekstur berulang; alternatif: karet atau kelapa kebun rakyat; uji: ukuran barisan kebun rakyat biasanya tak serapi dan asosiasi pabrik berkurang. Cuplikan D: badan air tenang seperti teluk atau danau; elemen pendukung: gelap NIR dan SWIR karena air menyerap kuat, permukaan hampir merata (tekstur sangat halus), berbatasan tanah terang; alternatif: kolam tambak luas; uji: periksa adanya sekat petakan dan bangunan pesisir; teluk tenang tanpa sekat, tambak berpola kotak dengan sekat tanggul."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press.",
        "Jensen, J. R. (2016). Introductory Digital Image Processing: A Remote Sensing Perspective (4th ed.). Pearson.",
        "European Space Agency. Copernicus Data Space Ecosystem untuk citra latihan: dataspace.copernicus.eu."
    ]
}

L2 = {
    "id": "rsf-m3-l2",
    "title": "Kunci Interpretasi dan Identifikasi Tutupan Lahan",
    "minutes": 30,
    "objectives": [
        "Setelah pelajaran ini mahasiswa mampu menyusun kunci interpretasi berbasis elemen citra untuk kelas tutupan lahan tertentu.",
        "Mengidentifikasi agroekosistem utama Indonesia seperti sawah dan kebun pada citra multispektral.",
        "Membedakan pola permukiman, area industri, dan vegetasi perkotaan pada citra.",
        "Mengenali jejak perubahan lahan seperti deforestasi dan area terbakar pada citra.",
        "Mengintegrasikan verifikasi lapangan untuk menilai keandalan hasil interpretasi."
    ],
    "prerequisites": [
        "Menyelesaikan pelajaran rsf-m3-l1 tentang tujuh elemen interpretasi",
        "Memahami konsep tutupan lahan dan penggunaan lahan"
    ],
    "keyConcepts": [
        { "term": "Kunci interpretasi", "definition": "Alat bantu berupa urutan pertanyaan atau ciri kelas yang memandu interpreter menetapkan identifikasi secara konsisten." },
        { "term": "Tutupan lahan", "definition": "Penutup fisik permukaan bumi seperti hutan, sawah, air, dan permukiman yang teramati dari citra." },
        { "term": "Agroekosistem", "definition": "Sistem lahan pertanian yang dikelola manusia seperti sawah, kebun, dan perkebunan, dengan pola citra khas masing-masing." },
        { "term": "Kombinasi warna palsu", "definition": "Penataan band pada warna layar untuk menonjolkan perbedaan objek, misalnya NIR pada merah agar vegetasi tampak merah menyala." },
        { "term": "Jejak perubahan", "definition": "Bukti perubahan tutupan lahan yang teramati lintas tanggal, seperti pola tebangan hutan atau area terbakar yang gelap pada SWIR." },
        { "term": "Verifikasi lapangan", "definition": "Pengecekan langsung atau melalui data yang sangat andal untuk mengonfirmasi hasil interpretasi dan menaksir keandalannya." }
    ],
    "sections": [
        {
            "id": "s1",
            "heading": "Menyusun Kunci Interpretasi",
            "level": 1,
            "contentMd": "Kunci interpretasi mengubah intuisi menjadi prosedur. Bentuk paling lazim adalah kunci dikotomis: daftar pertanyaan berjawaban dua pilihan yang mengarah ke satu kelas. Kunci lain berbentuk tabel ciri: baris kelas, kolom elemen interpretasi, berisi deskripsi rona, tekstur, pola, lokasi, dan asosiasi per kelas.\n\nMenyusun kunci dimulai dari daftar kelas yang dipakai proyek, biasanya mengikuti klasifikasi tutupan lahan yang ditetapkan lembaga. Setiap kelas dijelaskan dengan ciri citra yang stabil antar musim; ciri yang berganti musim seperti warna sawah dicatat sebagai ciri berubah. Kunci kemudian diuji pada sampel poligon: bila dua kelas sering tertukar pada uji, kunci perlu diperbaiki dengan menambah ciri pembeda.\n\nKunci yang baik menyatakan keterbatasannya secara jujur. Kelas yang hanya bisa dibedakan dengan konteks waktu, seperti hutan sekunder dan semak, perlu diberi catatan keandalan rendah. Dokumentasi kunci juga memisahkan dua istilah yang sering tertukar: tutupan lahan yang teramati dari citra, dan penggunaan lahan yang menyatakan fungsi yang ditentukan manusia. Citra menunjukkan tutupan; penggunaan memerlukan penafsiran tambahan yang harus dikonfirmasi."
        },
        {
            "id": "s2",
            "heading": "Mengenali Sawah dan Perkebunan",
            "level": 2,
            "contentMd": "Sawah menjadi kelas yang paling sering dijumpai di Indonesia dan paling kaya sinyal waktu. Pada band NIR dan kombinasi warna palsu, sawah berubah cerah saat tanaman hijau, gelap saat tergenang sebelum tanam, dan terang keabuan saat panen. Pola petakannya berulang dan berbatas tanggul, sering mengikuti kontur di terasering dan berbentuk kotak di dataran. Lokasinya menyatu dengan sumber air: dataran aluvial, tepi sungai, dan terasering dengan saluran.\n\nPerkebunan skala besar seperti kelapa sawit menampilkan pola barisan yang sangat teratur dengan jarak tanam seragam, tekstur berulang halus, dan jaringan jalan kebun yang menyusuri blok. Kebun rakyat campuran lebih tak beraturan, diselingi rumah dan pepohonan buah, sehingga teksturnya lebih kasar. Perbedaan keteraturan pola menjadi pembeda utama antara perkebunan korporasi dan kebun rakyat.\n\nKelas-kelas pertanian lain memiliki ciri tambahan. Kebun tebu menampilkan blok besar dengan siklus panen yang tampak sebagai perubahan cerah gelap berkala; kebun karet memperlihatkan barisan dengan jarak lebih lebar; hortikultura di dataran tinggi menampilkan petakan kecil bercampur. Ketika dua agroekosistem berbagi pola, kunci interpretasi mengandalkan kombinasi: siklus waktu, ukuran petakan, asosiasi pabrik, dan lokasi agroekologis. Praktik lapangan yang baik mengambil foto titik kontrol yang menghubungkan keadaan citra dengan keadaan permukaan."
        },
        {
            "id": "s3",
            "heading": "Permukiman, Industri, dan Vegetasi Perkotaan",
            "level": 3,
            "contentMd": "Permukiman dikenali dari kombinasi atap, jalan, dan pola. Atap bergentayangan dengan bermacam warna dan bentuk menghasilkan tekstur kasar yang khas; jaringan jalan berpola grid atau menyusuri jalan lama; vegetasi kebun pekarangan menyelingi. Permukiman padat tepi kota menampilkan atap rapat hampir tanpa jarak; permukiman desa lebih tersebar dengan pola menyusuri jalan dan sawah.\n\nArea industri menampilkan bangunan besar berbentuk bermacam dengan lantai keras yang luas, area parkir, dan akses jalan besar atau pelabuhan. Gudang menampilkan atap rapi memanjang; pabrik disertai struktur tinggi yang menimbulkan bayangan. Pemisahan antara gudang logistik dan pabrik memerlukan asosiasi: pelabuhan dan jalan tol mengarah ke logistik, cerobong dan kolam menunjuk ke industri.\n\nVegetasi perkotaan seperti taman dan pohon jalan memberi kontras yang menolong membaca kota: taman berbentuk poligon dengan tekstur kanopi, pohon jalan berupa garis di sepanjang jalan. Pada interpretasi kerawanan panas, distribusi vegetasi perkotaan menjadi informasi penting. Keterbatasan yang harus diakui: citra beresolusi menengah tidak cukup memisahkan fungsi dalam permukiman, sehingga klasifikasi perkotaan yang rinci memerlukan citra sangat halus atau data atribut resmi sebagai penyokong."
        },
        {
            "id": "s4",
            "heading": "Air, Mangrove, dan Jejak Perubahan Lahan",
            "level": 4,
            "contentMd": "Air jernih menyerap kuat di NIR dan SWIR sehingga tampak gelap pada kedua band; air keruh atau berada di muara memantulkan lebih banyak di band tampak sehingga tampak kebiruan kecokelatan. Kolam tambak di pesisir menampilkan pola kotak dengan sekat tanggul, dan gerakan air pasang memengaruhi kejelasan tepian. Mata air dan sungai kecil pada hutan menampilkan garis gelap yang menyala saat kombinasi band menyertakan NIR.\n\nMangrove dikenali dari lokasi pesisir dan perbedaan pantulan dari vegetasi darat; pada kombinasi yang menyertakan SWIR, kanopi mangrove yang lembap menampilkan kontras dengan vegetasi kering di belakangnya. Batas mangrove dengan tambak dan permukiman pesisir menjadi objek pemantauan yang penting secara ekologis di banyak wilayah Indonesia.\n\nJejak perubahan lahan paling mudah ditangkap lintas tanggal. Deforestasi menampilkan pola tebangan tepi hutan yang menyusut dari satu tanggal ke tanggal berikutnya; kebakaran menampilkan area yang gelap pada SWIR, disertai asap pada tanggal kejadian; pembukaan lahan untuk kebun menampilkan pola barisan baru pada lahan yang sebelumnya bertekstur kasar. Aturan interpretasi perubahan yang sehat: gunakan tanggal pada musim yang serupa, catat tanggal, dan jangan menyimpulkan perubahan dari satu pasangan tanggal yang kondisinya berbeda jauh."
        },
        {
            "id": "s5",
            "heading": "Verifikasi Lapangan dan Keandalan",
            "level": 5,
            "contentMd": "Interpretasi tanpa verifikasi adalah hipotesis. Verifikasi lapangan mengambil sampel titik, mengecek keadaan permukaan, dan membandingkannya dengan hasil interpretasi pada citra. Sampel dipilih menutup seluruh kelas dan wilayah, bukan hanya titik yang mudah dijangkau, agar penaksiran keandalan tidak bias.\n\nPraktik verifikasi yang rapi mencatat koordinat titik, foto permukaan, tanggal pengecekan, dan kelas yang teramati. Perbandingan dengan hasil interpretasi menghasilkan tingkat kesesuaian per kelas, dan kelas yang sering tertukar kembali menjadi bahan perbaikan kunci interpretasi. Untuk proyek skala luas, citra resolusi sangat tinggi yang tersedia lewat layanan peta dapat menjadi pengganti sebagian kunjungan lapangan, tetapi pengecekan lapangan tetap diperlukan untuk kasus yang sulit dihakimi dari citra.\n\nHasil akhir pelaporan yang jujur memuat: daftar kelas dan ciri citranya, jumlah sampel verifikasi, kesesuaian per kelas, dan catatan keterbatasan seperti tutupan awan pada wilayah tertentu. Pola pelaporan ini meniru praktik pemetaan nasional yang menaruh penilaian akurasi sebagai bagian dari produk. Bagi mahasiswa, kebiasaan menghubungkan interpretasi dengan verifikasi sejak proyek kecil akan membangun disiplin yang dibutuhkan saat bekerja pada produk kebijakan."
        }
    ],
    "exercise": {
        "title": "Latihan: Menyusun Kunci Interpretasi Lima Kelas",
        "prompt": "Susun kunci interpretasi dikotomis untuk lima kelas tutupan lahan di satu kabupaten pesisir: hutan alami, kebun kelapa sawit, sawah, permukiman, dan tambak. Kunci harus memakai elemen interpretasi dalam urutan yang efisien: mulai dari elemen yang paling memisahkan kelas (misalnya kehadiran air atau vegetasi), kemudian tekstur dan pola, lalu lokasi dan asosiasi. Tuliskan kunci dalam bentuk urutan pertanyaan berjawaban dua pilihan yang mengarah ke setiap kelas, dan tambahkan satu catatan keandalan rendah untuk pasangan kelas yang paling mudah tertukar.",
        "hints": [
            "Mulai dari pertanyaan yang memisahkan kelompok besar: air versus daratan, vegetasi versus terbangun, lalu rinci di dalam kelompok.",
            "Sawah dan tambak sama-sama berpola petakan; cari elemen pembeda yang stabil seperti lokasi terhadap air pasang surut dan siklus warna musiman."
        ],
        "solution": "Kunci dikotomis yang layak: (1) apakah permukaan dominan air atau tanah basih dengan pola sekat? Ya: lanjut (2); Tidak: lanjut (3). (2) apakah petakan berpola kotak dengan tanggul dan terletak di zona pasang surut pesisir, dengan sambungan saluran ke laut? Ya: tambak; Tidak: sawah, dengan pembeda: sawah mengikuti kontur atau dataran sungai dan warnanya berubah siklus tanam. (3) apakah area dominan vegetasi berkayakan? Ya: lanjut (4); Tidak: lanjut (5). (4) apakah tekstur kasar tak beraturan tanpa barisan, dengan bayangan kanopi bervariasi dan keberadaan celah sungai? Ya: hutan alami; Tidak: kebun kelapa sawit dengan barisan teratur, jalan kebun, dan asosiasi pabrik. (5) apakah terdapat atap rapat, jaringan jalan, dan permukaan keras? Ya: permukiman; Tidak: kelas tak dikenal untuk pemeriksaan lanjutan. Catatan keandalan rendah: pasangan hutan alami tua dan kebun sawit tua yang barisannya tertutup kanopi, serta sawah pascapanen dan lahan terbuka yang keduanya terang tanpa vegetasi; keduanya wajib diverifikasi dengan citra tanggal lain atau lapangan. Pelajaran: kunci yang baik menyebutkan ciri stabil, urutan pertanyaan yang efisien, dan titik lemahnya secara terbuka."
    },
    "references": [
        "Lillesand, T. M., Kiefer, R. W., & Chipman, J. W. (2015). Remote Sensing and Image Interpretation (7th ed.). Wiley.",
        "Campbell, J. B., & Wynne, R. H. (2011). Introduction to Remote Sensing (5th ed.). Guilford Press.",
        "European Space Agency. ESA WorldCover sebagai pembanding tutupan lahan: esa-worldcover.org.",
        "Jensen, J. R. (2016). Introductory Digital Image Processing: A Remote Sensing Perspective (4th ed.). Pearson."
    ]
}

MOD = {"moduleId": "rsf-m3", "lessons": [L1, L2]}

path = "/home/z/my-project/content/curated/lessons/rsf-m3.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(MOD, f, ensure_ascii=False, indent=2)
print("wrote", path)
