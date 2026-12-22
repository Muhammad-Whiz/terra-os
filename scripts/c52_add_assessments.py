#!/usr/bin/env python3
"""C-52: Tambahkan 2 kuis pendamping lab ke content/curated/assessments.json.

Menambahkan:
  1. quiz-lab-modeler   (pendamping lab qgis-processing-modeler)
  2. quiz-lab-dissolve  (pendamping lab geopandas-02-dissolve)

Struktur 100% dicerminkan dari quiz-lab-rasterio dan quiz-lab-statistik-spasial.
Script melakukan validasi menyeluruh sebelum dan sesudah menulis, termasuk
byte-identity untuk 32 entri lama dan pemindaian em/en dash.
"""
import json

PATH = "/home/z/my-project/content/curated/assessments.json"
LABS_PATH = "/home/z/my-project/content/curated/labs.json"
MODEL_IDS = ("quiz-lab-rasterio", "quiz-lab-statistik-spasial")
NEW1_ID = "quiz-lab-modeler"
NEW2_ID = "quiz-lab-dissolve"

MODELER_LAB_ID = "qgis-processing-modeler"
MODELER_LAB_TITLE = "Membangun Model Alur Analisis dengan Processing Modeler QGIS"
DISSOLVE_LAB_ID = "geopandas-02-dissolve"
DISSOLVE_LAB_TITLE = "Agregasi Vektor dengan Dissolve pada GeoPandas"


def build_quiz_modeler():
    return {
        "id": NEW1_ID,
        "title": "Kuis Lab: Membangun Model Alur Analisis dengan Processing Modeler",
        "description": "Kuis lima soal untuk lab Membangun Model Alur Analisis dengan Processing Modeler QGIS yang menguji antarmuka Model Designer pada menu Processing beserta panel Inputs dan Toolbox, peran input Vector Layer dan Raster Layer sebagai parameter model, perangkaian algoritma Buffer, Clip, dan Dissolve antar node pada kanvas, perbedaan pengisian nilai statis dan input model, serta penyimpanan berkas .model3 dan eksekusi model dari Processing Toolbox.",
        "lessonId": MODELER_LAB_ID,
        "subjectCode": None,
        "questions": [
            {
                "id": "q1",
                "concept": "Antarmuka Model Designer",
                "question": "Langkah kedua lab meminta membuka menu Processing > Model Designer untuk mulai menyusun alur analisis. Penjelasan ilmiah lab dan langkah tersebut menggambarkan antarmuka Model Designer sebagai:",
                "choices": [
                    "Dialog algoritma tunggal tanpa kanvas sehingga urutan antar algoritma tidak dapat dilihat",
                    "Panel Inputs yang memuat algoritma dan panel Toolbox yang memuat jenis input, sedangkan kanvas hanya menampilkan log eksekusi",
                    "Kanvas kosong di tengah sebagai tempat model disusun, panel Inputs yang memuat jenis input model antara lain Vector Layer dan Raster Layer, serta panel Toolbox yang memuat seluruh algoritma Processing yang dapat diseret ke kanvas",
                    "Jendela peta seperti jendela utama QGIS sehingga layer langsung tergambar pada kanvas model"
                ],
                "answer": "C",
                "explain": "Langkah kedua lab menjelaskan bahwa kanvas kosong di tengah adalah tempat model disusun, panel Inputs memuat jenis input model antara lain Vector Layer dan Raster Layer, dan panel Toolbox memuat seluruh algoritma Processing yang dapat diseret ke kanvas; penjelasan ilmiah lab menambahkan bahwa Model Designer menyusun analisis sebagai graf alur kerja yang dapat dijalankan ulang, sebagaimana dirujuk pada QGIS User Guide bab Processing untuk Model Designer.",
                "prereq": {
                    "lessonId": MODELER_LAB_ID,
                    "title": MODELER_LAB_TITLE
                }
            },
            {
                "id": "q2",
                "concept": "Input model sebagai parameter",
                "question": "Langkah ketiga lab menyeret dua input Vector Layer dari panel Inputs ke kanvas, memberi nama jalan dan batas_kajian beserta tipe geometrinya, kemudian menambahkan satu input Raster Layer bernama raster_kajian. Peran input model yang dibuat seperti ini adalah:",
                "choices": [
                    "Input yang dibuat menjadi parameter model yang diminta pada dialog ketika model dijalankan sehingga layer dapat diganti tanpa mengedit model",
                    "Input model hanya berupa label dekoratif pada kanvas yang tidak dipakai algoritma mana pun",
                    "Input model menyimpan salinan data ke dalam berkas .model3 sehingga model membawa data wilayah kajian sendiri",
                    "Input model langsung mengeksekusi algoritma pertama begitu node input diseret ke kanvas"
                ],
                "answer": "A",
                "explain": "Langkah ketiga lab menyatakan input yang dibuat menjadi parameter model yang diminta pada dialog ketika model dijalankan sehingga layer dapat diganti tanpa mengedit model; penjelasan ilmiah lab menegaskan input model berfungsi ganda, yaitu nama yang dipakai algoritma saat penyusunan dan parameter yang diisi pengguna saat eksekusi. Daftar kekeliruan umum lab mencatat bahaya mengisi parameter algoritma dengan layer proyek tertentu alih-alih menghubungkannya ke input model karena model menjadi terkunci pada satu data.",
                "prereq": {
                    "lessonId": MODELER_LAB_ID,
                    "title": MODELER_LAB_TITLE
                }
            },
            {
                "id": "q3",
                "concept": "Perangkaian algoritma",
                "question": "Langkah empat sampai enam lab merangkai algoritma Buffer dari kelompok Vector geometry dengan jarak 500 meter pada data latihan, lalu Clip dari kelompok Vector overlay, lalu Dissolve dengan Field to dissolve on berisi kolom kelas jalan. Cara kerja perangkaian pada kanvas yang tepat menurut lab adalah:",
                "choices": [
                    "Ketiga algoritma berjalan paralel tanpa ketergantungan sehingga urutan penyusunan node tidak berpengaruh pada hasil",
                    "Dropdown parameter hanya memuat layer proyek sehingga keluaran node buffer tidak dapat dipakai sebagai Input layer bagi Clip",
                    "Keluaran node buffer dijadikan Input layer pada dialog Clip, keluaran Clip dijadikan input Dissolve, dan panah antar node menyatakan ketergantungan sehingga QGIS mengeksekusi algoritma dalam urutan yang benar dan meneruskan keluaran antara secara otomatis kepada algoritma berikutnya",
                    "Dissolve dieksekusi lebih dulu karena algoritma terakhir pada kanvas selalu dijalankan pertama"
                ],
                "answer": "C",
                "explain": "Langkah lima lab menunjukkan dropdown parameter memuat keluaran node sebelumnya sehingga Input layer Clip diisi keluaran buffer dan Overlay layer diisi input batas_kajian; penjelasan ilmiah lab menegaskan panah pada kanvas menyatakan ketergantungan sehingga QGIS mengeksekusi algoritma dalam urutan yang benar dan meneruskan keluaran antara kepada algoritma berikutnya. Jarak 500 meter adalah nilai latihan pada skenario koridor jalan lab, dan input vektor pada CRS proyeksi meter dipersyaratkan agar jarak tersebut bermakna meter.",
                "prereq": {
                    "lessonId": MODELER_LAB_ID,
                    "title": MODELER_LAB_TITLE
                }
            },
            {
                "id": "q4",
                "concept": "Nilai statis dan input model",
                "question": "Langkah ketujuh lab membuka ulang dialog node Buffer dan mengubah cara pengisian kolom jarak. Praktik parameterisasi yang benar menurut lab adalah:",
                "choices": [
                    "Jarak buffer wajib diisi angka tetap karena algoritma Buffer tidak dapat menerima input model",
                    "Menghubungkan parameter ke input model mengunci model pada satu data sehingga model tidak dapat dipakai ulang untuk wilayah lain",
                    "Nilai statis otomatis berubah menjadi input model setelah model disimpan sebagai berkas .model3",
                    "Pada kolom jarak, cara pengisian nilai dialihkan dari nilai statis ke input model sehingga jarak koridor dapat diubah pengguna saat model dijalankan, sedangkan parameter lain yang nilainya tetap cukup dibiarkan statis"
                ],
                "answer": "D",
                "explain": "Langkah ketujuh lab menyatakan kolom jarak dialihkan dari nilai statis ke input model agar jarak koridor dapat diubah saat model dijalankan, dan parameter lain yang sering berubah dapat diperlakukan sama sedangkan nilai yang tetap cukup statis; penjelasan ilmiah lab menambahkan parameter algoritma dapat diisi nilai statis yang terkunci atau dihubungkan ke input model agar fleksibel sehingga satu model dapat dipakai ulang untuk data wilayah atau periode berbeda.",
                "prereq": {
                    "lessonId": MODELER_LAB_ID,
                    "title": MODELER_LAB_TITLE
                }
            },
            {
                "id": "q5",
                "concept": "Penyimpanan dan eksekusi model",
                "question": "Langkah kedelapan lab menyimpan model melalui tombol Save pada editor model dengan nama model_koridor_jalan, kemudian menjalankannya. Pernyataan yang tepat mengenai penyimpanan dan eksekusi tersebut adalah:",
                "choices": [
                    "Model tersimpan sebagai proyek .qgz sehingga seluruh layer proyek ikut tersimpan di dalamnya",
                    "Model tersimpan sebagai berkas .model3 pada folder model bawaan, setiap berkas .model3 di folder itu otomatis muncul pada Processing Toolbox, dan model dijalankan dengan klik dua kali pada toolbox lalu mengisi dialog parameter sebelum layer hasil diperiksa pada kanvas dan log eksekusi dibaca",
                    "Model dijalankan melalui menu Layer > Add Layer karena model berlaku sebagai layer, bukan sebagai algoritma",
                    "Berkas .model3 hanya dapat dijalankan pada komputer tempat model disusun sehingga model tidak dapat dibagikan kepada rekan kerja"
                ],
                "answer": "B",
                "explain": "Langkah kedelapan lab mencatat model tersimpan sebagai berkas .model3 pada folder model bawaan dan setiap berkas .model3 di folder itu otomatis muncul pada Processing Toolbox, dijalankan dengan klik dua kali lalu dialog parameter diisi, dan log eksekusi dibaca untuk melihat urutan algoritma yang berjalan; penjelasan ilmiah lab menambahkan model sendiri berlaku sebagai algoritma sehingga berkasnya cukup disalin kepada rekan kerja, dan daftar kekeliruan umum mencatat model yang disimpan di luar folder model tidak muncul di toolbox.",
                "prereq": {
                    "lessonId": MODELER_LAB_ID,
                    "title": MODELER_LAB_TITLE
                }
            }
        ]
    }


def build_quiz_dissolve():
    return {
        "id": NEW2_ID,
        "title": "Kuis Lab: Agregasi Vektor dengan Dissolve pada GeoPandas",
        "description": "Kuis lima soal untuk lab Agregasi Vektor dengan Dissolve pada GeoPandas yang menguji dissolve() tanpa argumen by beserta perilaku bawaan aggfunc first, dissolve(by='kecamatan') dengan geometri union per kelompok dan kolom pengelompok menjadi indeks, bentuk aggfunc berupa nama fungsi, daftar, dan kamus yang diteruskan ke groupby.aggregate, sahnya perhitungan luas setelah reproyeksi ke CRS meter, serta verifikasi silang dengan groupby().agg() dan ekspor to_file serta to_json.",
        "lessonId": DISSOLVE_LAB_ID,
        "subjectCode": None,
        "questions": [
            {
                "id": "q1",
                "concept": "Dissolve tanpa by",
                "question": "Langkah kelima lab menjalankan gabung = gdf_m[['kecamatan', 'luas_km2', 'geometry']].dissolve() tanpa argumen by pada data desa. Perilaku dissolve dalam kasus ini menurut dokumentasi GeoPandas dan lab adalah:",
                "choices": [
                    "Seluruh fitur masuk satu kelompok sehingga keluaran hanya satu baris dengan geometri union seluruh desa, dan tanpa aggfunc kolom atribut diisi nilai fitur pertama karena bawaannya first",
                    "Keluaran berisi satu baris untuk tiap desa karena dissolve tanpa by setara dengan membaca ulang berkas sumber",
                    "Tanpa argumen by, dissolve otomatis menjumlahkan seluruh kolom numerik seolah aggfunc diisi sum",
                    "Dissolve tanpa by menghapus seluruh kolom atribut sehingga hanya geometri yang tersisa"
                ],
                "answer": "A",
                "explain": "Penjelasan ilmiah lab menegaskan tanpa argumen by seluruh baris masuk satu kelompok sehingga keluaran hanya satu baris dengan geometri union, dan bila tidak diberikan bawaan aggfunc adalah first yang hanya mengambil nilai fitur pertama kelompok, perilaku yang sering disalahpahami sebagai penjumlahan; langkah kelima lab meminta memeriksa gabung.shape dan gabung.plot() serta memperhatikan perilaku bawaan first tersebut, sebagaimana ditulis pada user guide GeoPandas tentang Aggregation with dissolve.",
                "prereq": {
                    "lessonId": DISSOLVE_LAB_ID,
                    "title": DISSOLVE_LAB_TITLE
                }
            },
            {
                "id": "q2",
                "concept": "Dissolve per kelompok",
                "question": "Langkah keenam lab menjalankan rekap = gdf_m.dissolve(by='kecamatan', aggfunc='sum') untuk menyusun rekap per kecamatan. Pernyataan yang paling tepat mengenai hasilnya adalah:",
                "choices": [
                    "Jumlah baris keluaran selalu sama dengan jumlah fitur desa karena geometri antar desa tidak benar-benar digabung",
                    "Jumlah baris keluaran sama dengan jumlah nilai unik kolom kecamatan dengan satu geometri gabungan per kecamatan, dan kolom kecamatan tersimpan sebagai indeks yang dapat dikembalikan menjadi kolom biasa melalui reset_index()",
                    "Kolom kecamatan hilang dari keluaran karena dissolve tidak menyimpan kolom pengelompok dalam bentuk apa pun",
                    "aggfunc='sum' hanya berlaku pada geometri sehingga kolom numerik pada keluaran dibiarkan kosong"
                ],
                "answer": "B",
                "explain": "Langkah keenam lab menjelaskan hasil dissolve(by='kecamatan', aggfunc='sum') berisi satu geometri per kecamatan berupa gabungan seluruh desa di dalamnya dengan kolom numerik dijumlahkan, dan kolom kecamatan menjadi indeks sehingga reset_index() dipakai bila ingin kembali menjadi kolom biasa; penjelasan ilmiah lab menegaskan jumlah baris keluaran sama dengan jumlah nilai unik kolom pengelompok. Daftar kekeliruan umum lab mencatat lupa reset_index() menyulitkan penggabungan tabel melalui merge.",
                "prereq": {
                    "lessonId": DISSOLVE_LAB_ID,
                    "title": DISSOLVE_LAB_TITLE
                }
            },
            {
                "id": "q3",
                "concept": "Bentuk aggfunc",
                "question": "Langkah ketujuh lab mencoba aggfunc={'luas_km2': ['sum', 'mean'], 'jumlah_penduduk': 'sum'} untuk memperoleh beberapa statistik sekaligus. Cara kerja argumen aggfunc pada dissolve yang benar adalah:",
                "choices": [
                    "aggfunc hanya menerima satu nama fungsi sehingga bentuk kamus pasti menghasilkan galat pada setiap versi",
                    "aggfunc dihitung GeoPandas terhadap geometri, bukan terhadap kolom atribut, sehingga bentuk kamus menyangkut operasi union",
                    "aggfunc diteruskan ke groupby.aggregate sehingga dapat berupa satu nama fungsi seperti sum, daftar fungsi seperti ['sum', 'mean'], atau kamus kolom dan fungsi, dengan catatan nama kolom ada pada GeoDataFrame dan fungsi yang dipakai didukung groupby.aggregate pada versi pandas terpasang",
                    "Bentuk kamus aggfunc menggantikan kolom pengelompok sehingga argumen by tidak lagi diperlukan"
                ],
                "answer": "C",
                "explain": "Penjelasan ilmiah lab menyatakan argumen aggfunc diteruskan ke groupby.aggregate sehingga dapat berupa satu nama fungsi, daftar fungsi, atau kamus kolom dan fungsi; langkah ketujuh lab meminta memastikan angka dissolve konsisten dengan tabel groupby karena dissolve meneruskan aggfunc ke groupby.aggregate, dan bagian troubleshooting lab mencatat galat aggfunc berupa kamus diperiksa dengan memastikan nama kolom ada pada GeoDataFrame serta fungsi didukung pada versi pandas terpasang.",
                "prereq": {
                    "lessonId": DISSOLVE_LAB_ID,
                    "title": DISSOLVE_LAB_TITLE
                }
            },
            {
                "id": "q4",
                "concept": "Luas dan CRS meter",
                "question": "Lab membuat kolom luas dengan gdf_m['luas_km2'] = gdf_m.area / 1e6 hanya setelah gdf_m = gdf.to_crs(gdf.estimate_utm_crs()). Mengapa perhitungan luas baru sah setelah reproyeksi ke CRS meter?",
                "choices": [
                    "Karena area() hanya dapat dijalankan pada GeoDataFrame yang telah disimpan ke berkas terlebih dahulu",
                    "Karena CRS geografis seperti EPSG:4326 berunit derajat sehingga area() menghasilkan derajat kuadrat yang tidak bermakna luas permukaan, dan luas dalam km2 hanya sah setelah data direproyeksi ke CRS proyeksi meter seperti zona UTM",
                    "Karena reproyeksi menambah jumlah fitur sehingga luas terhitung lebih teliti",
                    "Karena dissolve menuntut CRS meter sedangkan perhitungan luas boleh dilakukan pada CRS apa pun"
                ],
                "answer": "B",
                "explain": "Langkah keempat lab menyatakan CRS geografis seperti EPSG:4326 berunit derajat sehingga luas tidak bermakna km2 dan meminta reproyeksi ke CRS meter melalui estimate_utm_crs() sebelum kolom luas dibuat; penjelasan ilmiah lab menegaskan area() pada EPSG:4326 menghasilkan derajat kuadrat dan luas dalam km2 hanya sah setelah data direproyeksi ke CRS proyeksi meter seperti zona UTM sebelum dissolve. Daftar kekeliruan umum lab mencatat menghitung area saat data masih EPSG:4326 sebagai kekeliruan utama.",
                "prereq": {
                    "lessonId": DISSOLVE_LAB_ID,
                    "title": DISSOLVE_LAB_TITLE
                }
            },
            {
                "id": "q5",
                "concept": "Verifikasi dan ekspor",
                "question": "Langkah ketujuh dan kesembilan lab memverifikasi hasil dengan stat = gdf_m.drop(columns='geometry').groupby('kecamatan')['luas_km2'].agg(['count', 'sum', 'mean']) lalu mengekspor rekap. Alur penutup yang tepat menurut lab adalah:",
                "choices": [
                    "Tabel groupby digunakan menggantikan dissolve karena groupby mampu menyatukan geometri antar desa",
                    "GeoJSON diekspor langsung dari CRS meter karena spesifikasi GeoJSON menerima CRS proyeksi apa pun",
                    "Ekspor cukup dilakukan sekali melalui to_json karena berkas GeoPackage tidak dapat dibaca ulang oleh gpd.read_file",
                    "Tabel groupby dipakai memastikan angka dissolve konsisten, hasil disimpan dengan to_file (driver GPKG untuk berkas .gpkg) atau melalui to_json dengan konversi balik ke CRS 4326 terlebih dahulu untuk GeoJSON, lalu berkas dibaca ulang dengan gpd.read_file dan dibandingkan shape serta jumlah luasnya"
                ],
                "answer": "D",
                "explain": "Langkah ketujuh lab meminta memastikan angka dissolve dan tabel groupby konsisten karena dissolve meneruskan aggfunc ke groupby.aggregate; langkah kesembilan menyatakan GeoPackage disimpan dengan to_file(driver='GPKG'), GeoJSON ditulis setelah konversi balik ke CRS 4326 karena spesifikasi GeoJSON memakai CRS geografis atau diambil sebagai string melalui to_json(), dan berkas dimuat ulang dengan gpd.read_file untuk membandingkan shape serta jumlah luas dengan notebook asli.",
                "prereq": {
                    "lessonId": DISSOLVE_LAB_ID,
                    "title": DISSOLVE_LAB_TITLE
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
        assert q["choices"][idx].strip(), f"{label}/{q['id']}: pilihan jawaban kosong"
        assert q["concept"].strip() and q["question"].strip() and q["explain"].strip(), f"{label}/{q['id']}: ada string kosong"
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
    assert len(old_ids) == 32, f"jumlah awal harus 32, ditemukan {len(old_ids)}"
    assert len(set(old_ids)) == 32, "id awal tidak unik"

    # Deteksi serialisasi lewat byte round-trip.
    round_trip = detect_serialization(old_bytes, old_data)
    assert round_trip == old_bytes, "byte round-trip data lama gagal"
    print("OK  serialisasi terdeteksi: json.dumps(data, ensure_ascii=False, indent=1) + '\\n'")

    # Validasi model quiz-lab.
    models = {a["id"]: a for a in entries if a["id"] in MODEL_IDS}
    assert len(models) == 2, "kedua model quiz-lab harus ada"
    model = models["quiz-lab-rasterio"]
    for mid in MODEL_IDS:
        m = models[mid]
        assert m["subjectCode"] is None, f"model {mid}: subjectCode bukan null"
        assert m["lessonId"], f"model {mid}: lessonId kosong"
        assert len(m["questions"]) == 5, f"model {mid}: jumlah soal model bukan 5"
        assert m["questions"][0]["prereq"]["lessonId"] == m["lessonId"], f"model {mid}: prereq.lessonId tidak menunjuk lab"
    print("OK  konvensi model: lessonId = id lab, subjectCode = null, prereq = {lessonId, title} lab")

    new1 = build_quiz_modeler()
    new2 = build_quiz_dissolve()

    # Sumber kebenaran lab (labs.json) untuk pencocokan judul dan id.
    with open(LABS_PATH, "rb") as f:
        labs = json.loads(f.read().decode("utf-8"))
    lab_map = {l["id"]: l["title"] for l in labs["labs"]}
    assert MODELER_LAB_ID in lab_map, f"lab {MODELER_LAB_ID} tidak ada di labs.json"
    assert DISSOLVE_LAB_ID in lab_map, f"lab {DISSOLVE_LAB_ID} tidak ada di labs.json"
    assert lab_map[MODELER_LAB_ID] == MODELER_LAB_TITLE, "judul lab modeler tidak cocok dengan labs.json"
    assert lab_map[DISSOLVE_LAB_ID] == DISSOLVE_LAB_TITLE, "judul lab dissolve tidak cocok dengan labs.json"
    print(f"OK  lab terverifikasi: {MODELER_LAB_ID} = '{lab_map[MODELER_LAB_ID]}'")
    print(f"OK  lab terverifikasi: {DISSOLVE_LAB_ID} = '{lab_map[DISSOLVE_LAB_ID]}'")

    validate_entry(new1, model, set(old_ids), NEW1_ID, MODELER_LAB_ID, lab_map[MODELER_LAB_ID])
    validate_entry(new2, model, set(old_ids) | {NEW1_ID}, NEW2_ID, DISSOLVE_LAB_ID, lab_map[DISSOLVE_LAB_ID])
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
    assert json.dumps({"assessments": entries}, ensure_ascii=False, indent=1) + "\n" == old_bytes.decode("utf-8"), "reserialisasi 32 entri lama tidak identik dengan berkas lama"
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
    assert len(final_data["assessments"]) == 34, f"total akhir harus 34, ditemukan {len(final_data['assessments'])}"
    final_ids = [a["id"] for a in final_data["assessments"]]
    assert len(set(final_ids)) == 34, "id akhir tidak unik"
    assert final_ids[:32] == old_ids, "urutan 32 entri lama berubah"
    assert final_data["assessments"][:32] == old_data["assessments"], "isi 32 entri lama berubah setelah reload"
    assert final_data["assessments"][32]["id"] == NEW1_ID and final_data["assessments"][33]["id"] == NEW2_ID
    print("OK  reload: total 34 entri, id unik, 32 entri lama identik mendalam")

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
    print("C-52 SELESAI")


if __name__ == "__main__":
    main()
