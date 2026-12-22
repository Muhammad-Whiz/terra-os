# -*- coding: utf-8 -*-
"""C-72: tambah 2 assessment pendamping lab C-67 (quiz-lab-sjoin; quiz-lab-maplibre-dd).
Aturan: schema kunci dan urutan kunci identik entri model quiz-lab-network; append-only;
tanpa em/en dash; soal hanya merujuk isi lab geopandas-03-sjoin dan maplibre-02-data-driven."""
import json

PATH = "content/curated/assessments.json"

QUIZ_SJOIN = {
    "id": "quiz-lab-sjoin",
    "title": "Kuis Lab: Spatial Join dengan sjoin pada GeoPandas",
    "description": "Kuis lima soal untuk lab Spatial Join dengan sjoin pada GeoPandas yang menguji akibat CRS kedua layer yang berbeda terhadap hasil join, perbedaan how left dan how inner beserta baris berkolom kosong, arah relasi predicate contains dan within, peran max_distance serta distance_col pada sjoin_nearest, dan penggunaan kolom index_right beserta rekap groupby untuk mendeteksi titik yang tidak tertugaskan.",
    "lessonId": "geopandas-03-sjoin",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Kesamaan CRS sebelum join",
            "question": "Anda menjalankan sjoin antara layer poligon kelurahan dan layer titik lokasi, tetapi hasilnya kosong padahal pada peta titik terlihat jelas di dalam poligon. Penyebab dan tindakan yang tepat sesuai lab adalah:",
            "choices": [
                "CRS kedua layer berbeda sehingga relasi spasial gagal terdeteksi; samakan dulu dengan to_crs() sebelum join",
                "GeoPandas otomatis menyamakan CRS sehingga hasil kosong berarti data memang tidak beririsan dan tidak perlu tindakan",
                "Jumlah titik terlalu banyak sehingga sjoin membatasi hasil; kurangi jumlah titik lalu jalankan ulang",
                "Argumen how='inner' harus diganti how='outer' agar hasil tidak kosong pada semua kasus"
            ],
            "answer": "A",
            "explain": "Langkah troubleshooting lab menegaskan hasil join kosong padahal titik tampak di dalam poligon pada peta menandakan CRS kedua layer berbeda; spatial join membandingkan geometri langsung sehingga kedua layer harus memakai CRS yang sama, dan langkah ketiga lab meminta reproyeksi dengan to_crs() ke CRS proyeksi meter yang sama sebelum join dijalankan.",
            "prereq": {
                "lessonId": "geopandas-03-sjoin",
                "title": "Spatial Join dengan sjoin pada GeoPandas"
            }
        },
        {
            "id": "q2",
            "concept": "Argumen how pada sjoin",
            "question": "Bila Anda mengganti argumen how dari inner menjadi left pada sjoin titik ke poligon kelurahan, perilaku yang benar sesuai dokumentasi dan lab adalah:",
            "choices": [
                "Seluruh titik dipertahankan sehingga titik di luar semua poligon tetap muncul dengan kolom kelurahan kosong",
                "Seluruh baris poligon dipertahankan dan titik yang tidak beririsan dihapus otomatis",
                "Jumlah baris hasil selalu sama persis dengan how='inner' karena GeoPandas menyaring baris kosong secara bawaan",
                "GeoPandas melempar galat karena left tidak didukung pada sjoin"
            ],
            "answer": "A",
            "explain": "Langkah kelima lab membandingkan how='inner' dan how='left': pada how='left' seluruh titik dipertahankan sehingga titik di luar semua poligon tetap muncul dengan kolom atribut poligon kosong, sedangkan how='inner' hanya mempertahankan pasangan yang cocok; dokumentasi menyatakan geometri yang dipertahankan mengikuti aturan how yang dipilih.",
            "prereq": {
                "lessonId": "geopandas-03-sjoin",
                "title": "Spatial Join dengan sjoin pada GeoPandas"
            }
        },
        {
            "id": "q3",
            "concept": "Arah relasi predicate",
            "question": "Anda ingin menugaskan nama kelurahan ke tiap titik, lalu mencoba gdf_poly.sjoin(gdf_titik, predicate='contains'). Hasil yang benar sesuai penjelasan arah relasi pada lab adalah:",
            "choices": [
                "Contains tidak memberikan hasil yang dimaksud karena predicate menguji geometri kiri terhadap geometri kanan, sehingga contains cocok saat poligon berada di sisi kiri join",
                "Contains bekerja sama baiknya dari arah mana pun karena GeoPandas menukar urutan argumen secara otomatis",
                "Contains selalu salah untuk titik dan poligon sehingga tidak boleh dipakai pada kasus apa pun",
                "Contains memberi hasil sama dengan intersects sehingga tidak ada perbedaan perilaku di antara keduanya"
            ],
            "answer": "A",
            "explain": "Langkah keenam lab menunjukkan bahwa contains hanya cocok saat poligon berada di sisi kiri join; predicate mendelegasikan uji ke binary predicate Shapely dan arah uji mengikuti urutan argumen, sehingga titik.within(poligon) benar sedangkan poligon.within(titik) selalu salah untuk kasus penugasan titik ke kelurahan.",
            "prereq": {
                "lessonId": "geopandas-03-sjoin",
                "title": "Spatial Join dengan sjoin pada GeoPandas"
            }
        },
        {
            "id": "q4",
            "concept": "sjoin_nearest max_distance dan distance_col",
            "question": "Untuk titik yang tercatat kosong karena berada tepat di luar poligon, lab menyediakan sjoin_nearest dengan max_distance=500 dan distance_col='jarak_m'. Pernyataan yang benar sesuai lab adalah:",
            "choices": [
                "max_distance adalah radius pencarian maksimum dalam satuan CRS aktif sehingga CRS meter membuatnya bermakna, dan distance_col menambahkan kolom jarak ke poligon terdekat",
                "max_distance adalah satuan derajat lintang dan distance_col mengganti nama kolom geometri hasil join",
                "distance_col wajib diisi atau sjoin_nearest menolak berjalan, sedangkan max_distance hanyalah label dekoratif tanpa efek kinerja",
                "max_distance menghapus titik yang lebih jauh dari batasnya sedangkan distance_col menghitung waktu tempuh ke poligon terdekat"
            ],
            "answer": "A",
            "explain": "Langkah ketujuh lab menjalankan sjoin_nearest dengan max_distance=500 dan distance_col='jarak_m' pada CRS meter agar radius bermakna, dan kolom jarak_m memuat jarak ke poligon terdekat; dokumentasi GeoPandas menyarankan selalu mengisi max_distance karena dampaknya pada kinerja pencarian tetangga terdekat.",
            "prereq": {
                "lessonId": "geopandas-03-sjoin",
                "title": "Spatial Join dengan sjoin pada GeoPandas"
            }
        },
        {
            "id": "q5",
            "concept": "Kolom index_right dan rekap",
            "question": "Setelah sjoin berhasil, Anda memeriksa hasil.columns dan merangkum jumlah lokasi per kelurahan. Perilaku yang benar sesuai lab adalah:",
            "choices": [
                "Hasil membawa kolom index_right yang menunjuk baris poligon asal, dan rekap groupby pada kolom nama kelurahan perlu dibandingkan dengan jumlah baris layer titik untuk mendeteksi titik yang tidak tertugaskan",
                "Hasil tidak memuat kolom tambahan apa pun sehingga rekap hanya bisa dilakukan dengan merge manual pada spreadsheet",
                "Jumlah baris hasil join selalu sama dengan jumlah baris layer titik sehingga perbandingan jumlah tidak pernah diperlukan",
                "Kolom index_right menyimpan nama kelurahan sehingga groupby harus memakai kolom itu alih alih kolom nama kelurahan"
            ],
            "answer": "A",
            "explain": "Langkah keempat lab menunjukkan kolom index_right yang menunjuk baris poligon asal, dan langkah kedelapan merangkum rekap = hasil.groupby('nama_kelurahan').size() lalu membandingkan jumlah titik hasil join dengan jumlah baris gdf_titik untuk mendeteksi titik yang tidak tertugaskan; pemahaman kolom hasil menjadi dasar rekapitulasi yang benar.",
            "prereq": {
                "lessonId": "geopandas-03-sjoin",
                "title": "Spatial Join dengan sjoin pada GeoPandas"
            }
        }
    ]
}

QUIZ_MLDD = {
    "id": "quiz-lab-maplibre-dd",
    "title": "Kuis Lab: Peta Tematik Data-Driven dengan MapLibre GL JS",
    "description": "Kuis lima soal untuk lab Peta Tematik Data-Driven dengan MapLibre GL JS yang menguji cara kerja ekspresi get membaca properti fitur per fitur, argumen fallback terakhir pada match, penanganan properti kosong dengan case dan has, perbedaan camera expression dengan operator zoom terhadap ekspresi data biasa beserta perilaku interpolate lawan step, serta verifikasi baris data-driven styling pada tabel SDK Support dan batasan feature-state hanya untuk paint property.",
    "lessonId": "maplibre-02-data-driven",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Ekspresi get",
            "question": "Pada langkah keempat lab, paint line-color diubah menjadi ekspresi ['get', 'kelas'] mengikuti contoh resmi MapLibre. Perilaku yang benar sesuai lab adalah:",
            "choices": [
                "Setiap fitur membaca nilai properti kelas miliknya sendiri pada saat digambar sehingga warna tidak lagi seragam",
                "MapLibre mengambil satu nilai kelas dari baris pertama GeoJSON lalu memakainya untuk seluruh layer",
                "Ekspresi get mengganti isi properti kelas pada berkas GeoJSON secara permanen",
                "Ekspresi get hanya berlaku pada layout property dan tidak sah untuk paint property"
            ],
            "answer": "A",
            "explain": "Langkah keempat lab mengikuti pola contoh resmi data-driven MapLibre yang menetapkan line-color berisi ['get', 'kelas'] agar setiap fitur membaca propertinya sendiri saat digambar; penjelasan ilmiah lab menegaskan simbologi data-driven berarti nilai paint property dihitung per fitur dari properti data, bukan tetap untuk seluruh layer.",
            "prereq": {
                "lessonId": "maplibre-02-data-driven",
                "title": "Peta Tematik Data-Driven dengan MapLibre GL JS"
            }
        },
        {
            "id": "q2",
            "concept": "Fallback pada match",
            "question": "Pada langkah kelima lab, line-color memakai ['match', ['get', 'kelas'], pasangan nilai dan warna, warna bawaan]. Akibat yang tepat bila argumen warna bawaan terakhir lupa diisi adalah:",
            "choices": [
                "Fitur dengan nilai properti di luar daftar match tidak terpetakan ke warna mana pun sehingga peta tidak dapat diandalkan",
                "MapLibre otomatis memakai warna hitam sebagai fallback bawaan untuk nilai di luar daftar",
                "MapLibre menghentikan seluruh peta dengan galat keras setiap kali ada nilai di luar daftar",
                "Argumen terakhir match bersifat opsional sehingga tidak ada akibat apa pun pada rendering"
            ],
            "answer": "A",
            "explain": "Langkah kelima lab menjelaskan ekspresi match memetakan nilai properti ke warna dan argumen terakhir menjadi fallback, dengan instruksi memastikan setiap nilai unik properti tercantum sebelum fallback; daftar kesalahan umum lab menandai lupa argumen fallback sebagai penyebab fitur dengan nilai di luar daftar gagal digambar.",
            "prereq": {
                "lessonId": "maplibre-02-data-driven",
                "title": "Peta Tematik Data-Driven dengan MapLibre GL JS"
            }
        },
        {
            "id": "q3",
            "concept": "Case dan has untuk nilai kosong",
            "question": "Langkah keenam lab membungkus warna menjadi ['case', ['has', 'kelas'], ekspresi match, warna abu khusus]. Tujuan dan perilaku konstruksi ini sesuai lab adalah:",
            "choices": [
                "Operator has menguji keberadaan properti kelas sehingga fitur tanpa properti tersebut jatuh ke warna abu pembeda alih alih mengikuti match",
                "Operator has menghapus fitur tanpa properti kelas dari layer sehingga peta hanya menampilkan fitur lengkap",
                "Case bekerja hanya pada filter layer dan tidak sah dipakai sebagai nilai paint property",
                "Case mengubah nilai properti kelas fitur kosong menjadi abu agar match tidak pernah gagal"
            ],
            "answer": "A",
            "explain": "Langkah keenam lab memakai ['case', ['has', 'kelas'], ekspresi match, warna abu khusus] agar fitur tanpa properti kelas mendapat warna pembeda, dan penjelasan ilmiah lab menegaskan operator has menguji keberadaan properti sedangkan keluarga operator keputusan seperti case dan match memilih nilai berdasarkan kondisi atau persamaan nilai.",
            "prereq": {
                "lessonId": "maplibre-02-data-driven",
                "title": "Peta Tematik Data-Driven dengan MapLibre GL JS"
            }
        },
        {
            "id": "q4",
            "concept": "Camera expression dan interpolate lawan step",
            "question": "Langkah ketujuh dan kedelapan lab memakai ['interpolate', ['linear'], ['zoom'], nilai pasangan] untuk line-width lalu membandingkannya dengan ['step', ['zoom'], pasangan nilai bertingkat]. Penilaian yang benar sesuai lab adalah:",
            "choices": [
                "Operator zoom menjadikan ekspresi itu camera expression yang nilainya berubah mengikuti tinggi zoom, interpolate menyambung nilai secara berangsur, sedangkan step berganti nilai secara diskret pada ambang tertentu",
                "Interpolate dan step menghasilkan tampilan yang identik sehingga pemilihannya hanya soal selera penulisan kode",
                "Operator zoom membuat ekspresi membaca properti fitur sedangkan operator get membuat ekspresi membaca tinggi zoom",
                "Step berjalan berangsur antar nilai seperti interpolate tetapi hanya pada perangkat dengan dukungan WebGL tingkat lanjut"
            ],
            "answer": "A",
            "explain": "Langkah ketujuh lab menjelaskan ekspresi dengan operator zoom adalah camera expression, dan langkah kedelapan meminta membandingkan interpolate yang berangsur dengan step yang melompat pada ambang; penjelasan ilmiah lab menegaskan keduanya tercantum pada kelompok ramps, scales, curves di halaman Expressions dan perilakunya berbeda.",
            "prereq": {
                "lessonId": "maplibre-02-data-driven",
                "title": "Peta Tematik Data-Driven dengan MapLibre GL JS"
            }
        },
        {
            "id": "q5",
            "concept": "Verifikasi SDK Support dan batasan feature-state",
            "question": "Langkah kesepuluh lab meminta verifikasi baris data-driven styling pada tabel SDK Support, dan penjelasan ilmiah lab menyebut batasan operator feature-state. Pernyataan yang benar sesuai lab adalah:",
            "choices": [
                "Tidak semua property mendukung ekspresi data sehingga dukungan dicek pada baris data-driven styling tabel SDK Support, dan operator feature-state hanya sah pada paint property",
                "Seluruh paint dan layout property mendukung ekspresi data tanpa kecuali sehingga tabel SDK Support tidak perlu dibaca",
                "Operator feature-state sah pada seluruh property karena tidak ada pembatasan penggunaannya dalam style specification",
                "Baris data-driven styling hanya berlaku untuk property warna dan tidak relevan untuk property ukuran seperti line-width"
            ],
            "answer": "A",
            "explain": "Langkah kesepuluh lab memerintahkan membuka style specification untuk property yang dipakai dan menemukan baris data-driven styling pada tabel SDK Support; penjelasan ilmiah lab menegaskan dukungan ditandai pada baris tersebut dan operator feature-state yang menata gaya berbasis keadaan interaktif hanya sah pada paint property.",
            "prereq": {
                "lessonId": "maplibre-02-data-driven",
                "title": "Peta Tematik Data-Driven dengan MapLibre GL JS"
            }
        }
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    assessments = doc["assessments"]
    model = [x for x in assessments if x["id"] == "quiz-lab-network"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (QUIZ_SJOIN, QUIZ_MLDD):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {x["id"] for x in assessments}
    for new in (QUIZ_SJOIN, QUIZ_MLDD):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. struktur soal konsisten: 5 soal, 4 opsi, jawaban valid, kunci jawaban konsisten
    valid_answers = {"A", "B", "C", "D"}
    for new in (QUIZ_SJOIN, QUIZ_MLDD):
        assert len(new["questions"]) == 5, f"jumlah soal bukan 5: {new['id']}"
        for q in new["questions"]:
            assert len(q["choices"]) == 4, f"opsi bukan 4 pada {new['id']}/{q['id']}"
            assert q["answer"] in valid_answers, f"jawaban tidak valid: {new['id']}/{q['id']}"
            assert q["prereq"]["lessonId"] == new["lessonId"], f"prereq tidak konsisten: {new['id']}/{q['id']}"

    # 4. nol em dash / en dash
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(QUIZ_SJOIN); walk(QUIZ_MLDD)

    # 5. snapshot byte lama (append-only)
    before_dump = json.dumps(assessments, ensure_ascii=False)

    assessments.append(QUIZ_SJOIN)
    assessments.append(QUIZ_MLDD)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["assessments"]) == len(assessments), "jumlah assessment tidak konsisten"
    ids = [x["id"] for x in after["assessments"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: assessments.json kini {len(after['assessments'])} entri")
    print(f"  + {QUIZ_SJOIN['id']} (lessonId {QUIZ_SJOIN['lessonId']}; 5 soal x 4 opsi)")
    print(f"  + {QUIZ_MLDD['id']} (lessonId {QUIZ_MLDD['lessonId']}; 5 soal x 4 opsi)")
    # 7. entri lama byte identik (append-only)
    assert json.dumps(after["assessments"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
