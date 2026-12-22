#!/usr/bin/env python3
"""C-43: Tambahkan 2 kuis pendamping lab ke content/curated/assessments.json.

Menambahkan:
  1. quiz-lab-rasterio           (pendamping lab python-rasterio-01-baca-raster)
  2. quiz-lab-statistik-spasial  (pendamping lab qgis-statistik-spasial)

Struktur 100% dicerminkan dari quiz-lab-idw dan quiz-lab-scp. Script melakukan
validasi menyeluruh sebelum dan sesudah menulis, termasuk byte-identity untuk
entri lama.
"""
import json
import sys

PATH = "/home/z/my-project/content/curated/assessments.json"
MODEL_IDS = ("quiz-lab-idw", "quiz-lab-scp")
NEW1_ID = "quiz-lab-rasterio"
NEW2_ID = "quiz-lab-statistik-spasial"

RASTERIO_LAB_ID = "python-rasterio-01-baca-raster"
RASTERIO_LAB_TITLE = "Membaca Raster dengan Rasterio pada Python"
STATSPASIAL_LAB_ID = "qgis-statistik-spasial"
STATSPASIAL_LAB_TITLE = "Statistik Spasial Dasar pada QGIS"


def build_quiz_rasterio():
    return {
        "id": NEW1_ID,
        "title": "Kuis Lab: Membaca Raster dengan Rasterio pada Python",
        "description": "Kuis lima soal untuk lab Membaca Raster dengan Rasterio pada Python yang menguji perilaku rasterio.open() dan isi profile, pembacaan band ke array NumPy beserta penanganan nodata, georeferensi melalui transform, CRS, dan bounds, serta penutupan dataset dengan context manager, rasterio.Env, dan pemanggilan close.",
        "lessonId": RASTERIO_LAB_ID,
        "subjectCode": None,
        "questions": [
            {
                "id": "q1",
                "concept": "Objek dataset dan profile",
                "question": "Lab membuka berkas GeoTIFF dengan src = rasterio.open('data/dem_tile.tif') lalu mencetak src.profile dan src.meta. Menurut penjelasan ilmiah lab, apa yang disimpan objek dataset hasil rasterio.open() dan kapan piksel benar-benar dimuat?",
                "choices": [
                    "rasterio.open() segera memuat seluruh piksel ke memori, sedangkan profile hanya menyimpan nama berkas dan tanggal pembuatan",
                    "rasterio.open() mengembalikan teks path berkas, dan piksel hanya dapat dibaca setelah berkas dikonversi menjadi GeoPackage",
                    "rasterio.open() mengembalikan objek dataset yang menyimpan metadata seperti driver, dtype, width, height, count, crs, dan transform tanpa memuat seluruh piksel, sedangkan piksel baru dibaca saat dataset.read() dipanggil",
                    "rasterio.open() mengembalikan array NumPy berisi seluruh band, sedangkan profile merupakan salinan metadata yang dihitung ulang setiap kali read dijalankan"
                ],
                "answer": "C",
                "explain": "rasterio.open() mengembalikan objek dataset yang bekerja di atas GDAL dan baru menyimpan metadata pada profile maupun meta, meliputi driver, dtype, width, height, count, crs, dan transform; pembacaan bersifat tertunda sehingga piksel baru masuk memori ketika dataset.read() dipanggil, sebagaimana ditulis pada penjelasan ilmiah lab dan daftar kekeliruan umumnya.",
                "prereq": {
                    "lessonId": RASTERIO_LAB_ID,
                    "title": RASTERIO_LAB_TITLE
                }
            },
            {
                "id": "q2",
                "concept": "Transform, CRS, dan bounds",
                "question": "Selanjutnya lab meminta Anda mencetak src.crs, src.transform, dan src.bounds, lalu menghubungkan komponen transform dengan width dan height. Pernyataan yang paling tepat mengenai georeferensi berkas tersebut adalah:",
                "choices": [
                    "src.transform adalah matriks afin enam angka yang memetakan indeks piksel kolom dan baris ke koordinat peta sekaligus memuat resolusi dan titik asal, src.bounds diturunkan dari transform bersama dimensi berkas, sedangkan src.crs menjelaskan sistem koordinat yang dirujuk angka-angka itu",
                    "src.transform menyimpan daftar nilai nodata per band, sedangkan src.bounds merupakan kotak pembatas yang dihitung QGIS saat berkas dibuka di peta",
                    "Indeks baris dan kolom array NumPy dapat langsung dibaca sebagai bujur dan lintang tanpa memerlukan transform maupun CRS",
                    "src.crs berisi koordinat titik asal berkas, sedangkan src.transform hanya berguna saat berkas diekspor menjadi gambar PNG"
                ],
                "answer": "A",
                "explain": "Penjelasan ilmiah lab menegaskan bahwa transform adalah matriks afin enam angka yang memetakan indeks piksel ke koordinat peta dan menentukan resolusi serta orientasi berkas, bounds diturunkan dari transform dan dimensi, sedangkan CRS menjelaskan sistem koordinat yang dirujuk; daftar kekeliruan umum lab mencatat bahaya mengartikan indeks baris dan kolom sebagai bujur dan lintang tanpa transform dan CRS.",
                "prereq": {
                    "lessonId": RASTERIO_LAB_ID,
                    "title": RASTERIO_LAB_TITLE
                }
            },
            {
                "id": "q3",
                "concept": "Pembacaan band ke NumPy",
                "question": "Pada langkah membaca band, lab membandingkan src.read(1), src.read() tanpa argumen, dan src.read(1, masked=True) untuk berkas yang memiliki nilai nodata. Hasil yang tepat dari perbandingan tersebut adalah:",
                "choices": [
                    "Ketiganya selalu mengembalikan array dua dimensi berukuran sama, hanya berbeda urutan band",
                    "src.read(1, masked=True) menghapus band dari berkas sehingga ukuran berkas pada disk menyusut",
                    "src.read(1) mengembalikan array dua dimensi untuk satu band, src.read() tanpa argumen mengembalikan array tiga dimensi berbentuk (band, baris, kolom), sedangkan src.read(1, masked=True) menghasilkan masked array yang menyembunyikan nilai nodata agar statistik hanya dihitung atas piksel valid",
                    "src.read(1) mengembalikan array tiga dimensi, sedangkan src.read() tanpa argumen mengembalikan citra yang telah direproyeksi ke EPSG:4326"
                ],
                "answer": "C",
                "explain": "Langkah pembacaan band lab menunjukkan band1 = src.read(1) menghasilkan array dua dimensi yang band1.shape dan band1.dtype dapat diperiksa, src.read() tanpa argumen mengembalikan array tiga dimensi berbentuk (band, baris, kolom) untuk berkas multispektral, dan src.read(1, masked=True) menghasilkan masked array NumPy sehingga nilai nodata tidak ikut mengacaukan minimum, maksimum, atau rata-rata.",
                "prereq": {
                    "lessonId": RASTERIO_LAB_ID,
                    "title": RASTERIO_LAB_TITLE
                }
            },
            {
                "id": "q4",
                "concept": "Context manager rasterio.Env",
                "question": "Lab memperkenalkan pola with rasterio.open(...) as src serta rasterio.Env dari dokumentasi Rasterio. Fungsi kedua context manager tersebut adalah:",
                "choices": [
                    "Keduanya mengompres berkas GeoTIFF secara otomatis agar hemat ruang simpan",
                    "rasterio.Env mengatur lingkungan kerja driver GDAL, misalnya menerapkan opsi konfigurasi hanya dalam blok tertentu, sedangkan with rasterio.open(...) menjamin dataset ditutup segera setelah blok selesai atau galat terjadi",
                    "rasterio.Env menyimpan versi Rasterio yang dipakai, sedangkan with rasterio.open(...) mencadangkan berkas sebelum dibaca",
                    "rasterio.Env mengonversi CRS berkas, sedangkan with rasterio.open(...) memaksa semua band dimuat ke memori lebih dulu"
                ],
                "answer": "B",
                "explain": "Dokumentasi Rasterio memperkenalkan rasterio.Env sebagai context manager yang mengatur lingkungan kerja driver GDAL sehingga konfigurasi hanya berlaku dalam blok itu, dan pola with rasterio.open(...) sebagai pola baku yang menjamin penutupan dataset begitu blok selesai maupun saat pengecualian terjadi, sebagaimana dipraktikkan pada langkah context manager lab.",
                "prereq": {
                    "lessonId": RASTERIO_LAB_ID,
                    "title": RASTERIO_LAB_TITLE
                }
            },
            {
                "id": "q5",
                "concept": "Menutup dataset",
                "question": "Untuk membandingkan pola pembukaan, lab sengaja membuka dataset tanpa with lalu menutupnya secara manual. Perilaku yang benar sesuai langkah penutupan dataset lab adalah:",
                "choices": [
                    "Dataset yang dibuka tanpa with otomatis ditutup Python pada akhir sel sehingga src.close() tidak pernah diperlukan",
                    "Pemanggilan src.close() menghapus isi array yang telah dibaca dari memori sehingga band perlu dibaca ulang setiap saat",
                    "Atribut src.closed bernilai False selamanya karena tidak ada cara memeriksa status penutupan dataset",
                    "Dataset yang dibuka tanpa with harus ditutup dengan src.close() setelah selesai, dan atribut src.closed menjadi True sebagai bukti dataset telah ditutup; pola with dijadikan kebiasaan baku untuk mencegah berkas terkunci dan memori menumpuk pada notebook yang panjang"
                ],
                "answer": "D",
                "explain": "Langkah penutupan dataset lab meminta pemanggilan src.close() pada pola manual dan pemeriksaan src.closed yang bernilai True setelah dataset ditutup; daftar kekeliruan umum lab mencatat risiko berkas tetap terkunci dan memori menumpuk bila dataset dibiarkan terbuka pada notebook panjang, sehingga pola with dijadikan kebiasaan baku.",
                "prereq": {
                    "lessonId": RASTERIO_LAB_ID,
                    "title": RASTERIO_LAB_TITLE
                }
            }
        ]
    }


def build_quiz_statistik_spasial():
    return {
        "id": NEW2_ID,
        "title": "Kuis Lab: Statistik Spasial Dasar pada QGIS",
        "description": "Kuis lima soal untuk lab Statistik Spasial Dasar pada QGIS yang menguji algoritma Basic statistics for fields pada kelompok Vector analysis, perhitungan mean center dengan Mean coordinate(s) termasuk versi berbobot dan versi per kategori, penurunan standard distance dari kolom koordinat, algoritma Statistics by categories, serta batasan interpretasi ringkasan statistik spasial.",
        "lessonId": STATSPASIAL_LAB_ID,
        "subjectCode": None,
        "questions": [
            {
                "id": "q1",
                "concept": "Basic statistics for fields",
                "question": "Langkah kedua lab menjalankan algoritma Basic statistics for fields dari Processing Toolbox pada satu kolom numerik layer titik, lalu membuka hasilnya melalui Processing > Results viewer. Statistik yang dihasilkan algoritma ini untuk kolom numerik adalah:",
                "choices": [
                    "Hanya minimum dan maksimum karena QGIS tidak menghitung statistik lain untuk kolom numerik",
                    "Daftar semua koordinat x dan y fitur beserta histogram sebaran titik pada peta",
                    "Perkiraan luas polygon buffer di sekitar titik dan jarak antar titik terdekat",
                    "Count, Minimum, Maximum, Sum, Mean, Median, dan Standard deviation, dengan hasil berupa tabel maupun berkas HTML yang dibuka melalui Results viewer"
                ],
                "answer": "D",
                "explain": "Langkah lab mencatat Count, Minimum, Maximum, Mean, Median, Standard deviation, dan Sum sebagai statistik kolom pilihan, dan dokumentasi QGIS untuk algoritma Basic statistics for fields pada kelompok Vector analysis menunjukkan keluaran tersebut tersedia sebagai tabel maupun HTML melalui Processing > Results viewer; langkah membaca kritis lab juga meminta membandingkan mean dengan median untuk menandai kecondongan sebaran nilai.",
                "prereq": {
                    "lessonId": STATSPASIAL_LAB_ID,
                    "title": STATSPASIAL_LAB_TITLE
                }
            },
            {
                "id": "q2",
                "concept": "Mean center",
                "question": "Untuk menghitung mean center, lab menjalankan algoritma Mean coordinate(s) pada kelompok Vector analysis, lalu mengulanginya dengan Weight field berisi kolom numerik seperti kapasitas. Cara algoritma menghitung pusat dan akibat pemberian bobot adalah:",
                "choices": [
                    "Mean center adalah titik rata-rata koordinat seluruh titik, yaitu nilai x dan y yang dirata-ratakan; ketika Weight field diisi kolom numerik, titik dengan bobot besar menggeser pusat ke arahnya sehingga pusat berbobot dapat bergeser dari pusat tanpa bobot",
                    "Mean center selalu jatuh tepat di fitur pertama pada tabel atribut karena QGIS memakai fitur pertama sebagai acuan",
                    "Weight field menghapus titik berbobot kecil dari layer sehingga jumlah fitur berkurang sebelum pusat dihitung",
                    "Mean center dihitung dari pusat kotak pembatas layer, sedangkan Weight field hanya mengubah simbologi titik pada peta"
                ],
                "answer": "A",
                "explain": "Penjelasan ilmiah lab menegaskan mean center adalah titik rata-rata koordinat yang dihitung algoritma Mean coordinate(s) sebagai pusat massa geometri input dengan opsi bobot; langkah lab meminta membandingkan pusat berbobot dengan pusat tanpa bobot untuk mengamati pergeserannya, dan dokumentasi algoritma menjelaskan Weight field sebagai kolom penimbang kontribusi tiap fitur.",
                "prereq": {
                    "lessonId": STATSPASIAL_LAB_ID,
                    "title": STATSPASIAL_LAB_TITLE
                }
            },
            {
                "id": "q3",
                "concept": "Standard distance",
                "question": "Kelompok Vector analysis QGIS tidak menyediakan algoritma khusus bernama standard distance, sehingga lab menurunkannya secara transparan dari statistik kolom. Rangkaian langkah yang benar menurut lab adalah:",
                "choices": [
                    "Menjalankan Nearest neighbour analysis lalu memakai nilai rata-rata nearest neighbor sebagai standard distance",
                    "Membuat buffer di sekitar tiap titik dengan jarak sembarang lalu menjumlahkan luas seluruh buffer",
                    "Membuat kolom x berisi $x dan kolom y berisi $y melalui field calculator pada layer CRS meter, menghitung rata-rata kedua kolom, membuat kolom kuadrat_jarak berisi (x dikurangi rata-rata x) dikuadratkan ditambah (y dikurangi rata-rata y) dikuadratkan, menjalankan Basic statistics for fields pada kolom itu, lalu menghitung akar dari Sum dibagi Count",
                    "Membaca angka Standard deviation dari hasil Basic statistics for fields pada kolom atribut kapasitas karena angka itu sama dengan standard distance"
                ],
                "answer": "C",
                "explain": "Langkah lab menurunkan standard distance dari kolom koordinat $x dan $y pada layer CRS proyeksi meter, membentuk kuadrat jarak tiap titik terhadap rata-rata x dan rata-rata y, lalu menghitung akar dari Sum dibagi Count hasil Basic statistics for fields; penjelasan ilmiah lab menegaskan standard distance adalah padanan dua dimensi simpangan baku, yaitu akar jumlah kuadrat jarak setiap titik terhadap mean center dibagi jumlah titik, dan angka Standard deviation kolom atribut biasa bukanlah standard distance.",
                "prereq": {
                    "lessonId": STATSPASIAL_LAB_ID,
                    "title": STATSPASIAL_LAB_TITLE
                }
            },
            {
                "id": "q4",
                "concept": "Statistik per kategori",
                "question": "Lab kemudian membandingkan kelompok dengan mengisi Unique ID field pada Mean coordinate(s) menggunakan kolom kategori serta menjalankan Statistics by categories untuk kolom numerik. Tujuan dan hasil kedua langkah itu adalah:",
                "choices": [
                    "Kedua algoritma menghapus kategori yang jumlah titiknya paling sedikit agar peta lebih sederhana",
                    "Mean coordinate(s) dengan Unique ID field menghasilkan satu mean center untuk tiap kategori, sedangkan Statistics by categories merangkum kolom numerik per kategori sehingga pusat dan statistik antar kategori dapat diperbandingkan",
                    "Unique ID field menyalin geometri tiap kategori ke berkas baru, sedangkan Statistics by categories hanya menghitung jumlah fitur tanpa rata-rata",
                    "Kedua algoritma menggabungkan seluruh kategori menjadi satu nilai tunggal sehingga perbandingan antar kategori tidak mungkin dilakukan"
                ],
                "answer": "B",
                "explain": "Langkah lima lab mengisi Unique ID field dengan kolom kategori sehingga Mean coordinate(s) menghasilkan satu pusat untuk tiap kategori, dan langkah kedelapan menjalankan Statistics by categories untuk merangkum kolom numerik per kategori; daftar kekeliruan umum lab mencatat lupa mengisi Unique ID field membuat QGIS hanya menghasilkan satu titik untuk seluruh layer.",
                "prereq": {
                    "lessonId": STATSPASIAL_LAB_ID,
                    "title": STATSPASIAL_LAB_TITLE
                }
            },
            {
                "id": "q5",
                "concept": "Batasan interpretasi",
                "question": "Pada langkah akhir, lab meminta menggambarkan mean center dan lingkaran beradius standard distance di atas layer titik, lalu menyusun paragraf batasan untuk pembaca non teknis. Pernyataan batasan yang paling tepat adalah:",
                "choices": [
                    "Lingkaran standard distance menjamin seluruh titik berada di dalamnya sehingga peta dapat dibaca sebagai batas wilayah yang pasti",
                    "Satu titik dan satu lingkaran menyederhanakan sebaran sehingga pencilan dapat menggeser mean center dan membesarkan standard distance, banyak titik dapat berada di luar lingkaran, dan gambar ini tidak menunjukkan bentuk, arah, maupun klaster sebaran",
                    "Mean center dan standard distance hanya berlaku untuk data titik hasil digitasi sendiri dan tidak dapat diterapkan pada data OpenStreetMap",
                    "Nilai mean center tidak dipengaruhi oleh pencilan karena dihitung dari geometri, sehingga laporan tidak perlu menyebut batasan apa pun"
                ],
                "answer": "B",
                "explain": "Paragraf batasan lab menyatakan satu titik dan satu lingkaran menyederhanakan sebaran dan tidak menunjukkan bentuk, arah, atau klaster; daftar kekeliruan umum lab menambahkan bahwa satu titik pencilan dapat menggeser mean center dan membesarkan standard distance tanpa terlihat pada tabel statistik, serta banyak titik dapat berada di luar lingkaran standard distance.",
                "prereq": {
                    "lessonId": STATSPASIAL_LAB_ID,
                    "title": STATSPASIAL_LAB_TITLE
                }
            }
        ]
    }


def iter_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from iter_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_strings(v)


def detect_serialization(raw_bytes, data):
    candidates = []
    for ensure in (False, True):
        for indent in (1, 2, 4, None):
            base = json.dumps(data, ensure_ascii=ensure, indent=indent)
            for suffix in ("\n", ""):
                candidates.append((base + suffix).encode("utf-8"))
    for cand in candidates:
        if cand == raw_bytes:
            return cand
    raise AssertionError("Serialisasi tidak terdeteksi: tidak ada kandidat yang cocok byte-per-byte")


def validate_entry(entry, model, existing_ids, label, lab_id, lab_title):
    # Urutan dan himpunan kunci tingkat atas harus persis sama dengan model.
    assert list(entry.keys()) == list(model.keys()), f"{label}: urutan kunci atas tidak cocok dengan model"
    assert entry["id"] not in existing_ids, f"{label}: id duplikat"
    assert entry["subjectCode"] is None, f"{label}: subjectCode harus null sesuai konvensi quiz-lab"
    assert entry["lessonId"] == lab_id, f"{label}: lessonId tidak menunjuk lab {lab_id}"
    assert len(entry["questions"]) == 5, f"{label}: jumlah soal harus 5"
    for qi, q in enumerate(entry["questions"]):
        assert list(q.keys()) == list(model["questions"][0].keys()), f"{label}/{q['id']}: urutan kunci soal tidak cocok dengan model"
        assert q["id"] == f"q{qi + 1}", f"{label}/{q['id']}: penomoran soal tidak sesuai konvensi q1..q5"
        assert len(q["choices"]) == 4, f"{label}/{q['id']}: jumlah pilihan harus 4"
        assert isinstance(q["answer"], str) and len(q["answer"]) == 1, f"{label}/{q['id']}: jawaban harus huruf tunggal"
        idx = "ABCD".index(q["answer"])
        assert 0 <= idx <= 3, f"{label}/{q['id']}: indeks jawaban tidak valid"
        prereq = q["prereq"]
        assert list(prereq.keys()) == ["lessonId", "title"], f"{label}/{q['id']}: struktur prereq tidak cocok dengan model"
        assert prereq["lessonId"] == lab_id, f"{label}/{q['id']}: prereq.lessonId harus menunjuk lab"
        assert prereq["title"] == lab_title, f"{label}/{q['id']}: prereq.title harus judul lab"
    # Nol em dash dan nol en dash pada setiap string.
    for s in iter_strings(entry):
        assert "\u2014" not in s and "\u2013" not in s, f"{label}: ada em/en dash pada string: {s[:80]}"


def main():
    with open(PATH, "rb") as f:
        old_bytes = f.read()
    old_data = json.loads(old_bytes.decode("utf-8"))
    entries = old_data["assessments"]
    old_ids = [a["id"] for a in entries]
    assert len(old_ids) == 30, f"jumlah awal harus 30, ditemukan {len(old_ids)}"
    assert len(set(old_ids)) == 30, "id awal tidak unik"

    # Deteksi serialisasi lewat byte round-trip.
    round_trip = detect_serialization(old_bytes, old_data)
    assert round_trip == old_bytes, "byte round-trip data lama gagal"
    print("OK  serialisasi terdeteksi: json.dumps(data, ensure_ascii=False, indent=1) + '\\n'")

    # Validasi model quiz-lab.
    models = {a["id"]: a for a in entries if a["id"] in MODEL_IDS}
    assert len(models) == 2, "kedua model quiz-lab harus ada"
    model = models["quiz-lab-idw"]
    for mid in MODEL_IDS:
        m = models[mid]
        assert m["subjectCode"] is None, f"model {mid}: subjectCode bukan null"
        assert m["lessonId"], f"model {mid}: lessonId kosong"
        assert m["questions"][0]["prereq"]["lessonId"] == m["lessonId"], f"model {mid}: prereq.lessonId tidak menunjuk lab"
    print("OK  konvensi model: lessonId = id lab, subjectCode = null, prereq = {lessonId, title} lab")

    new1 = build_quiz_rasterio()
    new2 = build_quiz_statistik_spasial()

    # Sumber kebenaran lab (labs.json) untuk pencocokan judul dan id.
    with open("/home/z/my-project/content/curated/labs.json", "rb") as f:
        labs = json.loads(f.read().decode("utf-8"))
    lab_map = {l["id"]: l["title"] for l in labs["labs"]}
    assert RASTERIO_LAB_ID in lab_map, f"lab {RASTERIO_LAB_ID} tidak ada di labs.json"
    assert STATSPASIAL_LAB_ID in lab_map, f"lab {STATSPASIAL_LAB_ID} tidak ada di labs.json"
    print(f"OK  lab terverifikasi: {RASTERIO_LAB_ID} = '{lab_map[RASTERIO_LAB_ID]}'")
    print(f"OK  lab terverifikasi: {STATSPASIAL_LAB_ID} = '{lab_map[STATSPASIAL_LAB_ID]}'")

    validate_entry(new1, model, set(old_ids), NEW1_ID, RASTERIO_LAB_ID, lab_map[RASTERIO_LAB_ID])
    validate_entry(new2, model, set(old_ids) | {NEW1_ID}, NEW2_ID, STATSPASIAL_LAB_ID, lab_map[STATSPASIAL_LAB_ID])
    print("OK  kedua entri baru lolos validasi struktur (kunci, urutan, 5 soal x 4 pilihan, jawaban A..D, prereq, id unik)")

    # Susun data baru dan byte baru.
    new_data = {"assessments": entries + [new1, new2]}
    new_bytes = (json.dumps(new_data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")

    # Byte-identity entri lama: seluruh prefiks lama harus identik, hanya ada
    # koma tambahan setelah kurung penutup entri terakhir lama.
    marker = old_bytes.rfind(b"  }\n ]\n}\n")
    assert marker != -1, "pola ekor berkas lama tidak ditemukan"
    prefix_old = old_bytes[:marker + len(b"  }")]
    assert new_bytes.startswith(prefix_old + b","), "prefiks entri lama berubah pada byte baru"
    assert new_bytes.endswith(b" ]\n}\n"), "ekor berkas baru tidak sesuai"
    assert new_bytes.count(b'"id"') == old_bytes.count(b'"id"') + 12, "jumlah blok id tidak sesuai (2 entri x 6 id)"
    print("OK  byte-identity: seluruh isi lama identik byte-per-byte (hanya koma penambahan pada entri terakhir)")

    # Tulis berkas.
    with open(PATH, "wb") as f:
        f.write(new_bytes)

    # Validasi pasca-tulis.
    with open(PATH, "rb") as f:
        final_bytes = f.read()
    final_data = json.loads(final_bytes.decode("utf-8"))
    assert final_bytes == new_bytes, "berkas akhir berbeda dari byte yang ditulis"
    assert len(final_data["assessments"]) == 32, f"total akhir harus 32, ditemukan {len(final_data['assessments'])}"
    final_ids = [a["id"] for a in final_data["assessments"]]
    assert len(set(final_ids)) == 32, "id akhir tidak unik"
    assert final_ids[:30] == old_ids, "urutan 30 entri lama berubah"
    assert final_data["assessments"][:30] == old_data["assessments"], "isi 30 entri lama berubah setelah reload"
    assert final_data["assessments"][30]["id"] == NEW1_ID and final_data["assessments"][31]["id"] == NEW2_ID
    print("OK  reload: total 32 entri, id unik, 30 entri lama identik mendalam")

    # Pemindaian em/en dash: per string (seluruh berkas) dan seluruh berkas.
    dash_strings = 0
    for s in iter_strings(final_data):
        if "\u2014" in s or "\u2013" in s:
            dash_strings += 1
    assert dash_strings == 0, f"ditemukan {dash_strings} string bermuatan em/en dash"
    whole = final_bytes.decode("utf-8")
    assert whole.count("\u2014") == 0 and whole.count("\u2013") == 0, "em/en dash ditemukan pada teks berkas utuh"
    print("OK  nol em dash (U+2014) dan nol en dash (U+2013): per string dan pada seluruh berkas")

    print()
    print("ID baru 1:", NEW1_ID, "|", new1["title"])
    print("ID baru 2:", NEW2_ID, "|", new2["title"])
    print("Total entri assessments:", len(final_data["assessments"]))
    print("C-43 SELESAI")


if __name__ == "__main__":
    main()
