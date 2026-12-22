# -*- coding: utf-8 -*-
"""
C-28: menambahkan 2 assessment (kuis lab) baru ke content/curated/assessments.json.

Kuis yang ditambahkan (untuk 2 lab baru hasil Batch C-4):
1. quiz-lab-idw : Kuis Lab: Interpolasi IDW          (lab qgis-idw-interpolasi)
2. quiz-lab-scp : Kuis Lab: Klasifikasi Terbimbing dengan SCP (lab qgis-scp-klasifikasi)

Skrip ini membaca assessments.json, memastikan 28 assessment lama tidak berubah,
menambahkan 2 kuis di akhir array "assessments", menulis ulang berkas dengan
indent=1 dan ensure_ascii=False, lalu memvalidasi hasil:
- json.load ulang (JSON valid)
- jumlah assessment = 30
- cek karakter em dash (U+2014) dan en dash (U+2013)
- tiap soal punya 4 opsi dan kunci jawaban ada di opsi
"""

import copy
import json
import os
import sys

ASSESSMENTS_PATH = "/home/z/my-project/content/curated/assessments.json"

# ---------------------------------------------------------------------------
# Kuis lab 1: Interpolasi IDW (lab: qgis-idw-interpolasi)
# ---------------------------------------------------------------------------

PREREQ_IDW = {"lessonId": "qgis-idw-interpolasi", "title": "Interpolasi IDW untuk Data Titik"}

QUIZ_LAB_IDW = {
    "id": "quiz-lab-idw",
    "title": "Kuis Lab: Interpolasi IDW",
    "description": "Kuis lima soal untuk lab Interpolasi IDW untuk Data Titik yang menguji prinsip penimbang jarak IDW pada algoritma Processing Toolbox, pengaruh jumlah tetangga dan koefisien jarak, keterbatasan IDW seperti bullseye effect dan rentang sampel, serta perbandingannya dengan TIN interpolation.",
    "lessonId": "qgis-idw-interpolasi",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Prinsip penimbang jarak",
            "question": "Pada Processing Toolbox QGIS, algoritma IDW interpolation berada pada kelompok Interpolation. Sesuai langkah pengenalan algoritma pada lab, cara IDW menaksir nilai di lokasi tanpa sampel adalah:",
            "choices": [
                "Mengambil begitu saja nilai titik sampel terdekat tanpa memperhatikan titik lain",
                "Memodelkan struktur autokorelasi melalui variogram lalu menghitung varians galat duga",
                "Membangun jaringan segitiga tak beraturan antar titik sampel lalu menginterpolasi linear di dalam tiap segitiga",
                "Menghitung rata-rata tertimbang nilai titik di sekitarnya dengan bobot berbanding terbalik terhadap jarak berpangkat",
            ],
            "answer": "D",
            "explain": "IDW adalah interpolasi penimbang jarak: nilai di lokasi tanpa sampel diperkirakan sebagai rata-rata tertimbang nilai titik di sekitarnya dengan bobot berbanding terbalik terhadap jarak berpangkat sehingga titik terdekat berpengaruh paling besar; opsi lain menggambarkan nearest neighbor, kriging, dan TIN, bukan IDW.",
            "prereq": PREREQ_IDW,
        },
        {
            "id": "q2",
            "concept": "Jumlah titik tetangga",
            "question": "Lab menguji IDW dengan jumlah tetangga kecil (misalnya 3) dan besar (misalnya 12) sambil mempertahankan parameter lain. Perbedaan hasil yang tepat adalah:",
            "choices": [
                "Tetangga sedikit menghasilkan permukaan yang mengikuti nilai lokal, sedangkan tetangga banyak menghaluskan permukaan karena titik jauh ikut dibobot",
                "Tetangga sedikit menghaluskan permukaan, sedangkan tetangga banyak membuat permukaan mengikuti nilai lokal",
                "Jumlah tetangga tidak memengaruhi pola hasil karena bobot hanya ditentukan oleh atribut nilai sampel",
                "Tetangga banyak membuat nilai raster melampaui nilai sampel maksimum sehingga rentang melebar",
            ],
            "answer": "A",
            "explain": "Langkah pengujian parameter pada lab mencatat bahwa tetangga sedikit membuat permukaan condong mengikuti nilai lokal, sedangkan tetangga banyak menghaluskan permukaan karena titik yang jauh ikut dibobot dalam rata-rata tertimbang; karena tetap rata-rata tertimbang, nilai hasil tidak pernah melampaui rentang sampel.",
            "prereq": PREREQ_IDW,
        },
        {
            "id": "q3",
            "concept": "Koefisien jarak",
            "question": "Koefisien jarak (distance coefficient) dinaikkan dari 1 menjadi 3 dengan parameter lain tetap. Pengaruh perubahan ini terhadap permukaan IDW adalah:",
            "choices": [
                "Pengaruh titik tetangga menyebar lebih jauh sehingga permukaan menjadi semakin halus",
                "Rentang nilai raster meluas hingga melampaui nilai sampel maksimum",
                "Jumlah titik tetangga yang dilibatkan otomatis berkurang menjadi 3",
                "Pengaruh titik tetangga meluruh lebih cepat sehingga permukaan condong ke nilai di sekitar titik sampel",
            ],
            "answer": "D",
            "explain": "Koefisien jarak mengatur cepatnya peluruhan pengaruh menurut jarak; percobaan lab dengan koefisien 1 berbanding 3 menunjukkan koefisien besar membuat pengaruh titik meluruh cepat sehingga permukaan condong ke nilai di sekitar titik, sedangkan koefisien kecil menyebarkan pengaruh titik lebih jauh.",
            "prereq": PREREQ_IDW,
        },
        {
            "id": "q4",
            "concept": "Keterbatasan IDW",
            "question": "Tiga keterbatasan IDW yang harus ditelaah dan dibuktikan pada data sendiri menurut langkah telaah lab adalah:",
            "choices": [
                "Kegagalan membaca CRS, hilangnya atribut titik sampel, dan berkas raster yang selalu rusak",
                "Bullseye effect berupa pola lingkaran konsentris di sekitar titik sampel ekstrem, nilai hasil yang tidak pernah melampaui nilai minimum atau maksimum sampel, dan pengabaian karakter permukaan seperti lereng dan arah aliran",
                "Ketidakmampuan menampilkan color ramp, keharusan reproyeksi otomatis, dan hilangnya titik sampel ekstrem",
                "Kebutuhan CRS derajat, kewajiban komposit warna asli, dan nilai hasil yang selalu melampaui rentang sampel",
            ],
            "answer": "B",
            "explain": "Karena hasilnya rata-rata tertimbang, IDW tidak menghasilkan nilai di luar rentang sampel dan cenderung menimbulkan bullseye effect berupa pola lingkaran konsentris di sekitar titik ekstrem karena fungsi penimbangnya simetris terhadap jarak dan tidak memperhatikan arah; IDW juga tidak memperhitungkan karakter permukaan seperti arah aliran, lereng, atau batas penutup lahan, sebagaimana ditelaah pada langkah telaah keterbatasan lab.",
            "prereq": PREREQ_IDW,
        },
        {
            "id": "q5",
            "concept": "IDW berbanding TIN",
            "question": "Tantangan lab meminta membandingkan IDW interpolation dan TIN interpolation dari kelompok Interpolation yang sama dengan color ramp identik. Perbedaan pokok keduanya adalah:",
            "choices": [
                "TIN menghitung rata-rata tertimbang menurut jarak, sedangkan IDW membangun jaringan segitiga antar titik sampel",
                "IDW menghasilkan nilai yang dapat melampaui rentang sampel, sedangkan TIN selalu terikat rentang sampel",
                "IDW menaksir nilai sebagai rata-rata tertimbang menurut jarak sehingga menghasilkan permukaan halus yang terikat rentang sampel, sedangkan TIN membangun permukaan dari jaringan segitiga tak beraturan yang menghubungkan titik sampel",
                "Keduanya identik sehingga hasil interpolasinya selalu sama pada data titik mana pun",
            ],
            "answer": "C",
            "explain": "IDW menghasilkan permukaan rata-rata tertimbang yang halus dan terikat rentang sampel, sedangkan TIN interpolation membangun permukaan dari jaringan segitiga tak beraturan antar titik sampel; keduanya tersedia pada kelompok Interpolation yang sama dan dibandingkan pada tantangan lab untuk menilai kapan IDW lebih tepat daripada TIN dan sebaliknya.",
            "prereq": PREREQ_IDW,
        },
    ],
}

# ---------------------------------------------------------------------------
# Kuis lab 2: Klasifikasi terbimbing dengan SCP (lab: qgis-scp-klasifikasi)
# ---------------------------------------------------------------------------

PREREQ_SCP = {"lessonId": "qgis-scp-klasifikasi", "title": "Klasifikasi Terbimbing Sederhana dengan SCP"}

QUIZ_LAB_SCP = {
    "id": "quiz-lab-scp",
    "title": "Kuis Lab: Klasifikasi Terbimbing dengan SCP",
    "description": "Kuis lima soal untuk lab Klasifikasi Terbimbing Sederhana dengan SCP yang menguji plugin Semi-Automatic Classification karya Luca Congedo, penyusunan band set citra Sentinel-2 dan Landsat, ROI pelatihan, algoritma Maximum Likelihood, serta penilaian akurasi dengan matriks kekeliruan.",
    "lessonId": "qgis-scp-klasifikasi",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Plugin SCP",
            "question": "Lab memasang Semi-Automatic Classification Plugin (SCP) melalui Plugins > Manage and Install Plugins lalu memuat dock SCP di sisi kanan QGIS. Apa itu SCP dan kemampuan mana saja yang dipakai dalam lab?",
            "choices": [
                "Menu klasifikasi raster bawaan QGIS yang aktif otomatis begitu QGIS dipasang",
                "Ekstensi berbayar yang hanya berjalan pada perangkat lunak penginderaan jauh komersial",
                "Format data vektor untuk menyimpan sampel pelatihan dan hasil klasifikasi dalam satu berkas",
                "Plugin QGIS karya Luca Congedo yang menyediakan unduhan citra Sentinel-2 dan Landsat dari layanan resmi, penyusunan band set, pembuatan ROI, klasifikasi terbimbing, dan penilaian akurasi",
            ],
            "answer": "D",
            "explain": "SCP adalah plugin QGIS karya Luca Congedo yang terdokumentasi resmi; dock-nya menyediakan tab Band set, Preprocessing, Download products, alat ROI creation, dan menu Basic tools, serta mengunduh citra Sentinel-2 melalui Copernicus Data Space Ecosystem (dataspace.copernicus.eu) dan Landsat melalui EarthExplorer (usgs.gov), sebagaimana diuraikan pada langkah awal lab.",
            "prereq": PREREQ_SCP,
        },
        {
            "id": "q2",
            "concept": "Band set",
            "question": "Band citra Sentinel-2 atau Landsat yang telah diunduh dimasukkan ke tab Band set sesuai urutan band sebelum komposit warna asli ditampilkan. Akibat yang tepat bila urutan band diabaikan adalah:",
            "choices": [
                "SCP otomatis menyusun ulang band sehingga tidak ada dampak pada hasil",
                "Tanggal akuisisi citra berubah pada metadata produk",
                "Komposit warna asli dan nilai input klasifikasi menjadi kacau sehingga hasil klasifikasi tidak dapat dipercaya",
                "Ukuran berkas band set mengecil sehingga unduhan menjadi lebih cepat",
            ],
            "answer": "C",
            "explain": "Klasifikasi bekerja pada nilai band yang konsisten antar band set; langkah penyusunan band set lab menekankan urutan band, dan daftar kekeliruan umum lab mencatat bahwa mengabaikan urutan band membuat komposit warna dan klasifikasi menjadi kacau.",
            "prereq": PREREQ_SCP,
        },
        {
            "id": "q3",
            "concept": "ROI pelatihan",
            "question": "ROI (Region of Interest) pelatihan dibuat dengan menggambar poligon kecil pada objek yang homogen lalu diberi nama kelas dan kode nilai yang unik untuk kelas vegetasi, air, bangunan, dan tanah terbuka. Praktik yang paling merusak mutu klasifikasi terbimbing adalah:",
            "choices": [
                "Menandai ROI pada objek campuran sehingga sampel pelatihan tidak murni mewakili satu kelas",
                "Membuat beberapa ROI per kelas untuk mewakili variasi penampakan objek",
                "Memberi kode nilai yang unik untuk tiap kelas sebelum klasifikasi dijalankan",
                "Menyimpan ROI ke ROI layer sebelum algoritma klasifikasi dijalankan",
            ],
            "answer": "A",
            "explain": "Penjelasan ilmiah lab menegaskan bahwa mutu hasil Maximum Likelihood sangat bergantung pada keterwakilan dan kemurnian ROI pelatihan; ROI pada objek campuran mengotori sebaran nilai kelas, dan daftar kekeliruan umum lab menempatkan penandaan ROI pada objek campuran sebagai kekeliruan pertama.",
            "prereq": PREREQ_SCP,
        },
        {
            "id": "q4",
            "concept": "Maximum Likelihood",
            "question": "Pada panel klasifikasi SCP, algoritma Maximum Likelihood dipilih untuk menghasilkan peta terklasifikasi. Cara algoritma ini menetapkan kelas untuk tiap piksel citra adalah:",
            "choices": [
                "Memilih kelas yang memiliki jumlah ROI pelatihan terbanyak",
                "Memilih kelas yang memberikan kemungkinan terbesar berdasarkan sebaran nilai sampel tiap kelas",
                "Menyalin kelas dari piksel tetangga terdekat tanpa memperhatikan nilai spektral",
                "Membagi citra menjadi petak lalu memberi satu kelas per petak sesuai urutan band set",
            ],
            "answer": "B",
            "explain": "Klasifikasi terbimbing mempelajari hubungan nilai spektral dan kelas dari sampel yang ditandai pengguna, lalu Maximum Likelihood memilih kelas yang memberikan kemungkinan terbesar berdasarkan sebaran nilai sampel tiap kelas dan menerapkan aturan itu ke seluruh piksel citra, sesuai penjelasan ilmiah lab.",
            "prereq": PREREQ_SCP,
        },
        {
            "id": "q5",
            "concept": "Matriks kekeliruan",
            "question": "ROI validasi dibuat pada lokasi yang tidak dipakai saat pelatihan, lalu matriks kekeliruan dihitung terhadap ROI validasi tersebut. Alasan dan manfaat penilaian akurasi seperti ini adalah:",
            "choices": [
                "ROI validasi menambah jumlah band pada band set sehingga klasifikasi menjadi lebih akurat",
                "Matriks kekeliruan hanya formalitas laporan yang isinya sama untuk semua citra",
                "ROI validasi berfungsi menggantikan komposit warna asli saat membaca hasil klasifikasi",
                "Memakai ROI yang sama untuk pelatihan dan validasi membuat akurasi terlihat terlalu baik, sedangkan matriks kekeliruan atas ROI validasi memperlihatkan akurasi keseluruhan serta pasangan kelas yang paling sering saling tertukar",
            ],
            "answer": "D",
            "explain": "Langkah penilaian akurasi lab memisahkan ROI validasi dari lokasi pelatihan; daftar kekeliruan umum lab mencatat bahwa memakai ROI yang sama membuat akurasi terlihat terlalu baik, sedangkan matriks kekeliruan menunjukkan akurasi keseluruhan beserta pasangan kelas yang saling tertukar, misalnya tanah terbuka dengan permukaan terbangun.",
            "prereq": PREREQ_SCP,
        },
    ],
}

NEW_ASSESSMENTS = [QUIZ_LAB_IDW, QUIZ_LAB_SCP]

# ---------------------------------------------------------------------------
# Validasi schema terhadap pola entri model (quiz-spdf-m2, quiz-gprog-m1,
# diag-webgis; prereq mengikuti pola as-gisf-m3 q1)
# ---------------------------------------------------------------------------

ENTRY_KEYS = ["id", "title", "description", "lessonId", "subjectCode", "questions"]
QUESTION_KEYS = ["id", "concept", "question", "choices", "answer", "explain", "prereq"]
ANSWER_LETTERS = ["A", "B", "C", "D"]


def validate_quiz(quiz):
    assert list(quiz.keys()) == ENTRY_KEYS, (
        "Urutan/kunci schema tidak cocok untuk %s: %s" % (quiz["id"], list(quiz.keys()))
    )
    assert isinstance(quiz["id"], str) and quiz["id"].startswith("quiz-lab-")
    assert isinstance(quiz["title"], str) and quiz["title"]
    assert isinstance(quiz["description"], str) and quiz["description"]
    assert isinstance(quiz["lessonId"], str) and quiz["lessonId"].startswith("qgis-")
    assert quiz["subjectCode"] is None
    assert isinstance(quiz["questions"], list) and len(quiz["questions"]) == 5, (
        "Kuis %s harus memuat tepat 5 soal" % quiz["id"]
    )
    qids = [q["id"] for q in quiz["questions"]]
    assert len(qids) == len(set(qids)), "id soal duplikat pada %s" % quiz["id"]
    for q in quiz["questions"]:
        assert list(q.keys()) == QUESTION_KEYS, (
            "Urutan/kunci soal tidak cocok pada %s/%s: %s" % (quiz["id"], q["id"], list(q.keys()))
        )
        assert isinstance(q["id"], str) and q["id"]
        assert isinstance(q["concept"], str) and q["concept"]
        assert isinstance(q["question"], str) and q["question"]
        assert isinstance(q["explain"], str) and q["explain"]
        assert isinstance(q["choices"], list) and len(q["choices"]) == 4, (
            "Soal %s/%s harus punya 4 opsi" % (quiz["id"], q["id"])
        )
        assert all(isinstance(c, str) and c.strip() for c in q["choices"]), (
            "Semua opsi pada soal %s/%s harus teks terisi" % (quiz["id"], q["id"])
        )
        assert q["answer"] in ANSWER_LETTERS, (
            "Kunci jawaban %s/%s bukan huruf A sampai D" % (quiz["id"], q["id"])
        )
        idx = ANSWER_LETTERS.index(q["answer"])
        assert q["choices"][idx].strip(), (
            "Kunci jawaban %s/%s tidak menunjuk opsi yang terisi" % (quiz["id"], q["id"])
        )
        assert isinstance(q["prereq"], dict) and list(q["prereq"].keys()) == ["lessonId", "title"]
        assert q["prereq"]["lessonId"] == quiz["lessonId"], (
            "prereq.lessonId pada %s/%s harus merujuk lab kuis" % (quiz["id"], q["id"])
        )
        assert isinstance(q["prereq"]["title"], str) and q["prereq"]["title"]


def check_dashes(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    locations = []
    for i, line in enumerate(text.split("\n"), start=1):
        for ch, name in ((chr(0x2014), "EM DASH"), (chr(0x2013), "EN DASH")):
            if ch in line:
                locations.append("baris %d: %s -> %r" % (i, name, line.strip()[:80]))
    return locations


def main():
    # Baca berkas dan ambil snapshot assessment lama untuk jaminan tidak berubah
    with open(ASSESSMENTS_PATH, encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict) and list(data.keys()) == ["assessments"], (
        "Struktur akar assessments.json tidak sesuai"
    )
    assessments = data["assessments"]
    assert len(assessments) == 28, "Jumlah assessment awal seharusnya 28, ditemukan %d" % len(assessments)
    snapshot = copy.deepcopy(assessments)
    existing_ids = {a["id"] for a in assessments}

    # Validasi schema kedua kuis baru sebelum menulis
    for quiz in NEW_ASSESSMENTS:
        validate_quiz(quiz)
        assert quiz["id"] not in existing_ids, "id sudah ada: %s" % quiz["id"]

    # Append di akhir, tulis ulang dengan indent=1 dan ensure_ascii=False
    for quiz in NEW_ASSESSMENTS:
        assessments.append(quiz)
    tmp_path = ASSESSMENTS_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_path, ASSESSMENTS_PATH)

    # Validasi 1: berkas dapat dibaca ulang sebagai JSON
    with open(ASSESSMENTS_PATH, encoding="utf-8") as f:
        reloaded = json.load(f)
    print("JSON valid")
    assert isinstance(reloaded, dict) and list(reloaded.keys()) == ["assessments"]
    total = len(reloaded["assessments"])
    assert total == 30, "Jumlah assessment seharusnya 30, ditemukan %d" % total
    print("Jumlah assessment =", total)

    # Validasi 2: 28 entri lama tidak berubah, 2 entri baru di akhir
    old = reloaded["assessments"][:28]
    new = reloaded["assessments"][28:]
    assert old == snapshot, "Assessment lama berubah; hanya boleh menambah di akhir"
    assert [a["id"] for a in new] == ["quiz-lab-idw", "quiz-lab-scp"], (
        "Dua kuis baru tidak berada di akhir array dengan urutan yang benar"
    )
    all_ids = [a["id"] for a in reloaded["assessments"]]
    assert len(all_ids) == len(set(all_ids)), "Ada id assessment duplikat"
    print("28 assessment lama: tidak berubah")
    for quiz in new:
        assert len(quiz["questions"]) == 5
        print("- %s (%s): %d soal" % (quiz["id"], quiz["lessonId"], len(quiz["questions"])))

    # Validasi 3: tiap soal punya 4 opsi dan kunci jawaban ada di opsi
    for quiz in new:
        for q in quiz["questions"]:
            assert len(q["choices"]) == 4
            assert q["answer"] in ANSWER_LETTERS and q["choices"][ANSWER_LETTERS.index(q["answer"])].strip()
    print("Kunci jawaban: konsisten (4 opsi per soal, kunci menunjuk opsi terisi)")

    # Validasi 4: cek em dash (U+2014) dan en dash (U+2013) pada seluruh berkas
    locations = check_dashes(ASSESSMENTS_PATH)
    if locations:
        print("DITEMUKAN KARAKTER TERLARANG:")
        for loc in locations:
            print(" ", loc)
        return 1
    print("EM DASH: NOL")
    print("EN DASH: NOL")

    return 0


if __name__ == "__main__":
    sys.exit(main())
