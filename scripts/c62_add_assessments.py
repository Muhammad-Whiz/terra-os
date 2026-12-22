# -*- coding: utf-8 -*-
"""C-62: tambah 2 assessment pendamping lab baru (quiz-lab-network; quiz-lab-atlas-batch) ke assessments.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash."""
import json

PATH = "content/curated/assessments.json"

NET_TITLE = "Analisis Jaringan Jalan dengan Service Area QGIS"
ATLAS_TITLE = "Ekspor Batch Layout Peta dengan Atlas Generator QGIS"

Q_NET = [
    {
        "id": "q1",
        "concept": "Topologi jaringan",
        "question": "Langkah kedua lab memeriksa kesiapan topologi jaringan sebelum analisis jalan. Akibat yang tepat bila segmen garis jalan tidak bersambung pada persimpangan dan analisis tetap dijalankan adalah:",
        "choices": [
            "Wilayah terjangkau robek menjadi pulau pulau terpisah karena penjajakan algoritma berhenti pada sambungan yang terputus",
            "QGIS otomatis menyambung seluruh ujung garis sehingga hasil tidak terpengaruh sama sekali",
            "Algoritma melempar galat keras dan menolak berjalan sehingga tidak ada keluaran apa pun",
            "Wilayah terjangkau melebar melebihi nilai Travel cost karena garis terputus dianggap sambungan cepat"
        ],
        "answer": "A",
        "explain": "Penjelasan ilmiah lab menegaskan jalan dimodelkan sebagai graf berbentuk simpul dan sisi, dan penjajakan service area bergerak menyusuri sisi yang tersambung; bila ujung garis tidak bersambung pada persimpangan, penjajakan berhenti sehingga wilayah terjangkau robek menjadi pulau pulau terpisah. QGIS tidak menyambung garis secara otomatis dan tidak selalu menghentikan proses dengan galat keras, jadi pemeriksaan geometri dan ketersambungan pada langkah kedua wajib dilakukan sebelum analisis.",
        "prereq": {"lessonId": "qgis-network-service-area", "title": NET_TITLE}
    },
    {
        "id": "q2",
        "concept": "Service area (from point)",
        "question": "Pada langkah keempat lab, algoritma Service area (from point) dijalankan dengan parameter Path type to calculate = Shortest dan batas Travel cost. Keluaran yang benar dari algoritma ini sesuai lab adalah:",
        "choices": [
            "Satu berkas tabel kepadatan penduduk per ruas jalan",
            "Dua keluaran yaitu jaringan yang terjangkau dari titik asal dan garis batas wilayah terjangkau",
            "Satu raster jarak euclidean dari titik asal ke seluruh arah",
            "Satu daftar nama desa yang terletak dekat titik asal"
        ],
        "answer": "B",
        "explain": "Langkah keempat lab menjelaskan bahwa algoritma service area menjajaki sisi yang dapat dicapai dari titik asal selama akumulasi biaya belum melewati batas Travel cost, lalu QGIS menyajikan dua keluaran yaitu layer jaringan terjangkau dan garis batas wilayah terjangkau. Keluaran ini berbeda dari raster jarak euclidean yang dihasilkan alat jarak, dan tidak ada tabel kepadatan penduduk maupun daftar desa pada algoritma tersebut.",
        "prereq": {"lessonId": "qgis-network-service-area", "title": NET_TITLE}
    },
    {
        "id": "q3",
        "concept": "Shortest path (point to point)",
        "question": "Langkah kelima lab menjalankan Shortest path (point to point) antara dua titik latihan. Manfaat membandingkan rute hasil dengan jarak garis lurus kedua titik adalah:",
        "choices": [
            "Menunjukkan bahwa analisis jaringan menghabiskan waktu lebih lama sehingga sebaiknya dihindari",
            "Membuktikan bahwa jarak garis lurus selalu lebih akurat daripada rute jalan",
            "Memperlihatkan perbedaan jarak mengikuti jalan lawan jarak euclidean sebagai dasar menilai keterbatasan buffer",
            "Menghitung biaya tol perjalanan antara kedua titik sesuai jadwal perusahaan"
        ],
        "answer": "C",
        "explain": "Rute terpendek mengikuti sisi jalan yang tersambung sehingga jaraknya biasanya lebih panjang daripada jarak euclidean antara titik asal dan tujuan; perbandingan ini memperlihatkan secara nyata bahwa buffer garis lurus mengabaikan topologi jalan, sesuai tujuan pembanding metodologis pada lab. Lab tidak menyentuh biaya tol, dan kedua pernyataan yang menganggap satu metode selalu lebih unggul tidak sesuai penjelasan ilmiah lab.",
        "prereq": {"lessonId": "qgis-network-service-area", "title": NET_TITLE}
    },
    {
        "id": "q4",
        "concept": "Field arah",
        "question": "Langkah keenam lab mengisi parameter Direction field beserta Value for forward direction, Value for backward direction, dan Default direction pada algoritma Shortest path. Tujuan pengaturan ini adalah:",
        "choices": [
            "Mengubah simbologi garis menjadi panah arah pada peta",
            "Memperhitungkan larangan arah seperti jalan satu arah sehingga rute mengikuti aturan arah data",
            "Menyaring ruas jalan yang rusak agar tidak ikut dianalisis",
            "Mengganti CRS jaringan menjadi proyeksi meter secara otomatis"
        ],
        "answer": "B",
        "explain": "Penjelasan ilmiah lab menyatakan parameter Direction field memungkinkan jaringan memperhitungkan larangan arah seperti jalan satu arah, dan cara penyandian arah pada data menentukan nilai yang diisi pada parameter arah maju, mundur, dan bawaan; karena itu lab meminta membaca dokumentasi sebelum mengisi dialog. Pengaturan ini tidak berkaitan dengan simbologi, penyaringan ruas rusak, maupun perubahan CRS.",
        "prereq": {"lessonId": "qgis-network-service-area", "title": NET_TITLE}
    },
    {
        "id": "q5",
        "concept": "Interpretasi kualitatif",
        "question": "Langkah kedelapan lab menyusun lembar interpretasi yang membandingkan buffer 800 meter dengan service area pada titik yang sama. Kesimpulan yang sesuai dengan batasan lab adalah:",
        "choices": [
            "Service area memberikan janji waktu tempuh pengguna yang pasti di lapangan",
            "Buffer selalu lebih menggambarkan keterjangkauan daripada service area",
            "Kedua hasil identik bila jaringan jalan padat",
            "Service area mengikuti jalan dan buffer mengikuti jarak euclidean, dan keduanya kualitatif karena tidak memasukkan arus lalu lintas nyata"
        ],
        "answer": "D",
        "explain": "Penjelasan ilmiah dan langkah kedelapan lab menegaskan perbedaan bentuk wilayah keduanya bersumber dari basis perhitungan: service area mengikuti jaringan jalan sedangkan buffer mengikuti jarak euclidean; lab juga menetapkan hasil tetap kualitatif karena tidak memasukkan arus lalu lintas nyata, kondisi permukaan, atau kejadian kemacetan, sehingga service area bukan janji waktu tempuh mutlak dan buffer bukan ukuran keterjangkauan yang lebih baik.",
        "prereq": {"lessonId": "qgis-network-service-area", "title": NET_TITLE}
    }
]

Q_ATLAS = [
    {
        "id": "q1",
        "concept": "Pengaturan atlas",
        "question": "Langkah kedua lab mengaktifkan Generate an atlas dengan Coverage layer berupa batas desa dan mengisi Page name dengan atribut nama desa. Alasan Page name menjadi pengaturan yang krusial pada ekspor batch menurut lab adalah:",
        "choices": [
            "Page name menentukan urutan warna simbologi tiap halaman",
            "Page name menjadi dasar penamaan berkas pada ekspor per berkas sehingga arsip tertata dari data",
            "Page name mengubah CRS halaman mengikuti lokasi desa",
            "Page name menyimpan riwayat penyuntingan layout"
        ],
        "answer": "B",
        "explain": "Langkah ketiga dan ketujuh lab menjelaskan bahwa nama halaman inilah yang menjadi dasar penamaan berkas ekspor per fitur, sehingga kualitas penamaan data sumber langsung menentukan keteraturan arsip dan nilai duplikat berisiko saling menimpa. Page name tidak berkaitan dengan warna simbologi, CRS halaman, maupun riwayat penyuntingan.",
        "prereq": {"lessonId": "qgis-atlas-batch-export", "title": ATLAS_TITLE}
    },
    {
        "id": "q2",
        "concept": "Control map by atlas",
        "question": "Kesalahan berikut muncul pada daftar commonMistakes lab: pengguna menonaktifkan Control map by atlas sebelum ekspor. Konsekuensi yang tepat sesuai lab adalah:",
        "choices": [
            "Ekspor gagal total dan tidak menghasilkan berkas apa pun",
            "Seluruh halaman memakai satu extent yang sama sehingga atlas kehilangan maknanya",
            "Setiap halaman otomatis memakai skala yang berbeda",
            "Nama berkas ekspor menjadi acak"
        ],
        "answer": "B",
        "explain": "Entri commonMistakes lab menyatakan lupa mengaktifkan Control map by atlas membuat seluruh halaman memakai satu extent yang sama sehingga atlas kehilangan maknanya. Ekspor tetap berjalan dan penamaan berkas tetap mengikuti Page name; konsekuensinya adalah kesalahan isi halaman, bukan kegagalan proses.",
        "prereq": {"lessonId": "qgis-atlas-batch-export", "title": ATLAS_TITLE}
    },
    {
        "id": "q3",
        "concept": "Data-defined override",
        "question": "Langkah keempat lab menerapkan data-defined override pada item layout, misalnya label judul yang diikat pada atribut nama desa. Makna mekanisme ini dalam produksi massal menurut penjelasan ilmiah lab adalah:",
        "choices": [
            "Memindahkan sumber kebenaran dari tangan operator ke data sehingga variasi antar halaman berasal dari atribut",
            "Mengunci layout agar tidak dapat disunting lagi oleh siapa pun",
            "Menyalin peta ke pelayanan web secara otomatis",
            "Mengganti atribut data sumber dengan teks manual pada tiap halaman"
        ],
        "answer": "A",
        "explain": "Penjelasan ilmiah lab menyatakan data-defined override adalah mekanisme kunci produksi massal karena memindahkan sumber kebenaran dari tangan operator ke data; layout menjadi template dan variasi antar halaman berasal dari atribut, bukan dari suntingan manual yang rawan inkonsistensi. Mekanisme ini tidak mengunci layout, tidak menyalin peta ke web, dan justru mengurangi penyuntingan manual.",
        "prereq": {"lessonId": "qgis-atlas-batch-export", "title": ATLAS_TITLE}
    },
    {
        "id": "q4",
        "concept": "Ekspor tunggal dan per berkas",
        "question": "Langkah keenam dan ketujuh lab menjalankan dua bentuk ekspor. Pernyataan yang tepat membandingkan keduanya sesuai lab adalah:",
        "choices": [
            "Ekspor tunggal menghasilkan satu PDF berhalaman sebanyak fitur coverage sedangkan ekspor per berkas menghasilkan satu PDF bernama sesuai Page name untuk tiap fitur",
            "Ekspor tunggal menghasilkan gambar PNG untuk tiap desa sedangkan ekspor per berkas menghasilkan peta web",
            "Kedua bentuk menghasilkan berkas yang identik tanpa perbedaan",
            "Ekspor per berkas hanya dapat dijalankan setelah ekspor tunggal selesai"
        ],
        "answer": "A",
        "explain": "Langkah keenam lab meminta ekspor atlas sebagai satu berkas PDF tunggal dengan jumlah halaman sama dengan jumlah fitur coverage, dan langkah ketujuh meminta ekspor berkas terpisah per halaman atlas yang namanya diturunkan dari Page name. Penjelasan ilmiah lab menegaskan mode berkas tunggal mengumpulkan seluruh halaman ke satu PDF berurutan sedangkan mode per berkas menulis hasil tiap iterasi ke berkas tersendiri; kedua bentuk berdiri sendiri dan hasilnya berbeda.",
        "prereq": {"lessonId": "qgis-atlas-batch-export", "title": ATLAS_TITLE}
    },
    {
        "id": "q5",
        "concept": "Kontrol kualitas batch",
        "question": "Langkah kedelapan lab memerintahkan kontrol kualitas dengan membuka berkas acak dari kedua bentuk keluaran menggunakan daftar periksa tertulis. Alasan daftar periksa tetap diperlukan menurut penjelasan ilmiah lab adalah:",
        "choices": [
            "Karena kesalahan sistematis seperti filter coverage aktif atau atribut kosong akan berulang di semua berkas",
            "Karena QGIS tidak menyediakan pratinjau sebelum ekspor",
            "Karena daftar periksa menggantikan kebutuhan menyimpan proyek",
            "Karena daftar periksa mempercepat proses ekspor"
        ],
        "answer": "A",
        "explain": "Penjelasan ilmiah lab menutup dengan pernyataan bahwa daftar periksa kualitas tetap diperlukan sebab kesalahan sistematis seperti filter coverage aktif atau atribut kosong akan berulang di semua berkas; pemeriksaan acak punya peran mendeteksi pola cacat itu. Pratinjau tersedia pada langkah kelima lab, penyimpanan proyek tetap wajib pada langkah kesembilan, dan daftar periksa tidak mempercepat ekspor.",
        "prereq": {"lessonId": "qgis-atlas-batch-export", "title": ATLAS_TITLE}
    }
]

def build(qid, title, desc, lab_id, questions):
    return {
        "id": qid,
        "title": title,
        "description": desc,
        "lessonId": lab_id,
        "subjectCode": None,
        "questions": questions
    }

A1 = build(
    "quiz-lab-network",
    "Kuis Lab: Analisis Jaringan Jalan dengan Service Area QGIS",
    "Kuis lima soal untuk lab Analisis Jaringan Jalan dengan Service Area QGIS yang menguji akibat topologi jalan yang tidak bersambung terhadap wilayah terjangkau, keluaran ganda algoritma Service area (from point) berupa jaringan terjangkau dan garis batas, manfaat membandingkan rute Shortest path (point to point) dengan jarak garis lurus, peran Direction field beserta nilai arah maju, mundur, dan bawaan pada jalan satu arah, serta batasan interpretasi kualitatif service area lawan buffer euclidean tanpa arus lalu lintas nyata.",
    "qgis-network-service-area",
    Q_NET
)

A2 = build(
    "quiz-lab-atlas-batch",
    "Kuis Lab: Ekspor Batch Layout Peta dengan Atlas Generator QGIS",
    "Kuis lima soal untuk lab Ekspor Batch Layout Peta dengan Atlas Generator QGIS yang menguji peran Page name sebagai dasar penamaan berkas dari data, konsekuensi menonaktifkan Control map by atlas, makna data-defined override sebagai pemindahan sumber kebenaran ke atribut, perbedaan hasil ekspor PDF tunggal dan ekspor per berkas, serta alasan daftar periksa kualitas tetap diperlukan untuk mendeteksi kesalahan sistematis yang berulang di seluruh berkas.",
    "qgis-atlas-batch-export",
    Q_ATLAS
)

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    items = doc["assessments"]
    model = items[-1]

    for new in (A1, A2):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"
        assert new["id"] not in {a["id"] for a in items}, f"id duplikat: {new['id']}"
        assert len(new["questions"]) == 5, f"soal bukan 5: {new['id']}"
        answers = {q["answer"] for q in new["questions"]}
        assert answers.issubset({"A", "B", "C", "D"}), "jawaban di luar A-D"
        for q in new["questions"]:
            assert list(q.keys()) == list(model["questions"][0].keys()), f"kunci soal tidak sama: {new['id']}/{q['id']}"
            assert len(q["choices"]) == 4, f"pilihan bukan 4: {new['id']}/{q['id']}"
        stack = [new]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                stack.extend(x.values())

    before_dump = json.dumps(items, ensure_ascii=False)
    items.append(A1)
    items.append(A2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    ids = [a["id"] for a in after["assessments"]]
    assert len(ids) == len(set(ids)), "id tidak unik"
    assert json.dumps(after["assessments"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"

    print(f"OK: assessments.json kini {len(after['assessments'])} entri")
    print(f"  + {A1['id']} (lessonId={A1['lessonId']}, 5 soal)")
    print(f"  + {A2['id']} (lessonId={A2['lessonId']}, 5 soal)")
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
