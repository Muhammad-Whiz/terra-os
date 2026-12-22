# -*- coding: utf-8 -*-
"""C-45: append 2 project entries (proj-das-crossboundary, proj-openaq-air) to
content/curated/projects.json with strict validation:
- schema/key order must match existing entries exactly
- unique ids
- zero em dash (U+2014) and zero en dash (U+2013) in every string value
- byte-identical serialization for the 16 pre-existing entries
- dataset/skill tokens must already exist in the file's conventions
"""
import json
import sys

PATH = "/home/z/my-project/content/curated/projects.json"

raw_before = open(PATH, "rb").read()
data = json.loads(raw_before.decode("utf-8"))
projects = data["projects"]
assert isinstance(projects, list) and len(projects) == 16, f"expected 16, got {len(projects)}"

MODEL_KEYS = list(projects[0].keys())
assert MODEL_KEYS == [
    "id", "title", "category", "difficulty", "hours", "problem", "context",
    "question", "objectives", "skills", "prerequisites", "datasets", "software",
    "workflow", "methodology", "limitations", "deliverables", "rubric",
    "references",
], MODEL_KEYS

existing_ids = [p["id"] for p in projects]
assert len(existing_ids) == len(set(existing_ids)), "pre-existing ids not unique"

# tokens already used in the file (conventions to reuse, not invent)
DS_TOKENS = {d for p in projects for d in p["datasets"]}
SKILL_TOKENS = {s for p in projects for s in p["skills"]}
DIFFICULTIES = {p["difficulty"] for p in projects}
assert "big-demnas" in DS_TOKENS and "openaq" in DS_TOKENS and "gadm-id" in DS_TOKENS

new_das = {
    "id": "proj-das-crossboundary",
    "title": "Analisis DAS Lintas Batas Administrasi dari DEM Nasional",
    "category": "Hydrology",
    "difficulty": "lanjutan",
    "hours": 16,
    "problem": "Sungai dan DAS tidak mengikuti batas administrasi, sedangkan keputusan pengelolaan air diambil per kabupaten dan provinsi. Ketidaksesuaian antara unit hidrologis dan unit administratif inilah akar banyak persoalan tata kelola air. Proyek ini membuat ketidaksesuaian tersebut terlihat secara spasial: satu DAS hasil delineasi dari DEM nasional dianalisis sejauh mana terpotong oleh batas kabupaten/provinsi, lalu implikasinya bagi tata kelola dibahas secara kualitatif.",
    "context": "Pilih satu DAS menengah di Indonesia yang hasil delineasi menunjukkan melintasi lebih dari satu kabupaten atau provinsi, misalnya DAS pada hulu sungai besar. DEM utama adalah DEMNAS dari portal tanahair.indonesia.go.id; batas administrasi kabupaten/provinsi diperoleh dari GADM level 2 (gadm.org) atau sumber kredibel lain. Delineasi sungai utama dan batas DAS dilakukan di QGIS Processing (algoritma SAGA atau GRASS: fill sinks, flow direction, flow accumulation). Kaitan dengan UU No. 7 Tahun 2004 tentang Sumber Daya Air dibahas pada tingkat prinsip umum pengelolaan sumber daya air, tanpa penafsiran pasal per pasal.",
    "question": "Bagaimana DAS hasil delineasi dari DEM terpotong oleh batas administrasi kabupaten/provinsi, dan apa implikasi kualitatifnya bagi tata kelola sumber daya air lintas administrasi?",
    "objectives": [
        "Mengunduh dan pra-proses DEMNAS: mosaik tile, clip area kajian, dan reproyeksi ke UTM",
        "Mendelineasi batas DAS dan jaringan sungai utama dengan fill sinks, flow direction, dan flow accumulation pada Processing Toolbox QGIS (SAGA atau GRASS), lalu memvalidasi hasil terhadap sungai pada peta referensi",
        "Meng-overlay batas DAS dengan batas administrasi kabupaten/provinsi dan menghitung proporsi luas DAS per unit administrasi dari hasil delineasi sendiri",
        "Memetakan DAS, sungai utama, dan batas administrasi dalam satu komposisi yang menonjolkan pertemuan kedua sistem batas",
        "Menyusun pembahasan kualitatif tata kelola DAS lintas administrasi yang merujuk prinsip umum UU No. 7 Tahun 2004 tanpa mengarang pasal",
        "Menuliskan keterbatasan delineasi otomatis, data batas, dan cakupan analisis"
    ],
    "skills": [
        "gis-analysis",
        "remote-sensing",
        "cartography",
        "data-quality"
    ],
    "prerequisites": [
        "Lab qgis-07-dem",
        "Lab qgis-08-attributes",
        "Lab qgis-10-raster-intro"
    ],
    "datasets": [
        "big-demnas",
        "gadm-id"
    ],
    "software": [
        "QGIS (Processing: SAGA/GRASS)"
    ],
    "workflow": [
        "Unduh tile DEMNAS di portal tanahair.indonesia.go.id, lakukan mosaik, clip wilayah kajian, dan reproyeksi ke UTM meter",
        "Jalankan fill sinks, flow direction, dan flow accumulation; tetapkan outlet pada sungai utama dan hasilkan batas watershed di Processing Toolbox QGIS (SAGA atau GRASS)",
        "Periksa hasil delineasi: bandingkan jaringan sungai hasil ekstraksi dengan sungai pada peta topografi atau OSM dan catat ketidaksesuaian utama",
        "Unduh batas administrasi kabupaten/provinsi (GADM level 2 atau sumber setara), pastikan CRS selaras dengan layer DAS, lalu silangkan batas DAS dengan batas administrasi (Intersection) untuk memperoleh potongan DAS per unit administrasi",
        "Hitung luas tiap potongan DAS per unit administrasi dan proporsinya terhadap luas DAS total dari hasil delineasi sendiri; seluruh angka berasal dari komputasi proyek, tidak ada statistik DAS yang dikutip dari luar tanpa sumber",
        "Susun peta DAS lintas batas lengkap elemen kartografi, tabel proporsi luas per unit administrasi, dan pembahasan kualitatif tata kelola yang merujuk prinsip umum UU No. 7 Tahun 2004 beserta keterbatasan"
    ],
    "methodology": "Delineasi hidrologi otomatis standar (fill sinks, flow direction, flow accumulation, watershed) pada Processing Toolbox QGIS dengan algoritma SAGA atau GRASS, dilanjutkan overlay geometris batas DAS dengan batas administrasi dan perhitungan luas per potongan dari hasil delineasi proyek sendiri. Pembahasan tata kelola bersifat kualitatif dan konseptual: prinsip umum pengelolaan sumber daya air menurut UU No. 7 Tahun 2004 dijadikan pisau pembaca, bukan penafsiran hukum pasal per pasal. Proyek bukan dokumen perencanaan resmi dan tidak memodelkan kuantitas air.",
    "limitations": "Resolusi dan datum vertikal DEMNAS membatasi akurasi delineasi DAS kecil; delineasi otomatis perlu dicek terhadap peta topografi dan outlet yang dipilih mengubah hasil; batas administrasi GADM digeneralisasi sehingga dapat berbeda dari batas resmi BIG atau BPS; luas per unit administrasi hanya bermakna pada tingkat potongan DAS yang dianalisis dan tidak menggambarkan kuantitas air maupun banjir; analisis tidak menyentuh kelembagaan, anggaran, dan kebijakan daerah yang menentukan tata kelola sesungguhnya.",
    "deliverables": [
        "Peta DAS lintas batas administrasi dengan jaringan sungai utama, batas kabupaten/provinsi, dan legenda lengkap",
        "Tabel luas dan proporsi tiap potongan DAS per unit administrasi dari hasil delineasi sendiri",
        "Narasi pembahasan tata kelola DAS lintas administrasi merujuk prinsip umum UU No. 7 Tahun 2004",
        "Laporan metode, validasi delineasi, dan keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Pra-proses DEM dan delineasi DAS benar serta divalidasi terhadap peta referensi",
            "weight": 25
        },
        {
            "criterion": "Overlay DAS dengan batas administrasi dan perhitungan proporsi luas benar",
            "weight": 25
        },
        {
            "criterion": "Peta kartografis lengkap dan menonjolkan pertemuan DAS dengan batas administrasi",
            "weight": 20
        },
        {
            "criterion": "Pembahasan tata kelola kualitatif merujuk prinsip umum UU tanpa fabrikasi pasal",
            "weight": 20
        },
        {
            "criterion": "Keterbatasan jujur dan dokumentasi rapi",
            "weight": 10
        }
    ],
    "references": [
        "DEMNAS BIG (tanahair.indonesia.go.id)",
        "Batas administrasi GADM level 2 (gadm.org)",
        "Undang-Undang Nomor 7 Tahun 2004 tentang Sumber Daya Air",
        "Dokumentasi QGIS Processing SAGA/GRASS (docs.qgis.org)"
    ]
}

new_air = {
    "id": "proj-openaq-air",
    "title": "Indikator Kualitas Udara Terbuka dari Stasiun Publik OpenAQ",
    "category": "Environmental Geography",
    "difficulty": "menengah",
    "hours": 12,
    "problem": "Data kualitas udara terbuka memungkinkan siapa pun memeriksa pengukuran stasiun publik, tetapi diskusi publik sering menganggap data tersedia merata di semua tempat. Kenyataannya jumlah stasiun tidak merata dan tidak semua stasiun mengukur parameter yang sama. Proyek ini menyusun indikator ringkas dari arsip terbuka OpenAQ sekaligus melatih kejujuran membaca cakupan: lokasi stasiun apa saja yang ada, parameter apa yang benar-benar tersedia, dan bagian wilayah mana yang kosong data.",
    "context": "Pilih satu kota atau satu provinsi sebagai wilayah kajian. Sumber data adalah OpenAQ (openaq.org), platform data terbuka yang mengagregasi pengukuran stasiun pemantau publik dari berbagai sumber pemerintah. Kehadiran parameter (mis. PM2.5, PM10, O3, NO2, SO2, CO) bervariasi antarstasiun dan antarperiode; daftar parameter dicek per stasiun dan tidak diasumsikan sama. Batas administrasi wilayah untuk konteks peta diambil dari GADM (gadm.org). Seluruh angka indikator dihitung dari data yang diunduh sendiri, bukan dikutip dari ringkasan pihak lain.",
    "question": "Stasiun publik mana saja di wilayah X yang memiliki pengukuran terbuka pada periode yang dipilih, parameter apa yang tersedia di tiap stasiun, dan apa keterbatasan cakupannya bila dibaca sebagai indikator kualitas udara wilayah?",
    "objectives": [
        "Menginventarisasi stasiun pemantau publik wilayah pilihan di OpenAQ beserta koordinat, periode data, dan parameter yang tersedia di tiap stasiun",
        "Mengunduh pengukuran untuk setiap stasiun dan parameter yang benar-benar tersedia, lalu mendokumentasikan tanggal unduhan dan periode data",
        "Menyusun tabel indikator per stasiun, misalnya rentang nilai terendah dan tertinggi per parameter, yang seluruh angkanya berasal dari data terunduh",
        "Menilai kualitatif keterbatasan cakupan: jumlah dan sebaran stasiun, parameter yang tidak tersedia di sebagian stasiun, serta periode tanpa data",
        "Membuat peta sederhana lokasi stasiun terhadap batas administrasi dengan simbologi yang jujur terhadap parameter yang tersedia",
        "Mendokumentasikan atribusi sumber data serta menuliskan keterbatasan indikator"
    ],
    "skills": [
        "data-mgmt",
        "data-quality",
        "cartography"
    ],
    "prerequisites": [
        "Lab qgis-08-attributes"
    ],
    "datasets": [
        "openaq",
        "gadm-id"
    ],
    "software": [
        "QGIS",
        "Spreadsheet"
    ],
    "workflow": [
        "Telusuri stasiun publik wilayah pilihan di OpenAQ (openaq.org); catat nama, koordinat, periode data, dan daftar parameter per stasiun tanpa mengasumsikan keseragaman antarstasiun",
        "Unduh pengukuran untuk parameter yang tersedia di tiap stasiun; simpan tanggal unduhan dan sumber data tiap stasiun, lalu catat parameter yang tidak tersedia sebagai kosong, bukan nol",
        "Bersihkan dan rangkum data di spreadsheet: rentang nilai terendah dan tertinggi per stasiun per parameter beserta jumlah hari teramati",
        "Buat peta lokasi stasiun di QGIS di atas batas administrasi GADM; simbologi (mis. warna per parameter atau ukuran per rentang nilai) hanya menerapkan parameter yang benar-benar teramati",
        "Nilai kualitatif cakupan: bagian wilayah tanpa stasiun, parameter yang hilang di banyak stasiun, dan perbedaan periode data antarstasiun yang membatasi perbandingan",
        "Susun tabel indikator, peta, dan laporan keterbatasan cakupan beserta atribusi sumber sesuai ketentuan penggunaan OpenAQ"
    ],
    "methodology": "Inventarisasi stasiun dan statistik deskriptif sederhana per stasiun (rentang nilai, jumlah hari teramati) dari data terunduh, dilanjutkan pemetaan lokasional dan penilaian cakupan kualitatif. Proyek ini bukan interpolasi spasial polutan, bukan pemodelan paparan, dan bukan penyusunan indeks gabungan antarpolutan; fokusnya adalah representasi jujur atas apa yang tersedia dan apa yang tidak.",
    "limitations": "Cakupan stasiun tidak merata sehingga kawasan tanpa stasiun tidak dapat diinterpretasi; parameter bervariasi antarstasiun sehingga perbandingan antarlokasi hanya sah untuk parameter yang sama-sama teramati; rentang nilai sangat dipengaruhi perbedaan periode dan kelengkapan data antarstasiun; data agregat bergantung pada sumber pemerintah yang dapat berubah, terputus, atau direvisi; indikator titik stasiun tidak mewakili paparan wilayah dan bukan penetapan baku mutu resmi.",
    "deliverables": [
        "Tabel inventaris stasiun: koordinat, periode data, dan parameter tersedia per stasiun",
        "Peta lokasi stasiun dengan konteks batas administrasi dan legenda yang membedakan parameter yang teramati",
        "Ringkasan indikator rentang pengukuran per stasiun per parameter dari data terunduh",
        "Laporan penilaian kualitatif cakupan, atribusi sumber, dan keterbatasan"
    ],
    "rubric": [
        {
            "criterion": "Inventaris stasiun dan parameter terdokumentasi akurat tanpa asumsi keseragaman",
            "weight": 25
        },
        {
            "criterion": "Indikator dihitung murni dari data terunduh dan sel kosong diperlakukan jujur",
            "weight": 25
        },
        {
            "criterion": "Peta lokasi stasiun kartografis baik dan jujur terhadap ketersediaan parameter",
            "weight": 20
        },
        {
            "criterion": "Penilaian keterbatasan cakupan kritis dan berbasis peta",
            "weight": 20
        },
        {
            "criterion": "Atribusi sumber dan kerapian file",
            "weight": 10
        }
    ],
    "references": [
        "OpenAQ (openaq.org)",
        "Batas administrasi GADM (gadm.org)",
        "Dokumentasi QGIS (docs.qgis.org)"
    ]
}

new_entries = [new_das, new_air]

# --- structural assertions on the new entries ---
for e in new_entries:
    assert list(e.keys()) == MODEL_KEYS, f"key set/order mismatch for {e['id']}"
    assert e["id"] not in existing_ids, f"duplicate id {e['id']}"
    assert e["difficulty"] in DIFFICULTIES, f"unknown difficulty {e['difficulty']}"
    assert isinstance(e["hours"], int), "hours must be int"
    assert all(d in DS_TOKENS for d in e["datasets"]), f"unknown dataset token in {e['id']}"
    assert all(s in SKILL_TOKENS for s in e["skills"]), f"unknown skill token in {e['id']}"
    assert len(e["rubric"]) == 5 and sum(r["weight"] for r in e["rubric"]) == 100
    for r in e["rubric"]:
        assert list(r.keys()) == ["criterion", "weight"] and isinstance(r["weight"], int)

def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for x in obj:
            yield from walk_strings(x)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from walk_strings(v)

all_final = projects + new_entries
for i, e in enumerate(all_final):
    for s in walk_strings(e):
        assert "\u2014" not in s, f"em dash at entry {i}: {s[:80]}"
        assert "\u2013" not in s, f"en dash at entry {i}: {s[:80]}"

# byte round-trip check for the ORIGINAL 16 entries under the file's serialization
ser_old = (json.dumps(data, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
assert ser_old == raw_before, "re-serialization of original file is not byte-identical"

data["projects"] = all_final
out = (json.dumps(data, indent=1, ensure_ascii=False) + "\n").encode("utf-8")

# reload-validate before writing
recheck = json.loads(out.decode("utf-8"))
assert len(recheck["projects"]) == 18
assert len({p["id"] for p in recheck["projects"]}) == 18

with open(PATH, "wb") as f:
    f.write(out)

# post-write validation: old entries stay byte-identical
raw_after = open(PATH, "rb").read()
assert raw_after == out, "file bytes differ from what was written"
data_after = json.loads(raw_after.decode("utf-8"))
assert len(data_after["projects"]) == 18
trimmed = {k: (v[:16] if k == "projects" else v) for k, v in data_after.items()}
ser_trim = (json.dumps(trimmed, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
assert ser_trim == raw_before, "16 old entries are not byte-identical after write"

new_ids = [p["id"] for p in data_after["projects"][16:]]
print("OK: total projects =", len(data_after["projects"]))
print("new ids:", new_ids)
for p in data_after["projects"][16:]:
    print(" ", p["id"], "|", p["title"])
print("key order matches model for all 18:",
      all(list(p.keys()) == MODEL_KEYS for p in data_after["projects"]))
print("ids unique:", len({p["id"] for p in data_after["projects"]}) == 18)
print("rubric shape ok:",
      all(len(p["rubric"]) == 5 and sum(r["weight"] for r in p["rubric"]) == 100
          for p in data_after["projects"][16:]))
