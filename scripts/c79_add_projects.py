# -*- coding: utf-8 -*-
"""C-79: tambah 2 proyek (keterjangkauan pasar tradisional OSM kualitatif;
profil kemiringan lereng DEMNAS kualitatif) ke projects.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
tanpa angka fabrikasi; rubric berjumlah 100.
Referensi diverifikasi curl 200:
- wiki.openstreetmap.org/wiki/Tag:amenity%3Dmarketplace
- overpass-turbo.eu
- tanahair.indonesia.go.id dan tanahair.indonesia.go.id/demnas/
- docs.qgis.org/3.44 processing_algs qgis rasterterrainanalysis (Slope)
- openstreetmap.org"""
import json

PATH = "content/curated/projects.json"

PROJ_PASAR = {
    "id": "proj-pasar-keterjangkauan",
    "title": "Keterjangkauan Pasar Tradisional dari Data OSM",
    "category": "Accessibility",
    "difficulty": "menengah",
    "hours": 12,
    "problem": "Perencanaan layanan pasar sering dibicarakan tanpa peta yang dapat diperiksa ulang: siapa yang berdekatan dengan pasar dan wilayah mana yang tampak jauh dari pasar mana pun. Proyek ini melatih pembacaan keterjangkauan secara kualitatif: titik pasar tradisional diidentifikasi dari tag amenity=marketplace pada data OpenStreetMap (osm) untuk satu kota kecil pilihan, jarak peruntukan dibaca melalui zona penyangga dengan ambang yang dinyatakan jujur sebagai asumsi metode bukan standar resmi, lalu unit administrasi referensi dikategorikan berdasarkan keberadaan pasar di dalam zona tersebut. Fokusnya adalah kejujuran pembacaan: proyek tidak memiliki data perjalanan sungguhan, tidak mengukur waktu tempuh, dan tidak menetapkan status layanan resmi apa pun.",
    "context": "Pilih satu kota kecil atau satu kota besar yang dibatasi hanya pada beberapa kecamatan agar pemeriksaan manual masih mungkin. Titik pasar diambil dari ekspor Overpass Turbo (overpass-turbo.eu) atas data OpenStreetMap dengan tag amenity=marketplace dan wajib menyertakan atribusi serta mematuhi ODbL; acuan batas administrasi diambil dari GADM Indonesia (gadm-id) sesuai ketentuan lisensinya; basemap OpenStreetMap (openstreetmap.org) dipakai sebagai pembanding visual. Pasar pada OpenStreetMap bergantung kelengkapan pemetaan komunitas sehingga pasar yang belum dipetakan tidak akan muncul; kondisi ini harus dicatat sebagai keterbatasan, bukan dianggap pasar tidak ada.",
    "question": "Unit administrasi mana pada kota pilihan yang terletak dekat atau jauh dari titik pasar menurut zona penyangga dengan ambang asumsi metode, seberapa besar kesenjangan cakupan antarkecamatan yang terbaca dari peta, dan keterbatasan apa yang membatasi pembacaan keterjangkauan dari data titik OSM tanpa data perjalanan sungguhan?",
    "objectives": [
        "Mengekstrak titik amenity=marketplace untuk wilayah pilihan dari Overpass Turbo atas data OpenStreetMap dengan atribusi dan kepatuhan ODbL",
        "Memuat acuan batas administrasi GADM pada CRS meter dan menyelaraskan cakupan dengan titik pasar",
        "Membangun zona penyangga dengan ambang jarak yang dinyatakan eksplisit sebagai asumsi metode bukan standar resmi",
        "Mengategorikan unit administrasi berdasarkan keberadaan pasar di dalam zona dan menyusun tabel pembacaan kualitatif",
        "Menyusun peta keterjangkauan dengan atribusi lengkap dan daftar keterbatasan yang menyatakan proyek bukan penetapan wilayah layanan resmi"
    ],
    "skills": [
        "gis-query",
        "gis-analysis",
        "cartography"
    ],
    "prerequisites": [
        "Lab qgis-05-buffer",
        "Lab qgis-08-attributes"
    ],
    "datasets": [
        "osm",
        "gadm-id"
    ],
    "software": [
        "QGIS"
    ],
    "workflow": [
        "Tetapkan wilayah studi pilihan dan muat batas administrasi GADM pada QGIS dengan CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs",
        "Buat kueri Overpass Turbo untuk tag amenity=marketplace pada wilayah studi, ekspor GeoJSON, catat tanggal ekspor dan sumber atribusi OpenStreetMap, lalu muat titik pasar pada QGIS",
        "Periksa titik pasar satu per satu terhadap basemap dan daftar penamaan lokal untuk membuang duplikat atau tag yang keliru, serta catat pasar yang Anda ketahui ada namun belum dipetakan sebagai keterbatasan kelengkapan data",
        "Bangun zona penyangga pada titik pasar dengan ambang jarak meter yang Anda nyatakan sebagai asumsi metode, buat dua tingkat zona misalnya dekat dan menengah, dan tuliskan alasannya pada catatan metode",
        "Potong zona pada batas administrasi, kategorikan tiap unit administrasi berdasarkan keberadaan pasar di dalam zona dekat atau menengah, lalu susun tabel pembacaan per kecamatan",
        "Susun peta keterjangkauan dengan simbologi kategoris, legenda yang menyebut ambang asumsi, atribusi OpenStreetMap dan GADM, serta satu paragraf interpretasi kualitatif beserta daftar keterbatasan eksplisit"
    ],
    "methodology": "Deskriptif-kualitatif berbasis data komunitas terbuka: titik pasar dari tag amenity=marketplace pada OpenStreetMap dibaca terhadap zona penyangga dengan ambang jarak yang dinyatakan terbuka sebagai asumsi metode dan unit administrasi dikategorikan dari keberadaan pasar di dalam zona. Proyek tidak memiliki data perjalanan sungguhan sehingga tidak menghitung waktu tempuh, tidak melakukan analisis jaringan, tidak menetapkan wilayah layanan resmi, dan tidak mengklaim kelengkapan data pasar; pembacaan hanya menggambarkan kedekatan geometris dari titik yang telah dipetakan komunitas.",
    "limitations": "Kelengkapan data OpenStreetMap tidak seragam sehingga pasar yang belum dipetakan tidak muncul dan kategori jauh bisa keliru bagi wilayah yang pasar riilnya belum terdata; ambang zona penyangga adalah asumsi metode bukan standar keterjangkauan resmi dan tidak mempertimbangkan kondisi jalan, kemacetan, medan, maupun moda; analisis menggunakan jarak euclidean bukan jarak sepanjang jaringan jalan sehingga zona tidak menggambarkan rute perjalanan nyata; batas unit administrasi GADM hanya acuan referensi menurut lisensinya dan bukan batas resmi penataan ruang; proyek tidak menetapkan status pasar, tidak menilai kelayakan pasar baru, dan hasilnya tidak boleh dikutip sebagai penunjukan wilayah layanan resmi.",
    "deliverables": [
        "Berkas titik pasar hasil ekspor Overpass Turbo beserta catatan tanggal ekspor, atribusi OpenStreetMap, dan hasil pemeriksaan duplikat",
        "Tabel kategorisasi unit administrasi berdasarkan zona penyangga dengan penjelasan ambang asumsi metode agar dapat diperiksa ulang",
        "Peta keterjangkauan kualitatif dengan simbologi kategoris, legenda, atribusi OpenStreetMap dan GADM yang lengkap",
        "Laporan interpretasi antarkecamatan beserta daftar keterbatasan kelengkapan data dan asumsi metode yang eksplisit"
    ],
    "rubric": [
        {
            "criterion": "Ekstraksi titik amenity=marketplace benar dengan atribusi OpenStreetMap dan pemeriksaan duplikat terdokumentasi",
            "weight": 20
        },
        {
            "criterion": "Zona penyangga dibangun pada CRS meter dengan ambang yang dinyatakan eksplisit sebagai asumsi metode",
            "weight": 20
        },
        {
            "criterion": "Kategorisasi unit administrasi transparan dan dapat diperiksa ulang dari tabel",
            "weight": 20
        },
        {
            "criterion": "Peta rapi dengan legenda yang menyebut ambang asumsi dan atribusi lengkap",
            "weight": 20
        },
        {
            "criterion": "Daftar keterbatasan kelengkapan data OSM dan jarak euclidean eksplisit dan jujur",
            "weight": 20
        }
    ],
    "references": [
        "OpenStreetMap: tag amenity=marketplace pada wiki resmi OSM (wiki.openstreetmap.org)",
        "Overpass Turbo untuk ekspor data OpenStreetMap (overpass-turbo.eu)",
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright",
        "Batas administrasi GADM (gadm.org)"
    ]
}

PROJ_LERENG = {
    "id": "proj-lereng-demnas",
    "title": "Profil Kemiringan Lereng dari DEMNAS",
    "category": "Environmental Geography",
    "difficulty": "menengah",
    "hours": 14,
    "problem": "Pembacaan lahan miring sering melompat langsung ke klaim rawan tanpa dasar yang dapat diperiksa ulang. Proyek ini melatih pembuatan profil kemiringan secara kualitatif: DEM nasional DEMNAS dari portal tanahair (big-demnas) dipotong pada satu wilayah pilihan, kemiringan dihitung dari DEM pada CRS meter, kelas kemiringan dibentuk dengan ambang yang dinyatakan jujur sebagai asumsi pembacaan bukan klasifikasi resmi, lalu proporsi kelas dibaca per unit administrasi referensi. Fokusnya adalah disiplin kualitatif: DEMNAS punya resolusi dan keterbatasan presisi tersendiri, klasifikasi ambang bukan penetapan resmi, dan profil ini tidak boleh dikutip sebagai zonasi rawan gerakan tanah maupun dasar rekayasa.",
    "context": "Pilih satu wilayah berkontur bervariasi seperti satu kecamatan yang memuat dataran sekaligus lereng agar kelas kemiringan terbaca bermakna. DEM diambil dari DEMNAS melalui portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL; acuan batas administrasi diambil dari GADM Indonesia (gadm-id) sesuai ketentuan lisensinya; basemap OpenStreetMap (openstreetmap.org) dipakai sebagai pembanding visual. Algoritma Slope tersedia pada kelompok Raster terrain analysis di QGIS dan parameter perhitungannya dirujuk pada dokumentasi resmi QGIS.",
    "question": "Bagaimana komposisi kelas kemiringan pada wilayah pilihan menurut DEMNAS dengan ambang pembacaan yang dinyatakan, unit administrasi referensi mana yang dominan lereng curam atau dataran menurut perhitungan tersebut, dan keterbatasan apa yang membatasi profil kemiringan dari DEM nasional agar tidak dikutip sebagai zonasi resmi?",
    "objectives": [
        "Mengunduh DEMNAS wilayah pilihan dari portal tanahair dengan atribusi BADAN INFORMASI GEOSPASIAL yang benar",
        "Memuat DEM dan batas administrasi referensi pada CRS proyeksi meter dan memastikan keduanya selaras cakupan",
        "Menghitung kemiringan dengan algoritma Slope pada Raster terrain analysis QGIS sesuai dokumentasi resmi",
        "Membentuk kelas kemiringan dengan ambang yang dinyatakan eksplisit sebagai asumsi pembacaan dan menghitung proporsi kelas per unit administrasi",
        "Menyusun peta profil kemiringan dengan atribusi lengkap dan daftar keterbatasan yang menyatakan proyek bukan zonasi rawan resmi"
    ],
    "skills": [
        "remote-sensing",
        "gis-analysis",
        "cartography"
    ],
    "prerequisites": [
        "Lab qgis-07-dem",
        "Lab qgis-04-crs"
    ],
    "datasets": [
        "big-demnas",
        "gadm-id"
    ],
    "software": [
        "QGIS"
    ],
    "workflow": [
        "Unduh tile DEMNAS wilayah pilihan dari portal tanahair.indonesia.go.id/demnas dan catat resolusi produk serta atribusi BADAN INFORMASI GEOSPASIAL",
        "Muat DEMNAS dan batas administrasi GADM pada QGIS, potong DEM pada batas wilayah studi, lalu reproyeksikan ke CRS meter sebagaimana dipraktikkan pada lab qgis-04-crs karena kemiringan membutuhkan satuan horizontal dan vertikal yang selaras",
        "Hitung kemiringan dengan algoritma Slope pada kelompok Raster terrain analysis Processing Toolbox sesuai parameter dokumentasi resmi QGIS dan periksa rentang nilai hasil pada panel Information",
        "Bentuk kelas kemiringan dengan ambang yang Anda nyatakan sebagai asumsi pembacaan misalnya datar, landai, dan curam, tuliskan alasan tiap ambang pada catatan metode, dan jangan menautkannya dengan regulasi resmi apa pun",
        "Hitung proporsi luas tiap kelas kemiringan per unit administrasi pada CRS meter dengan statistik berbasis wilayah dan susun tabel profil per desa atau kecamatan",
        "Susun peta profil kemiringan dengan legenda kelas dan atribusi lengkap lalu tutup laporan dengan interpretasi kualitatif antarunit administrasi serta daftar keterbatasan DEM dan metode secara eksplisit"
    ],
    "methodology": "Deskriptif-kualitatif berbasis DEM nasional terbuka: kemiringan dihitung dari DEMNAS pada CRS meter dengan algoritma Slope QGIS, diklasifikasi dengan ambang yang dinyatakan terbuka sebagai asumsi pembacaan, dan proporsi kelas dibaca per unit administrasi referensi tanpa mengarang angka resmi. Proyek tidak memvalidasi kemiringan dengan pengukuran lapangan, tidak mengaitkan kelas dengan bahaya apa pun, tidak menetapkan zonasi rawan gerakan tanah, dan hasilnya tidak boleh dikutip sebagai dasar rekayasa maupun dokumen penataan ruang.",
    "limitations": "Resolusi DEMNAS membatasi detail bentuk lahan kecil sehingga lereng pada fitur sempit seperti tanggul atau galian bisa tidak terwakili; reproyeksi dan resampling DEM dapat mengubah nilai kemiringan sel dan harus dicatat sebagai bagian metode; ambang kelas kemiringan adalah asumsi pembacaan yang ditetapkan peneliti bukan klasifikasi resmi dan pilihan ambang berbeda akan menghasilkan profil berbeda; batas unit administrasi GADM hanya acuan referensi menurut lisensinya dan bukan batas resmi penataan ruang; produk mewakili periode perekaman DEMNAS dan bukan kondisi mutakhir; proyek tidak menghitung stabilitas lereng, tidak menilai bahaya, dan hasilnya tidak boleh dikutip sebagai zonasi rawan gerakan tanah resmi.",
    "deliverables": [
        "DEMNAS terpotong wilayah studi beserta atribusi BADAN INFORMASI GEOSPASIAL dan catatan resolusi serta proses reproyeksi",
        "Raster kemiringan hasil algoritma Slope dengan rentang nilai yang terverifikasi pada panel Information",
        "Tabel proporsi kelas kemiringan per unit administrasi referensi dengan penjelasan ambang asumsi agar dapat diperiksa ulang",
        "Peta profil kemiringan dengan legenda kelas dan atribusi lengkap beserta laporan interpretasi kualitatif dan daftar keterbatasan eksplisit"
    ],
    "rubric": [
        {
            "criterion": "Unduhan dan pemotongan DEMNAS benar dengan atribusi BADAN INFORMASI GEOSPASIAL lengkap",
            "weight": 20
        },
        {
            "criterion": "Perhitungan kemiringan pada CRS meter sesuai dokumentasi algoritma Slope dan rentang nilai terverifikasi",
            "weight": 20
        },
        {
            "criterion": "Klasifikasi ambang dinyatakan eksplisit sebagai asumsi pembacaan dan proporsi per unit administrasi dapat diperiksa ulang",
            "weight": 20
        },
        {
            "criterion": "Peta profil rapi dengan legenda kelas dan atribusi lengkap",
            "weight": 20
        },
        {
            "criterion": "Daftar keterbatasan DEM dan metode eksplisit dengan penegasan bukan zonasi resmi",
            "weight": 20
        }
    ],
    "references": [
        "DEMNAS BADAN INFORMASI GEOSPASIAL melalui portal tanahair.indonesia.go.id/demnas dengan atribusi wajib",
        "QGIS User Manual: algoritma Slope pada kelompok Raster terrain analysis (docs.qgis.org)",
        "Batas administrasi GADM (gadm.org)",
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    pr = doc["projects"]
    model = [p for p in pr if p["id"] == "proj-coastal-landcover"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (PROJ_PASAR, PROJ_LERENG):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {p["id"] for p in pr}
    for new in (PROJ_PASAR, PROJ_LERENG):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. rubric jumlah 100
    for new in (PROJ_PASAR, PROJ_LERENG):
        total = sum(r["weight"] for r in new["rubric"])
        assert total == 100, f"rubric {new['id']} jumlah {total}"

    # 4. dataset token terdaftar
    reg = {d["id"] for d in json.load(open("content/curated/datasets.json"))["datasets"]}
    for new in (PROJ_PASAR, PROJ_LERENG):
        for ds in new["datasets"]:
            assert ds in reg, f"dataset tidak terdaftar: {ds}"

    # 5. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(PROJ_PASAR); walk(PROJ_LERENG)

    # 6. snapshot byte lama (append-only)
    before_dump = json.dumps(pr, ensure_ascii=False)

    pr.append(PROJ_PASAR)
    pr.append(PROJ_LERENG)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 7. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["projects"]) == len(pr), "jumlah proyek tidak konsisten"
    ids = [p["id"] for p in after["projects"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: projects.json kini {len(after['projects'])} entri")
    print(f"  + {PROJ_PASAR['id']} ({PROJ_PASAR['category']}, {PROJ_PASAR['hours']} jam)")
    print(f"  + {PROJ_LERENG['id']} ({PROJ_LERENG['category']}, {PROJ_LERENG['hours']} jam)")
    # 8. entri lama byte identik (append-only)
    assert json.dumps(after["projects"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
