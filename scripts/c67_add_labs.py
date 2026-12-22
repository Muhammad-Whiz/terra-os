# -*- coding: utf-8 -*-
"""C-67: tambah 2 lab (spatial join GeoPandas; peta tematik data-driven MapLibre) ke labs.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash.
Referensi diverifikasi curl 200: geopandas.org mergingdata, maplibre.org expressions,
maplibre.org example style-lines-with-a-data-driven-property, shapely.readthedocs.io,
pandas.pydata.org groupby."""
import json

PATH = "content/curated/labs.json"

LAB_SJOIN = {
    "id": "geopandas-03-sjoin",
    "title": "Spatial Join dengan sjoin pada GeoPandas",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["Python", "GeoPandas", "Jupyter"],
    "objectives": [
        "Memuat dua layer berbeda jenis yaitu poligon wilayah dan titik lokasi, lalu memastikan CRS keduanya sama sebelum join spasial",
        "Menjalankan sjoin dengan argumen how dan predicate untuk menugaskan atribut poligon ke setiap titik berdasarkan relasi spasial",
        "Membandingkan perilaku predicate intersects, within, dan contains serta menafsirkan arah relasi antar GeoDataFrame",
        "Menggunakan sjoin_nearest dengan max_distance dan distance_col untuk kasus penugasan tetangga terdekat",
        "Merangkum hasil join per wilayah dengan groupby dan mengekspor hasil ke GeoPackage serta GeoJSON dengan verifikasi baca ulang"
    ],
    "scenario": "Tim survei lingkungan di satu kota kecil menerima dua berkas: poligon batas kelurahan dari portal data resmi dan daftar titik lokasi pemeriksaan hasil kerja lapangan. Tabel lokasi belum memuat nama kelurahan sehingga rekapitulasi per wilayah tidak bisa disusun di spreadsheet tanpa ketik manual yang rawan salah. Anda diminta menugaskan nama kelurahan ke setiap titik secara terprogram dengan spatial join, memeriksa bagaimana pilihan predicate dan how mengubah hasil, menyediakan alternatif penugasan tetangga terdekat untuk titik yang tampak di luar poligon, lalu merangkum jumlah lokasi per kelurahan untuk lampiran laporan.",
    "prerequisites": [
        "Lab geopandas-01-analisis-vektor selesai atau terbiasa memuat data dengan gpd.read_file() dan mengubah CRS dengan to_crs()",
        "Lab geopandas-02-dissolve selesai atau memahami agregasi groupby pada pandas"
    ],
    "dataset": "Dua layer satu kota kecil: poligon batas desa atau kelurahan dari portal resmi tanahair.indonesia.go.id atau big.go.id, dan satu layer titik sederhana seperti hasil digitasi lokasi Anda sendiri atau ekspor Overpass Turbo dari data OpenStreetMap yang wajib menyertakan atribusi dan mematuhi ODbL. Kolom identitas wilayah seperti nama kelurahan harus ada pada poligon. Pilih kota dengan jumlah wilayah kecil agar pemeriksaan hasil mudah dilakukan manual.",
    "steps": [
        "Siapkan lingkungan dan data: gunakan lingkungan Python dari lab sebelumnya atau buat baru dengan python -m venv .venv, pastikan geopandas terpasang, lalu salin kedua berkas ke folder data/ proyek Anda.",
        "Muat dan inspeksi kedua layer: buka notebook, tulis import geopandas as gpd, muat gdf_poly = gpd.read_file('data/kelurahan.geojson') dan gdf_titik = gpd.read_file('data/lokasi_survei.geojson'); periksa gdf_poly.crs, gdf_titik.crs, gdf.shape, gdf.columns, dan gdf.head() untuk memastikan kolom nama wilayah ada.",
        "Samakan CRS: spatial join membandingkan geometri kedua layer sehingga CRS harus identik; bila berbeda, reproyeksikan dengan to_crs() ke CRS proyeksi meter yang sama seperti praktik pada lab geopandas-01-analisis-vektor, lalu gambar keduanya berlapis dengan gdf_poly.boundary.plot() dan gdf_titik.plot() untuk melihat cakupan titik terhadap wilayah.",
        "Jalankan sjoin dasar: tulis hasil = gdf_titik.sjoin(gdf_poly, how='inner', predicate='intersects'); periksa hasil.columns dan hasil.head(); perhatikan kolom index_right yang menunjuk baris poligon asal serta kolom atribut poligon seperti nama kelurahan yang kini melekat pada tiap titik.",
        "Pahami argumen how: ulangi join dengan how='left' dan bandingkan jumlah baris hasil.shape dengan how='inner'; pada how='left' seluruh titik dipertahankan sehingga titik di luar semua poligon tetap muncul dengan kolom kelurahan kosong, dan dokumentasi menyatakan geometri yang dipertahankan mengikuti aturan how yang dipilih.",
        "Uji predicate berbeda: jalankan kembali join dengan predicate='within' lalu bandingkan hasilnya dengan predicate='intersects'; ganti arah dengan gdf_poly.sjoin(gdf_titik, predicate='contains') untuk melihat bahwa contains hanya cocok saat poligon berada di sisi kiri join; daftar predicate yang didukung dokumentasikan pada catatan Anda dengan merujuk definisi binary predicate pada dokumentasi Shapely.",
        "Alternatif tetangga terdekat: untuk titik yang tercatat kosong karena berada tepat di luar poligon, jalankan terdekat = gdf_titik.sjoin_nearest(gdf_poly, max_distance=500, distance_col='jarak_m'); pastikan CRS masih meter agar max_distance bermakna, dan periksa kolom jarak_m yang memuat jarak ke poligon terdekat; dokumentasi GeoPandas menyarankan selalu mengisi max_distance karena dampaknya pada kinerja.",
        "Rekapitulasi per wilayah: susun rekap = hasil.groupby('nama_kelurahan').size().sort_values(ascending=False); bandingkan jumlah titik hasil join dengan jumlah baris gdf_titik untuk mendeteksi titik yang tidak tertugaskan; simpan rekap sebagai tabel CSV sederhana untuk lampiran laporan.",
        "Ekspor dan verifikasi: simpan hasil join ke GeoPackage dengan hasil.to_file('data/lokasi_dikelurahan.gpkg', driver='GPKG'); untuk GeoJSON konversi balik ke CRS geografis dengan hasil.to_crs(4326).to_file('data/lokasi_dikelurahan.geojson', driver='GeoJSON'); baca ulang kedua berkas dengan gpd.read_file() dan pastikan jumlah baris serta kolom sesuai.",
        "Tutup dengan atribusi: tulis catatan metode pada notebook yang memuat sumber data, atribusi OpenStreetMap bila data titik bersumber dari OSM, daftar predicate yang diuji, dan keputusan penanganan titik di luar poligon agar analisis dapat direproduksi."
    ],
    "scientificExplanation": "Spatial join menggabungkan atribut dua GeoDataFrame berdasarkan relasi spasial antar geometri, bukan berdasarkan kunci kolom seperti merge pada pandas. GeoPandas menyediakan dua metode: sjoin untuk relasi biner dan sjoin_nearest untuk kedekatan. Kedua metode memanfaatkan indeks spasial sehingga pencarian kandidat tidak dilakukan satu per satu untuk setiap pasangan fitur. Argumen predicate mendelegasikan uji relasi ke binary predicate Shapely seperti intersects, within, dan contains, dan arah uji mengikuti urutan argumen: titik.within(poligon) benar sedangkan poligon.within(titik) selalu salah untuk kasus ini. Argumen how menentukan baris mana yang dipertahankan: inner hanya mempertahankan pasangan yang cocok, left mempertahankan seluruh baris kiri sehingga titik tanpa pasangan muncul dengan atribut kanan kosong. sjoin_nearest menemukan geometri kanan terdekat untuk setiap geometri kiri melalui indeks spasial, dengan max_distance sebagai radius pencarian maksimum yang sekaligus menjaga kinerja, dan distance_col menambahkan kolom jarak hasil perhitungan pada CRS aktif. Karena hasil join tetap GeoDataFrame, seluruh lanjutan analisis vektor dan ekspor berkas geospasial berlaku seperti biasa.",
    "expectedOutput": "Notebook Jupyter berisi pemeriksaan CRS kedua layer, tabel hasil sjoin dengan kolom nama kelurahan melekat pada tiap titik, tabel perbandingan how='inner' lawan how='left' beserta jumlah barisnya, tabel perbandingan predicate intersects lawan within, hasil sjoin_nearest dengan kolom jarak untuk titik di luar poligon, rekap jumlah lokasi per kelurahan, serta dua berkas ekspor yang dibaca ulang dan terverifikasi jumlah barisnya. Laporan refleksi menuliskan berapa banyak titik yang harus ditangani lewat tetangga terdekat dan mengapa hal itu terjadi.",
    "commonMistakes": [
        "Menjalankan sjoin saat CRS kedua layer berbeda sehingga relasi spasial gagal terdeteksi dan hasil kosong",
        "Menganggap sjoin menyatukan geometri seperti dissolve, padahal sjoin menggabungkan atribut berdasarkan relasi spasial antar geometri",
        "Terbalik arah predicate: mengisi contains pada join dari layer titik ke poligon padahal contains hanya cocok saat poligon berada di sisi kiri",
        "Mengabaikan baris kosong pada how='left' sehingga rekap groupby menyertakan grup NaN dan angka lampiran tidak bermakna",
        "Menjalankan sjoin_nearest tanpa max_distance pada data besar sehingga proses berjalan sangat lambat",
        "Menyebarkan hasil peta tanpa atribusi OpenStreetMap padahal layer titik bersumber dari data OSM"
    ],
    "troubleshooting": [
        "Hasil join kosong padahal titik terlihat di dalam poligon pada peta: periksa CRS kedua layer dan samakan dengan to_crs() sebelum join",
        "Kolom kelurahan berisi NaN pada beberapa titik: itu titik di luar semua poligon pada how='left'; tangani lewat sjoin_nearest atau catat sebagai temuan",
        "Galat pada argumen predicate: cek ejaan dan pastikan nilai predicate termasuk daftar yang didukung dokumentasi seperti intersects, within, atau contains",
        "Kolom nama kelurahan tidak muncul di hasil: periksa bahwa kolom tersebut benar ada pada gdf_poly dan bukan tersimpan sebagai indeks; gunakan reset_index() bila perlu",
        "to_file gagal menulis: pastikan driver sesuai ekstensi dan berkas tujuan tidak sedang dibuka aplikasi lain"
    ],
    "challenge": "Tambahkan layer titik kedua dengan jenis berbeda, jalankan join yang sama untuk kedua layer, lalu susun satu tabel gabungan yang menampilkan jumlah lokasi tiap jenis per kelurahan; tandai kelurahan yang tidak memiliki titik sama sekali dengan cara membandingkan daftar kelurahan pada poligon lawan daftar kelurahan pada hasil join, dan tuliskan satu paragraf temuan kualitatif beserta batasan metode untuk laporan tim.",
    "assessment": "Jelaskan makna argumen how dan predicate pada sjoin beserta perbedaan hasil intersects, within, dan contains termasuk soal arah relasi; uraikan kapan sjoin_nearest lebih tepat dipilih daripada sjoin dan peran max_distance serta distance_col pada metode itu; dan tunjukkan alur menangani titik yang tidak terletak di dalam poligon mana pun hingga tabel rekap per kelurahan siap dilampirkan ke laporan.",
    "references": [
        "Dokumentasi resmi GeoPandas: Merging data, bagian Spatial joins untuk sjoin dan sjoin_nearest (geopandas.org)",
        "Dokumentasi resmi Shapely: binary predicates yang menjadi dasar nilai predicate (shapely.readthedocs.io)",
        "Dokumentasi resmi pandas: Group by untuk rekapitulasi hasil join (pandas.pydata.org)"
    ]
}

LAB_ML_DD = {
    "id": "maplibre-02-data-driven",
    "title": "Peta Tematik Data-Driven dengan MapLibre GL JS",
    "difficulty": "menengah",
    "minutes": 75,
    "software": ["HTML", "JavaScript", "MapLibre GL JS"],
    "objectives": [
        "Menyiapkan GeoJSON source dengan properti atribut per fitur sebagai dasar simbologi data-driven",
        "Memakai ekspresi get untuk mengambil nilai properti fitur pada paint property seperti line-color",
        "Menerapkan ekspresi match dan case untuk warna kategoris beserta nilai bawaan saat properti tidak tersedia",
        "Menggunakan step dan interpolate bersama operator zoom sehingga ketebalan garis berubah mengikuti tinggi zoom peta",
        "Memverifikasi dukungan data-driven styling sebuah paint property melalui tabel SDK Support dan menerapkan data expression pada filter layer"
    ],
    "scenario": "Tim kartografi web di satu dinas meminta peta jaringan jalan kota yang lebih informatif daripada garis satu warna: warna tiap ruas harus mengikuti kelas jalan yang tersimpan sebagai properti fitur, ruas tanpa atribut kelas perlu mendapat warna abu khusus agar terdeteksi, dan ketebalan garis harus menipis saat peta dikecilkan agar peta tetap terbaca. Simbologi statis tidak dapat memenuhi permintaan itu; Anda diminta membangun simbologi data-driven dengan ekspresi gaya MapLibre dan mendokumentasikan operator yang dipakai.",
    "prerequisites": [
        "Lab maplibre-01-peta-interaktif selesai atau terbiasa menyusun halaman HTML tunggal dengan MapLibre GL JS dari CDN serta menambahkan GeoJSON source dan layer"
    ],
    "dataset": "Satu berkas GeoJSON garis jaringan jalan satu kota kecil dengan properti kelas pada tiap fitur; sumber yang sah antara hasil digitasi Anda sendiri atau ekspor Overpass Turbo dari OpenStreetMap yang memakai tag kelas jalan sebagai properti dan wajib menyertakan atribusi serta mematuhi ODbL. Berkas cukup puluhan fitur agar pemeriksaan warna per ruas mudah dilakukan dengan mata.",
    "steps": [
        "Siapkan halaman dasar: buat peta_web/dd_jalan.html dengan struktur sama seperti lab maplibre-01-peta-interaktif, muat pustaka MapLibre dari CDN, gunakan style raster OpenStreetMap, dan pastikan atribusi tampil pada kontrol atribusi.",
        "Siapkan data berproperti: ekspor GeoJSON garis dengan properti kelas per fitur dari Overpass Turbo atau digitasi sendiri, salin ke folder peta_web sebagai jalan.geojson, lalu buka berkasnya dan catat nilai unik properti kelas yang Anda miliki karena daftar nilai ini menentukan isi ekspresi warna pada langkah berikutnya.",
        "Tambahkan source dan layer dasar: daftarkan map.addSource('jalan', { type: 'geojson', data: 'jalan.geojson' }) lalu map.addLayer dengan type 'line' dan paint line-width 3; jalankan di peramban dan pastikan seluruh garis tampil satu warna bawaan.",
        "Warna per properti dengan get: ubah paint menjadi line-color berisi ekspresi ['get', 'kelas'] sebagaimana contoh resmi data-driven MapLibre; muat ulang peta dan amati bahwa warna tidak lagi seragam karena tiap fitur membaca propertinya sendiri.",
        "Kategoris rapi dengan match: ganti line-color menjadi ['match', ['get', 'kelas'], daftar nilai dan warna pasangan Anda, warna bawaan]; ekspresi match memetakan nilai properti ke warna dan argumen terakhir menjadi fallback; pastikan setiap nilai unik dari langkah 2 tercantum sebelum fallback.",
        "Tangani properti kosong dengan case: bungkus kembali warna menjadi ['case', ['has', 'kelas'], ekspresi match Anda, warna abu khusus] sehingga fitur tanpa properti kelas mendapat warna pembeda; tuliskan di komentar kode bagian mana yang menangani nilai kosong.",
        "Ketebalan mengikuti zoom: beri line-width ekspresi ['interpolate', ['linear'], ['zoom'], nilai pasangan zoom dan piksel] sehingga garis menipis pada zoom rendah dan menebal saat diperbesar; inilah camera expression karena memakai operator zoom.",
        "Bandingkan dengan step: ganti sementara interpolate menjadi ['step', ['zoom'], pasangan nilai bertingkat] lalu muat ulang dan bandingkan perilaku keduanya; catat bahwa interpolate mengubah nilai berangsur sedangkan step melompat pada ambang tertentu, keduanya tercantum pada kelompok ramps, scales, curves di halaman Expressions.",
        "Filter dengan data expression: tambahkan satu tombol di halaman yang memanggil map.setFilter('nama-layer', ['==', ['get', 'kelas'], nilai]) untuk menampilkan hanya satu kelas dan tombol lain untuk mengosongkan filter; data expression pada filter sah menurut style specification.",
        "Verifikasi dukungan dan arsipkan: buka halaman style specification untuk property yang Anda pakai, temukan baris data-driven styling pada tabel SDK Support, dan tuliskan catatan dukungannya; simpan kode final dengan komentar atribusi data dan tangkap tangkapan layar peta pada dua tingkat zoom berbeda untuk laporan."
    ],
    "scientificExplanation": "Simbologi data-driven berarti nilai paint atau layout property sebuah layer dihitung per fitur dari properti data, bukan tetap untuk seluruh layer. MapLibre mengeksekusi ekspresi gaya pada saat fitur digambar: operator get membaca nilai properti fitur, operator has menguji keberadaan properti, sedangkan keluarga operator keputusan seperti case dan match memilih nilai berdasarkan kondisi atau persamaan nilai dengan fallback bawaan. Operator zoom membuat ekspresi menjadi camera expression yang nilainya berubah mengikuti tinggi zoom peta, dan operator interpolate atau step mengatur cara antar nilai: interpolate menyambung nilai secara berangsur pada kurva linear sedangkan step berganti nilai secara diskret pada ambang zoom. Tidak semua property mendukung ekspresi data; dukungan ditandai pada baris data-driven styling tabel SDK Support di style specification, dan operator feature-state yang menata gaya berbasis keadaan interaktif hanya sah pada paint property. Ekspresi juga dapat dipakai pada filter sehingga pilihan tampilan layer bisa dikendalikan dari nilai properti fitur tanpa mengubah data sumber.",
    "expectedOutput": "Satu halaman HTML dengan peta jaringan jalan yang warna garisnya berbeda per kelas dari properti fitur, ruas tanpa atribut kelas berwarna abu pembeda, ketebalan garis berubah antara dua tingkat zoom dengan perbandingan perilaku interpolate lawan step tercatat, satu pasang tombol filter yang menyaring layer berdasarkan properti, dan catatan verifikasi baris data-driven styling pada tabel SDK Support. Tangkapan layar dua tingkat zoom beserta komentar kode atribusi melengkapi laporan.",
    "commonMistakes": [
        "Lupa argumen fallback terakhir pada match sehingga fitur dengan nilai properti di luar daftar gagal digambar",
        "Mengisi warna dengan ['get', 'kelas'] tanpa memastikan nilai properti memang berupa teks warna atau tanpa memetakan nilainya, lalu heran peta tidak berwarna",
        "Menggunakan ekspresi dengan operator zoom pada property yang tidak mendukungnya dan mengabaikan tabel SDK Support yang sebenarnya sudah menyatakan keterbatasan",
        "Mengira step dan interpolate menghasilkan tampilan sama, padahal step berganti nilai secara diskret pada ambang",
        "Memakai operator feature-state pada layout property padahal dokumentasi membatasinya hanya untuk paint property",
        "Menampilkan peta tanpa atribusi OpenStreetMap padahal data jalan bersumber dari OSM"
    ],
    "troubleshooting": [
        "Garis tidak muncul sama sekali: periksa penulisan ekspresi bertingkat dan pastikan setiap pasangan nilai zoom terurut naik",
        "Warna tidak berubah meski sudah pakai get: buka GeoJSON dan pastikan properti kelas benar ada per fitur dengan ejaan konsisten",
        "Semua garis jatuh ke warna bawaan: nilai properti tidak cocok persis dengan daftar match, cek kapitalisasi dan spasi tersembunyi",
        "Tombol filter tidak berpengaruh: pastikan id layer pada setFilter benar dan ekspresi filter memakai bentuk ['==', ['get', 'kelas'], nilai]",
        "Perubahan kode tidak terlihat: lakukan hard reload peramban karena berkas dapat tersimpan dalam cache"
    ],
    "challenge": "Tambahkan layer titik berproperti kategori di atas layer garis, beri warna kategoris dengan match juga untuk circle-radius yang mengikuti zoom lewat interpolate, lalu susun satu legenda manual di sudut halaman berupa daftar warna dan artinya; tuliskan paragraf singkat yang menjelaskan kapan Anda memilih match lawan case dan interpolate lawan step pada desain peta tersebut.",
    "assessment": "Jelaskan cara kerja simbologi data-driven pada MapLibre beserta peran operator get, has, case, dan match; uraikan perbedaan camera expression dengan operator zoom terhadap ekspresi data biasa dan perbedaan perilaku interpolate dengan step; dan tunjukkan langkah memverifikasi dukungan data-driven styling sebuah paint property sebelum memakainya pada proyek.",
    "references": [
        "MapLibre Style Specification: halaman Expressions berisi operator get, has, case, match, step, interpolate, dan feature-state (maplibre.org)",
        "MapLibre GL JS Examples: Style lines with a data-driven property (maplibre.org)",
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    labs = doc["labs"]
    model = [l for l in labs if l["id"] == "geopandas-02-dissolve"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (LAB_SJOIN, LAB_ML_DD):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {l["id"] for l in labs}
    for new in (LAB_SJOIN, LAB_ML_DD):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(LAB_SJOIN); walk(LAB_ML_DD)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(labs, ensure_ascii=False)

    labs.append(LAB_SJOIN)
    labs.append(LAB_ML_DD)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 5. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["labs"]) == len(labs), "jumlah lab tidak konsisten"
    ids = [l["id"] for l in after["labs"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: labs.json kini {len(after['labs'])} entri")
    print(f"  + {LAB_SJOIN['id']} ({LAB_SJOIN['minutes']} mnt, {LAB_SJOIN['difficulty']})")
    print(f"  + {LAB_ML_DD['id']} ({LAB_ML_DD['minutes']} mnt, {LAB_ML_DD['difficulty']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["labs"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
