# -*- coding: utf-8 -*-
"""C-77: tambah 2 lab (visualisasi relief QGIS hillshade dan palet hypsometrik;
geoprosesing lanjutan GeoPandas union dan intersection) ke labs.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash.
Referensi diverifikasi curl 200:
- docs.qgis.org/3.44 user_manual processing_algs qgis rasterterrainanalysis (Hillshade, Z factor, Azimuth, Vertical angle; nilai 0 sampai 255)
- docs.qgis.org/3.44 user_manual working_with_raster raster_properties (Singleband pseudocolor, color ramp)
- geopandas.org/en/stable docs user_guide set_operations (overlay how union/intersection/difference/symmetric_difference/identity, keep_geom_type)
- geopandas.org/en/stable docs user_guide geometric_manipulations (GeoSeries.union, GeoSeries.intersection)"""
import json

PATH = "content/curated/labs.json"

LAB_RELIEF = {
    "id": "qgis-relief-visualisasi",
    "title": "Visualisasi Relief: Hillshade dan Palet Hypsometrik",
    "difficulty": "menengah",
    "minutes": 65,
    "software": ["QGIS"],
    "objectives": [
        "Menghasilkan layer hillshade dari DEM dengan algoritma Hillshade pada kelompok Raster terrain analysis beserta parameter Z factor, Azimuth, dan Vertical angle",
        "Menafsirkan nilai hillshade pada rentang 0 untuk bayangan penuh sampai 255 untuk sinar penuh dan mengaitkannya dengan posisi matahari semu",
        "Menerapkan render type Singleband pseudocolor dengan color ramp hypsometrik pada simbologi DEM melalui dialog Raster Properties",
        "Menumpuk layer hillshade transparan di atas DEM berwarna sebagai teknik penyajian relief yang lazim pada kartografi",
        "Menyusun lembar peta relief sederhana dengan atribusi sumber DEM dan catatan parameter yang dipakai"
    ],
    "scenario": "Lingkungan akademik program studi geografi meminta poster ruang jurusan berupa peta relief gunung berapi di satu kabupaten pilihan. DEM mentah berupa sel gelap abu tidak menarik untuk publik, sementara slope seperti pada lab qgis-07-dem mengukur kecuraman bukan pencahayaan. Anda diminta menyajikan relief secara kartografis: pencahayaan semu dari arah tertentu untuk menonjolkan punggungan dan lembah, warna ketinggian bertingkat dengan palet hypsometrik, lalu kombinasi keduanya pada satu komposisi sehingga pembaca awam langsung memahami bentuk tanah tanpa membaca angka elevasi.",
    "prerequisites": [
        "Lab qgis-07-dem selesai atau terbiasa memuat DEM dan menghasilkan layer derivatif di QGIS",
        "Lab qgis-10-raster-intro selesai atau memahami panel symbology dan render type pada layer raster"
    ],
    "dataset": "Satu tile DEM yang mencakup satu gunung atau perbukitan pilihan dari DEMNAS melalui portal tanahair.indonesia.go.id sebagaimana didaftarkan pada datasets.json dengan token big-demnas; pilih area cukup kecil misalnya seluas satu kecamatan agar proses cepat dan hasil mudah diperiksa. DEMNAS bersumber dari BADAN INFORMASI GEOSPASIAL sehingga setiap peta hasil wajib mencantumkan atribusi sumber data resmi tersebut pada layout dan pada catatan metode.",
    "steps": [
        "Muat DEM dan periksa rentangnya: tambahkan tile DEMNAS ke proyek QGIS baru, buka panel Information pada Properties layer untuk melihat jumlah baris, kolom, ukuran piksel, serta nilai minimum dan maksimum elevasi; catat rentang elevasi tersebut karena menjadi dasar klasifikasi warna nanti.",
        "Hasilkan hillshade bawaan: buka Processing Toolbox, cari algoritma Hillshade pada kelompok Raster terrain analysis, isi Elevation layer dengan DEM Anda, biarkan Z factor 1.0, Azimuth 300.0, dan Vertical angle 40.0 sesuai bawaan dokumentasi, lalu jalankan dan amati layer abu keabuan baru yang menggambarkan pencahayaan semu.",
        "Uji parameter Azimuth: jalankan ulang Hillshade dengan Azimuth 90 lalu 270 dan bandingkan arah punggungan yang terang atau gelap; dokumentasi menyatakan azimuth adalah sudut horizontal matahari searah jarum jam dengan 0 di utara pada rentang 0 sampai 360, sehingga mengubah nilai ini berarti memindahkan arah cahaya.",
        "Uji parameter Z factor dan Vertical angle: buat hillshade dengan Z factor 2 untuk melihat efek eksagerasi vertikal yang membuat hasil tampak lebih berbukit sebagaimana dijelaskan dokumentasi, lalu coba Vertical angle 20 dan 60 dan catat bagaimana ketinggian matahari semu mengubah panjang bayangan.",
        "Beri warna ketinggian dengan palet hypsometrik: buka Properties layer DEM, tab Symbology, ganti Render type menjadi Singleband pseudocolor, pilih Min dan Max sesuai rentang elevasi tercatat, pilih Color ramp bertingkat dari rendah ke tinggi untuk meniru palet hypsometrik, gunakan mode klasifikasi pada Color ramp shader classification lalu Apply dan amati peta warna ketinggian.",
        "Kombinasikan hillshade dengan DEM berwarna: susun urutan layer sehingga hillshade berada di atas DEM berwarna, turunkan Opacity layer hillshade sebagaimana teknik resmi pada dokumentasi yang menyarankan memberi nilai transparansi pada hillshade lalu menumpukannya dengan layer elevasi, dan evaluasi apakah bayangan tetap terbaca tanpa menutupi warna ketinggian.",
        "Rapikan klasifikasi: kembali ke tab Symbology DEM dan sesuaikan jumlah kelas serta batas kelas pada shader agar batas warna jatuh pada ketinggian yang bermakna seperti puncak, tengah lereng, dan dataran; hindari jumlah kelas berlebihan yang membuat gradien sulit dibedakan pada cetak.",
        "Susun lembar peta: buat layout sederhana dengan judul, legenda, skala, dan kotak atribusi yang menyebut DEMNAS BADAN INFORMASI GEOSPASIAL sebagai sumber DEM; ekspor PDF atau PNG dan lampirkan catatan parameter hillshade final yaitu nilai Azimuth, Vertical angle, dan Z factor yang Anda pilih beserta alasannya."
    ],
    "scientificExplanation": "Hillshade adalah simulasi pencahayaan permukaan dari posisi matahari semu yang dihitung dari orientasi permukaan lokal pada DEM. Orientasi permukaan diturunkan dari gradien tinggi sel terhadap tetangganya, lalu dikombinasikan dengan dua parameter geometris: azimuth yaitu sudut horizontal arah cahaya searah jarum jam dengan 0 menghadap utara, dan vertical angle yaitu ketinggian matahari di atas horizon. Nilai keluaran berada pada rentang 0 sampai 255 di mana 0 berarti bayangan penuh dan 255 berarti terkena sinar penuh, sehingga hillshade sejatinya adalah raster rasio terang yang diperlakukan seperti citra grayscale. Parameter Z factor menaikkan skala vertikal sebelum perhitungan dan bermanfaat ketika satuan Z tidak sejajar dengan satuan X dan Y atau ketika perancang peta sengaja menonjolkan relief. Sementara itu palet hypsometrik menerjemahkan kelas elevasi menjadi urutan warna konvensional dari hijau pada dataran menuju kuning, cokelat, hingga putih pada puncak; pada QGIS mekanisme ini diwujudkan render type Singleband pseudocolor yang mengklasifikasi nilai sel ke color ramp melalui color ramp shader. Kombinasi keduanya bekerja karena saling melengkapi: warna hypsometrik membawa informasi ketinggian absolut sedangkan hillshade membawa informasi bentuk relatif melalui bayangan, dan dokumentasi QGIS secara khusus menyarankan pemberian transparansi pada hillshade sebelum ditumpuk di atas layer elevasi agar kedua informasi terbaca sekaligus.",
    "expectedOutput": "Satu proyek QGIS berisi DEM asli, minimal empat varian hillshade dari kombinasi azimuth berbeda, dan DEM bersimbologi Singleband pseudocolor dengan palet hypsometrik; satu komposisi peta akhir yang menumpuk hillshade transparan di atas DEM berwarna; satu layout PDF atau PNG berjudul jelas dengan atribusi DEMNAS; serta tabel catatan singkat berisi rentang elevasi, jumlah kelas, dan parameter hillshade final beserta alasan pemilihannya.",
    "commonMistakes": [
        "Menggunakan hillshade sebagai produk akhir peta tematik tanpa konteks warna ketinggian sehingga pembaca awam sulit menafsirkan",
        "Menumpuk hillshade dengan opacity penuh di atas DEM berwarna sehingga palet hypsometrik tertutup seluruhnya",
        "Lupa mencatat azimuth dan vertical angle yang dipakai sehingga proses tidak dapat direproduksi oleh rekan satu tim",
        "Menganggap perbedaan hillshade antar azimuth sebagai kesalahan perangkat lunak, padahal perubahan arah cahaya memang mengubah bayangan",
        "Mengisi Z factor besar tanpa tujuan kartografis sehingga relief tampak berlebihan dan menyesatkan",
        "Menyajikan peta tanpa atribusi DEMNAS dan BADAN INFORMASI GEOSPASIAL padahal DEM bersumber dari layanan resmi tersebut"
    ],
    "troubleshooting": [
        "Hillshade tampak seragam tanpa bayangan: pastikan DEM benar terbaca dengan rentang elevasi bermakna pada panel Information dan bukan layer kosong atau nodata dominan",
        "Hasil hillshade bising dan berbintik pada DEM beresolusi sangat halus: pilih area lebih luas atau pertimbangkan resampling ringan sebelum menghitung",
        "Warna hypsometrik tidak tampil: pastikan Render type sudah Singleband pseudocolor dan Min Max terisi dari rentang elevasi nyata, bukan bawaan yang keliru",
        "Hillshade menutupi DEM berwarna: turunkan Opacity layer hillshade sesuai teknik dokumentasi hingga kedua informasi terbaca",
        "Layout ekspor tampak gelap atau pudar: periksa resolusi ekspor dan hindari kompresi agresif pada PNG untuk keperluan poster"
    ],
    "challenge": "Buat dua versi poster dari DEM yang sama: versi pagi dengan azimuth sekitar 135 dan versi sore dengan azimuth sekitar 300, lalu tuliskan satu paragraf perbandingan bagaimana perubahan arah cahaya mengubah penonjolan bentuk seperti punggungan, lembah, dan kawah. Tambahkan satu layer batas administrasi dari sumber resmi untuk konteks lokasi dan pastikan atribusi seluruh sumber data lengkap pada kedua layout.",
    "assessment": "Jelaskan makna parameter Z factor, Azimuth, dan Vertical angle pada algoritma Hillshade serta rentang nilai keluaran hillshade; uraikan langkah menerapkan palet hypsometrik melalui Singleband pseudocolor dan color ramp pada QGIS; dan tunjukkan mengapa teknik menumpuk hillshade transparan di atas DEM berwarna menghasilkan penyajian relief yang lebih informatif dibanding masing masing layer sendirian.",
    "references": [
        "Dokumentasi resmi QGIS 3.44: Processing algs, Raster terrain analysis, algoritma Hillshade dengan parameter Z factor, Azimuth, dan Vertical angle (docs.qgis.org)",
        "Dokumentasi resmi QGIS 3.44: Raster Properties, render type Singleband pseudocolor dan color ramp shader classification (docs.qgis.org)",
        "DEMNAS BADAN INFORMASI GEOSPASIAL melalui portal tanahair.indonesia.go.id sebagai sumber DEM dengan atribusi wajib"
    ]
}

LAB_OVERLAY = {
    "id": "geopandas-04-overlay",
    "title": "Geoprosesing Lanjutan: Union dan Intersection pada GeoPandas",
    "difficulty": "menengah",
    "minutes": 75,
    "software": ["Python", "GeoPandas", "Jupyter"],
    "objectives": [
        "Menjalankan operasi himpunan geometri pada GeoSeries dengan metode union dan intersection serta membedakannya dari operasi atribut",
        "Menggunakan gpd.overlay dengan how='union' dan how='intersection' untuk memotong dua layer poligon beserta atributnya",
        "Membaca parameter keep_geom_type untuk mengendalikan tipe geometri hasil overlay dan menangani fragmen garis atau titik",
        "Membandingkan overlay dengan sjoin dari lab geopandas-03-sjoin agar tidak tertukar pada pemilihan metode",
        "Merangkum luas hasil overlay per kelas dengan reproyeksi meter dan mengekspor hasil untuk lampiran laporan"
    ],
    "scenario": "Perencana kampus sebuah perguruan tinggi menerima dua layer poligon dari unit berbeda: layer batas zonasi penggunaan lahan versi tim tata ruang dan layer batas lahan rawan berdasarkan penilaian internal. Laporan perencanaan membutuhkan jawaban dua arah: area mana yang tercakup oleh kedua layer sekaligus untuk prioritas penanganan, dan area mana saja gabungan keduanya untuk pemetaan cakupan program. Potong dan gabung manual di peta tidak dapat direproduksi dan rawan salah; Anda diminta menyelesaikan kedua pertanyaan dengan operasi himpunan geometri pada GeoPandas, memverifikasi perbedaan hasil antar mode, dan menyajikan rekapitulasi luas yang siap dilampirkan.",
    "prerequisites": [
        "Lab geopandas-03-sjoin selesai atau memahami perbedaan join atribut berbasis relasi spasial dengan operasi geometri",
        "Lab geopandas-01-analisis-vektor selesai atau terbiasa reproyeksi to_crs ke CRS meter untuk perhitungan luas"
    ],
    "dataset": "Dua layer poligon satu area studi kecil seperti kampus atau kelurahan: satu layer zonasi atau penggunaan lahan dan satu layer kondisi atau peruntukan lain; sumber yang sah antara hasil digitasi Anda sendiri, berkas praktikum kampus, atau ekspor Overpass Turbo dari OpenStreetMap untuk fitur seperti lahan dan bangunan yang wajib menyertakan atribusi dan mematuhi ODbL. Kolom kelas pada masing masing layer harus ada supaya hasil overlay masih membawa atribut identitas.",
    "steps": [
        "Muat dan periksa kedua layer: buka notebook dengan import geopandas as gpd, muat gdf_zona = gpd.read_file('data/zonasi.geojson') dan gdf_rawan = gpd.read_file('data/rawan.geojson'); periksa crs, shape, columns, dan plot keduanya berdampingan untuk memastikan cakupan area sama dan kolom kelas tersedia.",
        "Samakan CRS dan pastikan geometri valid: reproyeksikan keduanya ke CRS proyeksi meter yang sama dengan to_crs() agar luas bermakna, lalu periksa validitas geometri dan perbaiki bila perlu sebelum operasi himpunan karena operasi geometri sensitif terhadap geometri tidak valid.",
        "Operasi metode langsung pada GeoSeries: pilih satu geometri poligon uji lalu jalankan geom.intersection(poligon_lain) dan geom.union(poligon_lain); visualkan hasilnya dengan plot berlapis dan amati bahwa intersection menghasilkan potongan bersama sedangkan union menghasilkan gabungan keluar dan dalam.",
        "Overlay intersection antar layer: jalankan potong = gpd.overlay(gdf_zona, gdf_rawan, how='intersection') dan inspeksi potong.columns; hasil membawa atribut kedua layer pada tiap fitur potongan, dan potong.plot dengan kolom kelas membantu memverifikasi bahwa hanya area bersama yang tersisa.",
        "Overlay union dan baca atribut kanan kiri: jalankan gabung = gpd.overlay(gdf_zona, gdf_rawan, how='union'); pada hasil union area yang hanya tercakup satu layer muncul dengan nilai atribut layer lain kosong, sehingga kosong tidaknya sebuah kolom justru menjadi informasi tentang keanggotaan cakupan.",
        "Kendalikan tipe geometri hasil: ulangi overlay dengan mengisi keep_geom_type=True dan bandingkan jumlah serta jenis fitur hasil sebelum dan sesudah; parameter ini mengendalikan apakah fragmen geometri berbeda tipe dari hasil operasi dipertahankan atau dibuang, dan catat keputusan Anda pada notebook.",
        "Bandingkan dengan sjoin: jalankan kembali kasus serupa dengan gdf_zona.sjoin(gdf_rawan, how='inner', predicate='intersects') dari lab geopandas-03-sjoin lalu bandingkan geometri hasilnya dengan overlay intersection; tuliskan kesimpulan bahwa sjoin menempelkan atribut tanpa memotong geometri sedangkan overlay benar benar menghitung geometri baru hasil operasi himpunan.",
        "Rekapitulasi luas dan ekspor: hitung luas dengan potong['luas_ha'] = potong.area / 10000 pada CRS meter, susun rekap = potong.groupby(kolom_kelas)['luas_ha'].sum().sort_values(ascending=False), ekspor hasil ke GeoPackage dengan to_file(driver='GPKG') dan baca ulang untuk verifikasi jumlah fitur; tutup notebook dengan catatan sumber data dan atribusi bila data bersumber dari OpenStreetMap."
    ],
    "scientificExplanation": "Operasi overlay bekerja pada semantik himpunan geometri: intersection menghasilkan area yang termuat pada kedua input, union menghasilkan area tercakup salah satu atau keduanya, difference menghasilkan bagian layer pertama yang berada di luar layer kedua, symmetric_difference menghasilkan bagian yang hanya tercakup satu layer, dan identity mempertahankan seluruh geometri layer pertama beserta potongan yang bersinggungan dengan layer kedua. Pada GeoPandas semantik itu tersedia dua jalur: metode langsung pada GeoSeries seperti union dan intersection yang mendelegasikan operasi ke Shapely untuk sepasang geometri atau geometri dengan elemen lain, serta fungsi gpd.overlay yang mengoperasikan seluruh layer sekaligus, menghitung potongan antar fitur, dan menyatukan atribut kedua layer pada hasilnya. Parameter keep_geom_type menyaring tipe geometri hasil sehingga pemanggil dapat memilih mempertahankan hanya poligon misalnya, hal penting karena operasi pada geometri tak beraturan dapat menghasilkan fragmen garis atau titik sisa presisi. Overlay berbeda fungsi dari sjoin: sjoin menggabungkan atribut berdasarkan predikat spasial tanpa mengubah geometri, sedangkan overlay menghasilkan geometri baru hasil operasi himpunan. Karena luas hanya bermakna pada CRS proyeksi, reproyeksi ke meter sebelum perhitungan adalah prasyarat, bukan opsi kosmetik.",
    "expectedOutput": "Notebook Jupyter berisi verifikasi CRS dan validitas kedua layer, hasil metode intersection dan union pada sepasang geometri uji dengan visual berlapis, tabel overlay intersection yang hanya memuat area bersama, tabel overlay union dengan kolom atribut lawan yang kosong pada area keanggotaan tunggal, perbandingan jumlah fitur sebelum sesudah keep_geom_type, kesimpulan perbandingan overlay lawan sjoin, rekapitulasi luas per kelas dalam hektare, dan satu berkas GeoPackage hasil ekspor yang dibaca ulang dan terverifikasi.",
    "commonMistakes": [
        "Menghitung luas hasil overlay pada CRS geografis derajat sehingga angka luas tidak bermakna",
        "Mengira overlay union sama dengan menggabungkan dua tabel atribut, padahal union adalah operasi himpunan geometri",
        "Menukar overlay intersection dengan sjoin predicate intersects lalu heran geometri tidak terpotong karena sjoin tidak memotong geometri",
        "Mengabaikan geometri tidak valid sehingga operasi himpunan gagal atau menghasilkan potongan janggal",
        "Membuang fragmen geometri lain tipe secara gegabah tanpa memahami peran keep_geom_type lalu kehilangan bagian hasil yang seharusnya dianalisis",
        "Menampilkan atau menyebarkan hasil tanpa atribusi OpenStreetMap padahal layer bersumber dari data OSM"
    ],
    "troubleshooting": [
        "Overlay menghasilkan baris geometri kosong: periksa bahwa kedua layer benar benar saling tumpang tindih pada area studi dan CRS keduanya sudah disamakan",
        "Galat TopologyException atau hasil janggal: perbaiki validitas geometri kedua layer sebelum overlay lalu jalankan ulang",
        "Atribut layer kedua berisi NaN banyak pada hasil union: itu normal karena area tersebut hanya tercakup layer pertama; gunakan kosongnya sebagai penanda keanggotaan",
        "Jumlah fitur overlay membengkak: potongan antar fitur memang mengalikan baris; lakukan dissolve per kelas bila rekapitulasi membutuhkan satu fitur per kelas",
        "Luas tidak konsisten antar eksekusi: pastikan reproyeksi ke CRS meter dilakukan sebelum .area dan tidak ada penyaringan baris yang tak sengaja mengubah seleksi"
    ],
    "challenge": "Tambahkan layer poligon ketiga misalnya batas manajemen unit, jalankan overlay berlapis untuk menjawab satu pertanyaan kebijakan seperti luas area prioritas per unit manajemen, lalu susun satu tabel rekap akhir dan satu paragraf temuan kualitatif; dokumentasikan pilihan how dan keep_geom_type pada setiap langkah beserta batasan metode agar penilaian sejawat dapat mengulang alur Anda.",
    "assessment": "Jelaskan semantik lima mode overlay yaitu union, intersection, difference, symmetric_difference, dan identity beserta perbedaan hasilnya; uraikan perbedaan mendasar antara overlay dan sjoin termasuk soal geometri hasil; dan tunjukkan alur kerja lengkap dari penyamaan CRS dan validitas geometri hingga rekapitulasi luas hektare per kelas yang siap dilampirkan ke laporan perencanaan.",
    "references": [
        "Dokumentasi resmi GeoPandas: Set operations with overlay untuk gpd.overlay dengan how union, intersection, difference, symmetric_difference, identity, dan keep_geom_type (geopandas.org)",
        "Dokumentasi resmi GeoPandas: Geometric manipulations untuk metode GeoSeries.union dan GeoSeries.intersection (geopandas.org)",
        "Dokumentasi resmi Shapely: set operations pada objek geometri sebagai dasar semantik himpunan (shapely.readthedocs.io)"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    labs = doc["labs"]
    model = [l for l in labs if l["id"] == "geopandas-03-sjoin"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (LAB_RELIEF, LAB_OVERLAY):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {l["id"] for l in labs}
    for new in (LAB_RELIEF, LAB_OVERLAY):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(LAB_RELIEF); walk(LAB_OVERLAY)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(labs, ensure_ascii=False)

    labs.append(LAB_RELIEF)
    labs.append(LAB_OVERLAY)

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
    print(f"  + {LAB_RELIEF['id']} ({LAB_RELIEF['minutes']} mnt, {LAB_RELIEF['difficulty']})")
    print(f"  + {LAB_OVERLAY['id']} ({LAB_OVERLAY['minutes']} mnt, {LAB_OVERLAY['difficulty']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["labs"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
