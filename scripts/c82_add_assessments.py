# -*- coding: utf-8 -*-
"""C-82: tambah 2 assessment pendamping lab C-77 (quiz-lab-relief untuk
qgis-relief-visualisasi; quiz-lab-overlay untuk geopandas-04-overlay) ke assessments.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
5 soal x 4 opsi + answer + explain + concept + prereq per soal."""
import json

PATH = "content/curated/assessments.json"

QUIZ_RELIEF = {
    "id": "quiz-lab-relief",
    "title": "Kuis Lab: Visualisasi Relief Hillshade dan Palet Hypsometrik",
    "description": "Kuis lima soal untuk lab Visualisasi Relief: Hillshade dan Palet Hypsometrik yang menguji parameter algoritma Hillshade beserta nilai bawaannya, makna azimuth sebagai sudut horizontal matahari, rentang nilai keluaran hillshade, langkah menerapkan palet hypsometrik lewat Singleband pseudocolor, serta teknik menumpuk hillshade transparan di atas DEM berwarna dan makna Z factor.",
    "lessonId": "qgis-relief-visualisasi",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Parameter bawaan algoritma Hillshade",
            "question": "Saat menjalankan algoritma Hillshade pada kelompok Raster terrain analysis dengan pengaturan bawaan dokumentasi, kombinasi parameter yang benar adalah:",
            "choices": [
                "Z factor 2.0, Azimuth 0.0, dan Vertical angle 90.0 sesuai rekomendasi umum poster",
                "Z factor 1.0, Azimuth 300.0, dan Vertical angle 40.0 sesuai nilai bawaan pada dokumentasi QGIS",
                "Z factor 1.0, Azimuth 90.0, dan Vertical angle 0.0 sehingga matahari tepat di timur horizon",
                "Z factor 0.0, Azimuth 300.0, dan Vertical angle 45.0 agar bayangan tidak muncul"
            ],
            "answer": "B",
            "explain": "Dokumentasi algoritma Hillshade QGIS menyebut nilai bawaan Z factor 1.0 tanpa eksagerasi vertikal, Azimuth 300.0 sebagai sudut horizontal matahari searah jarum jam, dan Vertical angle 40.0 sebagai ketinggian matahari semu; langkah kedua lab meminta menjalankan hillshade dengan pengaturan bawaan ini sebelum menguji variasi.",
            "prereq": {
                "lessonId": "qgis-relief-visualisasi",
                "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik"
            }
        },
        {
            "id": "q2",
            "concept": "Makna azimuth pada hillshade",
            "question": "Anda mengganti Azimuth dari 300 menjadi 90 lalu 270 dan hasil bayangan berubah. Penjelasan yang benar sesuai dokumentasi dan langkah lab adalah:",
            "choices": [
                "Azimuth adalah sudut horizontal arah cahaya searah jarum jam dengan 0 di utara, sehingga mengubahnya berarti memindahkan arah matahari semu",
                "Azimuth adalah sudut vertikal matahari di atas horizon sehingga perubahan hanya mengubah panjang bayangan tanpa mengubah arah",
                "Azimuth adalah faktor eksagerasi vertikal sehingga nilai 90 membuat relief tampak sembilan kali lebih curam",
                "Azimuth adalah resolusi keluaran dalam derajat sehingga perubahan nilai hanya menghaluskan raster"
            ],
            "answer": "A",
            "explain": "Dokumentasi menyatakan azimuth adalah sudut horizontal matahari searah jarum jam dengan rentang 0 sampai 360 dan 0 menghadap utara; langkah ketiga lab menguji Azimuth 90 dan 270 untuk mengamati perpindahan arah cahaya terhadap punggungan yang terang dan gelap.",
            "prereq": {
                "lessonId": "qgis-relief-visualisasi",
                "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik"
            }
        },
        {
            "id": "q3",
            "concept": "Rentang nilai keluaran hillshade",
            "question": "Rentang nilai sel pada layer hillshade beserta maknanya sesuai dokumentasi adalah:",
            "choices": [
                "0 sampai 100 dengan 0 berarti terang penuh dan 100 berarti bayangan penuh",
                "0 sampai 360 dengan nilai menyatakan arah hadap lereng seperti pada aspect",
                "0 sampai 255 dengan 0 berarti bayangan penuh dan 255 berarti terkena sinar penuh",
                "Tidak terbatas karena nilai hillshade mengikuti rentang elevasi DEM masukan"
            ],
            "answer": "C",
            "explain": "Dokumentasi menyatakan layer hillshade memuat nilai dari 0 untuk bayangan penuh sampai 255 untuk sinar penuh sehingga hillshade diperlakukan seperti raster rasio terang grayscale; ini dibedakan dari aspect yang menyatakan arah hadap lereng 0 sampai 360.",
            "prereq": {
                "lessonId": "qgis-relief-visualisasi",
                "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik"
            }
        },
        {
            "id": "q4",
            "concept": "Palet hypsometrik lewat Singleband pseudocolor",
            "question": "Langkah yang tepat untuk memberi warna ketinggian bertingkat dengan palet hypsometrik pada DEM di QGIS sesuai lab adalah:",
            "choices": [
                "Menjalankan algoritma Hillshade dua kali lalu menjumlahkan kedua hasilnya",
                "Membuka Properties layer, memilih render type Singleband pseudocolor, lalu memilih color ramp dan mengatur klasifikasi pada color ramp shader",
                "Mengubah CRS DEM ke EPSG:3857 lalu warna ketinggian muncul otomatis tanpa pengaturan simbologi",
                "Memakai render type Paletted untuk DEM kontinu karena hanya itu yang mendukung color ramp"
            ],
            "answer": "B",
            "explain": "Langkah kelima lab mengikuti dokumentasi Raster Properties: render type Singleband pseudocolor dengan Min Max sesuai rentang elevasi tercatat, pemilihan color ramp bertingkat rendah ke tinggi, dan pengaturan klasifikasi pada color ramp shader classification untuk membuang batas kelas yang tidak bermakna.",
            "prereq": {
                "lessonId": "qgis-relief-visualisasi",
                "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik"
            }
        },
        {
            "id": "q5",
            "concept": "Kombinasi hillshade dan DEM berwarna serta makna Z factor",
            "question": "Pernyataan yang benar tentang kombinasi layer pada lab dan makna Z factor adalah:",
            "choices": [
                "Hillshade diletakkan di atas DEM berwarna dengan opacity penuh agar warna ketinggian tidak terlihat, dan Z factor adalah jarak antargaris kontur",
                "Hillshade diletakkan di bawah DEM berwarna sehingga tak terlihat, dan Z factor adalah skala resolusi keluaran",
                "Hillshade transparan ditumpuk di atas DEM berwarna sebagaimana saran dokumentasi, dan Z factor adalah eksagerasi vertikal yang berguna saat satuan Z tidak sejajar satuan X dan Y",
                "Kedua layer harus digabung lewat merge karena hillshade dan DEM tidak boleh ditumpuk sebagai dua layer terpisah"
            ],
            "answer": "C",
            "explain": "Dokumentasi secara khusus menyarankan memberi nilai transparansi pada hillshade lalu menumpuknya dengan layer elevasi, dan mendefinisikan Z factor sebagai eksagerasi vertikal yang berguna ketika satuan Z berbeda dari satuan X dan Y; langkah keenam lab memakai teknik ini dan langkah keempat menguji efek Z factor 2.",
            "prereq": {
                "lessonId": "qgis-relief-visualisasi",
                "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik"
            }
        }
    ]
}

QUIZ_OVERLAY = {
    "id": "quiz-lab-overlay",
    "title": "Kuis Lab: Geoprosesing Lanjutan Union dan Intersection pada GeoPandas",
    "description": "Kuis lima soal untuk lab Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas yang menguji semantik overlay intersection dan union beserta makna atribut kosong, perbedaan mendasar overlay terhadap sjoin soal geometri hasil, peran parameter keep_geom_type, dan syarat CRS meter sebelum perhitungan luas hektare.",
    "lessonId": "geopandas-04-overlay",
    "subjectCode": None,
    "questions": [
        {
            "id": "q1",
            "concept": "Semantik overlay intersection",
            "question": "Anda menjalankan potong = gpd.overlay(gdf_zona, gdf_rawan, how='intersection'). Hasil yang benar sesuai lab adalah:",
            "choices": [
                "Seluruh geometri kedua layer dipertahankan utuh tanpa pemotongan dan hanya atribut yang bergabung",
                "Hanya area yang tercakup oleh kedua layer sekaligus yang tersisa, membawa atribut kedua layer pada tiap fitur potongan",
                "Area yang hanya tercakup satu layer muncul dengan atribut layer lain kosong",
                "Hasil selalu berupa MultiPoint karena overlay memecah poligon menjadi titik"
            ],
            "answer": "B",
            "explain": "Langkah keempat lab menegaskan overlay how='intersection' menghasilkan potongan bersama kedua layer dengan atribut kedua layer melekat pada tiap fitur potongan, berbeda dari sjoin yang tidak memotong geometri; deskripsi lab memakai operasi ini untuk memprioritaskan area yang tercakup kedua layer sekaligus.",
            "prereq": {
                "lessonId": "geopandas-04-overlay",
                "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas"
            }
        },
        {
            "id": "q2",
            "concept": "Semantik overlay union dan atribut kosong",
            "question": "Pada hasil gabung = gpd.overlay(gdf_zona, gdf_rawan, how='union') banyak baris memiliki atribut layer kedua berisi NaN. Penafsiran yang benar sesuai lab adalah:",
            "choices": [
                "Terjadi galat pemrosesan sehingga hasil harus dibuang dan dihitung ulang dengan sjoin",
                "Baris tersebut adalah area yang hanya tercakup layer pertama, sehingga kosongnya atribut lawan menjadi informasi keanggotaan cakupan",
                "GeoPandas menghapus geometri baris tersebut dan menyisakan tabel kosong yang harus difilter",
                "Atribut NaN menandakan geometri tidak valid dan wajib diganti dengan buffer nol sebelum dipakai"
            ],
            "answer": "B",
            "explain": "Langkah kelima lab menyatakan pada overlay union area yang hanya tercakup satu layer muncul dengan nilai atribut layer lain kosong sehingga kosong tidaknya kolom justru menjadi informasi tentang keanggotaan cakupan, bukan galat yang harus diperbaiki.",
            "prereq": {
                "lessonId": "geopandas-04-overlay",
                "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas"
            }
        },
        {
            "id": "q3",
            "concept": "Perbedaan overlay dan sjoin",
            "question": "Rekan tim mengusulkan mengganti overlay intersection dengan gdf_zona.sjoin(gdf_rawan, predicate='intersects') karena katanya sama saja. Penilaian yang benar sesuai perbandingan lab adalah:",
            "choices": [
                "Benar, keduanya menghasilkan geometri baru hasil operasi himpunan sehingga bisa dipertukarkan",
                "Keliru, sjoin hanya menempelkan atribut berdasarkan predikat spasial tanpa memotong geometri, sedangkan overlay menghitung geometri baru hasil operasi himpunan",
                "Keliru, karena sjoin membutuhkan CRS geografis sedangkan overlay membutuhkan CRS meter",
                "Benar untuk how='union' tetapi salah untuk how='intersection' karena union tidak didukung sjoin"
            ],
            "answer": "B",
            "explain": "Langkah ketujuh lab membandingkan keduanya dan menyimpulkan sjoin menempelkan atribut tanpa mengubah geometri sedangkan overlay benar benar menghitung geometri baru hasil operasi himpunan; penjelasan ilmiah lab menegaskan perbedaan fungsi ini sebagai inti pemilihan metode.",
            "prereq": {
                "lessonId": "geopandas-04-overlay",
                "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas"
            }
        },
        {
            "id": "q4",
            "concept": "Peran keep_geom_type",
            "question": "Mengapa langkah lab mengulang overlay dengan keep_geom_type=True dan apa maknanya:",
            "choices": [
                "Untuk mempercepat proses dengan membuang seluruh atribut layer kedua dari hasil",
                "Untuk mengonversi semua geometri hasil menjadi titik agar mudah dipetakan",
                "Untuk menyaring tipe geometri hasil sehingga fragmen garis atau titik sisa operasi dapat dibuang atau dipertahankan sesuai kebutuhan analisis",
                "Untuk memastikan hasil selalu dalam CRS meter tanpa perlu reproyeksi manual"
            ],
            "answer": "C",
            "explain": "Langkah keenam lab mengulang overlay dengan keep_geom_type=True dan membandingkan jumlah serta jenis fitur sebelum sesudah; dokumentasi menyebut parameter ini mengendalikan tipe geometri hasil karena operasi pada geometri tak beraturan dapat menghasilkan fragmen garis atau titik sisa presisi.",
            "prereq": {
                "lessonId": "geopandas-04-overlay",
                "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas"
            }
        },
        {
            "id": "q5",
            "concept": "CRS meter sebelum menghitung luas",
            "question": "Langkah rekapitulasi lab menghitung luas dengan potong.area / 10000 untuk hektare. Syarat yang benar sebelum perhitungan itu adalah:",
            "choices": [
                "Tidak ada syarat khusus karena .area otomatis memilih satuan yang benar untuk semua CRS",
                "Layer harus terlebih dahulu direproyeksikan ke CRS proyeksi meter dengan to_crs() karena luas hanya bermakna pada CRS proyeksi",
                "Layer harus diproyeksikan ulang ke EPSG:4326 agar luas dihitung dalam derajat kuadrat yang mudah dikonversi",
                "Luas harus dihitung sebelum overlay karena overlay menghapus informasi geometri"
            ],
            "answer": "B",
            "explain": "Langkah kedua dan kedelapan lab menuntut reproyeksi ke CRS proyeksi meter sebelum operasi dan perhitungan luas; penjelasan ilmiah lab menegaskan luas hanya bermakna pada CRS proyeksi sehingga reproyeksi ke meter adalah prasyarat perhitungan, bukan opsi kosmetik.",
            "prereq": {
                "lessonId": "geopandas-04-overlay",
                "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas"
            }
        }
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    ass = doc["assessments"]
    model = [a for a in ass if a["id"] == "quiz-lab-sjoin"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (QUIZ_RELIEF, QUIZ_OVERLAY):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik dan lessonId merujuk lab yang benar
    existing = {a["id"] for a in ass}
    for new in (QUIZ_RELIEF, QUIZ_OVERLAY):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"
    assert QUIZ_RELIEF["lessonId"] == "qgis-relief-visualisasi"
    assert QUIZ_OVERLAY["lessonId"] == "geopandas-04-overlay"

    # 3. setiap soal: 4 opsi, answer A..D, kunci soal identik model
    qkeys = list(model["questions"][0].keys())
    for new in (QUIZ_RELIEF, QUIZ_OVERLAY):
        assert len(new["questions"]) == 5, f"soal bukan 5: {new['id']}"
        for q in new["questions"]:
            assert list(q.keys()) == qkeys, f"kunci soal tidak sama: {new['id']}/{q['id']}"
            assert len(q["choices"]) == 4, f"opsi bukan 4: {new['id']}/{q['id']}"
            assert q["answer"] in ("A", "B", "C", "D"), f"answer tidak sah: {new['id']}/{q['id']}"
            assert q["prereq"]["lessonId"] == new["lessonId"], f"prereq tidak konsisten: {new['id']}/{q['id']}"

    # 4. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(QUIZ_RELIEF); walk(QUIZ_OVERLAY)

    # 5. snapshot byte lama (append-only)
    before_dump = json.dumps(ass, ensure_ascii=False)

    ass.append(QUIZ_RELIEF)
    ass.append(QUIZ_OVERLAY)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["assessments"]) == len(ass), "jumlah assessment tidak konsisten"
    ids = [a["id"] for a in after["assessments"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: assessments.json kini {len(after['assessments'])} entri")
    print(f"  + {QUIZ_RELIEF['id']} (lessonId {QUIZ_RELIEF['lessonId']}, 5 soal)")
    print(f"  + {QUIZ_OVERLAY['id']} (lessonId {QUIZ_OVERLAY['lessonId']}, 5 soal)")
    # 7. entri lama byte identik (append-only)
    assert json.dumps(after["assessments"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
