# -*- coding: utf-8 -*-
"""C-48: tambahkan 2 lab baru (QGIS Processing Modeler, GeoPandas dissolve) ke labs.json.

Validasi yang dijalankan:
- JSON round-trip byte-identik untuk data lama (indent=1 + trailing newline).
- ID unik terhadap seluruh 23 lab lama.
- Key set DAN urutan key sama persis dengan entri lama.
- Nol em dash (U+2014) dan nol en dash (U+2013) pada setiap string (rekursif) dan seluruh berkas.
- Difficulty dalam kosakata {pemula, pemula-menengah, menengah}; minutes dalam batas.
- Prasyarat hanya merujuk ID lab yang benar-benar ada.
- Entri lama tetap byte-identik setelah penulisan.
"""

import json
import re
import sys

PATH = "/home/z/my-project/content/curated/labs.json"

KEY_ORDER = [
    "id", "title", "difficulty", "minutes", "software", "objectives",
    "scenario", "prerequisites", "dataset", "steps", "scientificExplanation",
    "expectedOutput", "commonMistakes", "troubleshooting", "challenge",
    "assessment", "references",
]

LAB_1 = {
    "id": "qgis-processing-modeler",
    "title": "Membangun Model Alur Analisis dengan Processing Modeler QGIS",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["QGIS"],
    "objectives": [
        "Menjelaskan fungsi Model Designer pada Processing QGIS sebagai alat untuk merangkai beberapa algoritma menjadi satu model alur kerja yang dapat dijalankan ulang",
        "Menambahkan input model berupa layer vektor dan raster serta menandainya sebagai parameter model yang diisi saat eksekusi",
        "Merangkai algoritma buffer, clip, dan dissolve dengan menghubungkan output satu algoritma ke input algoritma berikutnya",
        "Menyimpan model sebagai berkas .model3, menjalankannya dari Processing Toolbox, serta mengekspor rancangannya sebagai gambar untuk dokumentasi",
        "Membagikan berkas model kepada rekan kerja dan menguraikan keuntungan otomatisasi alur analisis dibandingkan menjalankan algoritma satu per satu"
    ],
    "scenario": "Unit analisis di dinas tempat Anda bekerja menerima permintaan yang sama berulang setiap kali data terbaru tiba: membuat koridor 500 meter di sekitar jaringan jalan, memotongnya dengan batas wilayah kajian, lalu menyatukan hasilnya per kelas jalan untuk laporan. Menjalankan algoritma satu per satu pada Processing Toolbox tidak terdokumentasi dan mudah meleset pada pengulangan, terutama bila dikerjakan orang berbeda. Anda diminta menyusun keseluruhan alur tersebut menjadi satu model pada Processing Modeler QGIS sehingga analisis dapat dijalankan ulang secara konsisten, diedit saat parameter berubah, dan dibagikan kepada tim.",
    "prerequisites": [
        "Lab qgis-05-buffer selesai atau terbiasa menjalankan algoritma buffer pada Processing Toolbox",
        "Lab qgis-06-overlay selesai atau memahami operasi clip",
        "Lab qgis-03-load-data selesai"
    ],
    "dataset": "Dua layer vektor latihan yang Anda miliki secara sah: satu layer garis jaringan jalan dan satu layer polygon batas wilayah kajian, dari data proyek, hasil digitasi sendiri, atau OpenStreetMap yang diambil pada lab qgis-overpass-data (wajib atribusi dan mematuhi ketentuan ODbL); satu raster opsional seperti tile DEMNAS atau citra satelit untuk mempraktikkan input raster pada model. Pilih wilayah kecil agar setiap pengujian model berjalan cepat, simpan data pada folder proyek, dan pastikan kedua layer vektor memakai CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs.",
    "steps": [
        "Siapkan proyek dan data latihan: buat folder proyek berisi folder data/ untuk layer dan folder models/ untuk berkas model; muat layer garis jalan dan layer batas wilayah melalui Layer > Add Layer > Add Vector Layer; pastikan keduanya memakai CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs karena jarak buffer dihitung dalam satuan peta.",
        "Kenali antarmuka modeler: buka menu Processing > Model Designer (alat ini dikenal juga sebagai processing modeler atau graphical modeler pada sebutan versi lain). Kanvas kosong di tengah adalah tempat model disusun; panel Inputs memuat jenis input model antara lain Vector Layer dan Raster Layer, sedangkan panel Toolbox memuat seluruh algoritma Processing yang dapat diseret ke kanvas.",
        "Tambahkan input model: seret dua input Vector Layer dari panel Inputs ke kanvas, beri nama yang deskriptif seperti jalan dan batas_kajian, dan tetapkan tipe geometrinya (Line untuk jalan, Polygon untuk batas); tambahkan satu input Raster Layer bernama raster_kajian untuk latihan input raster. Input yang dibuat seperti ini menjadi parameter model yang diminta pada dialog ketika model dijalankan, sehingga layer dapat diganti tanpa mengedit model.",
        "Tambahkan algoritma pertama: cari algoritma Buffer pada panel Toolbox (kelompok Vector geometry), seret ke kanvas, hubungkan input jalan ke kolom Input layer pada dialog algoritma, isi jarak buffer 500 meter, dan biarkan opsi lain pada nilai bawaan; setelah dialog dikonfirmasi, node hasil buffer muncul pada kanvas sebagai keluaran antara alur.",
        "Rangkai clip: tambahkan algoritma Clip dari kelompok Vector overlay; isi Input layer dengan keluaran node buffer (dropdown parameter kini memuat keluaran node sebelumnya, bukan hanya layer proyek), dan isi Overlay layer dengan input batas_kajian; klik OK dan periksa panah ketergantungan antar node pada kanvas agar alur terbaca jelas.",
        "Rangkai dissolve dan tetapkan keluaran akhir: tambahkan algoritma Dissolve dari kelompok Vector geometry pada hasil clip, isi Field to dissolve on dengan kolom kelas jalan agar hasil menyatu per kelas, lalu beri nama keluaran akhir yang deskriptif seperti koridor_jalan_per_kelas; keluaran algoritma terakhir inilah yang dimuat ke proyek ketika model selesai.",
        "Parameterisasi nilai algoritma: buka ulang dialog node Buffer dan pada kolom jarak alihkan cara pengisian nilai dari nilai statis ke input model sehingga jarak koridor dapat diubah pengguna saat model dijalankan; praktik yang sama dapat diterapkan pada parameter lain yang sering berubah, sedangkan nilai yang tetap cukup dibiarkan statis.",
        "Simpan dan jalankan model: simpan melalui tombol Save pada editor model dengan nama deskriptif seperti model_koridor_jalan; model tersimpan sebagai berkas .model3 pada folder model bawaan, dan setiap berkas .model3 di folder itu otomatis muncul pada Processing Toolbox. Jalankan model dengan klik dua kali pada toolbox, isi dialog parameter (layer jalan, layer batas, nilai jarak), lalu periksa layer hasil di kanvas dan baca log eksekusi untuk melihat urutan algoritma yang berjalan.",
        "Dokumentasikan dan bagikan: gunakan menu Export pada editor model untuk menyimpan gambar rancangan model sebagai dokumentasi alur, lengkapi deskripsi model melalui opsi bantuan model bila perlu, lalu bagikan berkas .model3 kepada rekan kerja; penerima cukup menyalin berkas itu ke folder modelnya sehingga model langsung dapat dijalankan atau dijadikan blok penyusun di dalam model lain karena model sendiri berlaku sebagai algoritma."
    ],
    "scientificExplanation": "Processing Modeler menyusun analisis sebagai graf alur kerja: node input menyediakan data, node algoritma mengolah data dari node yang menunjuk kepadanya, dan panah pada kanvas menyatakan ketergantungan sehingga QGIS mengeksekusi algoritma dalam urutan yang benar dan meneruskan keluaran antara secara otomatis kepada algoritma berikutnya. Input model berfungsi ganda: pada saat penyusunan ia menjadi nama yang dipakai algoritma, dan pada saat eksekusi ia menjadi parameter yang diisi pengguna pada dialog, sehingga satu model dapat dipakai ulang untuk data wilayah atau periode berbeda tanpa menyusun ulang; parameter algoritma dapat diisi nilai statis yang terkunci atau dihubungkan ke input model agar fleksibel. Model tersimpan sebagai berkas .model3 pada folder model yang ditelusuri Processing Toolbox saat dimuat, sehingga berbagi model semudah menyalin satu berkas, dan karena model sendiri berlaku sebagai algoritma, ia dapat dipanggil oleh model lain sebagai blok penyusun alur yang lebih besar. Otomatisasi seperti ini menaikkan reproduktibilitas: urutan langkah, parameter, dan nama keluaran terdokumentasi dalam berkas model, bukan hanya dalam ingatan operator, sehingga pengulangan analisis pada data terbaru mengurangi kesalahan klik dan memudahkan penelusuran kesalahan melalui log eksekusi. Tetap perhatikan CRS: karena buffer dihitung dalam satuan peta, input vektor harus berada pada CRS proyeksi meter agar jarak 500 meter benar-benar bermakna meter.",
    "expectedOutput": "Berkas model_koridor_jalan.model3 tersimpan dan muncul pada Processing Toolbox; ketika dijalankan, dialog model meminta dua layer vektor, satu raster, dan nilai jarak buffer, kemudian menghasilkan layer koridor 500 meter hasil clip dengan batas kajian yang terdissolve per kelas jalan; satu gambar rancangan model tersimpan sebagai dokumentasi alur.",
    "commonMistakes": [
        "Menjalankan model saat layer input masih CRS geografis sehingga jarak buffer dihitung dalam derajat dan hasil koridor tidak bermakna",
        "Menyimpan model di luar folder model bawaan sehingga berkas .model3 tidak muncul di Processing Toolbox",
        "Menghapus atau mengganti input tanpa memeriksa koneksi algoritma yang memakainya sehingga model gagal di tengah eksekusi",
        "Mengisi parameter algoritma dengan layer proyek tertentu alih-alih menghubungkannya ke input model sehingga model terkunci pada satu data dan tidak dapat dipakai ulang",
        "Memberi nama node dan keluaran secara generik seperti layer1 dan hasil sehingga pada model besar sulit dilacak algoritma mana yang gagal saat membaca log"
    ],
    "troubleshooting": [
        "Model tidak muncul di Processing Toolbox: pastikan berkas .model3 tersimpan pada folder model bawaan atau folder model yang diatur pada pengaturan Processing, lalu muat ulang toolbox.",
        "Model berhenti di tengah eksekusi: buka log pada dialog eksekusi, temukan algoritma pertama yang gagal, periksa keabsahan geometri input dan kesesuaian tipe data (misalnya algoritma raster diberi input vektor), lalu perbaiki node tersebut.",
        "Parameter algoritma tidak dapat dihubungkan ke input model: tipe input tidak cocok dengan tipe parameter (misalnya input berupa Raster Layer dihubungkan ke parameter layer vektor); periksa tipe geometri atau jenis data pada node input.",
        "Hasil akhir tidak dimuat ke proyek: pastikan keluaran algoritma terakhir tidak dimatikan (Skip Output) pada dialog algoritma dan berikan nama keluaran yang valid."
    ],
    "challenge": "Perluas model dengan jalur raster: tambahkan satu algoritma pemotongan raster seperti Clip raster by mask layer dengan input raster_kajian dan masker berupa batas_kajian, tambahkan keluaran raster tersebut sebagai keluaran model, jalankan seluruh model dari toolbox, lalu tulis satu paragraf tentang kapan alur vektor dan raster sebaiknya dipisah menjadi dua model dan kapan digabung.",
    "assessment": "Jelaskan cara output satu algoritma menjadi input algoritma berikutnya dalam model beserta makna panah ketergantungan pada kanvas; uraikan perbedaan parameter yang diisi nilai statis dan parameter yang dihubungkan ke input model; dan tunjukkan langkah menyimpan, menjalankan ulang, serta membagikan berkas .model3 disertai dua keuntungan otomatisasi alur dibandingkan menjalankan algoritma satu per satu secara manual.",
    "references": [
        "QGIS User Guide: Model Designer pada bab Processing (docs.qgis.org)",
        "QGIS User Guide: penyimpanan berkas .model3 dan folder model pada Processing (docs.qgis.org)",
        "QGIS User Guide: algoritma Buffer, Clip, Dissolve, dan Clip raster by mask layer pada Processing (docs.qgis.org)"
    ]
}

LAB_2 = {
    "id": "geopandas-02-dissolve",
    "title": "Agregasi Vektor dengan Dissolve pada GeoPandas",
    "difficulty": "menengah",
    "minutes": 65,
    "software": ["Python", "GeoPandas", "Jupyter"],
    "objectives": [
        "Memuat data vektor dengan gpd.read_file() dan menyiapkan kolom pengelompok serta kolom numerik sebelum agregasi",
        "Menghitung luas pada CRS meter dan menyimpannya sebagai kolom baru pada GeoDataFrame",
        "Menjalankan dissolve() tanpa argumen by untuk menggabungkan seluruh fitur menjadi satu geometri",
        "Menjalankan dissolve(by='kolom') dengan aggfunc untuk menyatukan geometri sekaligus merangkum statistik atribut per grup, serta membandingkannya dengan groupby() pada pandas",
        "Mengekspor hasil agregasi dengan to_file() dan to_json() serta memverifikasinya dengan membaca ulang berkas"
    ],
    "scenario": "Laporan evaluasi tata ruang meminta dua keluaran dari data desa satu kabupaten: peta agregat tingkat kecamatan tanpa batas desa, dan tabel luas per kecamatan sebagai lampiran angka. Data desa sudah berupa puluhan fitur polygon dengan kolom kecamatan, tetapi merangkumnya manual di spreadsheet memisahkan geometri dari angka dan rawan tidak sinkron. Anda diminta melakukan agregasi secara terprogram dengan GeoPandas: menyatukan geometri desa per kecamatan melalui dissolve, merangkum luas dengan aggfunc, membandingkan hasilnya dengan statistik groupby, lalu mengekspor peta dan tabel untuk laporan.",
    "prerequisites": [
        "Lab geopandas-01-analisis-vektor selesai atau terbiasa memuat data dengan gpd.read_file()",
        "Pemahaman dasar pandas: kolom DataFrame, fungsi agregasi, dan groupby"
    ],
    "dataset": "Batas administrasi desa satu kabupaten atau kota dalam format GeoJSON atau GeoPackage dari portal resmi tanahair.indonesia.go.id atau big.go.id, dengan kolom pengelompok seperti kecamatan dan satu kolom numerik untuk statistik (misalnya jumlah penduduk); pilih kabupaten kecil agar proses union geometri ringan. Data garis sungai dari lab geopandas-01-analisis-vektor dapat dipakai ulang, tetapi tidak wajib untuk lab ini.",
    "steps": [
        "Siapkan lingkungan Python terpisah: pada terminal jalankan python -m venv .venv lalu aktifkan (.venv/Scripts/activate pada Windows PowerShell; source .venv/bin/activate pada Linux/macOS), atau gunakan conda: conda create -n gis python=3.11 kemudian conda activate gis. Lingkungan terpisah mencegah konflik dengan paket sistem.",
        "Instal pustaka: pip install geopandas jupyter, atau jalur yang lebih stabil: conda install -c conda-forge geopandas jupyter. Verifikasi dengan python -c 'import geopandas; print(geopandas.__version__)' dan catat versi di buku kerja Anda.",
        "Muat dan inspeksi data: pada notebook tulis import geopandas as gpd, lalu gdf = gpd.read_file('data/desa_kab.geojson'); periksa gdf.shape, gdf.head(), dan gdf.crs; pastikan ada kolom pengelompok (misalnya kecamatan) dan minimal satu kolom numerik (misalnya jumlah_penduduk). Nama kolom pada langkah berikutnya menyesuaikan data Anda.",
        "Reproyeksi dan hitung luas: CRS geografis seperti EPSG:4326 berunit derajat sehingga luas tidak bermakna km2; reproyeksikan ke CRS meter dengan gdf_m = gdf.to_crs(gdf.estimate_utm_crs()) sebagaimana dipraktikkan pada lab geopandas-01-analisis-vektor, lalu buat kolom luas dengan gdf_m['luas_km2'] = gdf_m.area / 1e6.",
        "Dissolve tanpa by: gabung = gdf_m[['kecamatan', 'luas_km2', 'geometry']].dissolve(); tanpa argumen by seluruh fitur digabung menjadi satu baris dengan geometri union seluruh desa; periksa gabung.shape dan gabung.plot(), lalu perhatikan bahwa tanpa aggfunc kolom atribut diisi nilai fitur pertama karena bawaannya first.",
        "Dissolve per kelompok: rekap = gdf_m.dissolve(by='kecamatan', aggfunc='sum'); hasilnya satu geometri per kecamatan berisi gabungan seluruh desa di dalamnya dengan kolom numerik dijumlahkan; kolom kecamatan kini menjadi indeks, gunakan rekap = rekap.reset_index() bila ingin kembali menjadi kolom biasa. Peta hasil: rekap.plot(column='luas_km2', legend=True) atau rekap.explore(column='luas_km2').",
        "Kendalikan statistik dengan aggfunc lanjutan: coba aggfunc={'luas_km2': ['sum', 'mean'], 'jumlah_penduduk': 'sum'} untuk memperoleh beberapa statistik sekaligus, dan pelajari daftar fungsi agregasi pada dokumentasi pandas; bandingkan hasilnya dengan tabel yang dihitung terpisah melalui groupby: stat = gdf_m.drop(columns='geometry').groupby('kecamatan')['luas_km2'].agg(['count', 'sum', 'mean']); pastikan angka keduanya konsisten karena dissolve meneruskan aggfunc ke groupby.aggregate.",
        "Uji sensitivitas kolom pengelompok: jalankan dissolve dengan kolom pengelompok lain bila tersedia pada data (misalnya kelas penggunaan lahan) dan amati bagaimana jumlah grup mengubah jumlah baris keluaran; jumlah baris keluaran sama dengan jumlah nilai unik kolom pengelompok, sehingga kualitas kolom pengelompok menentukan kualitas agregasi.",
        "Ekspor dan verifikasi: simpan hasil ke GeoPackage dengan rekap.to_file('data/rekap_kecamatan.gpkg', driver='GPKG'); untuk GeoJSON, konversi balik ke CRS geografis terlebih dahulu karena spesifikasi GeoJSON memakai CRS geografis, dengan rekap.to_crs(4326).to_file('data/rekap_kecamatan.geojson', driver='GeoJSON') atau ambil string melalui to_json() dan tulis ke berkas; muat ulang dengan gpd.read_file dan bandingkan shape serta jumlah luas dengan notebook asli."
    ],
    "scientificExplanation": "Dissolve adalah agregasi dua sisi sekaligus: pada sisi geometri, fitur dalam satu kelompok disatukan melalui operasi union sehingga batas internal antar fitur hilang dan tersisa satu polygon atau multipolygon per kelompok; pada sisi atribut, dissolve bekerja seperti groupby pada pandas, yaitu baris dikelompokkan menurut nilai kolom by lalu dirangkum dengan fungsi agregasi. Tanpa argumen by, seluruh baris masuk satu kelompok sehingga keluaran hanya satu baris; dengan dissolve(by='kecamatan'), jumlah baris keluaran sama dengan jumlah nilai unik kolom pengelompok. Argumen aggfunc diteruskan ke groupby.aggregate, sehingga dapat berupa satu nama fungsi seperti sum, daftar fungsi seperti ['sum', 'mean'], atau kamus kolom dan fungsi; bila tidak diberikan, bawaannya first yang hanya mengambil nilai fitur pertama kelompok, perilaku yang sering disalahpahami sebagai penjumlahan. Satuan luas ditentukan CRS: pada EPSG:4326 area() menghasilkan derajat kuadrat yang tidak bermakna luas permukaan, sehingga luas dalam km2 hanya sah setelah data direproyeksi ke CRS proyeksi meter seperti zona UTM sebelum dissolve. Kolom pengelompok tersimpan sebagai indeks pada keluaran, dan karena union geometri menggabungkan seluruh vertex kelompok, jumlah fitur dan kerumitan geometri input menentukan waktu proses; geometri tak valid dapat membuat union gagal atau keluarannya menyimpang, sehingga pemeriksaan is_valid sebelum agregasi menjadi kebiasaan yang baik.",
    "expectedOutput": "Notebook Jupyter berisi satu geometri gabungan seluruh desa hasil dissolve tanpa by, peta dan tabel rekap satu baris per kecamatan dengan luas dalam km2 hasil dissolve(by='kecamatan', aggfunc='sum'), tabel statistik groupby yang angkanya konsisten dengan hasil dissolve, serta berkas rekap_kecamatan.gpkg dan rekap_kecamatan.geojson yang terbaca kembali oleh gpd.read_file dan dapat dibuka di QGIS.",
    "commonMistakes": [
        "Menghitung area dan menjalankan dissolve saat data masih EPSG:4326 sehingga kolom luas_km2 berisi derajat kuadrat",
        "Menganggap nilai kolom numerik hasil dissolve sebagai penjumlahan, padahal tanpa aggfunc bawaannya first sehingga yang tercatat nilai fitur pertama",
        "Lupa reset_index() sehingga kolom kecamatan tersimpan sebagai indeks dan sulit digabung dengan tabel lain melalui merge",
        "Menjalankan dissolve pada data dengan geometri tak valid sehingga union gagal atau menghasilkan geometri yang menyimpang",
        "Menyimpan GeoJSON dalam CRS meter tanpa konversi balik ke 4326 sehingga berkas tampak salah saat dibuka di aplikasi lain"
    ],
    "troubleshooting": [
        "KeyError pada argumen by: nama kolom salah ejaan atau memuat spasi tersembunyi; periksa gdf.columns dan cocokkan persis.",
        "Dissolve lambat pada data besar: uji dulu pada subset kecil (misalnya satu kecamatan) untuk memastikan logika benar, pastikan geometri valid dengan gdf.geometry.is_valid.all(), dan mulailah dari wilayah yang ringan.",
        "aggfunc berupa kamus menghasilkan galat: periksa bahwa nama kolom ada pada GeoDataFrame dan fungsi yang dipakai didukung groupby.aggregate pada versi pandas Anda; lihat dokumentasi pandas untuk daftar fungsinya.",
        "to_file gagal menulis: pastikan driver sesuai ekstensi (GPKG untuk .gpkg, GeoJSON untuk .geojson), folder data/ ada, dan berkas tujuan tidak sedang dibuka aplikasi lain.",
        "Hasil dissolve berisi geometri kosong: periksa apakah ada geometri kosong pada input sebelum agregasi dan bersihkan dengan filter is_empty."
    ],
    "challenge": "Hitung persentase kontribusi tiap desa terhadap luas kecamatannya: buat tabel luas desa dari gdf_m.area, gabungkan dengan tabel rekap kecamatan melalui merge berdasarkan kolom kecamatan, tambahkan kolom persentase, lalu buat peta interaktif dengan explore() dan tulis satu paragraf interpretasi tentang sebaran kontribusi luas antar desa di dalam kecamatan.",
    "assessment": "Jelaskan perbedaan dissolve() tanpa by dan dissolve(by='kolom') beserta peran aggfunc dan perilaku bawaan first; uraikan mengapa luas harus dihitung setelah reproyeksi ke CRS meter dan bagaimana hasil dissolve sebaiknya diverifikasi dengan groupby; dan tunjukkan alur mengekspor hasil agregasi ke GeoPackage dan GeoJSON beserta langkah membaca ulang berkas untuk memastikan keluaran benar.",
    "references": [
        "Dokumentasi resmi GeoPandas: Aggregation with dissolve pada user guide (geopandas.org)",
        "Dokumentasi resmi GeoPandas: membaca dan menulis berkas untuk to_file serta to_json (geopandas.org)",
        "Dokumentasi resmi pandas: Group by: split-apply-combine (pandas.pydata.org)"
    ]
}

DIFFICULTY_VOCAB = {"pemula", "pemula-menengah", "menengah"}
ID_TOKEN_RE = re.compile(r"\b(?:qgis|geopandas|python-rasterio|postgis|maplibre)-[a-z0-9]+(?:-[a-z0-9]+)*\b")


def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for item in obj:
            yield from walk_strings(item)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from walk_strings(v)


def main():
    with open(PATH, "rb") as f:
        raw = f.read()
    old_text = raw.decode("utf-8")
    data = json.loads(old_text)
    old_labs = data["labs"]
    old_count = len(old_labs)

    # 1. Deteksi serialisasi via byte round-trip pada data lama.
    old_reserialized = (json.dumps(data, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    assert old_reserialized == raw, "Round-trip indent=1 + trailing newline tidak cocok dengan berkas asli"
    print(f"[OK] Byte round-trip identik (indent=1, ensure_ascii=False, trailing newline); lab lama: {old_count}")

    # 2. Key order kanonik: semua entri lama harus sudah konsisten.
    for e in old_labs:
        assert list(e.keys()) == KEY_ORDER, f"Urutan key entri lama menyimpang: {e.get('id')}"

    existing_ids = [e["id"] for e in old_labs]
    assert len(existing_ids) == len(set(existing_ids)), "ID lama duplikat (kondisi tak terduga)"

    # 3. Susun dua entri baru dengan key order persis sama.
    for new_entry in (LAB_1, LAB_2):
        assert list(new_entry.keys()) == KEY_ORDER, f"Key order baru salah: {new_entry['id']}"

    # 4. Validasi batas.
    for entry, m_lo, m_hi in ((LAB_1, 65, 75), (LAB_2, 60, 70)):
        assert entry["difficulty"] in DIFFICULTY_VOCAB, entry["id"]
        assert m_lo <= entry["minutes"] <= m_hi, entry["id"]
        assert isinstance(entry["software"], list) and entry["software"], entry["id"]
        assert isinstance(entry["dataset"], str) and entry["dataset"].strip(), entry["id"]
    print(f"[OK] Validasi difficulty/minutes/software/dataset: {LAB_1['id']} (menengah, {LAB_1['minutes']} mnt), {LAB_2['id']} (menengah, {LAB_2['minutes']} mnt)")

    # 5. ID unik terhadap seluruh 23 id lama (dan antar dua id baru).
    new_ids = [LAB_1["id"], LAB_2["id"]]
    all_ids = existing_ids + new_ids
    assert len(all_ids) == len(set(all_ids)) and len(set(new_ids)) == 2
    assert LAB_2["id"] != LAB_1["id"]
    print(f"[OK] ID unik: {new_ids[0]}, {new_ids[1]} (tidak bentrok dengan {old_count} id lama)")

    # 6. Referensi lab pada teks entri baru hanya boleh ke id yang benar-benar ada.
    id_set = set(all_ids)
    for entry in (LAB_1, LAB_2):
        referenced = set()
        for s in walk_strings(entry):
            referenced |= set(ID_TOKEN_RE.findall(s))
        forward_or_unknown = referenced - id_set
        assert not forward_or_unknown, f"Referensi lab tidak dikenal pada {entry['id']}: {forward_or_unknown}"
        prereq_refs = set()
        for p in entry["prerequisites"]:
            prereq_refs |= set(ID_TOKEN_RE.findall(p))
        assert all(r in id_set for r in prereq_refs), f"Prasyarat merujuk id tak dikenal: {prereq_refs}"
        print(f"[OK] Referensi lab pada {entry['id']}: {sorted(referenced)} (semua ada)")

    # 7. Nol em dash dan en dash pada setiap string entri baru.
    for entry in (LAB_1, LAB_2):
        for s in walk_strings(entry):
            assert "\u2014" not in s and "\u2013" not in s, f"Dash terlarang di {entry['id']}: {s[:60]}"
    print("[OK] Nol em dash dan en dash pada kedua entri baru")

    # 8. Append, serialisasi, dan cek byte-identity entri lama.
    old_body = old_reserialized[:-6]   # buang trailing newline dan penutup "\n ]\n}"; berakhiran "  }" entri terakhir
    data["labs"] = old_labs + [LAB_1, LAB_2]
    new_full = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    new_bytes = new_full.encode("utf-8")
    assert new_bytes.startswith(old_body), "Entri lama berubah secara byte setelah penyisipan"
    assert new_bytes.endswith(b"\n ]\n}\n"), "Penutup berkas berubah"
    assert "\u2014" not in new_full and "\u2013" not in new_full, "Dash terlarang pada hasil serialisasi"

    # JSON harus round-trip lagi setelah append.
    reloaded = json.loads(new_full)
    assert len(reloaded["labs"]) == old_count + 2
    for i, e in enumerate(old_labs):
        assert reloaded["labs"][i] == e, f"Entri lama ke-{i} berubah struktural"
        assert list(reloaded["labs"][i].keys()) == KEY_ORDER
    assert list(reloaded["labs"][old_count].keys()) == KEY_ORDER
    assert list(reloaded["labs"][old_count + 1].keys()) == KEY_ORDER

    # 9. Tulis kembali.
    with open(PATH, "wb") as f:
        f.write(new_bytes)
    print(f"[OK] Ditulis: {PATH} ({len(new_bytes)} byte; sebelumnya {len(raw)} byte)")

    # 10. Validasi akhir: muat ulang dari disk.
    with open(PATH, "rb") as f:
        final_raw = f.read()
    final = json.loads(final_raw.decode("utf-8"))
    assert len(final["labs"]) == 25, f"Total lab = {len(final['labs'])}, seharusnya 25"
    final_ids = [e["id"] for e in final["labs"]]
    assert len(final_ids) == len(set(final_ids)), "ID final duplikat"
    assert final_ids[-2:] == new_ids
    assert final_raw.count("\u2014".encode("utf-8")) == 0 and final_raw.count("\u2013".encode("utf-8")) == 0
    print("[OK] Reload: total 25 lab, id unik, penutup berkas utuh")
    print("[OK] Nol em dash/en dash pada seluruh berkas final")
    print("Dua lab baru:")
    for e in final["labs"][-2:]:
        print(f"  - {e['id']} | {e['title']} | {e['difficulty']} | {e['minutes']} menit | {e['software']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
